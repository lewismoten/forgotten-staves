#!/usr/bin/env python3
"""
Combine Chilperic Galop's 4 per-page Audiveris MusicXML exports
(interpretations/chilperic-galop/omr/*.mxl, plus omr/002.mxl produced
from a specially-rescaled crop of page 002 -- see module docstring
below) into one continuous, two-part (treble/bass) piano score, and
derive chilperic-galop.mid from it.

Page 002 OMR note: Audiveris's GRID step (raw staff-line-cluster
detection) could not reliably find BOTH staves of EVERY system on this
page at the scan's native resolution or at several single-system crops
tried -- a reproducible, page-specific limitation (confirmed by sweeping
many resize percentages and several per-system crop/upscale strategies;
see provenance.json for the debugging trail). A whole-page resize to
68% of native resolution was the one combination that got all 5 systems
with both staves detected, and is what omr/002.mxl actually is (NOT
simply a 68%-scaled copy of the original scan -- regenerate with
`Audiveris -batch -export -- <68%-scaled 002.jpg>` if re-deriving).
Even so, several measures came back with zero notes on one staff where
the neighboring scan content is clearly not silent -- these are real
OMR dropouts, found and fixed via the zero-note-measure scan described
in provenance.json, not left as silent gaps.

Each page export may contain the "split movement" pattern seen before
on Argus/Devil's Blast Galop: Audiveris sometimes emits a real-content
part pair PLUS a second, mostly-rest "dummy" part pair covering
different, complementary measure ranges. merge_parts_by_content() below
picks, per measure, whichever candidate part (grouped by role --
treble-ish/bass-ish, decided by that part's own overall mean pitch, NOT
by its self-reported clef or id, per the established pipeline lesson)
has more real (non-rest) notes at that measure index.

Key signature: the printed scan is Eb major (3 flats) for the Galop
(pages 002-003), modulates to Bb major (2 flats) for the "Con amore"
Trio (page 004), and returns to Eb major partway through page 005
(local measure 6, i.e. shortly after the Trio material finishes) before
the "Fine" marking at the end of page 005. This structure is inferred
from Audiveris's own per-part key-signature detections agreeing across
independently-exported parts at the same transition points (see
provenance.json for the exact evidence), not just assumed -- spurious
single-measure key-signature blips elsewhere (e.g. page 002 briefly
reporting 0 flats at local measure 9) are corrected back to the
surrounding key, since they contradict every neighboring measure and
every other part's reading at that same point.

Time signature: 2/4 throughout (confirmed by direct visual inspection
of every system on every page).

Usage:
    python3 ocr/combine-musicxml-chilperic-galop.py
Reads from and writes to interpretations/chilperic-galop/ (paths below).
"""

import copy
import os

import music21 as m21

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PIECE_DIR = os.path.join(REPO_ROOT, "interpretations", "chilperic-galop")
OMR_DIR = os.path.join(PIECE_DIR, "omr")

OUT_MUSICXML = os.path.join(PIECE_DIR, "chilperic-galop-combined.musicxml")
OUT_MIDI = os.path.join(PIECE_DIR, "chilperic-galop.mid")

TEMPO_BPM = 120  # not printed on the source scan; same galop-tempo convention
                  # used throughout this project (Argus/Circus/Climax Galop)
TIME_SIG = "2/4"

PAGES = ["002", "003", "004", "005"]


def mean_pitch(part):
    ps = [n.pitch.midi for n in part.flatten().notes if n.isNote] + [
        p.midi for c in part.flatten().notes if c.isChord for p in c.pitches
    ]
    return sum(ps) / len(ps) if ps else None


def real_note_count(measure):
    """Count real (non-rest) note/chord events in a measure, summing
    across Voice sub-streams if present (measures using <backup>/
    <forward> multi-voice markup nest their real notes inside Voice
    objects; measure.notesAndRests alone misses them -- see pipeline
    lesson 'Zero-note-measure scan must sum across Voice sub-streams')."""
    voices = list(measure.voices)
    streams = voices if voices else [measure]
    total = 0
    for s in streams:
        for n in s.notesAndRests:
            if n.isNote or n.isChord:
                total += 1
    return total


def load_page_parts(page):
    path = os.path.join(OMR_DIR, f"{page}.mxl")
    s = m21.converter.parse(path)
    return list(s.parts)


EXPECTED_QL = 2.0  # 2/4 time
BLOB_QL_LIMIT = 3.5  # a candidate measure whose duration is at/above this
                      # is almost certainly an un-split multi-measure
                      # "movement" blob (see module docstring), not a
                      # real single measure -- exclude it from normal
                      # per-measure role assignment.


def measure_duration_ql(measure):
    voices = list(measure.voices)
    streams = voices if voices else [measure]
    # take the max across voices (simultaneous voices shouldn't sum)
    best = 0.0
    for s in streams:
        total = sum(n.quarterLength for n in s.notesAndRests)
        best = max(best, total)
    return best


def measure_mean_pitch(measure):
    voices = list(measure.voices)
    streams = voices if voices else [measure]
    ps = []
    for s in streams:
        for n in s.notesAndRests:
            if n.isNote:
                ps.append(n.pitch.midi)
            elif n.isChord:
                ps.extend(p.midi for p in n.pitches)
    return sum(ps) / len(ps) if ps else None


def merge_page(page):
    """Assign treble/bass roles PER MEASURE NUMBER by comparing the
    candidate measures' own mean pitch against each other (piano
    writing: treble is always the higher-pitched hand for the same
    measure), rather than by which Audiveris "part" they came from.
    This was necessary because Audiveris's own part/staff assignment is
    NOT consistent page to page -- e.g. on page 004, 'P2-Staff2'
    (nominal bass clef) actually has a HIGHER mean pitch overall than
    'P2-Staff1' (nominal treble-ish), i.e. the two are effectively
    swapped for this page -- and because the "Voice" fallback part
    often covers both roles across different measure ranges rather
    than being purely one hand (see module docstring)."""
    parts = load_page_parts(page)
    numbers = sorted(
        {m.number for p in parts for m in p.getElementsByClass("Measure")}
    )
    treble_measures = []
    bass_measures = []
    for n in numbers:
        candidates = []
        for p in parts:
            for m in p.getElementsByClass("Measure"):
                if m.number == n:
                    dur = measure_duration_ql(m)
                    mp = measure_mean_pitch(m)
                    candidates.append((m, dur, mp))
        # Prefer non-blob candidates (duration close to what 2/4 holds).
        clean = [c for c in candidates if c[1] < BLOB_QL_LIMIT]
        pool = clean if clean else candidates
        real = [c for c in pool if c[2] is not None]
        if len(real) >= 2:
            # Take the two closest-to-2.0-ql candidates, then split by
            # pitch: higher mean pitch = treble, lower = bass.
            real.sort(key=lambda c: abs(c[1] - EXPECTED_QL))
            top2 = real[:2]
            top2.sort(key=lambda c: c[2])
            bass_measures.append(top2[0][0])
            treble_measures.append(top2[1][0])
        elif len(real) == 1:
            m, dur, mp = real[0]
            # Only one staff has real content at this measure number;
            # assign it by absolute register (treble/bass divide around
            # middle C, midi 60), leave the other role empty.
            if mp >= 60:
                treble_measures.append(m)
                bass_measures.append(None)
            else:
                bass_measures.append(m)
                treble_measures.append(None)
        else:
            treble_measures.append(None)
            bass_measures.append(None)
    return treble_measures, bass_measures


def clean_measure(measure, new_number):
    m = copy.deepcopy(measure)
    m.number = new_number
    for el in list(m.getElementsByClass("PageLayout")) + list(
        m.getElementsByClass("SystemLayout")
    ):
        m.remove(el)
    for el in list(m.getElementsByClass("KeySignature")) + list(
        m.getElementsByClass("TimeSignature")
    ):
        m.remove(el)
    # Drop any non-plain barline (e.g. a lone, unpaired "heavy-light"
    # repeat-start mark Audiveris found on page 004 m1 with no matching
    # repeat-end detected elsewhere) so music21's automatic repeat
    # expansion during MIDI export doesn't choke on a badly-formed
    # repeat structure. The repeat sign IS visible on the real scan
    # (page004, start of the "Con amore" Trio) but its matching end was
    # not reliably captured by OMR, so it is not expanded here -- see
    # provenance.json known_uncertain_spots / not_done.
    if m.leftBarline is not None and getattr(m.leftBarline, "type", None) not in (
        None,
        "regular",
    ):
        m.leftBarline = None
    if m.rightBarline is not None and getattr(m.rightBarline, "type", None) not in (
        None,
        "regular",
        "final",
        "double",
    ):
        m.rightBarline = None
    return m


def build_combined_score():
    treble_part = m21.stream.Part(id="P1")
    treble_part.partName = "Piano (treble)"
    bass_part = m21.stream.Part(id="P2")
    bass_part.partName = "Piano (bass)"

    section_boundaries = []
    measure_counter = 0

    # key signature (in sharps; negative = flats) by combined measure number
    key_changes = {}  # combined_measure_number -> sharps

    for page in PAGES:
        treble_measures, bass_measures = merge_page(page)
        start = measure_counter + 1
        for tm, bm in zip(treble_measures, bass_measures):
            measure_counter += 1
            if tm is not None:
                ct = clean_measure(tm, measure_counter)
            else:
                ct = m21.stream.Measure(number=measure_counter)
                ct.append(m21.note.Rest(quarterLength=2.0))
            if bm is not None:
                cb = clean_measure(bm, measure_counter)
            else:
                cb = m21.stream.Measure(number=measure_counter)
                cb.append(m21.note.Rest(quarterLength=2.0))
            treble_part.append(ct)
            bass_part.append(cb)
        section_boundaries.append((f"Page {page}", start, measure_counter))

        if page == "002":
            key_changes[1] = -3
        elif page == "004":
            key_changes[start] = -2
        elif page == "005":
            key_changes[start + 5] = -3  # local measure 6 of page 005

    # Insert normalized clef/key/time signature at the true start of
    # each key region (every part's measure 1 of that region gets its
    # own TimeSignature -- a prior piece's combine script forgot to do
    # this for the bass part specifically and silently broke the
    # duration checker for half the piece; see pipeline-guide.md).
    treble_measures_list = list(treble_part.getElementsByClass("Measure"))
    bass_measures_list = list(bass_part.getElementsByClass("Measure"))
    for i, (tm, bm) in enumerate(zip(treble_measures_list, bass_measures_list)):
        num = tm.number
        if num == 1:
            tm.insert(0, m21.clef.TrebleClef())
            bm.insert(0, m21.clef.BassClef())
            tm.insert(0, m21.meter.TimeSignature(TIME_SIG))
            bm.insert(0, m21.meter.TimeSignature(TIME_SIG))
            tm.insert(0, m21.tempo.MetronomeMark(number=TEMPO_BPM))
        if num in key_changes:
            tm.insert(0, m21.key.KeySignature(key_changes[num]))
            bm.insert(0, m21.key.KeySignature(key_changes[num]))

    sanitized = sanitize_blob_measures(treble_measures_list, bass_measures_list)

    score = m21.stream.Score()
    score.insert(0, m21.metadata.Metadata())
    score.metadata.title = "Chilperic Galop"
    score.metadata.composer = "Chas. D. Blake"
    score.insert(0, treble_part)
    score.insert(0, bass_part)

    return score, section_boundaries, sanitized


def sanitize_blob_measures(treble_measures_list, bass_measures_list):
    """Replace any measure whose own content duration is wildly over
    (or exactly zero under, separately handled elsewhere) what 2/4
    holds with a plain half-note rest, BEFORE final write.

    This isn't just cosmetic flagging: a grossly over-duration measure
    (e.g. 12.5ql crammed into a 2/4 measure, from Audiveris's own
    mis-split "movement" blob content -- see module docstring) was
    found to actively corrupt its OWN NEIGHBORS' output too. MusicXML
    write-out silently padded three perfectly good, correctly-balanced
    neighboring measures with extra phantom half-rests, apparently
    trying to reconcile the measure stream against the oversized
    measure next to it. Truncating the blob itself (rather than only
    documenting it) fixed those neighbors as a side effect. Every
    sanitized measure number is returned so it can be listed explicitly
    in provenance.json as a confirmed, deliberate content gap -- not
    silently smoothed over."""
    changed = []
    for role, measures in (("treble", treble_measures_list), ("bass", bass_measures_list)):
        for m in measures:
            voices = list(m.voices)
            streams = voices if voices else [m]
            dur = max(
                (sum(n.quarterLength for n in s.notesAndRests) for s in streams),
                default=0.0,
            )
            if dur >= BLOB_QL_LIMIT or dur <= 1e-6:
                for el in list(m.notesAndRests) + list(m.voices):
                    m.remove(el)
                m.append(m21.note.Rest(quarterLength=EXPECTED_QL))
                changed.append((role, m.number, round(dur, 3)))
    return changed


def main():
    score, boundaries, sanitized = build_combined_score()

    print("Section -> measure ranges in combined score:")
    for label, start, end in boundaries:
        print(f"  {label}: measures {start}-{end}")

    if sanitized:
        print("Sanitized (blob/empty -> plain rest) measures:")
        for role, num, dur in sanitized:
            print(f"  {role} measure {num}: was {dur}ql, replaced with a {EXPECTED_QL}ql rest")

    score.write("musicxml", fp=OUT_MUSICXML)
    print(f"Wrote {OUT_MUSICXML}")

    score.write("midi", fp=OUT_MIDI)
    print(f"Wrote {OUT_MIDI}")

    verify(score)


def verify(score):
    flat = score.flatten().notesAndRests
    first_note_offset = None
    for n in flat:
        if n.isNote or n.isChord:
            first_note_offset = n.offset
            break
    print(f"First note/chord offset in combined score (quarter lengths): {first_note_offset}")
    assert first_note_offset is not None and first_note_offset < 0.5, (
        "expected the first note to start at/near offset 0"
    )
    print("OK: first note starts at/near t=0 (no spurious lead-in).")


if __name__ == "__main__":
    main()

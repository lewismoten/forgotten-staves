#!/usr/bin/env python3
"""
Combine "Our Watch" Galop's 5 per-page Audiveris MusicXML exports
(interpretations/our-watch-galop/omr/*.mxl) into one continuous,
two-part (treble/bass) piano score, and derive our-watch-galop.mid
from it.

Page 002 was exported by Audiveris as TWO movements (a real split at
the printed "Introduction." / "Galop." section break on the same
physical page, not a bug): 002.mvt1.mxl (4-measure Introduction) and
002.mvt2.mxl (15-measure Galop opening). Both are treated as ordinary
page segments here, concatenated in printed order.

Pages 004 and 005 each exported 4 parts: 2 real Piano staves plus 2
"Voice"-id dummy parts that are mostly rests (the established
pattern from Argus/Devil's Blast/Chilperic Galop). merge_page() below
assigns treble/bass roles PER MEASURE by comparing candidates' own
mean pitch (not by Audiveris's part id/clef label), same approach as
combine-musicxml-chilperic-galop.py.

Time signature: Audiveris misread the printed time signature as 3/4
on page 002; the scan's printed signature is unambiguously 2/4 (seen
identically at the start of both the Introduction and Galop systems)
-- confirmed by direct visual inspection. 2/4 is used throughout and
is NOT re-derived from the OMR export's own (wrong) reading.

Key signature: printed C major (no sharps/flats) for the Introduction
and Galop opening (pages 002-003 up to page 003 local measure 17,
combined measure 21), modulating to Eb major (3 flats) from there
through the "Legato" section and into page 004, and returning to C
major before the final "PAR EXCELLENCE" section that starts on page
005 (confirmed visually: page 005 shows no flats/sharps in its key
signature throughout). The exact combined measure where the Eb->C
return happens is taken from Audiveris's own key-signature detection
on page 004 (local measure 22, where a new-system break also falls),
which is corroborated by, but not pinned down more precisely than,
a visual check of page 004's final system showing a key-signature
change partway through -- see provenance.json known_uncertain_spots
for the exact uncertainty window (return could be 1-2 measures off
from what is encoded here).

A single-measure "0 flats" blip Audiveris reported at page 003 local
measure 23 (within a system visually confirmed to still show 3 flats
throughout) is treated as spurious noise and corrected back to the
surrounding Eb key, per the established pipeline lesson (isolated
key-signature blips that contradict every neighboring measure and the
direct visual check are noise, not a real modulation).

Usage:
    python3 ocr/combine-musicxml-our-watch-galop.py
Reads from and writes to interpretations/our-watch-galop/ (paths below).
"""

import copy
import os

import music21 as m21

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PIECE_DIR = os.path.join(REPO_ROOT, "interpretations", "our-watch-galop")
OMR_DIR = os.path.join(PIECE_DIR, "omr")

OUT_MUSICXML = os.path.join(PIECE_DIR, "our-watch-galop-combined.musicxml")
OUT_MIDI = os.path.join(PIECE_DIR, "our-watch-galop.mid")

TEMPO_BPM = 120  # not printed on the scan; same galop-tempo convention used
                  # throughout this project (Argus/Circus/Climax/Chilperic Galop)
TIME_SIG = "2/4"

PAGES = ["002.mvt1", "002.mvt2", "003", "004", "005"]

EXPECTED_QL = 2.0  # 2/4 time (2 quarter-note beats per measure)
BLOB_QL_LIMIT = 6.0  # a candidate measure at/above this is almost certainly
                      # an un-split multi-measure "movement" blob, not a
                      # real single measure -- exclude from role assignment.
                      # (Set well above 2x the normal 2.0ql measure content:
                      # a couple of real measures here came back from
                      # Audiveris with legitimately-wrong-but-real content
                      # around 3.5-4.0ql, not true blobs -- a lower
                      # threshold silently discarded that real content
                      # instead of leaving it for the duration-check/vision
                      # spot-check pass to flag honestly.)


def measure_duration_ql(measure):
    voices = list(measure.voices)
    streams = voices if voices else [measure]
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


def load_page_parts(page):
    path = os.path.join(OMR_DIR, f"{page}.mxl")
    s = m21.converter.parse(path)
    return list(s.parts)


def merge_page(page):
    """Assign treble/bass roles PER MEASURE NUMBER by comparing the
    candidate measures' own mean pitch, not by which Audiveris part
    they came from -- same approach as Chilperic Galop, needed here
    because pages 004/005 each carry 2 extra "Voice"-id dummy parts
    alongside the 2 real Piano staves."""
    parts = load_page_parts(page)
    for p in parts:
        for m in p.getElementsByClass("Measure"):
            strip_padding_rest_voices(m)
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
        clean = [c for c in candidates if c[1] < BLOB_QL_LIMIT]
        pool = clean if clean else candidates
        real = [c for c in pool if c[2] is not None]
        if len(real) >= 2:
            real.sort(key=lambda c: abs(c[1] - EXPECTED_QL))
            top2 = real[:2]
            top2.sort(key=lambda c: c[2])
            bass_measures.append(top2[0][0])
            treble_measures.append(top2[1][0])
        elif len(real) == 1:
            m, dur, mp = real[0]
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


def repair_voices(part):
    """Audiveris sometimes splits a measure's content into several
    numbered Voice sub-streams whose ids don't recur on neighboring
    measures (e.g. '5','6','7' on one measure, '1','2' on the next).
    A naive export crashes in music21's makeTies/makeRests gap-filling
    step, which looks up a voice id in the next measure that doesn't
    exist there. Fix in three steps, per the established pipeline
    lesson: (1) renumber each measure's own voices to plain sequential
    ids; (2) strip all Tie markings (a tied pair then plays as two
    separate attacks instead of one sustained note -- a minor,
    deliberate playback simplification, documented in provenance.json,
    not a silent behavior change); (3) pad every voice-bearing measure
    in this part up to the part's own maximum voice count with an
    empty rest-only placeholder voice, so every potential tie/gap
    target resolves. Measures with no Voice sub-streams at all are
    left untouched."""
    measures = list(part.getElementsByClass("Measure"))
    max_voices = 0
    for m in measures:
        voices = list(m.voices)
        if voices:
            max_voices = max(max_voices, len(voices))
    if max_voices == 0:
        return
    for m in measures:
        voices = list(m.voices)
        if not voices:
            continue
        for i, v in enumerate(voices, 1):
            v.id = str(i)
            for n in v.notesAndRests:
                n.tie = None
        while len(list(m.voices)) < max_voices:
            placeholder = m21.stream.Voice(id=str(len(list(m.voices)) + 1))
            placeholder.append(m21.note.Rest(quarterLength=EXPECTED_QL))
            m.insert(0, placeholder)


def halve_doubled_measures(measures_list, role):
    """A small number of OMR-read measures on this page came back with
    total duration at/near EXACTLY double a normal 2/4 measure (4.0ql
    where 2.0ql is expected) -- a plausible systematic note-value
    misread (e.g. half notes read where the printed notes are quarter
    notes) rather than a genuinely extra/garbled measure. Halve every
    note/rest duration in such a measure (across any Voice
    sub-streams) so its total lands back on 2.0ql. Returns the list of
    (measure_number, old_duration) corrected, for honest disclosure in
    provenance.json -- this is a best-effort correction, not a
    confirmed fix; flag it for a scan spot-check same as any other
    duration mismatch."""
    fixed = []
    for m in measures_list:
        voices = list(m.voices)
        streams = voices if voices else [m]
        if len(streams) != 1:
            # Multi-voice measures are a separate, harder defect class
            # (see repair_voices) -- don't try to uniformly halve a
            # measure where only SOME voices are plausibly doubled;
            # leave it for the duration-check/vision spot-check pass.
            continue
        dur = sum(n.quarterLength for n in streams[0].notesAndRests)
        if 3.9 <= dur <= 4.1:
            streams[0].augmentOrDiminish(0.5, inPlace=True)
            fixed.append((role, m.number, dur))
    return fixed


def strip_padding_rest_voices(m):
    """Drop any Voice sub-stream that is ENTIRELY rests when the
    measure also has at least one voice with real note/chord content
    -- Audiveris sometimes emits a bookkeeping "background" rest voice
    whose own duration doesn't match the real measure length (seen as
    a 4.0ql whole rest in an otherwise-2.0ql 2/4 measure), which
    corrupts duration-based role assignment and measure-duration
    totals if left in. If ALL voices in the measure are pure rests,
    leave just one, clamped to the expected measure length, rather
    than dropping content entirely."""
    voices = list(m.voices)
    if not voices:
        return
    real = [v for v in voices if any(n.isNote or n.isChord for n in v.notesAndRests)]
    rest_only = [v for v in voices if v not in real]
    if real:
        for v in rest_only:
            m.remove(v)
    elif len(voices) > 1:
        for v in voices[1:]:
            m.remove(v)
        keep = voices[0]
        for n in list(keep.notesAndRests):
            keep.remove(n)
        keep.append(m21.note.Rest(quarterLength=EXPECTED_QL))


def build_combined_score():
    treble_part = m21.stream.Part(id="P1")
    treble_part.partName = "Piano (treble)"
    bass_part = m21.stream.Part(id="P2")
    bass_part.partName = "Piano (bass)"

    section_boundaries = []
    measure_counter = 0
    key_changes = {}  # combined_measure_number -> sharps(negative=flats)

    for page in PAGES:
        treble_measures, bass_measures = merge_page(page)
        start = measure_counter + 1
        for tm, bm in zip(treble_measures, bass_measures):
            measure_counter += 1
            if tm is not None:
                ct = clean_measure(tm, measure_counter)
            else:
                ct = m21.stream.Measure(number=measure_counter)
                ct.append(m21.note.Rest(quarterLength=EXPECTED_QL))
            if bm is not None:
                cb = clean_measure(bm, measure_counter)
            else:
                cb = m21.stream.Measure(number=measure_counter)
                cb.append(m21.note.Rest(quarterLength=EXPECTED_QL))
            treble_part.append(ct)
            bass_part.append(cb)
        section_boundaries.append((f"Page {page}", start, measure_counter))

        if page == "003":
            # local measure 17 of page 003 -> Eb major (confirmed visually:
            # key signature change printed at the end of page 003's 3rd
            # system, start of the "Legato" 4th system).
            key_changes[start + 16] = -3
        elif page == "004":
            # local measure 22 of page 004 -> return to C major (Audiveris's
            # own key-signature detection; corroborated but not pinned
            # precisely by a visual check -- see module docstring and
            # provenance.json known_uncertain_spots).
            key_changes[start + 21] = 0

    treble_measures_list = list(treble_part.getElementsByClass("Measure"))
    bass_measures_list = list(bass_part.getElementsByClass("Measure"))
    for tm, bm in zip(treble_measures_list, bass_measures_list):
        num = tm.number
        if num == 1:
            tm.insert(0, m21.clef.TrebleClef())
            bm.insert(0, m21.clef.BassClef())
            tm.insert(0, m21.meter.TimeSignature(TIME_SIG))
            bm.insert(0, m21.meter.TimeSignature(TIME_SIG))
            tm.insert(0, m21.key.KeySignature(0))
            bm.insert(0, m21.key.KeySignature(0))
            tm.insert(0, m21.tempo.MetronomeMark(number=TEMPO_BPM))
        if num in key_changes:
            tm.insert(0, m21.key.KeySignature(key_changes[num]))
            bm.insert(0, m21.key.KeySignature(key_changes[num]))

    sanitized = sanitize_blob_measures(treble_measures_list, bass_measures_list)

    halved = halve_doubled_measures(treble_measures_list, "treble")
    halved += halve_doubled_measures(bass_measures_list, "bass")

    repair_voices(treble_part)
    repair_voices(bass_part)

    score = m21.stream.Score()
    score.insert(0, m21.metadata.Metadata())
    score.metadata.title = '"Our Watch" Galop'
    score.metadata.composer = "Roe Stephens"
    score.insert(0, treble_part)
    score.insert(0, bass_part)

    return score, section_boundaries, sanitized, halved


def sanitize_blob_measures(treble_measures_list, bass_measures_list):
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
    score, boundaries, sanitized, halved = build_combined_score()

    print("Section -> measure ranges in combined score:")
    for label, start, end in boundaries:
        print(f"  {label}: measures {start}-{end}")

    if sanitized:
        print("Sanitized (blob/empty -> plain rest) measures:")
        for role, num, dur in sanitized:
            print(f"  {role} measure {num}: was {dur}ql, replaced with a {EXPECTED_QL}ql rest")
    else:
        print("No blob/empty measures needed sanitizing.")

    if halved:
        print("Halved (doubled-duration -> normal) measures:")
        for role, num, dur in halved:
            print(f"  {role} measure {num}: was {dur}ql, halved")
    else:
        print("No doubled-duration measures needed halving.")

    score.write("musicxml", fp=OUT_MUSICXML, makeNotation=False)
    print(f"Wrote {OUT_MUSICXML}")

    score.write("midi", fp=OUT_MIDI, makeNotation=False)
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

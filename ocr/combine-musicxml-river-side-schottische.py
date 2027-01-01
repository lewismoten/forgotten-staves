#!/usr/bin/env python3
"""
Combine River-side Schottische's 3 per-page Audiveris MusicXML exports
(interpretations/river-side-schottische/omr/00{3,4,5}.mxl -- pages 001/002
and 006 are non-music front/back-matter advertisement pages and were not
OMR'd) into one continuous, two-part (treble/bass) piano score, and derive
river-side-schottische.mid from it.

Key signature: the printed scan is F major / D minor (1 flat, Bb) on
EVERY system of all three music pages -- vision-confirmed directly
against the scan image for page 003 system 1, page 004 system 1, and
every one of page 005's 5 real systems (including the "Poco piano"
section). Audiveris's own per-page key-signature detection flip-flopped
wildly on page 005 (reporting 0, 1, and 2 flats at various measures
within the same page) -- this is a clear per-page OMR misdetection, not
a real modulation, and is overridden here to the single, vision-verified
1-flat signature for the whole piece.

Time signature: 2/4 throughout (vision-confirmed on pages 003 and 004;
no time signature is re-printed on page 005, consistent with an
unchanged meter carried over, per this project's usual convention).

Audiveris mis-segmented page 005 into 8 "systems" where the real,
vision-confirmed page layout is only 5 systems -- this comes from a
mid-staff clef change in the bass part (the era's convention of briefly
switching the LEFT hand to treble clef for a high passage, then back to
bass clef) being misread as a system/part break. The per-part measure
NUMBERING Audiveris assigned is still used here (1-26 on page 005) since
renumbering would require re-deriving system boundaries from scratch;
the measure-to-measure note content itself is unaffected by this
system-count artifact.

Page 005, measure 20's bass staff self-reports a Treble clef (a known
stale-clef-label artifact per this project's established "clef label can
be wrong even when content is right" pipeline lesson) -- treble/bass role
assignment below is done by comparing each candidate measure's own mean
pitch against its sibling, never by trusting either part's self-reported
clef, exactly as the Chilperic Galop combine script established.

A "2d time 8va." performance marking appears at the start of page 003's
3rd system ("Scherzando. 2d time 8va."), implying the printed piece may
be performed with a repeat (an 8va variant on a second pass) -- but no
Audiveris-detected repeat barline was found anywhere across all three
pages (checked programmatically). This transcription plays the piece
once through, straight, exactly as printed left-to-right -- the "2d
time" marking is NOT expanded/performed here. This is an honest,
documented simplification, not a silent omission (see provenance.json
known_uncertain_spots).

Usage:
    python3 ocr/combine-musicxml-river-side-schottische.py
Reads from and writes to interpretations/river-side-schottische/.
"""

import copy
import os

import music21 as m21

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PIECE_DIR = os.path.join(REPO_ROOT, "interpretations", "river-side-schottische")
OMR_DIR = os.path.join(PIECE_DIR, "omr")

OUT_MUSICXML = os.path.join(PIECE_DIR, "river-side-schottische-combined.musicxml")
OUT_MIDI = os.path.join(PIECE_DIR, "river-side-schottische.mid")
OUT_MIDI_REPEATS = os.path.join(PIECE_DIR, "river-side-schottische-repeats-expanded.mid")

TEMPO_BPM = 112  # not printed on the source scan ("Con vivacita" is a
                  # character marking, not a metronome number); a modest
                  # schottische tempo, same convention as prior pieces
                  # lacking a printed metronome mark.
TIME_SIG = "2/4"
KEY_SHARPS = -1  # 1 flat (F major / D minor), vision-confirmed throughout

PAGES = ["003", "004", "005"]

EXPECTED_QL = 2.0  # 2/4 time
BLOB_QL_LIMIT = 3.5


def real_note_count(measure):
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


def merge_page(page):
    """Assign treble/bass roles PER MEASURE NUMBER by comparing each
    candidate measure's own mean pitch against its sibling -- never by
    trusting either part's self-reported clef (page 005 has a stale
    Treble-clef label on what is actually the bass part at measure 20;
    see module docstring)."""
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


def renumber_voices(measure):
    """Audiveris assigned non-sequential voice ids on a few measures here
    (e.g. page 003 local measure 15 uses ids '1','3' instead of '1','2'),
    which breaks music21's cross-measure tie-matching (KeyError on a
    voice id absent from the next measure). Renumber each measure's own
    voices to plain sequential ids in their existing order -- keeps every
    voice's real note/rest content and genuine duration (so
    check_measure_durations.py's per-voice MAX-based balance check still
    works), it just avoids the crash. Also wraps any voice-less measure
    with real content into a single Voice(id='1') so pad_voice_gaps can
    treat every measure uniformly."""
    voices = list(measure.voices)
    if not voices:
        direct = [el for el in list(measure) if not isinstance(el, m21.stream.Voice)]
        note_rest_els = [
            el for el in direct if isinstance(el, (m21.note.NotRest, m21.note.Rest))
        ]
        if note_rest_els:
            v = m21.stream.Voice(id="1")
            for el in note_rest_els:
                measure.remove(el)
                v.insert(el.offset, el)
            measure.insert(0, v)
        return measure
    for i, v in enumerate(voices, start=1):
        v.id = str(i)
    return measure


def strip_ties(measure):
    """Strip all Tie markings -- even after renumbering, a tie on the
    last note of one measure's voice N can point at a voice N that
    doesn't exist in the next measure (voice count genuinely varies
    measure to measure in this OMR output). A tied pair plays as two
    separate attacks instead of one sustained note in the MIDI -- a
    minor, documented playback simplification, not a pitch/rhythm error."""
    for n in measure.recurse().notes:
        n.tie = None
    return measure


def pad_voice_gaps(part):
    """After a part is fully assembled, add an empty placeholder voice
    (one full-measure rest) to any measure missing a voice id present in
    an immediate neighbor, so every voice id that could plausibly be a
    tie target always resolves to a real Voice stream."""
    measures = list(part.getElementsByClass("Measure"))
    for i, m in enumerate(measures):
        neighbor_ids = set()
        if i > 0:
            neighbor_ids |= {v.id for v in measures[i - 1].voices}
        if i + 1 < len(measures):
            neighbor_ids |= {v.id for v in measures[i + 1].voices}
        existing_ids = {v.id for v in m.voices}
        missing = neighbor_ids - existing_ids
        if not missing:
            continue
        ts_list = m.getElementsByClass("TimeSignature")
        bar_len = ts_list[0].barDuration.quarterLength if ts_list else EXPECTED_QL
        for vid in missing:
            v = m21.stream.Voice(id=vid)
            v.insert(0, m21.note.Rest(quarterLength=bar_len))
            m.insert(0, v)
    return part


def clean_measure(measure, new_number):
    m = copy.deepcopy(measure)
    m = renumber_voices(m)
    m = strip_ties(m)
    m.number = new_number
    for el in list(m.getElementsByClass("PageLayout")) + list(
        m.getElementsByClass("SystemLayout")
    ):
        m.remove(el)
    for el in list(m.getElementsByClass("KeySignature")) + list(
        m.getElementsByClass("TimeSignature")
    ):
        m.remove(el)
    # Drop any non-plain barline -- no genuine repeat barline was found
    # by Audiveris anywhere in this piece (checked programmatically); any
    # odd barline artifact here is an OMR misread, not real structure.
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

    treble_measures_list = list(treble_part.getElementsByClass("Measure"))
    bass_measures_list = list(bass_part.getElementsByClass("Measure"))
    for tm, bm in zip(treble_measures_list, bass_measures_list):
        num = tm.number
        if num == 1:
            tm.insert(0, m21.clef.TrebleClef())
            bm.insert(0, m21.clef.BassClef())
            tm.insert(0, m21.meter.TimeSignature(TIME_SIG))
            bm.insert(0, m21.meter.TimeSignature(TIME_SIG))
            tm.insert(0, m21.key.KeySignature(KEY_SHARPS))
            bm.insert(0, m21.key.KeySignature(KEY_SHARPS))
            tm.insert(0, m21.tempo.MetronomeMark(number=TEMPO_BPM))

    sanitized = sanitize_blob_measures(treble_measures_list, bass_measures_list)
    strip_invalid_beams(treble_part)
    strip_invalid_beams(bass_part)
    pad_voice_gaps(treble_part)
    pad_voice_gaps(bass_part)

    score = m21.stream.Score()
    score.insert(0, m21.metadata.Metadata())
    score.metadata.title = "River-side Schottische"
    score.metadata.composer = "Phebe A. Little"
    score.insert(0, treble_part)
    score.insert(0, bass_part)

    return score, section_boundaries, sanitized


def strip_invalid_beams(part):
    """OpenSheetMusicDisplay refuses to render the WHOLE PAGE if even one
    note carries a Beam while its duration type is quarter-or-longer
    (invalid per MusicXML/engraving rules) -- a known rare Audiveris
    export artifact (most often a tuplet note whose quarterLength is
    correctly < 1.0 but whose duration.type string is still 'quarter').
    Strip any such beam; note/pitch/duration content is unchanged."""
    bad_types = {"quarter", "half", "whole", "breve", "longa", "complex"}
    for n in part.recurse().notes:
        if n.beams and len(n.beams) > 0 and n.duration.type in bad_types:
            n.beams = m21.beam.Beams()
    return part


def sanitize_blob_measures(treble_measures_list, bass_measures_list):
    changed = []
    for role, measures in (
        ("treble", treble_measures_list),
        ("bass", bass_measures_list),
    ):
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

    # Written (straight-through, once) MIDI.
    score.write("midi", fp=OUT_MIDI)
    print(f"Wrote {OUT_MIDI}")

    # No <repeat> barlines were found in this piece (checked
    # programmatically; see module docstring), so the repeat-expanded
    # MIDI is identical in content to the written one -- still generated
    # explicitly so the pipeline's standard two-MIDI convention holds and
    # any future repeat-barline correction has an obvious place to land.
    expanded = score.expandRepeats()
    expanded.write("midi", fp=OUT_MIDI_REPEATS)
    print(f"Wrote {OUT_MIDI_REPEATS}")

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

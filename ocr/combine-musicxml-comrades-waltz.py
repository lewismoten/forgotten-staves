#!/usr/bin/env python3
"""
Combine Comrades Waltz's 4 per-page Audiveris MusicXML exports
(interpretations/comrades-waltz/omr/{002,003,004,005}.mxl) into one
continuous, two-part (treble/bass) piano score, and derive
comrades-waltz.mid from it.

Each page exported as a single part split into 2 staves by music21
(P1-Staff1 = treble, P1-Staff2 = bass) -- confirmed by clef identity on
the first measure of each staff, not assumed from staff ordering.
Audiveris did NOT split any page into extra "garbage" dummy parts here
(each page's SystemManager log line reads "1 part along N systems").

Audiveris's own per-page exports need two normalizations before
combining, both confirmed by direct visual inspection of every system on
every page (the printed key signature is a constant 2 flats, Bb major,
throughout the whole piece; the printed time signature is a constant 3/4
throughout, this is a waltz):
  - Only page 002's export carries an explicit <time> signature (3/4).
    Pages 003/004/005 have none at all -- each part's measure 1 gets an
    explicit TimeSignature("3/4") inserted here so
    ocr/check_measure_durations.py / ocr/timing_check.py actually
    evaluate every measure instead of silently skipping undeclared-meter
    parts (see the pipeline skill's "unknown meter" lesson).
  - Page 004 spuriously reports a KeySignature change to 3 flats at its
    own local measure 13, with no such change visible anywhere on the
    real scan (004.jpg) -- every system on every page shows the same 2
    flats. This is stripped and replaced with a single constant
    KeySignature(-2) on every measure.

No repeat barlines, D.C./D.S., or Fine markings were found anywhere in
this piece by direct visual inspection of all 4 pages -- it is a
straightforward single pass, Introduction + Waltz, no internal repeat
structure. No repeat expansion is therefore needed for the MIDI.

Several measures across all 4 pages were split by Audiveris into multiple
numbered Voice streams with ids like '5','6','7' that do NOT recur on
neighboring measures (the classic Devil's Blast Galop-style multi-voice
export bug documented in the pipeline skill). A naive combine/export
crashes with a KeyError in music21's makeTies because it looks up a voice
id in the next measure that doesn't exist there. Fixed with the same
three-step repair used previously: (1) renumber each measure's own voices
to plain sequential ids so at least some neighbor-to-neighbor matches are
possible; (2) strip all Tie markings (a tied pair then plays as two
separate attacks instead of one sustained note -- a minor, deliberate
playback simplification, documented here and in provenance.json, not a
silent behavior change); (3) pad any measure that's still missing a voice
id present in an immediate neighbor with an empty rest-only placeholder
voice, so every potential tie target resolves.

Usage:
    python3 ocr/combine-musicxml-comrades-waltz.py
Reads from and writes to interpretations/comrades-waltz/ (paths below).
"""

import copy
import os

import music21 as m21

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PIECE_DIR = os.path.join(REPO_ROOT, "interpretations", "comrades-waltz")
OMR_DIR = os.path.join(PIECE_DIR, "omr")

OUT_MUSICXML = os.path.join(PIECE_DIR, "comrades-waltz-combined.musicxml")
OUT_MIDI = os.path.join(PIECE_DIR, "comrades-waltz.mid")

TEMPO_BPM = 144  # not printed on the source scan ("Tempo di Valse" only);
                 # a reasonable period waltz tempo, not a measured/sourced value
TIME_SIG = "3/4"  # confirmed by direct visual inspection on every page
KEY_SHARPS = -2   # 2 flats, Bb major -- confirmed constant on every page

PAGE_FILES = ["002.mxl", "003.mxl", "004.mxl", "005.mxl"]


def clean_measure(measure, new_number):
    m = copy.deepcopy(measure)
    m.number = new_number
    for el in list(m.getElementsByClass("PageLayout")) + list(
        m.getElementsByClass("SystemLayout")
    ):
        m.remove(el)
    return m


def strip_existing_key_clef_time(measure):
    """Remove any KeySignature/Clef/TimeSignature Audiveris attached to
    this measure -- a hallucinated mid-piece key change on page 004 (see
    module docstring) is stripped in favor of an explicit, scan-verified
    constant value."""
    for el in (
        list(measure.getElementsByClass("KeySignature"))
        + list(measure.getElementsByClass("Clef"))
        + list(measure.getElementsByClass("TimeSignature"))
    ):
        measure.remove(el)


def load_plain_treble_bass(filename):
    """Each page here exported as one part with 2 staves; music21 splits
    that into '<id>-Staff1' (treble) and '<id>-Staff2' (bass). Verified by
    clef identity on the FIRST measure of each staff (not just assuming
    Staff1/Staff2 ordering = treble/bass), per the pipeline guide's
    'merge by clef, not part id' rule."""
    path = os.path.join(OMR_DIR, filename)
    s = m21.converter.parse(path)
    parts = {p.id: p for p in s.parts}
    staff_ids = sorted(pid for pid in parts if "-Staff" in pid)
    assert len(staff_ids) == 2, f"expected 2 staves in {path}, got {list(parts)}"

    def first_clef_is_bass(p):
        clefs = p.flatten().getElementsByClass("Clef")
        return bool(clefs) and isinstance(clefs[0], m21.clef.BassClef)

    p_a, p_b = parts[staff_ids[0]], parts[staff_ids[1]]
    if first_clef_is_bass(p_a) and not first_clef_is_bass(p_b):
        bass, treble = p_a, p_b
    elif first_clef_is_bass(p_b) and not first_clef_is_bass(p_a):
        bass, treble = p_b, p_a
    else:
        # Fall back to the known convention (Staff1=upper/treble,
        # Staff2=lower/bass) if neither/both staves' own clef label is
        # reliable -- not needed on this piece (both pages confirmed
        # unambiguous treble/bass clefs) but kept as a safety net.
        treble, bass = p_a, p_b

    treble_measures = list(treble.getElementsByClass("Measure"))
    bass_measures = list(bass.getElementsByClass("Measure"))
    return treble_measures, bass_measures


def strip_ties(measure):
    for n in measure.recurse().notesAndRests:
        if n.tie is not None:
            n.tie = None


def renumber_voices_sequentially(measure):
    for i, v in enumerate(measure.voices, start=1):
        v.id = str(i)


def repair_multivoice_part(part):
    """Fix Audiveris's non-recurring voice-id export bug across a whole
    part, three steps in order (see module docstring): renumber each
    measure's own voices sequentially, strip all ties (a tied pair then
    plays as two separate attacks -- documented, deliberate
    simplification), then pad any measure missing a voice id present in
    an immediate neighbor with an empty rest-only placeholder voice so
    every potential tie target resolves."""
    measures = list(part.getElementsByClass("Measure"))
    for m in measures:
        strip_ties(m)
        renumber_voices_sequentially(m)

    for i, m in enumerate(measures):
        own_ids = {v.id for v in m.voices}
        neighbor_ids = set()
        if i > 0:
            neighbor_ids |= {v.id for v in measures[i - 1].voices}
        if i + 1 < len(measures):
            neighbor_ids |= {v.id for v in measures[i + 1].voices}
        missing = neighbor_ids - own_ids
        if missing and own_ids:
            # Only pad measures that already use voices (single-voice
            # measures don't need a matching multi-voice structure).
            bar_ql = m.barDuration.quarterLength
            for vid in sorted(missing):
                placeholder = m21.stream.Voice(id=vid)
                placeholder.append(m21.note.Rest(quarterLength=bar_ql))
                m.insert(0, placeholder)


def build_combined_score():
    sections = []  # (label, treble_measures, bass_measures)
    for fname in PAGE_FILES:
        t, b = load_plain_treble_bass(fname)
        sections.append((fname, t, b))

    treble_part = m21.stream.Part(id="P1")
    treble_part.partName = "Piano (treble)"
    bass_part = m21.stream.Part(id="P2")
    bass_part.partName = "Piano (bass)"

    measure_counter = 0
    section_boundaries = []

    for label, t_measures, b_measures in sections:
        start = measure_counter + 1
        for meas in t_measures:
            measure_counter += 1
            cleaned = clean_measure(meas, measure_counter)
            strip_existing_key_clef_time(cleaned)
            cleaned.insert(0, m21.clef.TrebleClef())
            cleaned.insert(0, m21.key.KeySignature(KEY_SHARPS))
            if measure_counter == 1:
                cleaned.insert(0, m21.meter.TimeSignature(TIME_SIG))
                cleaned.insert(0, m21.tempo.MetronomeMark(number=TEMPO_BPM))
            else:
                cleaned.insert(0, m21.meter.TimeSignature(TIME_SIG))
            treble_part.append(cleaned)

        bass_counter = measure_counter - len(t_measures)
        for meas in b_measures:
            bass_counter += 1
            cleaned = clean_measure(meas, bass_counter)
            strip_existing_key_clef_time(cleaned)
            cleaned.insert(0, m21.clef.BassClef())
            cleaned.insert(0, m21.key.KeySignature(KEY_SHARPS))
            cleaned.insert(0, m21.meter.TimeSignature(TIME_SIG))
            bass_part.append(cleaned)

        section_boundaries.append((label, start, measure_counter))

    score = m21.stream.Score()
    score.insert(0, m21.metadata.Metadata())
    score.metadata.title = "Comrades Waltz"
    score.metadata.composer = "Felix McGlennon (arr. L. Raymond)"
    repair_multivoice_part(treble_part)
    repair_multivoice_part(bass_part)

    score.insert(0, treble_part)
    score.insert(0, bass_part)

    return score, section_boundaries


def main():
    score, boundaries = build_combined_score()

    print("Page -> combined measure ranges:")
    for label, start, end in boundaries:
        print(f"  {label}: measures {start}-{end}")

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

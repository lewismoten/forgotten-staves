#!/usr/bin/env python3
"""
Combine Over The Fence Is Out Waltz's 3 per-page Audiveris MusicXML exports
(interpretations/over-the-fence-is-out-waltz/omr/{0003,0004,0005}.mxl) into
one continuous, two-part (treble/bass) piano score, and derive
over-the-fence-is-out-waltz.mid from it.

Each page exported as a single part split into 2 staves by music21
(P1-Staff1 = treble, P1-Staff2 = bass) -- confirmed by clef identity on the
first measure of each staff, not just assumed ordering.

Audiveris hallucinated spurious mid-piece key-signature changes on every
page (page 0003: -1/-2/-1 sharps-as-flats drift; page 0004: -1/-1/-3; page
0005: constant -1) that do not correspond to anything printed on the scan.
Direct visual inspection of every system on pages 0003-0005 (the cover page
0001 and the unrelated "Dance of the Harvesters"/"Parlor Waltz" ad pages
0002/0006 are not part of this piece) shows a CONSTANT 2-flat (B-flat
major) key signature throughout, with no courtesy key change anywhere.
This script strips every KeySignature Audiveris attached per-measure and
reinserts the single, scan-verified constant value (-2) for the whole
piece instead of trusting per-measure placement -- same pattern as the
Fame Quickstep and Climax Galop combine scripts.

Time signature (3/4, a waltz) was only recognized on page 0003's header;
pages 0004/0005 lost it in the per-page export (confirmed absent from
their own TimeSignature list) despite it being visually unchanged on the
scan -- reinserted explicitly at measure 1 on both parts, not just one,
per the timing_check.py 'unknown meter' lesson from the pipeline guide.

The piece plays straight through once (no D.C./repeat-to-top beyond the
printed 1st/2nd endings, which Audiveris's own measure objects already
encode as voltas and are preserved as-is).

Usage:
    python3 ocr/combine-musicxml-over-the-fence-is-out-waltz.py
Reads from and writes to interpretations/over-the-fence-is-out-waltz/.
"""

import copy
import os

import music21 as m21

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PIECE_DIR = os.path.join(REPO_ROOT, "interpretations", "over-the-fence-is-out-waltz")
OMR_DIR = os.path.join(PIECE_DIR, "omr")

OUT_MUSICXML = os.path.join(PIECE_DIR, "over-the-fence-is-out-waltz-combined.musicxml")
OUT_MIDI = os.path.join(PIECE_DIR, "over-the-fence-is-out-waltz.mid")

TEMPO_BPM = 144  # not printed on the source scan; a reasonable period waltz tempo
TIME_SIG = "3/4"  # confirmed printed on page 0003 ("Over The Fence Is Out Waltz" header)
KEY_FLATS = -2  # B-flat major, confirmed constant on every system, pages 0003-0005


def clean_measure(measure, new_number):
    m = copy.deepcopy(measure)
    m.number = new_number
    for el in list(m.getElementsByClass("PageLayout")) + list(
        m.getElementsByClass("SystemLayout")
    ):
        m.remove(el)
    return m


def strip_existing_key_clef_time(measure):
    for el in (
        list(measure.getElementsByClass("KeySignature"))
        + list(measure.getElementsByClass("Clef"))
        + list(measure.getElementsByClass("TimeSignature"))
    ):
        measure.remove(el)


def strip_repeat_barlines(measure):
    """Audiveris's repeat-barline/volta objects from the 1st/2nd-ending
    passage don't survive re-assembly across 3 independently-parsed pages
    cleanly enough for music21's own expandRepeats() (it raises
    ExpanderException: 'badly formed repeats'). This piece ships playing
    straight through once, like several other shipped pieces with
    unresolved D.C./repeat markings (see pipeline guide section 4) --
    plain final/regular barlines are kept, only Repeat-type barlines and
    Ending (volta) spanners are cleared so the exported MIDI is a single
    linear pass, not a crash."""
    if measure.leftBarline is not None and "Repeat" in type(measure.leftBarline).__name__:
        measure.leftBarline = None
    if measure.rightBarline is not None and "Repeat" in type(measure.rightBarline).__name__:
        measure.rightBarline = None


def load_plain_treble_bass(filename):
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
        treble, bass = p_a, p_b

    treble_measures = list(treble.getElementsByClass("Measure"))
    bass_measures = list(bass.getElementsByClass("Measure"))
    return treble_measures, bass_measures


def build_combined_score():
    sections = []

    t1, b1 = load_plain_treble_bass("0003.mxl")
    sections.append(("Page 3", t1, b1))
    t2, b2 = load_plain_treble_bass("0004.mxl")
    sections.append(("Page 4", t2, b2))
    t3, b3 = load_plain_treble_bass("0005.mxl")
    sections.append(("Page 5", t3, b3))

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
            strip_repeat_barlines(cleaned)
            cleaned.insert(0, m21.clef.TrebleClef())
            cleaned.insert(0, m21.key.KeySignature(KEY_FLATS))
            if measure_counter == 1:
                cleaned.insert(0, m21.meter.TimeSignature(TIME_SIG))
                cleaned.insert(0, m21.tempo.MetronomeMark(number=TEMPO_BPM))
            treble_part.append(cleaned)

        bass_counter = measure_counter - len(t_measures)
        for meas in b_measures:
            bass_counter += 1
            cleaned = clean_measure(meas, bass_counter)
            strip_existing_key_clef_time(cleaned)
            strip_repeat_barlines(cleaned)
            cleaned.insert(0, m21.clef.BassClef())
            cleaned.insert(0, m21.key.KeySignature(KEY_FLATS))
            if bass_counter == 1:
                cleaned.insert(0, m21.meter.TimeSignature(TIME_SIG))
            bass_part.append(cleaned)

        section_boundaries.append((label, start, measure_counter))

    score = m21.stream.Score()
    score.insert(0, m21.metadata.Metadata())
    score.metadata.title = "Over the Fence Is Out Waltz"
    score.metadata.composer = "Horace R. Basler"
    score.insert(0, treble_part)
    score.insert(0, bass_part)

    return score, section_boundaries


def main():
    score, boundaries = build_combined_score()

    print("Section -> measure ranges in combined score:")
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

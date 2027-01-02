#!/usr/bin/env python3
"""
Combine Un de Plus Galop's (Carrie Uhlmann, 1887) 4 per-page Audiveris
MusicXML exports (interpretations/un-de-plus-galop/omr/*.mxl) into one
continuous, two-part (treble/bass) piano score, and derive
un-de-plus-galop.mid from it.

Unlike several other recent pieces in this project, Audiveris exported
every page cleanly as a single 2-staff part (no fabricated-rest-padding
page split) -- simpler combine, no reassembly logic needed.

Printed measure numbering (this piece's own, continuous across all 4
pages): page 0002 = measures 1-33, page 0003 = measures 34-66, page 0004
= measures 67-94, page 0005 = measures 95-124.

Usage:
    python3 ocr/combine-musicxml-un-de-plus-galop.py
"""

import copy
import os

import music21 as m21

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PIECE_DIR = os.path.join(REPO_ROOT, "interpretations", "un-de-plus-galop")
OMR_DIR = os.path.join(PIECE_DIR, "omr")

OUT_MUSICXML = os.path.join(PIECE_DIR, "un-de-plus-galop-combined.musicxml")
OUT_MIDI = os.path.join(PIECE_DIR, "un-de-plus-galop.mid")

TEMPO_BPM = 120  # not printed on the source scan; a reasonable galop tempo
TIME_SIG = "2/4"  # confirmed by direct visual inspection, every system, every page
KEY_SHARPS = 0    # no key signature printed (accidentals used throughout instead) --
                  # confirmed by direct visual inspection of page 0002's opening


def clean_measure(measure, new_number):
    m = copy.deepcopy(measure)
    m.number = new_number
    for el in (
        list(m.getElementsByClass("PageLayout"))
        + list(m.getElementsByClass("SystemLayout"))
        + list(m.getElementsByClass("Clef"))
    ):
        m.remove(el)
    return m


def load_plain_treble_bass(filename):
    path = os.path.join(OMR_DIR, filename)
    s = m21.converter.parse(path)
    parts = {p.id: p for p in s.parts}
    staff_ids = sorted(pid for pid in parts if "-Staff" in pid)
    assert len(staff_ids) == 2, f"expected 2 staves in {path}, got {list(parts)}"
    treble = parts[staff_ids[0]]
    bass = parts[staff_ids[1]]
    return (list(treble.getElementsByClass("Measure")),
            list(bass.getElementsByClass("Measure")))


def build_combined_score():
    sections = []
    for label, fname in [
        ("p.0002", "0002_ds.mxl"),
        ("p.0003", "0003_ds.mxl"),
        ("p.0004", "0004_ds.mxl"),
        ("p.0005", "0005_ds.mxl"),
    ]:
        t, b = load_plain_treble_bass(fname)
        sections.append((label, t, b))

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
            if measure_counter == 1:
                cleaned.insert(0, m21.clef.TrebleClef())
                cleaned.insert(0, m21.key.KeySignature(KEY_SHARPS))
                cleaned.insert(0, m21.meter.TimeSignature(TIME_SIG))
                cleaned.insert(0, m21.tempo.MetronomeMark(number=TEMPO_BPM))
            treble_part.append(cleaned)
        bass_counter = measure_counter - len(t_measures)
        for meas in b_measures:
            bass_counter += 1
            cleaned = clean_measure(meas, bass_counter)
            if bass_counter == 1:
                cleaned.insert(0, m21.clef.BassClef())
                cleaned.insert(0, m21.key.KeySignature(KEY_SHARPS))
                cleaned.insert(0, m21.meter.TimeSignature(TIME_SIG))
            bass_part.append(cleaned)
        section_boundaries.append((label, start, measure_counter))

    score = m21.stream.Score()
    score.insert(0, m21.metadata.Metadata())
    score.metadata.title = "Un de Plus Galop"
    score.metadata.composer = "Carrie Uhlmann"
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

    # music21's plain score.write("midi") ALWAYS calls expandRepeats()
    # internally (prepareStreamForMidi), regardless of whether this script
    # calls it directly -- and the raw OMR-derived repeat-barline data is
    # not well-formed enough for that ("badly formed repeats or repeat
    # expressions"). Rather than hand-patch ambiguous barline data, strip
    # every Repeat/RepeatExpression element from a MIDI-only copy of the
    # score so the internal expandRepeats() call is a no-op -- the piece
    # ships as a single straight linear pass through all 124 printed
    # measures for the MIDI (the MusicXML above keeps the original OMR
    # barline data, repeat marks included, for visual/future reference).
    # Disclosed in provenance.json, not a silent simplification.
    import copy as _copy
    midi_score = _copy.deepcopy(score)
    for part in midi_score.parts:
        for measure in part.getElementsByClass("Measure"):
            for barline in list(measure.getElementsByClass("Barline")):
                if "Repeat" in barline.classes:
                    if measure.rightBarline is barline:
                        measure.rightBarline = None
                    if measure.leftBarline is barline:
                        measure.leftBarline = None
            for rb in list(measure.getElementsByClass("RepeatBracket")):
                measure.remove(rb)
    midi_score.write("midi", fp=OUT_MIDI)
    print(f"Wrote {OUT_MIDI} (repeats NOT expanded -- plays through once, "
          "see provenance.json)")


if __name__ == "__main__":
    main()

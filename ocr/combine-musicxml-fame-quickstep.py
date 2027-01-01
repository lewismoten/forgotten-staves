#!/usr/bin/env python3
"""
Combine Fame Quickstep's 3 per-page Audiveris MusicXML exports
(interpretations/fame-quickstep/omr/{002,003,004}.mxl) into one continuous,
two-part (treble/bass) piano score, and derive fame-quickstep.mid from it.

Each page exported as a single part split into 2 staves by music21
(P1-Staff1 = treble, P1-Staff2 = bass) -- unlike Argus Galop, Audiveris did
NOT split any page into extra "garbage" dummy parts here (confirmed: each
page's `SystemManager` log line reads "1 part along N systems"), so there
is no clef-based dummy-part merge needed this time. The per-clef merge
rule from the pipeline guide/skill was still checked explicitly (see
provenance.json `omr.part_structure_check`) before concluding this.

However, Audiveris's own per-page exports are internally INCONSISTENT in a
different way that does need normalizing: it hallucinated mid-piece clef
AND key-signature changes that do not exist on the scan (confirmed absent
by direct visual inspection of every system on every page -- no courtesy
clef/key-signature change is printed anywhere in this piece after the
initial header). Specifically:
  - page 002 (combined m1-16): key sig exported as 1 sharp at m1, 0 sharps
    at m16 (mid-piece "reset" to C major), back to 1 sharp at m24 (out of
    page002's own 16 measures -- clearly a bogus offset). Also a spurious
    clef("GSopranoClef") on Staff1 mid-page.
  - page 003 (combined m17-41): key sig exported as 2 sharps -> 0 sharps ->
    2 sharps -> 0 sharps across the page; clef briefly misread as
    "GSopranoClef".
  - page 004 (combined m42-64): key sig 1 sharp -> 0 sharps; clef misread
    through 4 different classes (GSopranoClef/SopranoClef/BassClef/
    TrebleClef) on the supposedly-treble staff alone.

None of this corresponds to anything printed on the scan -- the printed
key signature is a constant 1 sharp (G major) throughout page 002/003 and
2 sharps (D major, the Trio's modulation) throughout pages 003-004 doesn't
change further, and the printed clef for Staff1/Staff2 never changes
within a page. This script strips every KeySignature/Clef Audiveris
attached per-measure and reinserts the single, scan-verified constant
value for each page instead of trusting per-measure placement.

Usage:
    python3 ocr/combine-musicxml-fame-quickstep.py
Reads from and writes to interpretations/fame-quickstep/ (paths below).
"""

import copy
import os

import music21 as m21

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PIECE_DIR = os.path.join(REPO_ROOT, "interpretations", "fame-quickstep")
OMR_DIR = os.path.join(PIECE_DIR, "omr")

OUT_MUSICXML = os.path.join(PIECE_DIR, "fame-quickstep-combined.musicxml")
OUT_MIDI = os.path.join(PIECE_DIR, "fame-quickstep.mid")

TEMPO_BPM = 120  # not printed on the source scan; a reasonable quickstep tempo
TIME_SIG = "2/4"  # confirmed by direct visual inspection on page 002 (002.jpg)

# Page 002 (Galop/quickstep first strain): confirmed 1 sharp (G major)
# throughout by direct visual inspection -- no courtesy key change anywhere.
PAGE002_KEY_SHARPS = 1
# Pages 003 and 004 (Trio, modulates up to D major): confirmed 2 sharps
# throughout both pages by direct visual inspection.
TRIO_KEY_SHARPS = 2


def clean_measure(measure, new_number):
    m = copy.deepcopy(measure)
    m.number = new_number
    for el in list(m.getElementsByClass("PageLayout")) + list(
        m.getElementsByClass("SystemLayout")
    ):
        m.remove(el)
    return m


def strip_existing_key_clef_time(measure):
    """Remove any KeySignature/Clef/TimeSignature Audiveris attached to this
    measure -- hallucinated mid-piece changes (see module docstring) are
    stripped in favor of explicit, scan-verified constant values."""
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
        # Neither/both staves' first clef read as BassClef (Audiveris
        # misread the treble header clef on some pages here, e.g.
        # "GSopranoClef") -- fall back to the known convention that
        # Staff1 is always the upper (treble) staff and Staff2 the lower
        # (bass) staff in this piece's 2-staff-per-system layout, since the
        # clef symbol itself is unreliable but the staff position isn't.
        treble, bass = p_a, p_b

    treble_measures = list(treble.getElementsByClass("Measure"))
    bass_measures = list(bass.getElementsByClass("Measure"))
    return treble_measures, bass_measures


def build_combined_score():
    sections = []  # (label, treble_measures, bass_measures, key_sharps)

    t002, b002 = load_plain_treble_bass("002.mxl")
    sections.append(("Page 3 (First strain, G major)", t002, b002, PAGE002_KEY_SHARPS))

    t003, b003 = load_plain_treble_bass("003.mxl")
    sections.append(("Page 4 (Trio, D major)", t003, b003, TRIO_KEY_SHARPS))

    t004, b004 = load_plain_treble_bass("004.mxl")
    sections.append(("Page 5 (Trio continued, D.C.)", t004, b004, TRIO_KEY_SHARPS))

    treble_part = m21.stream.Part(id="P1")
    treble_part.partName = "Piano (treble)"
    bass_part = m21.stream.Part(id="P2")
    bass_part.partName = "Piano (bass)"

    measure_counter = 0
    section_boundaries = []

    for label, t_measures, b_measures, key_sharps in sections:
        start = measure_counter + 1
        is_section_start = True
        for meas in t_measures:
            measure_counter += 1
            cleaned = clean_measure(meas, measure_counter)
            strip_existing_key_clef_time(cleaned)
            cleaned.insert(0, m21.clef.TrebleClef())
            cleaned.insert(0, m21.key.KeySignature(key_sharps))
            if measure_counter == 1:
                cleaned.insert(0, m21.meter.TimeSignature(TIME_SIG))
                cleaned.insert(0, m21.tempo.MetronomeMark(number=TEMPO_BPM))
            treble_part.append(cleaned)
            is_section_start = False

        bass_counter = measure_counter - len(t_measures)
        for meas in b_measures:
            bass_counter += 1
            cleaned = clean_measure(meas, bass_counter)
            strip_existing_key_clef_time(cleaned)
            cleaned.insert(0, m21.clef.BassClef())
            cleaned.insert(0, m21.key.KeySignature(key_sharps))
            if bass_counter == 1:
                cleaned.insert(0, m21.meter.TimeSignature(TIME_SIG))
            bass_part.append(cleaned)

        section_boundaries.append((label, start, measure_counter))

    score = m21.stream.Score()
    score.insert(0, m21.metadata.Metadata())
    score.metadata.title = "Fame Quickstep"
    score.metadata.composer = "E. Mack"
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

#!/usr/bin/env python3
"""
Combine Circus Galop's 2 per-page Audiveris MusicXML exports
(interpretations/circus-galop/omr/{002,003}.mxl) into one continuous,
two-part (treble/bass) piano score, and derive transcription.mid from it.

Unlike Argus Galop, Audiveris did NOT split either page into multiple
"movements" here -- each page produced exactly one Score with one part
(2 staves). So this script is a much simpler straight concatenation with
explicit measure renumbering, plus two documented key-signature
normalizations (see corrections_made in provenance.json for the full
reasoning):

1. Page 002 (measures 1-29 in the combined score): the two staves'
   MusicXML disagreed on exactly which measure the printed key signature
   changes from 0 sharps (C major) to 1 sharp (G major) -- the treble
   staff (P1-Staff1) placed it at measure 24, the bass staff (P1-Staff2)
   at measure 18. Accidental evidence (explicit F# naturals/sharps
   appearing in the treble shortly after m24, nothing similarly clear in
   the bass around m18) weakly favors m24, so both staves are normalized
   to change at m24. This is flagged as a known_uncertain_spot, not
   presented as certain.
2. Page 003 (measures 30-55 in the combined score, i.e. its own m1-26):
   Audiveris's MusicXML for this page carries NO key signature at its
   first measure at all (defaults to implicit C major / 0 sharps) even
   though the scan's page003 system 1 visibly redraws a 1-sharp courtesy
   key signature at the start of the staff, continuing directly from
   page 002's G major section. This is exactly the "per-page export
   missing a header present in the printed scan" case the pipeline guide
   calls out -- normalized explicitly here by inserting a 1-sharp key
   signature at the start of the combined score's measure 30.
   Page 003's own internal change to 1 flat at its local measure 11
   (where the printed "Trio." label appears, combined-score measure 40)
   WAS correctly detected by Audiveris and is left as exported.

Time signature: 2/4 throughout (confirmed by direct visual inspection of
every system on both pages); page 003's export carries no time signature
at all (another missing-header case) so it is inserted explicitly at the
start of the combined score.

Usage:
    python3 ocr/combine-musicxml-circus-galop.py
Reads from and writes to interpretations/circus-galop/ (paths below).
"""

import copy
import os

import music21 as m21

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PIECE_DIR = os.path.join(REPO_ROOT, "interpretations", "circus-galop")
OMR_DIR = os.path.join(PIECE_DIR, "omr")

OUT_MUSICXML = os.path.join(PIECE_DIR, "circus-galop-combined.musicxml")
OUT_MIDI = os.path.join(PIECE_DIR, "transcription.mid")

TEMPO_BPM = 120  # not printed on the source scan; a reasonable galop tempo,
                  # same convention as Argus Galop
TIME_SIG = "2/4"  # confirmed by direct visual inspection, every system, both pages

# Page 002: 0 sharps (C major) for m1-23, 1 sharp (G major) from m24 on,
# per the normalization decision documented in the module docstring above.
PAGE002_KEY_CHANGE_MEASURE = 24
# Page 003 (local numbering): no explicit key sig in the export at all;
# 1 sharp carries over from page 002's ending until the Trio switches to
# 1 flat, which Audiveris DID correctly detect at local measure 11.
PAGE003_TRIO_LOCAL_MEASURE = 11


def clean_measure(measure, new_number):
    m = copy.deepcopy(measure)
    m.number = new_number
    for el in list(m.getElementsByClass("PageLayout")) + list(
        m.getElementsByClass("SystemLayout")
    ):
        m.remove(el)
    return m


def load_plain_treble_bass(filename):
    """Each page here exported as one part with 2 staves; music21 splits
    that into '<id>-Staff1' (treble) and '<id>-Staff2' (bass)."""
    path = os.path.join(OMR_DIR, filename)
    s = m21.converter.parse(path)
    parts = {p.id: p for p in s.parts}
    staff_ids = sorted(pid for pid in parts if "-Staff" in pid)
    assert len(staff_ids) == 2, f"expected 2 staves in {path}, got {list(parts)}"
    treble = parts[staff_ids[0]]
    bass = parts[staff_ids[1]]
    treble_measures = list(treble.getElementsByClass("Measure"))
    bass_measures = list(bass.getElementsByClass("Measure"))
    return treble_measures, bass_measures


def strip_existing_key_and_time(measure):
    """Remove any KeySignature/TimeSignature Audiveris attached to this
    measure -- we reinsert normalized ones explicitly at the points
    documented in the module docstring, instead of trusting per-page
    placement verbatim."""
    for el in list(measure.getElementsByClass("KeySignature")) + list(
        measure.getElementsByClass("TimeSignature")
    ):
        measure.remove(el)


def build_combined_score():
    sections = []  # (label, treble_measures, bass_measures)

    t002, b002 = load_plain_treble_bass("002.mxl")
    sections.append(("Page 2 (Galop, C major -> G major)", t002, b002))

    t003, b003 = load_plain_treble_bass("003.mxl")
    sections.append(("Page 3 (Galop conclusion + Trio + D.C. al Fine)", t003, b003))

    treble_part = m21.stream.Part(id="P1")
    treble_part.partName = "Piano (treble)"
    bass_part = m21.stream.Part(id="P2")
    bass_part.partName = "Piano (bass)"

    measure_counter = 0
    section_boundaries = []
    page002_len = len(t002)

    for label, t_measures, b_measures in sections:
        start = measure_counter + 1
        page_is_002 = label.startswith("Page 2")
        for local_idx, meas in enumerate(t_measures, start=1):
            measure_counter += 1
            cleaned = clean_measure(meas, measure_counter)
            strip_existing_key_and_time(cleaned)
            if measure_counter == 1:
                cleaned.insert(0, m21.clef.TrebleClef())
                cleaned.insert(0, m21.key.KeySignature(0))
                cleaned.insert(0, m21.meter.TimeSignature(TIME_SIG))
                cleaned.insert(0, m21.tempo.MetronomeMark(number=TEMPO_BPM))
            elif page_is_002 and local_idx == PAGE002_KEY_CHANGE_MEASURE:
                cleaned.insert(0, m21.key.KeySignature(1))
            elif (not page_is_002) and local_idx == 1:
                # Page 003 opens with no key-sig header in the export;
                # normalize: carry over the 1-sharp key from page 002's end.
                cleaned.insert(0, m21.key.KeySignature(1))
            elif (not page_is_002) and local_idx == PAGE003_TRIO_LOCAL_MEASURE:
                cleaned.insert(0, m21.key.KeySignature(-1))
            treble_part.append(cleaned)

        bass_counter = measure_counter - len(t_measures)
        for local_idx, meas in enumerate(b_measures, start=1):
            bass_counter += 1
            cleaned = clean_measure(meas, bass_counter)
            strip_existing_key_and_time(cleaned)
            if bass_counter == 1:
                cleaned.insert(0, m21.clef.BassClef())
                cleaned.insert(0, m21.key.KeySignature(0))
                cleaned.insert(0, m21.meter.TimeSignature(TIME_SIG))
            elif page_is_002 and local_idx == PAGE002_KEY_CHANGE_MEASURE:
                cleaned.insert(0, m21.key.KeySignature(1))
            elif (not page_is_002) and local_idx == 1:
                cleaned.insert(0, m21.key.KeySignature(1))
            elif (not page_is_002) and local_idx == PAGE003_TRIO_LOCAL_MEASURE:
                cleaned.insert(0, m21.key.KeySignature(-1))
            bass_part.append(cleaned)

        section_boundaries.append((label, start, measure_counter))

    score = m21.stream.Score()
    score.insert(0, m21.metadata.Metadata())
    score.metadata.title = "Circus Galop"
    score.metadata.composer = "Francis Mueller"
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

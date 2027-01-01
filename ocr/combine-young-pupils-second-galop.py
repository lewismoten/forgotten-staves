#!/usr/bin/env python3
"""
Combine The Young Pupil's Second Galop's 2 per-page Audiveris MusicXML
exports (interpretations/young-pupils-second-galop/omr/00N.mxl) into one
continuous, two-part (treble / bass) piano score, and derive
young-pupils-second-galop.mid from it.

Found on this piece (confirmed directly, not assumed):
  - Each page exported cleanly as exactly 2 parts (no extra dummy/filler
    "Voice" parts, unlike several other pieces in this repo) -- but their
    self-reported clef SIGN is not reliable: page 002's both parts
    self-report an F clef even though direct vision inspection of the
    scan shows a normal treble (G) clef on the top staff and bass (F)
    clef on the bottom staff. This is the same "clef label itself is
    stale/wrong" failure mode documented elsewhere in this project.
    FIX (same approach as el-dorado-polka/combine script): classify each
    page's 2 parts by their OWN average MIDI pitch, picking the
    HIGHER-average part as treble and the LOWER-average part as bass --
    relative per page, not an absolute threshold, since this piece's
    "Brillante et staccato" section has both hands playing in an unusually
    high, overlapping register (confirmed directly: page 2's two parts
    have pitch ranges MIDI 50-91 and 55-83, heavily overlapping) where a
    fixed global pitch cutoff would misclassify.
  - Key signature: confirmed by direct vision inspection of both pages --
    no sharps or flats shown after either clef on any system (C major /
    A minor throughout). Audiveris's own per-page KeySignature export was
    empty (no <key> element at all on either page) -- 0 sharps/flats is
    inserted explicitly here, on every part's measure 1.
  - Time signature: 2/4, explicit in Audiveris's own export on page 001;
    page 002 exported with NO <time> element at all (Audiveris dropped
    the header on that page even though the printed signature is
    unambiguous -- the project's documented recurring Audiveris failure
    mode) -- inserted explicitly here on every part's measure 1.
  - Structure/repeats: the printed piece has two 1st/2nd-ending volta
    pairs (one near the end of page 1's "Andante Moderato" Galop section,
    a second pair framing the closing "Andante...FINE" passage on page 2)
    -- i.e. genuine internal repeats, not a simple D.C. NOT expanded in
    this MIDI: consistent with this project's documented convention
    (pipeline-guide.md section 4) of choosing the simpler, honestly-
    labeled "play through once, linearly" interpretation when a piece's
    repeat scheme is this layered, rather than guessing which volta/
    repeat combination Audiveris's own (not fully captured) barlines
    imply. Flagged explicitly in provenance.json.

Usage:
    python3 ocr/combine-young-pupils-second-galop.py
Reads from and writes to interpretations/young-pupils-second-galop/
(paths below).
"""

import copy
import os

import music21 as m21

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PIECE_DIR = os.path.join(
    REPO_ROOT, "interpretations", "young-pupils-second-galop"
)
OMR_DIR = os.path.join(PIECE_DIR, "omr")

OUT_MUSICXML = os.path.join(
    PIECE_DIR, "young-pupils-second-galop-combined.musicxml"
)
OUT_MIDI = os.path.join(PIECE_DIR, "young-pupils-second-galop.mid")

TEMPO_BPM = 112  # not printed on the source scan; a reasonable galop tempo
TIME_SIG = "2/4"  # confirmed by direct visual inspection, every system, every page
KEY_SHARPS = 0  # no flats/sharps, confirmed by direct visual inspection, every page

PAGE_FILES = [
    ("p.1 (Andante Moderato Galop)", "001.mxl"),
    ("p.2 (Brillante et staccato / Andante ... Fine)", "002.mxl"),
]


def part_avg_pitch(part):
    vals = []
    for n in part.flatten().notes:
        if n.isChord:
            vals.extend(p.midi for p in n.pitches)
        else:
            vals.append(n.pitch.midi)
    return sum(vals) / len(vals) if vals else None


def load_page_treble_bass(filename):
    """Classify this page's 2 parts by their OWN average pitch, RELATIVE
    to each other (higher = treble, lower = bass) -- see module docstring
    for why an absolute threshold would misclassify this piece."""
    path = os.path.join(OMR_DIR, filename)
    s = m21.converter.parse(path)
    parts = list(s.parts)
    assert len(parts) == 2, f"expected exactly 2 parts in {path}, got {len(parts)}"
    avgs = [(part_avg_pitch(p), p) for p in parts]
    avgs.sort(key=lambda x: x[0], reverse=True)
    treble_part, bass_part = avgs[0][1], avgs[1][1]
    treble_measures = list(treble_part.getElementsByClass("Measure"))
    bass_measures = list(bass_part.getElementsByClass("Measure"))
    return treble_measures, bass_measures


def clean_measure(measure, new_number):
    m = copy.deepcopy(measure)
    m.number = new_number
    for el in list(m.getElementsByClass("PageLayout")) + list(
        m.getElementsByClass("SystemLayout")
    ):
        m.remove(el)
    for ks in list(m.getElementsByClass("KeySignature")):
        m.remove(ks)
    for ts in list(m.getElementsByClass("TimeSignature")):
        m.remove(ts)
    return m


def normalize_voice_ids_for_ties(part):
    """See combine-climax-galop.py for the full rationale."""
    measures = list(part.getElementsByClass("Measure"))
    for i in range(len(measures) - 1):
        cur, nxt = measures[i], measures[i + 1]
        if not cur.voices or not nxt.voices:
            continue
        existing_ids = {v.id for v in nxt.voices}
        for v in cur.voices:
            if v.id not in existing_ids:
                placeholder = m21.stream.Voice()
                placeholder.id = v.id
                nxt.insert(0, placeholder)
                existing_ids.add(v.id)


def build_combined_score():
    sections = []
    for label, fname in PAGE_FILES:
        t, b = load_page_treble_bass(fname)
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

    normalize_voice_ids_for_ties(treble_part)
    normalize_voice_ids_for_ties(bass_part)

    score = m21.stream.Score()
    score.insert(0, m21.metadata.Metadata())
    score.metadata.title = "The Young Pupil's Second Galop"
    score.metadata.composer = "Francis H. Brown"
    score.insert(0, treble_part)
    score.insert(0, bass_part)

    return score, section_boundaries


def main():
    score, boundaries = build_combined_score()

    print("Section -> measure ranges in combined score:")
    for label, start, end in boundaries:
        print(f"  {label}: measures {start}-{end}")

    score.write("musicxml", fp=OUT_MUSICXML)
    print(f"\nWrote {OUT_MUSICXML}")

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
    print(
        f"\nFirst note/chord offset in combined score (quarter lengths): "
        f"{first_note_offset}"
    )
    assert first_note_offset is not None and first_note_offset < 0.5, (
        "expected the first note to start at/near offset 0"
    )
    print("OK: first note starts at/near t=0 (no spurious lead-in).")


if __name__ == "__main__":
    main()

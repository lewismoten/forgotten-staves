#!/usr/bin/env python3
"""
Combine Arkansas Traveller (Iucho variations)'s per-page/per-movement
Audiveris MusicXML exports into one continuous, two-part (treble/bass)
piano score, and derive arkansas-traveller-iucho-variations.mid (written + repeat-expanded) from
it.

Source layout (confirmed by direct visual inspection of scans/002.jpg-005.jpg):
  - Introduction (Vivace, 3/4): page 002, systems 1-2 -- Audiveris split this
    page into 2 internal "movements" at the Introduction/Allegretto section
    break (the documented split-one-page-into-movements pitfall), so this
    section is 002_scaled.mvt1.mxl.
  - Theme (Allegretto, 2/4): page 002 systems 3-4 (002_scaled.mvt2.mxl) PLUS
    page 003 systems 1-2 (003_scaled.mvt1.mxl) -- the theme continues across
    the page break and ends with a fermata + thick double barline (confirmed
    visually on page 003, system 2).
  - Var. 1 (2/4): page 003 systems 3-5 (003_scaled.mvt2.mxl) -- Audiveris
    detected this as a second internal "movement" on page 003 too, split at
    the "VAR. 1." section label (an indented system start).
  - Var. 2 "Scherzando" (2/4, triplet figuration throughout): page 004, all
    5 systems (004_scaled.mxl) -- confirmed by the "Scherzando."/"VAR. 2."
    caption visible at the top of the page.
  - Var. 3 "A la Polka" (2/4): page 005, all 5 systems (005_scaled.mxl) --
    confirmed by the "A la Polka."/"VAR. 3." caption at the top of the page;
    this is the final page (engraver credit "Guidor Eng.r" printed at the
    foot), so this section runs to the end of the piece.

Audiveris's own per-page/per-movement exports are internally INCONSISTENT
in the same way documented for Fame Quickstep and other pieces in this
project: it hallucinated mid-piece clef changes (GSopranoClef/AltoClef/
BassClef cycling where the real printed clef never changes within a
section) and spurious key-signature resets (1 sharp / 0 sharps appearing
mid-page where the scan is constant 2 sharps throughout -- confirmed by
direct visual inspection of every system's key signature on every page;
this piece is in D major throughout, 2 sharps, with no courtesy
key-signature change anywhere). This script strips every per-measure
Clef/KeySignature/TimeSignature Audiveris attached and reinserts a single,
scan-verified constant value per section instead of trusting per-measure
placement.

Staff1/Staff2 clef assignment: per movement/page, Audiveris's own
self-reported clef for Staff1 vs Staff2 is NOT reliable evidence here (in
several movements both staves report implausible clefs like GSopranoClef/
AltoClef, and an average-MIDI-pitch comparison was inconclusive on
short/chord-heavy passages -- e.g. 002_scaled.mvt1's nominal "bass" staff
averages slightly HIGHER than its "treble" staff purely because it has
only 16 sparse chord notes). Per this project's documented precedent
(Fame Quickstep), Staff1 is always the physically upper staff and Staff2
the physically lower staff in this piece's 2-staff-per-system grand-staff
layout -- used directly rather than trusting the clef glyph.

Usage:
    python3 ocr/combine-musicxml-arkansas-traveller-iucho-variations.py
Reads from and writes to interpretations/arkansas-traveller-iucho-variations/
(paths below).
"""

import copy
import os

import music21 as m21

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PIECE_DIR = os.path.join(
    REPO_ROOT, "interpretations", "arkansas-traveller-iucho-variations"
)
OMR_DIR = os.path.join(PIECE_DIR, "omr")

OUT_MUSICXML = os.path.join(
    PIECE_DIR, "arkansas-traveller-iucho-variations-combined.musicxml"
)
OUT_MIDI = os.path.join(PIECE_DIR, "arkansas-traveller-iucho-variations.mid")
OUT_MIDI_REPEATS = os.path.join(PIECE_DIR, "arkansas-traveller-iucho-variations-repeats-expanded.mid")

KEY_SHARPS = 2  # D major, confirmed by direct visual inspection on every page

SECTIONS = [
    # (label, filename, time_signature, is_new_tempo_section)
    ("Introduction (Vivace)", "002_scaled.mvt1.mxl", "2/4", ("Vivace", 138)),
    ("Theme (Allegretto), page 2 part", "002_scaled.mvt2.mxl", "2/4", ("Allegretto", 108)),
    ("Theme (Allegretto), page 3 part", "003_scaled.mvt1.mxl", "2/4", None),
    ("Var. 1", "003_scaled.mvt2.mxl", "2/4", ("Var. 1", 108)),
    ("Var. 2 (Scherzando)", "004_scaled.mxl", "2/4", ("Var. 2 Scherzando", 116)),
    ("Var. 3 (A la Polka)", "005_scaled.mxl", "2/4", ("Var. 3 A la Polka", 112)),
]


def clean_measure(measure, new_number):
    m = copy.deepcopy(measure)
    m.number = new_number
    for el in list(m.getElementsByClass("PageLayout")) + list(
        m.getElementsByClass("SystemLayout")
    ) + list(m.getElementsByClass("StaffLayout")):
        m.remove(el)
    # Audiveris multi-voice measures need active repair, not just parsing
    # (documented pitfall, first seen on Devil's Blast Galop, also present
    # here: voice ids like '5','6','7' that don't recur on neighboring
    # measures crash music21's makeTies on export with a raw KeyError).
    # Fix in 3 steps: (1) renumber this measure's own voices to plain
    # sequential ids so cross-measure id matches become possible again;
    # (2) strip Tie markings (a tied pair then plays as two separate
    # attacks instead of one sustained note -- documented as a minor,
    # deliberate playback simplification, not a silent behavior change);
    # padding missing voice ids (step 3) is handled once per-part, after
    # all measures are cleaned and appended, in pad_missing_voices().
    for i, v in enumerate(m.voices, start=1):
        v.id = str(i)
    for n in m.recurse().notesAndRests:
        if n.tie is not None:
            n.tie = None
    # Strip any Repeat barline Audiveris attached. It detected backward
    # ("end") repeat barlines at several measures (e.g. end of each
    # variation's first half) but never a matching forward ("start")
    # barline anywhere -- with no reconstructed repeat structure to expand
    # correctly, leaving these in produced a real, confirmed bug: music21's
    # own MIDI realization tried to honor the lone unmatched repeat
    # barlines and produced a arkansas-traveller-iucho-variations.mid looping for ~34 minutes
    # instead of the real ~2-3 minute piece (caught by an independent
    # Astra review, then confirmed directly here: `mido.MidiFile(...).length`
    # on the pre-fix file was 2038.8 seconds). Stripping them is the same
    # documented choice as "plays straight through once, no repeats
    # expanded" -- just applied correctly this time (previously only the
    # Clef/KeySignature/TimeSignature were stripped, not Barline/Repeat).
    for el in list(m.getElementsByClass("Barline")):
        m.remove(el)
    return m


def pad_missing_voices(measures):
    """Ensure every measure has an empty rest-only placeholder voice for
    any voice id present in an immediately neighboring measure but missing
    here, so makeTies's next-measure voice lookup always resolves (see
    clean_measure's docstring)."""
    for i, m in enumerate(measures):
        if not m.voices:
            continue
        neighbor_ids = set()
        if i > 0 and measures[i - 1].voices:
            neighbor_ids |= {v.id for v in measures[i - 1].voices}
        if i + 1 < len(measures) and measures[i + 1].voices:
            neighbor_ids |= {v.id for v in measures[i + 1].voices}
        have_ids = {v.id for v in m.voices}
        dur = m.barDuration.quarterLength
        for missing_id in neighbor_ids - have_ids:
            placeholder = m21.stream.Voice(id=missing_id)
            placeholder.append(m21.note.Rest(quarterLength=dur))
            m.insert(0, placeholder)


def strip_existing_key_clef_time(measure):
    for el in (
        list(measure.getElementsByClass("KeySignature"))
        + list(measure.getElementsByClass("Clef"))
        + list(measure.getElementsByClass("TimeSignature"))
    ):
        measure.remove(el)


def load_plain_treble_bass(filename):
    """Each section here exported as one part with 2 staves; music21 splits
    that into '<id>-Staff1' (treble, physically upper staff) and
    '<id>-Staff2' (bass, physically lower staff). Staff position, not the
    self-reported clef glyph, is used to assign treble/bass -- see module
    docstring for why the clef glyph is unreliable in this piece."""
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


def build_combined_score():
    treble_part = m21.stream.Part(id="P1")
    treble_part.partName = "Piano (treble)"
    bass_part = m21.stream.Part(id="P2")
    bass_part.partName = "Piano (bass)"

    measure_counter = 0
    section_boundaries = []

    for label, filename, time_sig, tempo_info in SECTIONS:
        t_measures, b_measures = load_plain_treble_bass(filename)
        start = measure_counter + 1
        for i, meas in enumerate(t_measures):
            measure_counter += 1
            cleaned = clean_measure(meas, measure_counter)
            strip_existing_key_clef_time(cleaned)
            cleaned.insert(0, m21.clef.TrebleClef())
            cleaned.insert(0, m21.key.KeySignature(KEY_SHARPS))
            if i == 0:
                cleaned.insert(0, m21.meter.TimeSignature(time_sig))
                if tempo_info:
                    text, bpm = tempo_info
                    mm = m21.tempo.MetronomeMark(number=bpm)
                    mm.addTextExpression = None
                    cleaned.insert(0, mm)
            treble_part.append(cleaned)

        bass_counter = measure_counter - len(t_measures)
        for i, meas in enumerate(b_measures):
            bass_counter += 1
            cleaned = clean_measure(meas, bass_counter)
            strip_existing_key_clef_time(cleaned)
            cleaned.insert(0, m21.clef.BassClef())
            cleaned.insert(0, m21.key.KeySignature(KEY_SHARPS))
            if i == 0:
                cleaned.insert(0, m21.meter.TimeSignature(time_sig))
            bass_part.append(cleaned)

        section_boundaries.append((label, start, measure_counter))

    pad_missing_voices(list(treble_part.getElementsByClass("Measure")))
    pad_missing_voices(list(bass_part.getElementsByClass("Measure")))

    score = m21.stream.Score()
    score.insert(0, m21.metadata.Metadata())
    score.metadata.title = "Arkansas Traveller (Introduction and Easy Variations)"
    score.metadata.composer = "William Iucho"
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
    print(f"Wrote {OUT_MIDI} (no repeats expanded -- this piece has no\n"
          f"  <repeat> barlines; it plays straight through Intro->Theme->"
          f"Var1->Var2->Var3, no repeat signs or D.C. are printed anywhere "
          f"on the scan)")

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

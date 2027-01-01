#!/usr/bin/env python3
"""
Combine Argus Galop's 5 per-page Audiveris MusicXML exports
(interpretations/argus-galop/omr/*.musicxml) into one continuous,
two-part (treble / bass) piano score, and derive transcription.mid from it.

Root cause of the previously-documented spurious ~6-second silent lead-in
(provenance.json `known_defect_confirmed_2027_01_01`, now fixed by this
script):

  Audiveris did not export page 002's "Introduction" movement as a single
  continuous 2-staff piano part across its two printed systems. Instead it
  split the two systems into FOUR separate parts:
    - "Voice" (treble) and "Voice" (bass): real content for measures 1-6
      (the page's first system), but fabricated whole-measure RESTS for
      measures 7-12 as filler/padding.
    - "P1-Staff1" (treble) and "P1-Staff2" (bass): fabricated whole-measure
      RESTS for measures 1-6, but real content for measures 7-12 (the
      page's second system).
  (Verified directly: see docs/research/argus-galop-002-introduction-split.md
  dump of note/rest content per measure per part.)

  The original (lost) combine script most likely picked "the first part(s)"
  of this movement by index/name to use as the treble/bass lines for the
  whole Introduction. Whichever pairing it picked, one of the two duplicate
  part-pairs starts with up to 6 measures of pure rest before its real
  content begins -- exactly the ~6-measure (~6-second at 120bpm/2/4) silent
  lead-in that was confirmed in the shipped transcription.mid.

  FIX: reassemble the Introduction's real measures by taking measures 1-6
  from the "Voice" pair and measures 7-12 from the "P1-Staff" pair (the
  halves of each pair that actually contain notes), instead of taking
  either duplicate pair whole. This removes the fabricated rest padding
  entirely rather than trimming/truncating it after the fact.

Usage:
    python3 ocr/combine-musicxml.py
Reads from and writes to interpretations/argus-galop/ (paths below).
"""

import copy
import os

import music21 as m21

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PIECE_DIR = os.path.join(REPO_ROOT, "interpretations", "argus-galop")
OMR_DIR = os.path.join(PIECE_DIR, "omr")

OUT_MUSICXML = os.path.join(PIECE_DIR, "argus-galop-combined.musicxml")
OUT_MIDI = os.path.join(PIECE_DIR, "transcription.mid")

TEMPO_BPM = 120  # not printed on the source scan; a reasonable galop tempo
TIME_SIG = "2/4"  # confirmed by direct visual inspection, every system, every page
KEY_SHARPS = 1  # G major / one sharp, confirmed by direct visual inspection


def clean_measure(measure, new_number):
    """Deep-copy a measure, renumber it, and strip layout/print clutter
    that doesn't matter once everything is re-engraved by a new renderer."""
    m = copy.deepcopy(measure)
    m.number = new_number
    for el in list(m.getElementsByClass("PageLayout")) + list(
        m.getElementsByClass("SystemLayout")
    ):
        m.remove(el)
    return m


def take_measures(part, lo, hi):
    """Return cloned Measure objects numbered lo..hi (inclusive) from a part."""
    out = []
    for meas in part.getElementsByClass("Measure"):
        if lo <= meas.number <= hi:
            out.append(meas)
    return out


def all_rest(measure):
    notes = measure.flatten().notesAndRests
    return len(notes) > 0 and all(n.isRest for n in notes)


def load_introduction_treble_bass():
    """Special-case reassembly of page 002's split 'Introduction' movement.
    See module docstring for why this is needed."""
    path = os.path.join(OMR_DIR, "002-introduction.musicxml")
    s = m21.converter.parse(path)
    parts = list(s.parts)
    assert len(parts) == 4, f"expected 4 parts in {path}, got {len(parts)}"

    by_id = {}
    for p in parts:
        by_id.setdefault(p.id, []).append(p)

    p1_staff1 = by_id["P1-Staff1"][0]
    p1_staff2 = by_id["P1-Staff2"][0]
    voice_a, voice_b = by_id["Voice"]

    # Of the two "Voice" parts, the treble one has higher clef/register.
    def is_treble(p):
        clefs = p.flatten().getElementsByClass("Clef")
        return bool(clefs) and isinstance(clefs[0], m21.clef.TrebleClef)

    voice_treble, voice_bass = (voice_a, voice_b) if is_treble(voice_a) else (voice_b, voice_a)

    # Sanity-check the fabricated-rest-padding hypothesis before trusting it.
    for p, rng in [
        (voice_treble, range(7, 13)),
        (voice_bass, range(7, 13)),
        (p1_staff1, range(1, 7)),
        (p1_staff2, range(1, 7)),
    ]:
        measures = {m.number: m for m in p.getElementsByClass("Measure")}
        for n in rng:
            if n in measures and not all_rest(measures[n]):
                raise AssertionError(
                    f"expected measure {n} of part {p.id} to be filler rest, "
                    "but it has real notes -- re-check the split-part hypothesis"
                )

    treble_measures = take_measures(voice_treble, 1, 6) + take_measures(p1_staff1, 7, 12)
    bass_measures = take_measures(voice_bass, 1, 6) + take_measures(p1_staff2, 7, 12)
    assert len(treble_measures) == 12 and len(bass_measures) == 12
    return treble_measures, bass_measures


def load_plain_treble_bass(filename):
    """Normal case: a page exported as one part with 2 staves; music21
    already splits that into '<id>-Staff1' (treble) and '<id>-Staff2' (bass)."""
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
    sections = []  # list of (label, treble_measures, bass_measures)

    intro_treble, intro_bass = load_introduction_treble_bass()
    sections.append(("Introduction", intro_treble, intro_bass))

    for label, fname in [
        ("Galop", "002-galop.musicxml"),
        ("Trio/Scherzo/Galop (p.3)", "003.musicxml"),
        ("Trio/Scherzo/Galop (p.4)", "004.musicxml"),
        ("Galop reprise (p.5)", "005.musicxml"),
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
    score.metadata.title = "Argus Galop"
    score.metadata.composer = "Ethelbert Baron"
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

    midi_stream = score.flatten()
    score.write("midi", fp=OUT_MIDI)
    print(f"Wrote {OUT_MIDI}")

    # Verify the fix: first note-on should be at or near t=0, not ~6 measures in.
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
        "expected the first note to start at/near offset 0 -- lead-in bug may not be fixed"
    )
    print("OK: first note starts at/near t=0 (no spurious lead-in).")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Combine '"Off for School" Galop's 3 per-page Audiveris MusicXML exports
(interpretations/off-for-school-galop/omr/*.mxl) into one continuous,
two-part (treble/bass) piano score, and derive off-for-school-galop.mid from it.

Source pages used: 002.jpg, 003.jpg, 004.jpg (printed pages 3, 4, 5 of
the scan). Page 001.jpg is the title/cover page (no music). Page
005.jpg is NOT music -- it is a full-page advertisement ("National
School for the Piano-Forte" by W. F. Sudds) printed on the back of
this copy, confirmed by direct visual inspection; it is excluded here
and from provenance.json's pages_used.

Each of the 3 pages exported cleanly as exactly 2 parts (P1-Staff1 =
treble, P1-Staff2 = bass) with no dummy "Voice"-id parts, unlike
several other pieces in this repo -- so no per-measure treble/bass
role-reassignment by pitch is needed here, just a straight per-page,
per-staff concatenation.

Time signature: 2/4 throughout, confirmed visually and matching
Audiveris's own reading on page 002 (the only page whose export
carried a <time> element at all -- pages 003 and 004 did not export
one on either part, so 2/4 is applied explicitly to every part's
measure 1 here, per the established pipeline lesson about checking
EVERY part, not just one).

Key signature: page 002 and the first 16 measures of page 003 are 1
flat (F major), matching Audiveris's own KeySignature(-1) reading and
the visually unambiguous single flat printed on page 002 (scan page
3). Audiveris's own export additionally detected key-signature
changes at page 003 local measure 17 (-1 -> -2, i.e. to 2 flats) and
at page 004 local measures 19 (-2 -> 0, i.e. to C major) and 25 (0 ->
-2, back to 2 flats). These three modulation points were corroborated
by a visual check that page 003's third system and page 004's third
and fourth systems do show a different accidental pattern (natural
signs appearing where the surrounding systems don't need them) right
around those boundaries, consistent with a real key change -- but the
EXACT measure each change lands on was not re-derived independently
of Audiveris's own detection; see provenance.json known_uncertain_spots
for this caveat.

Ending: the final measure of page 004 (combined measure 80) is marked
with a segno-like "D.S."/repeat-to-sign marking in the printed scan
(visually confirmed at the very end of the piece). This transcription
does NOT expand that -- see "not_done" in provenance.json, same
documented simplification used for Argus Galop's D.C.

Usage:
    python3 ocr/combine-musicxml-off-for-school-galop.py
Reads from and writes to interpretations/off-for-school-galop/.
"""

import copy
import os

import music21 as m21

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PIECE_DIR = os.path.join(REPO_ROOT, "interpretations", "off-for-school-galop")
OMR_DIR = os.path.join(PIECE_DIR, "omr")

OUT_MUSICXML = os.path.join(PIECE_DIR, "off-for-school-galop-combined.musicxml")
OUT_MIDI = os.path.join(PIECE_DIR, "off-for-school-galop.mid")

TEMPO_BPM = 120  # not printed ("Allegro" only) -- project convention, same as
                  # Argus/Circus/Climax/Chilperic/Our Watch Galop.
TIME_SIG = "2/4"
EXPECTED_QL = 2.0

PAGES = ["002", "003", "004"]

# combined_measure_number -> sharps (negative = flats), per Audiveris's own
# detected key-signature changes (see module docstring for corroboration).
KEY_CHANGES_BY_PAGE = {
    "003": {17: -2},
    "004": {19: 0, 25: -2},
}


def strip_padding_rest_voices(m):
    """Drop any Voice sub-stream that is ENTIRELY rests when the measure
    also has at least one voice with real note/chord content."""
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
    """See combine-musicxml-our-watch-galop.py for the full rationale;
    same three-step fix (renumber voice ids, strip ties, pad missing
    voices) applied here in case any measure on these pages carries a
    multi-voice split that doesn't line up with its neighbors."""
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


def load_page_parts(page):
    path = os.path.join(OMR_DIR, f"{page}.mxl")
    s = m21.converter.parse(path)
    parts = list(s.parts)
    assert len(parts) == 2, f"page {page}: expected 2 parts, got {len(parts)}"
    treble, bass = parts[0], parts[1]
    for p in (treble, bass):
        for m in p.getElementsByClass("Measure"):
            strip_padding_rest_voices(m)
    return treble, bass


def build_combined_score():
    treble_part = m21.stream.Part(id="P1")
    treble_part.partName = "Piano (treble)"
    bass_part = m21.stream.Part(id="P2")
    bass_part.partName = "Piano (bass)"

    section_boundaries = []
    measure_counter = 0
    key_changes = {}

    for page in PAGES:
        treble_src, bass_src = load_page_parts(page)
        treble_measures = list(treble_src.getElementsByClass("Measure"))
        bass_measures = list(bass_src.getElementsByClass("Measure"))
        assert len(treble_measures) == len(bass_measures), (
            f"page {page}: treble/bass measure count mismatch "
            f"({len(treble_measures)} vs {len(bass_measures)})"
        )
        start = measure_counter + 1
        for tm, bm in zip(treble_measures, bass_measures):
            measure_counter += 1
            ct = clean_measure(tm, measure_counter)
            cb = clean_measure(bm, measure_counter)
            treble_part.append(ct)
            bass_part.append(cb)
        section_boundaries.append((f"Page {page}", start, measure_counter))

        for local_num, sharps in KEY_CHANGES_BY_PAGE.get(page, {}).items():
            key_changes[start + local_num - 1] = sharps

    treble_measures_list = list(treble_part.getElementsByClass("Measure"))
    bass_measures_list = list(bass_part.getElementsByClass("Measure"))
    for tm, bm in zip(treble_measures_list, bass_measures_list):
        num = tm.number
        if num == 1:
            tm.insert(0, m21.clef.TrebleClef())
            bm.insert(0, m21.clef.BassClef())
            tm.insert(0, m21.meter.TimeSignature(TIME_SIG))
            bm.insert(0, m21.meter.TimeSignature(TIME_SIG))
            tm.insert(0, m21.key.KeySignature(-1))
            bm.insert(0, m21.key.KeySignature(-1))
            tm.insert(0, m21.tempo.MetronomeMark(number=TEMPO_BPM))
        if num in key_changes:
            tm.insert(0, m21.key.KeySignature(key_changes[num]))
            bm.insert(0, m21.key.KeySignature(key_changes[num]))

    repair_voices(treble_part)
    repair_voices(bass_part)

    score = m21.stream.Score()
    score.insert(0, m21.metadata.Metadata())
    score.metadata.title = '"Off for School" Galop'
    score.metadata.composer = "Thos. P. Westendorf"
    score.insert(0, treble_part)
    score.insert(0, bass_part)

    return score, section_boundaries


def main():
    score, boundaries = build_combined_score()

    print("Section -> measure ranges in combined score:")
    for label, start, end in boundaries:
        print(f"  {label}: measures {start}-{end}")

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

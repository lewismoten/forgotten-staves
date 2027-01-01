#!/usr/bin/env python3
"""
Combine Mountain Echo Quickstep's 4 per-page Audiveris MusicXML exports
(interpretations/mountain-echo-quickstep/omr/00{2,3,4,5}.mxl) into one
continuous, two-part (treble/bass) piano score, and derive
mountain-echo-quickstep.mid from it.

Structure (Introduction - Allegretto/Quickstep - Trio - reprise),
confirmed by direct vision inspection of every page plus cross-checking
Audiveris's own per-part key-signature detections where independently
exported parts (treble vs bass, or page005's duplicate candidate pair)
agree with each other:

- Page 002 m1 - page003 local m21 (combined measures 1-58): Eb major
  (3 flats, DIRECTLY CONFIRMED by zooming the real scan at page 002's
  opening key signature), 2/4 throughout (also directly confirmed on
  the scan).
- Page 003 local m22 (combined measure 59): both of page 003's
  independently-exported parts agree on 0 sharps/flats here -- a short
  bridge/transition measure, consistent with the 1./2. repeat endings
  visible on the scan at this point.
- Page 003 local m28 (combined measure 65) through page 004 m1: Trio
  section in sharps. Audiveris's two page-003 parts agree on 4 sharps
  (E major) at m28; its two page-004 parts independently agree with
  EACH OTHER on 6 sharps at page004 m1, which would be an unusual
  Eb->E->F# chain. This discrepancy is NOT resolved in this pass --
  E major (4 sharps) is used throughout the Trio as the more
  plausible/conservative reading (F# major = 6 sharps is a very rare
  key for an 1880 parlor quickstep and the visual scan crop of page
  004's opening key signature is ambiguous at available resolution).
  Flagged explicitly in provenance.json as a known_uncertain_spot.
- Page 004 local m22 (combined measure 86): both parts agree on 0
  sharps/flats -- another bridge point.
- Page 005 m1 (combined measure 108): 4 flats (Ab major), DIRECTLY
  CONFIRMED by zooming the real scan -- all 4 of page 005's exported
  parts (2 candidate pairs) independently agree with this too.
- Page 005 local m15 (combined measure 122): 1 flat (F major) -- 3 of
  4 exported parts agree.
- Page 005 local m28 (combined measure 135) to the end (m149): 5 flats
  (Db major), agreed by multiple independently-exported parts.

Time signature: 2/4 throughout (directly confirmed on the scan at
page 002; no page's OMR export recognized a time signature at all --
see provenance.json's omr.blanket_warnings note).

Page 005 OMR note: Audiveris exported 4 parts (2 treble + 2 bass) for
this page -- the familiar "real-content part pair PLUS a second,
mostly-rest dummy part pair" pattern seen on prior pieces (Argus
Galop, Devil's Blast Galop). merge_parts_by_content() picks, per
measure, whichever candidate has more real (non-rest) notes.

Usage:
    python3 ocr/combine-musicxml-mountain-echo-quickstep.py
Reads from and writes to interpretations/mountain-echo-quickstep/.
"""

import copy
import os

import music21 as m21

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PIECE_DIR = os.path.join(REPO_ROOT, "interpretations", "mountain-echo-quickstep")
OMR_DIR = os.path.join(PIECE_DIR, "omr")

OUT_MUSICXML = os.path.join(PIECE_DIR, "mountain-echo-quickstep-combined.musicxml")
OUT_MIDI = os.path.join(PIECE_DIR, "mountain-echo-quickstep.mid")

TEMPO_BPM = 120  # not printed on the source scan; same galop/quickstep-tempo
                  # convention used throughout this project
TIME_SIG = "2/4"

PAGES = ["002", "003", "004", "005"]

EXPECTED_QL = 2.0  # 2/4 time
BLOB_QL_LIMIT = 3.5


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
    """Assign treble/bass roles PER MEASURE NUMBER by comparing the
    candidate measures' own mean pitch against each other, not by which
    Audiveris part they came from (see module docstring + established
    pipeline lesson)."""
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


def build_combined_score():
    treble_part = m21.stream.Part(id="P1")
    treble_part.partName = "Piano (treble)"
    bass_part = m21.stream.Part(id="P2")
    bass_part.partName = "Piano (bass)"

    section_boundaries = []
    measure_counter = 0

    key_changes = {}  # combined_measure_number -> sharps(+)/flats(-)

    for page in PAGES:
        treble_measures, bass_measures = merge_page(page)
        start = measure_counter + 1
        for tm, bm in zip(treble_measures, bass_measures):
            measure_counter += 1
            if tm is not None:
                ct = clean_measure(tm, measure_counter)
            else:
                ct = m21.stream.Measure(number=measure_counter)
                ct.append(m21.note.Rest(quarterLength=2.0))
            if bm is not None:
                cb = clean_measure(bm, measure_counter)
            else:
                cb = m21.stream.Measure(number=measure_counter)
                cb.append(m21.note.Rest(quarterLength=2.0))
            treble_part.append(ct)
            bass_part.append(cb)
        section_boundaries.append((f"Page {page}", start, measure_counter))

        if page == "002":
            key_changes[1] = -3  # Eb major, confirmed on scan
        elif page == "003":
            key_changes[start + 21] = 0   # local m22: bridge
            key_changes[start + 27] = 4   # local m28: Trio, E major (uncertain)
        elif page == "004":
            key_changes[start + 21] = 0   # local m22: bridge
        elif page == "005":
            key_changes[start] = -4        # local m1: Ab major, confirmed on scan
            key_changes[start + 14] = -1   # local m15: F major
            key_changes[start + 27] = -5   # local m28: Db major, to the end

    treble_measures_list = list(treble_part.getElementsByClass("Measure"))
    bass_measures_list = list(bass_part.getElementsByClass("Measure"))
    for tm, bm in zip(treble_measures_list, bass_measures_list):
        num = tm.number
        if num == 1:
            tm.insert(0, m21.clef.TrebleClef())
            bm.insert(0, m21.clef.BassClef())
            tm.insert(0, m21.meter.TimeSignature(TIME_SIG))
            bm.insert(0, m21.meter.TimeSignature(TIME_SIG))
            tm.insert(0, m21.tempo.MetronomeMark(number=TEMPO_BPM))
        if num in key_changes:
            tm.insert(0, m21.key.KeySignature(key_changes[num]))
            bm.insert(0, m21.key.KeySignature(key_changes[num]))

    sanitized = sanitize_blob_measures(treble_measures_list, bass_measures_list)

    score = m21.stream.Score()
    score.insert(0, m21.metadata.Metadata())
    score.metadata.title = "Mountain Echo Quickstep"
    score.metadata.composer = "J. A. Buxton"
    score.insert(0, treble_part)
    score.insert(0, bass_part)

    return score, section_boundaries, sanitized


def sanitize_blob_measures(treble_measures_list, bass_measures_list):
    changed = []
    for role, measures in ((
        "treble", treble_measures_list,
    ), ("bass", bass_measures_list)):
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

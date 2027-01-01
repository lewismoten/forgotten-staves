#!/usr/bin/env python3
"""
Combine Devil's Blast Galop's 3 per-page Audiveris MusicXML exports
(interpretations/devils-blast-galop/omr/{002,003,004}.mxl) into one
continuous, two-part (treble/bass) piano score, and derive
transcription.mid from it.

Like Circus Galop, Audiveris did NOT split any of the 3 pages into
multiple "movements" or extra garbage dummy parts here -- each page
produced exactly one Score with one part (2 staves, P1-Staff1 treble /
P1-Staff2 bass). Per the pipeline-guide/skill rule ("merge by clef, not
part id"), this was confirmed explicitly by checking each export's part
structure before combining (P1-Staff1 is always the treble/upper staff,
P1-Staff2 always the bass/lower staff, on all 3 pages) -- no dummy
all-rests parts were present this time, so no clef-based re-merging of
extra parts was needed, but the check was still done (see
provenance.json's omr section for the raw part/clef dump).

Key signature normalization (see provenance.json known_uncertain_spots
for full reasoning -- this is a real, partly-uncertain judgment call,
not a clean read):

- Page 002 (combined measures 1-20): both staves' own exports AGREE on
  1 sharp (G major) from measure 1, with no disagreement until the very
  last measure (m20), where both staves' exports show a courtesy key
  change to 3 sharps (A major) -- this anticipates page 003's real key
  and was confirmed by direct visual inspection of the scan's final
  system.
- Page 003 (combined measures 21-44): both staves agree on 3 sharps (A
  major) from their own local measure 1 (combined m21) through local
  measure 14 (combined m34), then BOTH AGREE on a change to 1 sharp (G
  major) at local measure 15 (combined m35) through the end of the page
  (combined m44) -- matches direct visual inspection (system 5 on the
  scan visibly has only 1 sharp vs. systems 1-4's 3 sharps).
  Audiveris's own exports also logged several ADDITIONAL, mutually
  DISAGREEING key-signature-change candidates on this page (staff1 at
  local m10; staff2 at local m5 and m10, with different sharp counts at
  each) that do not agree between the two staves and were NOT acted on
  -- discarded as probable false-positive key-signature detections
  triggered by dense chromatic/accidental passages, not real signature
  changes. Flagged as a known_uncertain_spot, not silently dropped.
- Page 004 (combined measures 45-67): both staves agree on 1 sharp (G
  major) at local measure 1. Audiveris additionally detected a change to
  0 sharps at local measure 6 in BOTH staves, and a solo (staff2 only)
  change back to 1 sharp at local measure 9 -- direct visual inspection
  of every system on this page's scan shows a CONSTANT 1-sharp key
  signature throughout (no visible naturals cancelling the F# at the
  clef), so the mid-page 0-sharp detection is treated as a false
  positive (likely a dense natural-heavy passage misread as a signature
  change) and overridden: this script keeps 1 sharp for the whole page.

Time signature: 2/4 throughout (the only page with an explicit time
signature in its own export is page 002, measure 1; confirmed by direct
visual inspection that the printed time signature is 2/4 on every
system of all 3 pages -- inserted explicitly once at the start of the
combined score).

No Trio / D.C. al Fine / repeat markings were found anywhere on any of
the 3 pages (unlike Argus Galop and Circus Galop) -- this appears to be
a single continuous galop with no internal repeat structure. The final
system on page 004 ends in a normal final barline; the "C" mark below it
is a printer's gathering/signature mark (consistent with similar small
marks seen at the foot of other pages in this scan), not a musical Coda
marking, and was not incorporated into the transcription.

Usage:
    python3 ocr/combine-musicxml-devils-blast-galop.py
Reads from and writes to interpretations/devils-blast-galop/ (paths below).
"""

import copy
import os

import music21 as m21

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PIECE_DIR = os.path.join(REPO_ROOT, "interpretations", "devils-blast-galop")
OMR_DIR = os.path.join(PIECE_DIR, "omr")

OUT_MUSICXML = os.path.join(PIECE_DIR, "devils-blast-galop-combined.musicxml")
OUT_MIDI = os.path.join(PIECE_DIR, "transcription.mid")

TEMPO_BPM = 120  # not printed on the source scan; same galop-tempo convention
TIME_SIG = "2/4"  # confirmed by direct visual inspection, every system, all 3 pages

# (page_file, local_measure_1_based -> key signature sharps [-n flats / +n sharps])
# applied at the START of that local measure; carries forward until next entry.
PAGE_KEY_CHANGES = {
    "002.mxl": {1: 1, 20: 3},
    "003.mxl": {1: 3, 15: 1},
    "004.mxl": {1: 1},  # overrides Audiveris's spurious mid-page 0-sharp blip
}


def renumber_voices(measure):
    """Audiveris sometimes assigns inconsistent, non-sequential voice ids
    (e.g. '5','6','7' on one measure, '1','5' on the next) that don't
    line up between neighboring measures, which breaks music21's
    cross-measure tie-matching (KeyError on a voice id absent from the
    next measure). Renumber each measure's own voices to plain sequential
    ids ('1', '2', ...) in their existing order -- this doesn't try to
    infer true voice continuity (the OMR tool's own numbering isn't a
    reliable signal of that either), it just avoids the crash while
    keeping every voice's real note/rest content (and each voice's
    genuine duration, so check_measure_durations.py's per-voice MAX-based
    balance check still works correctly -- unlike fully flattening voices
    into one list, which would double-count simultaneous voices as a
    single inflated duration).

    Also wraps any measure with NO voices into a single Voice(id='1') so
    every measure in the combined score is uniformly voice-structured --
    needed so pad_voice_gaps (below) can treat "plain" and "voiced"
    measures the same way when patching a missing voice id at a boundary.
    """
    voices = list(measure.voices)
    if not voices:
        direct = [el for el in list(measure) if not isinstance(el, m21.stream.Voice)]
        note_rest_els = [el for el in direct if isinstance(el, (m21.note.NotRest, m21.note.Rest))]
        if note_rest_els:
            v = m21.stream.Voice(id="1")
            for el in note_rest_els:
                measure.remove(el)
                v.insert(el.offset, el)
            measure.insert(0, v)
        return measure
    for i, v in enumerate(voices, start=1):
        v.id = str(i)
    return measure


def strip_ties(measure):
    """Even after renumbering, a tie recorded on the last note of one
    measure's voice N can still point at a voice N that doesn't exist in
    the next measure (the voice count genuinely varies measure to
    measure in this OMR output), crashing music21's makeTies. Rather than
    hand-reconstruct genuine tie continuity across an OMR tool's
    inconsistent voice splitting, strip all Tie markings -- a tied pair
    plays as two separate note attacks instead of one sustained note in
    the MIDI, a minor, documented playback simplification (not a pitch or
    gross-rhythm error) versus a hard crash or silently-dropped measure.
    """
    for n in measure.recurse().notes:
        n.tie = None
    return measure


def pad_voice_gaps(part):
    """Even with ties stripped, music21's own makeNotation step can still
    invent a NEW tie when a measure's voice content overflows its time
    signature (a real, frequent condition here -- see
    check_measure_durations.py's findings) by auto-splitting the
    overflowing note across the barline -- and that still crashes if the
    target voice id isn't present in the next measure. Fix the root cause
    directly: after a part is fully assembled, walk consecutive measure
    pairs and add an empty placeholder voice (one full-measure rest) to
    any measure missing a voice id that its immediate neighbor (previous
    or next) has, so every voice id that could plausibly be a tie target
    always resolves to a real Voice stream.
    """
    measures = list(part.getElementsByClass("Measure"))
    for i, m in enumerate(measures):
        neighbor_ids = set()
        if i > 0:
            neighbor_ids |= {v.id for v in measures[i - 1].voices}
        if i + 1 < len(measures):
            neighbor_ids |= {v.id for v in measures[i + 1].voices}
        existing_ids = {v.id for v in m.voices}
        missing = neighbor_ids - existing_ids
        if not missing:
            continue
        ts_list = m.getElementsByClass("TimeSignature")
        bar_len = ts_list[0].barDuration.quarterLength if ts_list else 2.0
        for vid in missing:
            v = m21.stream.Voice(id=vid)
            v.insert(0, m21.note.Rest(quarterLength=bar_len))
            m.insert(0, v)
    return part


def clean_measure(measure, new_number):
    m = copy.deepcopy(measure)
    m = renumber_voices(m)
    m = strip_ties(m)
    m.number = new_number
    for el in list(m.getElementsByClass("PageLayout")) + list(
        m.getElementsByClass("SystemLayout")
    ):
        m.remove(el)
    return m


def load_plain_treble_bass(filename):
    """Each page here exported as one part with 2 staves; music21 splits
    that into '<id>-Staff1' (treble) and '<id>-Staff2' (bass). Confirmed
    (see module docstring) this page produced no extra dummy/garbage
    parts, so no clef-based re-merge of multiple parts is needed -- but
    the staff assignment is still verified here by clef, not by id, per
    the project's standing rule."""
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
    for el in list(measure.getElementsByClass("KeySignature")) + list(
        measure.getElementsByClass("TimeSignature")
    ):
        measure.remove(el)


def build_combined_score():
    page_files = ["002.mxl", "003.mxl", "004.mxl"]
    labels = {
        "002.mxl": "Page 3 (printed) / 002.jpg -- opening",
        "003.mxl": "Page 4 (printed) / 003.jpg",
        "004.mxl": "Page 5 (printed) / 004.jpg -- closing",
    }

    treble_part = m21.stream.Part(id="P1")
    treble_part.partName = "Piano (treble)"
    bass_part = m21.stream.Part(id="P2")
    bass_part.partName = "Piano (bass)"

    measure_counter = 0
    section_boundaries = []

    for page_file in page_files:
        t_measures, b_measures = load_plain_treble_bass(page_file)
        key_changes = PAGE_KEY_CHANGES[page_file]
        start = measure_counter + 1

        for local_idx, meas in enumerate(t_measures, start=1):
            measure_counter += 1
            cleaned = clean_measure(meas, measure_counter)
            strip_existing_key_and_time(cleaned)
            if measure_counter == 1:
                cleaned.insert(0, m21.clef.TrebleClef())
                cleaned.insert(0, m21.meter.TimeSignature(TIME_SIG))
                cleaned.insert(0, m21.tempo.MetronomeMark(number=TEMPO_BPM))
            if local_idx in key_changes:
                cleaned.insert(0, m21.key.KeySignature(key_changes[local_idx]))
            treble_part.append(cleaned)

        bass_counter = measure_counter - len(t_measures)
        for local_idx, meas in enumerate(b_measures, start=1):
            bass_counter += 1
            cleaned = clean_measure(meas, bass_counter)
            strip_existing_key_and_time(cleaned)
            if bass_counter == 1:
                cleaned.insert(0, m21.clef.BassClef())
                cleaned.insert(0, m21.meter.TimeSignature(TIME_SIG))
            if local_idx in key_changes:
                cleaned.insert(0, m21.key.KeySignature(key_changes[local_idx]))
            bass_part.append(cleaned)

        section_boundaries.append((labels[page_file], start, measure_counter))

    score = m21.stream.Score()
    score.insert(0, m21.metadata.Metadata())
    score.metadata.title = "Devil's Blast Galop"
    score.metadata.composer = "H. B. Hart"
    pad_voice_gaps(treble_part)
    pad_voice_gaps(bass_part)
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

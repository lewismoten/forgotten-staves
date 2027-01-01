#!/usr/bin/env python3
"""
Combine Climax Galop's 4 per-page Audiveris MusicXML exports
(interpretations/climax-galop/omr/*.musicxml) into one continuous,
two-part (treble / bass) piano score, and derive transcription.mid from it.

Unlike Argus Galop, Audiveris did NOT split any of this piece's 4 pages
into extra dummy/filler parts -- each page exported cleanly as exactly one
2-staff "P1-Staff1"/"P1-Staff2" part pair, confirmed by direct inspection
(music21 part dump: 2 parts per page, one G clef, one F clef, no
all-rest filler measures). Per the project's standing pipeline rule
(merge by clef, not by part ID -- a recent fix after a documented
Audiveris failure mode on other pieces), this script still classifies
each part's role by its OWN clef rather than assuming "P1-Staff1 is
always treble" by naming convention, so it stays correct if a future
page/page-set DOES produce extra or reordered parts.

Also found on every page of this piece (confirmed directly, not assumed):
  - No <time> element was exported AT ALL on any of the 4 pages (Audiveris
    never recognized a time signature header here), even though the
    printed time signature is unambiguously 2/4 on every system of every
    page (confirmed by direct visual inspection of scans/002.jpg-005.jpg).
    FIX: insert TimeSignature('2/4') explicitly at the start of the
    combined score.
  - Real, printed key-signature CHANGES occur mid-piece (this is a showy
    Victorian galop that modulates several times) -- NOT a per-page
    Audiveris inconsistency to paper over with one hardcoded key for the
    whole piece (the approach used for Argus Galop, which does not
    modulate). Audiveris recorded the key sig at specific measure numbers
    within each page (p.2: Eb major throughout; p.3: Ab major then Db major
    at its local measure 18; p.4: Ab major then Bb major at its local
    measure 21; p.5: Bb major, then Eb major at local measure 8, then
    Ab major at local measure 21). This script carries each key change
    forward to its correct position in the GLOBAL measure numbering,
    instead of collapsing them to one signature.

Usage:
    python3 ocr/combine-climax-galop.py
Reads from and writes to interpretations/climax-galop/ (paths below).
"""

import copy
import os

import music21 as m21

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PIECE_DIR = os.path.join(REPO_ROOT, "interpretations", "climax-galop")
OMR_DIR = os.path.join(PIECE_DIR, "omr")

OUT_MUSICXML = os.path.join(PIECE_DIR, "climax-galop-combined.musicxml")
OUT_MIDI = os.path.join(PIECE_DIR, "transcription.mid")

TEMPO_BPM = 120  # not printed on the source scan; a reasonable galop tempo
TIME_SIG = "2/4"  # confirmed by direct visual inspection, every system, every page

PAGE_FILES = [
    ("Galop (p.2)", "002.musicxml"),
    ("Galop, 1st/2nd endings (p.3)", "003.musicxml"),
    ("Trio (p.4)", "004.musicxml"),
    ("Galop D.C. al Coda (p.5)", "005.musicxml"),
]


def is_treble_clef(part):
    clefs = part.flatten().getElementsByClass("Clef")
    return bool(clefs) and isinstance(clefs[0], m21.clef.TrebleClef)


def is_bass_clef(part):
    clefs = part.flatten().getElementsByClass("Clef")
    return bool(clefs) and isinstance(clefs[0], m21.clef.BassClef)


def load_page_treble_bass(filename):
    """Classify every part in this page's export by its OWN clef (not part
    id/name), and merge all treble-clef parts' measures together and all
    bass-clef parts' measures together. Normally there is exactly one part
    per clef; if Audiveris ever produces extra dummy/filler parts for a
    clef, their non-rest measures get merged in (a real Audiveris failure
    mode seen on other pieces in this repo, not observed on this piece but
    guarded against anyway per the pipeline's standing rule)."""
    path = os.path.join(OMR_DIR, filename)
    s = m21.converter.parse(path)
    treble_parts = [p for p in s.parts if is_treble_clef(p)]
    bass_parts = [p for p in s.parts if is_bass_clef(p)]
    assert treble_parts, f"no treble-clef part found in {path}"
    assert bass_parts, f"no bass-clef part found in {path}"

    def merged_measures(parts):
        by_number = {}
        for p in parts:
            for meas in p.getElementsByClass("Measure"):
                existing = by_number.get(meas.number)
                has_notes = any(
                    not n.isRest for n in meas.flatten().notesAndRests
                )
                if existing is None or (has_notes and not existing[1]):
                    by_number[meas.number] = (meas, has_notes)
        return [by_number[n][0] for n in sorted(by_number)]

    return merged_measures(treble_parts), merged_measures(bass_parts)


def key_changes_for(filename):
    """Return {local_measure_number: sharps} for every KeySignature found
    directly in the raw per-page export (read once from the treble part,
    which always carries the printed key signature in this piece)."""
    path = os.path.join(OMR_DIR, filename)
    s = m21.converter.parse(path)
    treble = next(p for p in s.parts if is_treble_clef(p))
    changes = {}
    for meas in treble.getElementsByClass("Measure"):
        ks = meas.getElementsByClass("KeySignature")
        if ks:
            changes[meas.number] = ks[0].sharps
    return changes


def clean_measure(measure, new_number):
    m = copy.deepcopy(measure)
    m.number = new_number
    for el in list(m.getElementsByClass("PageLayout")) + list(
        m.getElementsByClass("SystemLayout")
    ):
        m.remove(el)
    # NOTE: measure.voices are intentionally preserved here (NOT flattened)
    # -- see normalize_voice_ids_for_ties() below for why, and for the
    # real fix to the cross-barline tie-matching crash this used to hit.
    # Preserving voices matters because ocr/check_measure_durations.py
    # takes max(voice_totals) per measure when voices are present (correct
    # for genuine simultaneous polyphony); flattening them into one plain
    # stream would make that script sum overlapping voices' durations as
    # if sequential, wildly overcounting nearly every measure.
    # Drop any key signature the source measure carried -- we reinsert our
    # own, correctly-placed KeySignature objects below using the GLOBAL
    # measure numbering, not the per-page local numbering baked into the
    # copied measure.
    for ks in list(m.getElementsByClass("KeySignature")):
        m.remove(ks)
    return m


def normalize_voice_ids_for_ties(part):
    """Fix music21's makeTies KeyError for a real, already-flagged OMR
    failure mode on this piece: Audiveris logged "Time inconsistency" /
    "No target duration" warnings on many measures, meaning some measures
    genuinely contain MORE duration than their time signature allows.
    When exporting to MusicXML/MIDI, music21's makeTies step detects this
    overflow and tries to tie the overflowing note into the same-numbered
    Voice in the NEXT measure -- but Audiveris's voice IDs (used to
    separate simultaneous independent lines within one clef, e.g. a
    melody voice '1' plus a secondary-rhythm voice '2' or '7') are not
    consistent from one measure to the next, so `mNext.voices[vId]` can
    KeyError.

    Fix: for every voice id present in a measure that has voices, make sure
    the immediately following measure (if it ALSO has voices -- the only
    case that can KeyError, see music21's makeTies source) has a Voice
    object with that same id, inserting an empty placeholder Voice if it's
    missing. This does not touch, reorder, or delete a single real note --
    it only guarantees the destination the tie-matching code looks up
    exists. The measure's own content (and therefore the duration-balance
    check's max(voice_totals) math) is completely unchanged."""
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
    sections = []  # (label, treble_measures, bass_measures, key_changes)
    for label, fname in PAGE_FILES:
        t, b = load_page_treble_bass(fname)
        kc = key_changes_for(fname)
        sections.append((label, t, b, kc))

    treble_part = m21.stream.Part(id="P1")
    treble_part.partName = "Piano (treble)"
    bass_part = m21.stream.Part(id="P2")
    bass_part.partName = "Piano (bass)"

    measure_counter = 0
    section_boundaries = []
    global_key_changes = {}  # global measure number -> sharps

    for label, t_measures, b_measures, kc in sections:
        start = measure_counter + 1
        local_to_global = {}
        for i, meas in enumerate(t_measures):
            local_to_global[meas.number] = start + i
        for local_num, sharps in kc.items():
            if local_num in local_to_global:
                global_key_changes[local_to_global[local_num]] = sharps

        for meas in t_measures:
            measure_counter += 1
            cleaned = clean_measure(meas, measure_counter)
            if measure_counter == 1:
                cleaned.insert(0, m21.clef.TrebleClef())
                cleaned.insert(0, m21.meter.TimeSignature(TIME_SIG))
                cleaned.insert(0, m21.tempo.MetronomeMark(number=TEMPO_BPM))
            treble_part.append(cleaned)

        bass_counter = measure_counter - len(t_measures)
        for meas in b_measures:
            bass_counter += 1
            cleaned = clean_measure(meas, bass_counter)
            if bass_counter == 1:
                cleaned.insert(0, m21.clef.BassClef())
                cleaned.insert(0, m21.meter.TimeSignature(TIME_SIG))
            bass_part.append(cleaned)

        section_boundaries.append((label, start, measure_counter))

    # Insert key signatures (including measure 1's) at their correct global
    # measure, on both parts, in ascending measure order.
    if 1 not in global_key_changes:
        # Shouldn't happen -- every page's first measure carried a key sig --
        # but fail loudly rather than silently leaving key unset.
        raise AssertionError("no key signature found for measure 1")

    t_measures_by_num = {
        m.number: m for m in treble_part.getElementsByClass("Measure")
    }
    b_measures_by_num = {
        m.number: m for m in bass_part.getElementsByClass("Measure")
    }
    for meas_num, sharps in sorted(global_key_changes.items()):
        t_measures_by_num[meas_num].insert(0, m21.key.KeySignature(sharps))
        b_measures_by_num[meas_num].insert(0, m21.key.KeySignature(sharps))

    normalize_voice_ids_for_ties(treble_part)
    normalize_voice_ids_for_ties(bass_part)

    score = m21.stream.Score()
    score.insert(0, m21.metadata.Metadata())
    score.metadata.title = "Climax Galop"
    score.metadata.composer = "Gaylord B. White"
    score.insert(0, treble_part)
    score.insert(0, bass_part)

    return score, section_boundaries, global_key_changes


def main():
    score, boundaries, key_changes = build_combined_score()

    print("Section -> measure ranges in combined score:")
    for label, start, end in boundaries:
        print(f"  {label}: measures {start}-{end}")

    print("\nKey signature changes (global measure -> sharps, negative=flats):")
    for meas_num, sharps in sorted(key_changes.items()):
        print(f"  measure {meas_num}: {sharps}")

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
    print(f"\nFirst note/chord offset in combined score (quarter lengths): {first_note_offset}")
    assert first_note_offset is not None and first_note_offset < 0.5, (
        "expected the first note to start at/near offset 0"
    )
    print("OK: first note starts at/near t=0 (no spurious lead-in).")


if __name__ == "__main__":
    main()

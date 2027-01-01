"""Combine per-page Audiveris MusicXML exports for
'Sounds from the Sea Shore Galop' (Chas. N. Weisenborn, 1878) into one
continuous score + sounds-from-the-sea-shore-galop.mid.

Source pages (all under interpretations/sounds-from-the-sea-shore-galop/omr/):
  002.mxl  -- printed page 3 (Introduction + start of Tempo di Galop), 2/4, 24 measures
  003.mxl  -- printed page 4, 25 measures, continuous Tempo di Galop
  004.mxl  -- printed page 5, 24 measures, continuous; contains a forward repeat
              barline at measure 9 (no matching backward repeat was captured by
              Audiveris anywhere on the page -- the printed 1st/2nd-ending
              bracket visible on the scan was NOT recognized as structured
              MusicXML <ending> data). The unmatched forward-repeat barline is
              stripped here rather than guessed-at, see provenance.json.
  005.mvt1.mxl -- printed page 6, first 18 measures (systems 1-4). Audiveris
              split this page into two internal "movements" at an indentation
              break on its last (narrow) system -- mvt2's output merged both
              hands into a single mis-registered "Voice" part across 2
              measures that could not be trusted as transcribed (see
              provenance.json known_uncertain_spots). The final 6 measures of
              the piece are instead hand-encoded below directly from the real
              scan image (manual override, documented, NOT Audiveris output).

Clef assignment: both staves on every page self-report the correct clef
(P1-Staff1 = treble, P1-Staff2 = bass) and this was spot-checked against the
scans directly -- no clef-swap correction was needed for this piece, unlike
some earlier pieces in this repo. Per the established project practice we
still classify/merge by clef, not by Audiveris's part id, and verified this
by checking average pitch register per part before combining.

Key/time signature normalization:
  - 2/4 time signature is inserted explicitly on EVERY part's measure 1 (the
    printed time signature is visually unambiguous and identical on every
    system of every page) -- Audiveris's own page-002 export already carried
    2/4 on the treble part's measure 1 but NOT on the bass part's measure 1;
    this is exactly the bug the pipeline guide's timing_check.py section
    warns about, so it is fixed here on import, not left for the checker to
    silently under-count.
  - Page-003's Audiveris export oscillates between a 2-sharp (D major) and a
    1-sharp (G major) key signature every ~5 measures. This was NOT
    independently re-verified pitch-by-pitch against the scan (see
    provenance.json known_uncertain_spots) -- Audiveris's own reported
    changes are kept as-is rather than flattened to a guess, since page 004
    begins in 1 sharp (matching page 003's own final reported key), which is
    at least internally consistent.
"""
import copy
from pathlib import Path

import music21

OMR_DIR = Path(__file__).resolve().parent.parent / "interpretations" / "sounds-from-the-sea-shore-galop" / "omr"
OUT_DIR = OMR_DIR.parent
SLUG = "sounds-from-the-sea-shore-galop"


def load_part_pair(path):
    """Return (treble_measures, bass_measures) as lists of Measure objects,
    classified by clef (and cross-checked by average pitch register)."""
    s = music21.converter.parse(str(path))
    assert len(s.parts) == 2, f"{path} has {len(s.parts)} parts, expected 2"
    parts_by_clef = {}
    for p in s.parts:
        meas = list(p.getElementsByClass("Measure"))
        first_clef = None
        for m in meas:
            clefs = m.getElementsByClass("Clef")
            if clefs:
                first_clef = clefs[0]
                break
        pitches = []
        for m in meas:
            voices = m.voices
            stream_to_scan = voices if voices else [m]
            for st in stream_to_scan:
                for n in st.flatten().notes:
                    if n.isChord:
                        pitches.extend(pp.midi for pp in n.pitches)
                    else:
                        pitches.append(n.pitch.midi)
        avg = sum(pitches) / len(pitches) if pitches else None
        is_treble = isinstance(first_clef, music21.clef.TrebleClef)
        parts_by_clef[p.id] = dict(measures=meas, is_treble=is_treble, avg=avg)

    # Cross-check clef label against actual average register; if they
    # disagree (both claim same clef, or the "bass" part is higher on
    # average than the "treble" part), fall back to register.
    ids = list(parts_by_clef)
    a, b = parts_by_clef[ids[0]], parts_by_clef[ids[1]]
    if a["is_treble"] == b["is_treble"]:
        # Same self-reported clef for both -- use register instead.
        if a["avg"] >= b["avg"]:
            treble, bass = a, b
        else:
            treble, bass = b, a
    else:
        treble = a if a["is_treble"] else b
        bass = b if a["is_treble"] else a
        # Sanity: treble's average register really should be higher.
        if treble["avg"] is not None and bass["avg"] is not None:
            assert treble["avg"] >= bass["avg"] - 12, (
                f"{path}: clef-labeled treble part has lower average pitch "
                f"than bass part ({treble['avg']} vs {bass['avg']}) -- "
                "possible clef-label bug, needs manual check"
            )
    return treble["measures"], bass["measures"]


def repair_multivoice_measures(measures):
    """Fix Audiveris's non-recurring per-measure Voice ids (e.g. '5','6','7'
    on one measure but not its neighbors), which otherwise crash music21's
    makeTies on export with a KeyError looking up a voice id in the next
    measure. Three-step fix, in order (see forgotten-staves-omr-pipeline
    skill's 'Audiveris multi-voice measures need active repair' lesson):
      1. renumber each measure's own voices to plain sequential ids ('1','2',...)
      2. strip all Tie markings (tied pairs play as two separate attacks --
         a minor, deliberate, documented playback simplification)
      3. pad any measure still missing a voice id present in an immediate
         neighbor with an empty rest-only placeholder voice
    """
    has_multivoice = any(m.voices for m in measures)
    if not has_multivoice:
        return

    for m in measures:
        for i, v in enumerate(m.voices, start=1):
            v.id = str(i)

    for m in measures:
        for n in m.flatten().notesAndRests:
            if hasattr(n, "tie") and n.tie is not None:
                n.tie = None

    max_voices = max((len(m.voices) for m in measures), default=0)
    if max_voices == 0:
        return
    for m in measures:
        existing = len(m.voices)
        if existing == 0 and max_voices > 0:
            continue  # single-stream measure, nothing to pad against voices
        ts = m.getElementsByClass("TimeSignature")
        bar_len = ts[0].barDuration.quarterLength if ts else 2.0
        for i in range(existing + 1, max_voices + 1):
            v = music21.stream.Voice(id=str(i))
            v.append(music21.note.Rest(quarterLength=bar_len))
            m.insert(0, v)


def ensure_time_signature(measures, ts_str="2/4"):
    m1 = measures[0]
    if not m1.getElementsByClass("TimeSignature"):
        m1.insert(0, music21.meter.TimeSignature(ts_str))


def strip_unmatched_repeats(measures):
    """Remove any Repeat barline that has no matching partner on this page
    (see module docstring: page 004 measure 9 forward repeat, no backward)."""
    repeats = [m for m in measures if isinstance(m.leftBarline, music21.bar.Repeat)
               or isinstance(m.rightBarline, music21.bar.Repeat)]
    if not repeats:
        return
    starts = [m for m in measures if isinstance(m.leftBarline, music21.bar.Repeat)]
    ends = [m for m in measures if isinstance(m.rightBarline, music21.bar.Repeat)]
    if starts and not ends:
        for m in starts:
            m.leftBarline = None
    elif ends and not starts:
        for m in ends:
            m.rightBarline = None


def renumber_and_append(dest_measures, new_measures, next_number):
    for m in new_measures:
        m2 = copy.deepcopy(m)
        m2.number = next_number
        dest_measures.append(m2)
        next_number += 1
    return next_number


def build_final_measures_manual():
    """Hand-encoded final 6 measures of the piece (printed page 6, last
    system), reconstructed directly from the scan image because Audiveris's
    own OMR output for this passage (omr/005.mvt2.mxl) merged both hands into
    a single mis-registered part and could not be trusted (see module
    docstring / provenance.json). Key: G major (1 sharp), 2/4.

    This is a best-effort manual reconstruction, NOT a letter-exact certainty
    -- documented at medium confidence in provenance.json known_uncertain_spots.
    The visual pattern (4 staccato tonic chords, 2x accented-chord-plus-rest
    bars separated by whole-measure rests, ending on a dotted-quarter-tied-to-
    quarter ff tonic chord) is clear; the exact inner voicing of each chord is
    an approximation built from the only clearly OMR'd nearby tonic chord
    (G4-B4-D5-G5, taken from page 005's own measure 16 treble part) rather
    than independently re-derived letter-by-letter for every chord here.
    """
    treble_chord = ["G4", "B4", "D5", "G5"]
    bass_low = ["G2", "D3"]
    bass_chord = ["G2", "B2", "D3"]

    def mk_measure(number, treble_events, bass_events, ts=None, ks=None):
        mt = music21.stream.Measure(number=number)
        mb = music21.stream.Measure(number=number)
        if ts:
            mt.insert(0, music21.meter.TimeSignature(ts))
            mb.insert(0, music21.meter.TimeSignature(ts))
        if ks is not None:
            mt.insert(0, music21.key.KeySignature(ks))
            mb.insert(0, music21.key.KeySignature(ks))
        for ev in treble_events:
            mt.append(ev)
        for ev in bass_events:
            mb.append(ev)
        return mt, mb

    treble_measures = []
    bass_measures = []

    # m1: 4 staccato eighth chords (treble), accented quarter chord + rest (bass)
    mt, mb = mk_measure(
        92,
        [music21.chord.Chord(treble_chord, quarterLength=0.5) for _ in range(4)],
        [music21.chord.Chord(bass_low, quarterLength=1.0), music21.note.Rest(quarterLength=1.0)],
        ts="2/4", ks=1,
    )
    treble_measures.append(mt); bass_measures.append(mb)

    # m2, m4: accented quarter chord + eighth rest, then quarter rest (2/4 total)
    for num in (93, 95):
        mt, mb = mk_measure(
            num,
            [music21.chord.Chord(treble_chord, quarterLength=1.0), music21.note.Rest(quarterLength=1.0)],
            [music21.chord.Chord(bass_low, quarterLength=1.0), music21.note.Rest(quarterLength=1.0)],
        )
        treble_measures.append(mt); bass_measures.append(mb)

    # m3, m5: whole-measure rest
    for num in (94, 96):
        mt, mb = mk_measure(
            num,
            [music21.note.Rest(quarterLength=2.0)],
            [music21.note.Rest(quarterLength=2.0)],
        )
        treble_measures.append(mt); bass_measures.append(mb)

    # m6 (final): dotted-quarter chord tied to quarter chord, ff, ending barline
    c1 = music21.chord.Chord(treble_chord, quarterLength=1.5)
    c2 = music21.chord.Chord(treble_chord, quarterLength=0.5)
    c1.tie = music21.tie.Tie("start")
    c2.tie = music21.tie.Tie("stop")
    c1.volume.velocity = 112
    b1 = music21.chord.Chord(bass_chord, quarterLength=1.5)
    b2 = music21.chord.Chord(bass_chord, quarterLength=0.5)
    b1.tie = music21.tie.Tie("start")
    b2.tie = music21.tie.Tie("stop")
    b1.volume.velocity = 112
    mt, mb = mk_measure(97, [c1, c2], [b1, b2])
    mt.rightBarline = music21.bar.Barline("final")
    mb.rightBarline = music21.bar.Barline("final")
    treble_measures.append(mt); bass_measures.append(mb)

    return treble_measures, bass_measures


def strip_beams_on_long_notes(score):
    """Strip any Beam on a note/chord whose own duration type is
    quarter-or-longer -- OSMD refuses to render the WHOLE page and shows a
    raw JS error in place of the entire score if even one such
    leftover-beam artifact survives (see forgotten-staves-omr-pipeline
    skill). Found 2 real instances here (both genuine quarter notes
    Audiveris left tagged mid-beam from a neighboring eighth-note group)."""
    long_types = {"quarter", "half", "whole", "breve", "longa", "complex"}
    fixed = 0
    for n in score.flatten().notesAndRests:
        beams = getattr(n, "beams", None)
        if beams is not None and beams.beamsList and n.duration.type in long_types:
            n.beams = music21.beam.Beams()
            fixed += 1
    print(f"strip_beams_on_long_notes: fixed {fixed} note(s)")


def main():
    pages = ["002.mxl", "003.mxl", "004.mxl", "005.mvt1.mxl"]
    treble_all, bass_all = [], []
    next_number = 1
    for page in pages:
        treble, bass = load_part_pair(OMR_DIR / page)
        repair_multivoice_measures(treble)
        repair_multivoice_measures(bass)
        ensure_time_signature(treble)
        ensure_time_signature(bass)
        if page == "004.mxl":
            strip_unmatched_repeats(treble)
            strip_unmatched_repeats(bass)
        next_number_t = renumber_and_append(treble_all, treble, next_number)
        next_number_b = renumber_and_append(bass_all, bass, next_number)
        assert next_number_t == next_number_b
        next_number = next_number_t

    manual_treble, manual_bass = build_final_measures_manual()
    # Fix up manual measure numbers to continue the real sequence.
    start = next_number
    for i, m in enumerate(manual_treble):
        m.number = start + i
    for i, m in enumerate(manual_bass):
        m.number = start + i
    treble_all.extend(manual_treble)
    bass_all.extend(manual_bass)

    treble_part = music21.stream.Part(id="P1-Treble")
    treble_part.partName = "Piano (treble)"
    bass_part = music21.stream.Part(id="P2-Bass")
    bass_part.partName = "Piano (bass)"
    for m in treble_all:
        treble_part.append(m)
    for m in bass_all:
        bass_part.append(m)

    score = music21.stream.Score()
    score.metadata = music21.metadata.Metadata()
    score.metadata.title = "Sounds from the Sea Shore Galop"
    score.metadata.composer = "Chas. N. Weisenborn"
    score.insert(0, treble_part)
    score.insert(0, bass_part)

    strip_beams_on_long_notes(score)

    out_xml = OUT_DIR / f"{SLUG}-combined.musicxml"
    score.write("musicxml", fp=str(out_xml))
    print("wrote", out_xml, "measures:", len(treble_all))

    midi_score = copy.deepcopy(score)
    out_mid = OUT_DIR / "sounds-from-the-sea-shore-galop.mid"
    midi_score.write("midi", fp=str(out_mid))
    print("wrote", out_mid)


if __name__ == "__main__":
    main()

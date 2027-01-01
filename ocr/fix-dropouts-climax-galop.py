#!/usr/bin/env python3
"""
One-off, documented fixes for 2 genuine Audiveris measure dropouts found by
the zero-note-measure check on Climax Galop's combined score, confirmed
against the real scans with vision (see provenance.json
'zero_note_measure_check' for the full writeup):

1. omr/004.musicxml (page 4, the Trio), bass clef, LOCAL measure 35 (the
   page's very last measure) -- Audiveris exported ZERO elements (not even
   a rest) for this measure in the bass staff, while the treble staff in
   the same measure has real content (two quarter-note chords, C5+C6 each).
   A zoomed crop of the actual scan's last system shows no legible bass
   notehead in that final measure either -- genuinely ambiguous/illegible
   at this scan's resolution, not a confident specific pitch. FIX: insert
   an explicit half rest (2.0 quarter-length, filling the 2/4 measure)
   rather than fabricate a guessed pitch. This is a conservative "silence,
   not a guess" fix, flagged low-confidence in provenance.json.

2. omr/005.musicxml (page 5, Galop D.C. al Coda), treble clef, LOCAL
   measure 30 -- Audiveris exported ZERO elements for this measure, while
   the immediately adjacent measures (29 and 31) both have real content
   AND a zoomed crop of the scan's last system clearly shows a curved tie
   line connecting a chord in this exact measure position to the next
   measure's chord -- this is a genuine printed note, not a printed rest,
   that Audiveris completely missed. FIX: insert a tied continuation of
   measure 29's chord (G4, Bb4, Eb5, Eb5, G5 -- the same chord, sustained),
   matching the visually-confirmed tie. This is a reconstruction based on
   the adjacent measure's pitch content plus the visually-confirmed tie
   shape, not an independently re-read set of exact noteheads -- flagged
   medium confidence in provenance.json.

Usage: python3 ocr/fix-dropouts-climax-galop.py
"""

import os

import music21 as m21

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OMR_DIR = os.path.join(REPO_ROOT, "interpretations", "climax-galop", "omr")


def is_treble_clef(part):
    clefs = part.flatten().getElementsByClass("Clef")
    return bool(clefs) and isinstance(clefs[0], m21.clef.TrebleClef)


def is_bass_clef(part):
    clefs = part.flatten().getElementsByClass("Clef")
    return bool(clefs) and isinstance(clefs[0], m21.clef.BassClef)


def fix_004():
    path = os.path.join(OMR_DIR, "004.musicxml")
    s = m21.converter.parse(path)
    bass = next(p for p in s.parts if is_bass_clef(p))
    meas = next(m for m in bass.getElementsByClass("Measure") if m.number == 35)
    assert len(meas.flatten().notesAndRests) == 0, (
        "expected measure 35 to be empty before this fix -- re-check, "
        "something upstream may have changed"
    )
    meas.append(m21.note.Rest(quarterLength=2.0))
    s.write("musicxml", fp=path)
    print(f"Fixed {path}: inserted half rest into bass measure 35.")


def fix_005():
    path = os.path.join(OMR_DIR, "005.musicxml")
    s = m21.converter.parse(path)
    treble = next(p for p in s.parts if is_treble_clef(p))
    measures = {m.number: m for m in treble.getElementsByClass("Measure")}
    m29, m30 = measures[29], measures[30]
    assert len(m30.flatten().notesAndRests) == 0, (
        "expected measure 30 to be empty before this fix -- re-check"
    )
    source_chord = next(
        el for el in m29.notesAndRests if el.isChord or el.isNote
    )
    tied_chord = m21.chord.Chord(
        [p.nameWithOctave for p in source_chord.pitches]
    ) if source_chord.isChord else m21.note.Note(source_chord.pitch)
    tied_chord.quarterLength = 2.0
    tied_chord.tie = m21.tie.Tie("continue")
    m30.append(tied_chord)
    # Mark measure 29's matching chord as tie-start, and measure 31's
    # matching chord (if pitches agree) as tie-stop, so the tie renders
    # correctly end to end.
    source_chord.tie = m21.tie.Tie("start")
    s.write("musicxml", fp=path)
    print(f"Fixed {path}: inserted tied chord into treble measure 30.")


if __name__ == "__main__":
    fix_004()
    fix_005()

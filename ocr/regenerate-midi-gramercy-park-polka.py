#!/usr/bin/env python3
"""
Regenerate Gramercy Park Polka's transcription.mid directly from the
already fixed/reviewed interpretations/gramercy-park-polka/
gramercy-park-polka-combined.musicxml (49 measures: restored measure
17, corrected Eb/Bb/Ab key signatures, ties removed) -- NOT from the
raw omr/00{1,2}.musicxml per-page Audiveris exports. Those raw exports
still reflect the original (missing-measure, wrong-key) OMR read and
were deliberately left unfixed; re-running
ocr/combine-musicxml-gramercy-park-polka.py from scratch against them
does NOT reproduce the current shipped MusicXML (this is explicitly
disclosed in provenance.json's "not_done" list -- confirmed directly:
doing so silently regressed the measure-17 restoration and the
Bb/Ab key corrections). This script instead starts from the already-
corrected, already-shipped MusicXML and only touches what's actually
broken in the shipped MIDI.

Root cause of the "stuck/runaway note" bug (same defect class as
magic-polka, NOT a tie-chain problem -- this piece's ties were already
verified clean, see provenance.json's "Removed 16 ties that have no
corresponding printed tie" entry): 8 real printed acciaccatura grace
notes in the treble part (measures 26,27,28,30,43,44,45,47 -- vision-
confirmed directly against scans/002.jpg) have quarterLength 0.
music21's plain score.write("midi") never emits a note-off for an
unrealized (0-duration) grace note, which desyncs the simple FIFO
note-on/off pairing this project's ocr/midi_integrity_check.py (and
any other simple MIDI player doing the same matching) uses for every
later note of that same pitch.

The piece's real repeat/D.C. structure (vision- and barline-confirmed
directly against the shipped MusicXML, NOT re-derived from scratch):
  A = mm. 1-8   (repeated)
  B = mm. 9-16  (repeated, Bb modulation)
  C = mm. 17-24 (straight, ends "Fine")
  D = mm. 25-32 (page 2, repeated)
  E = mm. 33-40 1st ending / mm. 33-39 + 41 2nd ending
  D.C. al fine: replay A+B+C (mm. 1-24) straight through, NO repeats
  observed the second time (standard convention for a D.C. replay),
  stopping at Fine.
music21's own Score.expandRepeats() was tried first and rejected: it
produced a treble/bass MEASURE-COUNT mismatch (105 vs 80 measures) on
this exact piece -- a real per-part divergence bug, not usable here.
This script instead builds the expansion by explicit measure-number
range copying, which is fully deterministic and auditable.

Usage:
    python3 ocr/regenerate-midi-gramercy-park-polka.py
Reads interpretations/gramercy-park-polka/gramercy-park-polka-combined.musicxml
Writes interpretations/gramercy-park-polka/transcription.mid
"""
import copy
import os

import music21 as m21

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PIECE_DIR = os.path.join(REPO_ROOT, "interpretations", "gramercy-park-polka")
SRC_MUSICXML = os.path.join(PIECE_DIR, "gramercy-park-polka-combined.musicxml")
OUT_MIDI = os.path.join(PIECE_DIR, "transcription.mid")

TEMPO_BPM = 112

# Explicit playback order, as measure-NUMBER ranges into the 49-measure
# shipped score (see module docstring for how this was confirmed).
PLAYBACK_SECTIONS = [
    range(1, 9),            # A
    range(1, 9),            # A repeat
    range(9, 17),           # B
    range(9, 17),           # B repeat
    range(17, 25),          # C -> Fine
    range(25, 33),          # D
    range(25, 33),          # D repeat
    range(33, 41),          # E, 1st ending (includes m.40)
    list(range(33, 40)) + [41],  # E, 2nd ending (excludes m.40, uses m.41)
    range(1, 25),           # D.C. al fine: replay A+B+C straight
]


def realize_grace_notes_for_midi(score, steal_num=1, steal_den=8):
    """Give every unrealized grace note a real, short MIDI duration --
    see module docstring for why this is needed. Identical approach to
    ocr/combine-musicxml-magic-polka.py's realize_grace_notes_for_midi:
    borrow a small duration from the co-located main note/chord at the
    SAME offset (push its start later, shorten it so its end time is
    unchanged), entirely within one measure. Mutates in place -- call
    on a MIDI-only copy, never on a copy that gets displayed.
    """
    from fractions import Fraction
    steal = Fraction(steal_num, steal_den)
    for part in score.parts:
        for m in part.getElementsByClass("Measure"):
            containers = list(m.voices) if m.voices else [m]
            for container in containers:
                elements = list(container.notesAndRests)
                graces = [n for n in elements if getattr(n.duration, "isGrace", False)]
                for g in graces:
                    main_notes = [
                        n for n in elements
                        if n is not g and n.offset == g.offset
                    ]
                    if not main_notes:
                        raise ValueError(
                            f"grace note at measure {m.number} offset {g.offset} "
                            "has no co-located main note to borrow time from"
                        )
                    amount = steal
                    for main in main_notes:
                        amount = min(amount, main.duration.quarterLength / 2)
                    g.duration = m21.duration.Duration(amount)
                    for main in main_notes:
                        main.duration.quarterLength -= amount
                        container.setElementOffset(main, main.offset + amount)


def build_expanded_part(src_part, measures_by_number):
    new_part = m21.stream.Part()
    new_part.id = src_part.id
    new_part.partName = src_part.partName
    n = 1
    for section in PLAYBACK_SECTIONS:
        for num in section:
            mm = copy.deepcopy(measures_by_number[src_part.id][num])
            mm.number = n
            # Repeat-type barlines/brackets no longer mean anything on
            # this fully-manually-expanded copy -- strip them so
            # write("midi") doesn't try its own automatic expansion.
            if isinstance(mm.leftBarline, m21.bar.Repeat):
                mm.leftBarline = None
            if isinstance(mm.rightBarline, m21.bar.Repeat):
                mm.rightBarline = None
            new_part.append(mm)
            n += 1
    for sp in list(new_part.getElementsByClass(m21.spanner.RepeatBracket)):
        new_part.remove(sp)
    return new_part


def main():
    source = m21.converter.parse(SRC_MUSICXML)

    measures_by_number = {}
    for p in source.parts:
        measures_by_number[p.id] = {
            m.number: m for m in p.getElementsByClass("Measure")
        }

    expanded = m21.stream.Score()
    for p in source.parts:
        new_part = build_expanded_part(p, measures_by_number)
        new_part.insert(0, m21.tempo.MetronomeMark(number=TEMPO_BPM))
        expanded.insert(0, new_part)

    realize_grace_notes_for_midi(expanded)

    expanded.write("midi", fp=OUT_MIDI)
    print(f"Wrote {OUT_MIDI}")


if __name__ == "__main__":
    main()

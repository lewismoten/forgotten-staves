#!/usr/bin/env python3
"""Detail dump for zero-note-count measures: does the measure actually
contain an explicit whole-bar rest (legit silence) or is it truly empty
(genuine OMR dropout, duration check will also show a mismatch there)?"""
import sys
import music21 as m21


def main():
    path = sys.argv[1]
    s = m21.converter.parse(path)
    for p in s.parts:
        name = p.partName or p.id
        print(f"=== {name} ===")
        for meas in p.getElementsByClass("Measure"):
            voices = list(meas.voices)
            if voices:
                notes = []
                for v in voices:
                    notes.extend(v.notesAndRests)
            else:
                notes = list(meas.notesAndRests)
            n_notes = sum(1 for n in notes if n.isNote or n.isChord)
            if n_notes == 0:
                total_dur = sum(n.quarterLength for n in notes)
                elements = [str(n) for n in notes]
                print(f"  measure {meas.number}: 0 notes, elements={elements}, total_duration={total_dur}, has_voices={bool(voices)}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Dump full note/voice content for specific measure numbers in a part,
for manual inspection of duration-check flagged measures."""
import sys
import music21 as m21


def main():
    path = sys.argv[1]
    nums = set(int(x) for x in sys.argv[2:])
    s = m21.converter.parse(path)
    for p in s.parts:
        name = p.partName or p.id
        print(f"=== {name} ===")
        for meas in p.getElementsByClass("Measure"):
            if meas.number not in nums:
                continue
            voices = list(meas.voices)
            print(f" measure {meas.number} (voices={len(voices)}):")
            if voices:
                for i, v in enumerate(voices):
                    items = [(str(n), n.quarterLength) for n in v.notesAndRests]
                    print(f"   voice {i}: {items}")
            else:
                items = [(str(n), n.quarterLength) for n in meas.notesAndRests]
                print(f"   (no sub-voices): {items}")


if __name__ == "__main__":
    main()

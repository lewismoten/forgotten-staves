#!/usr/bin/env python3
"""Flag measures where one hand's note count drops to zero while the
measures immediately before and after (in that same staff) are non-empty.
See the pipeline guide / forgotten-staves-omr-pipeline skill: this is a
free, cheap check that catches Audiveris's worst failure mode (whole
measure dropouts), separate from the duration-balance check.

Usage: python3 ocr/zero_note_scan.py <musicxml>
"""
import sys
import music21 as m21


def main():
    path = sys.argv[1]
    s = m21.converter.parse(path)
    any_flagged = False
    for p in s.parts:
        name = p.partName or p.id
        counts = {}
        for meas in p.getElementsByClass("Measure"):
            voices = list(meas.voices)
            if voices:
                notes = []
                for v in voices:
                    notes.extend(v.notesAndRests)
            else:
                notes = list(meas.notesAndRests)
            n_notes = sum(1 for n in notes if n.isNote or n.isChord)
            counts[meas.number] = n_notes
        nums = sorted(counts)
        print(f"=== {name} ===")
        for i, n in enumerate(nums):
            if counts[n] == 0:
                prev_n = counts[nums[i - 1]] if i > 0 else None
                next_n = counts[nums[i + 1]] if i < len(nums) - 1 else None
                flag = (prev_n is not None and prev_n > 0) and (next_n is not None and next_n > 0)
                marker = "  <<< FLAG (dropout candidate)" if flag else ""
                print(f"  measure {n}: ZERO notes (prev={prev_n}, next={next_n}){marker}")
                if flag:
                    any_flagged = True
    if not any_flagged:
        print("\nNo zero-note-measure dropout candidates found.")


if __name__ == "__main__":
    main()

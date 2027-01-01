#!/usr/bin/env python3
"""
Flag measures whose actual note+rest duration doesn't add up to what the
measure's own time signature says it should hold.

Lewis's idea: use the printed time signature as a built-in checksum. Every
measure in 2/4 must sum to exactly 2 quarter-notes of content (notes +
rests, chord notes don't double-count); every measure in 3/4 to 3, etc. An
OMR tool that dropped a note, added a phantom one, or misread a duration
will almost always throw that sum off -- so mismatches are a strong,
free signal for "go look at this measure by eye," without reading a single
note ourselves first. This doesn't catch every error (a tool could drop one
note AND add a same-duration phantom note and still balance), but it's a
real, automatic first pass that needs no ground truth and costs nothing to
run on every MusicXML this project produces.

This is exactly the condition Audiveris's own "Time inconsistency" log
warnings already flag -- but only a piece's *own* provenance.json captures
those today, at export time. This script re-derives the same signal
directly from the shipped score, so it runs on ANY combined MusicXML,
regardless of which OMR tool produced it or whether its own log survived.

Usage:
    python3 ocr/check_measure_durations.py <path-to-musicxml> [<path-to-musicxml> ...]

Exit code is nonzero if any mismatch is found (so it can gate a pipeline
step), but it always prints every mismatch it finds rather than stopping
at the first one.
"""

import sys

import music21 as m21


def expected_measure_length(time_sig):
    """Quarter-note length a measure in this time signature should total."""
    return time_sig.barDuration.quarterLength


def check_part(part, part_label, path):
    mismatches = []
    current_time_sig = None
    for measure in part.getElementsByClass("Measure"):
        ts_list = measure.getElementsByClass("TimeSignature")
        if ts_list:
            current_time_sig = ts_list[0]
        if current_time_sig is None:
            # No time signature seen yet on this part -- can't judge this
            # measure's expected length, so skip it rather than guess.
            continue

        expected = expected_measure_length(current_time_sig)

        # Sum actual content: each top-level note/rest counts once; chord
        # notes stacked on one note event don't add extra duration; any
        # <backup>/<forward>-style multi-voice overlap in music21 shows up
        # as separate Voice streams, which we sum and take the MAX of,
        # since simultaneous voices should each independently fill the bar.
        voices = list(measure.voices)
        if voices:
            voice_totals = []
            for v in voices:
                total = sum(
                    n.quarterLength for n in v.notesAndRests
                )
                voice_totals.append(total)
            actual = max(voice_totals) if voice_totals else 0
        else:
            actual = sum(
                n.quarterLength for n in measure.notesAndRests
            )

        # Allow a tiny float-rounding tolerance, not a real musical one.
        if abs(actual - expected) > 1e-6:
            mismatches.append(
                {
                    "measure": measure.number,
                    "expected_quarter_length": float(expected),
                    "actual_quarter_length": float(actual),
                    "diff": float(actual - expected),
                }
            )
    return mismatches


def check_file(path):
    print(f"\n=== {path} ===")
    score = m21.converter.parse(path)
    any_found = False
    flagged_measures = set()
    for part in score.parts:
        label = part.partName or part.id
        mismatches = check_part(part, label, path)
        if not mismatches:
            print(f"  {label}: all measures balance against their time signature. OK.")
            continue
        any_found = True
        print(f"  {label}: {len(mismatches)} measure(s) DON'T sum to their time signature:")
        for m in mismatches:
            sign = "+" if m["diff"] > 0 else ""
            print(
                f"    measure {m['measure']}: expected {m['expected_quarter_length']:.3f}ql, "
                f"got {m['actual_quarter_length']:.3f}ql ({sign}{m['diff']:.3f}ql) "
                f"-- likely a dropped/extra note, wrong duration, or missing rest"
            )
            flagged_measures.add(m["measure"])
    return any_found, sorted(flagged_measures)


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    found_any = False
    all_flagged = {}
    for path in sys.argv[1:]:
        found, flagged = check_file(path)
        if found:
            found_any = True
        all_flagged[path] = flagged

    if JSON_OUT:
        import json
        # Single-file invocation writes {"measures": [...]}; this is what
        # the player (player/js/main.js) fetches to highlight measures.
        if len(sys.argv[1:]) == 1:
            payload = {"measures": list(all_flagged[sys.argv[1]])}
        else:
            payload = all_flagged
        with open(JSON_OUT, "w") as f:
            json.dump(payload, f, indent=2)
        print(f"\nWrote flagged-measure list to {JSON_OUT}")

    if found_any:
        print(
            "\nSome measures don't balance -- treat each flagged measure as a "
            "priority spot-check against the real scan, not a confirmed error "
            "(a dropped note + an equal-duration phantom note would cancel out "
            "and NOT be caught by this check)."
        )
        sys.exit(1)
    print("\nAll checked measures balance against their own time signature.")
    sys.exit(0)


if __name__ == "__main__":
    JSON_OUT = None
    args = sys.argv[1:]
    if "--json-out" in args:
        idx = args.index("--json-out")
        JSON_OUT = args[idx + 1]
        del args[idx : idx + 2]
        sys.argv = [sys.argv[0]] + args
    main()


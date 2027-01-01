# Gen. Zachary Taylor's Grand March Polka (1848)

**Samuel Ackerman**, arranged for the piano by Asahel Abbot -- published
New York, C. Holt Jr., 1848. One of the oldest pieces in this catalog (81
years before the 1929 PD cutoff), and a presidential-campaign novelty tied
to Zachary Taylor's 1848 election run.

The scan is genuinely 2 pages (title + music on p.1, continuation/ending
on p.2) -- `docs/research/candidate-pieces.md` row #6 listed this as "3
pages," re-checked directly against archive.org's own item metadata during
this pass and corrected (no `003.jpg` exists for this identifier).

## A note on this piece's task framing

This piece's transcription task described it as "flagged with 10 caution
notes in the existing log." That specific claim does not match what's
actually in `docs/research/search-log.csv`: the "10" in that row is the
item's `views_alltime` column (also shown in `candidate-pieces.md`'s
summary table), and its reason text is a single short, positive note with
no caution language at all. This is disclosed honestly in
`provenance.json`'s `caution_notes_discrepancy` field rather than
fabricating 10 caution items to match a premise the data doesn't support.

## Why this piece needed a full re-transcription, not patching

Audiveris's own per-page export split the piece into 4 garbled parts per
page with unreliable self-reported clefs. A pitch-register-based combine
attempt (`ocr/combine-musicxml-zachary-taylors-grand-march-polka.py`, kept
in the repo for provenance) still found **zero recoverable content in 8 of
47 measures, and only one hand in another 22** -- a ~64% blanket dropout,
the worst seen in this catalog so far. Per this project's own triage rule
(blanket OMR failure = re-transcribe, don't patch measure-by-measure), this
was escalated to Astra (the local `codex exec` CLI) for a full
from-scratch manual reading of both scan pages.

## What was verified (not just trusted)

- Astra's delivered reproducible kit (`external-review/astra-2027-01-01/run.py`)
  was actually re-run in this project's own venv: 100/100 staff-measures
  balance against 4/4, 0 zero-note measures, 0 dropouts.
- This project's own independent diagnostics (`ocr/check_measure_durations.py`,
  `ocr/timing_check.py`, `ocr/score_check.py`) were separately re-run
  against the delivered file and agree: all 50 measures balance, all 50
  report "full" timing, and exactly one review-level flag remains (an F
  natural in measure 2 that Astra itself already disclosed as provisional).
- The single highest-value claim -- measures 1-2, entirely missing from
  every Audiveris-exported part -- was spot-checked directly against
  `scans/001.jpg` and matches the visible chord-repetition + alternating-
  bass pattern.
- The printed 1st-time/2nd-time repeat ending was confirmed visually and
  independently corroborated by `score_check.py`'s structural scan of the
  delivered MusicXML (repeat_forward=1, repeat_backward=1, 2 endings).
- Key signature (2 sharps, D major) confirmed by direct vision inspection
  of both pages.

See `provenance.json` for the full accounting, including what was
explicitly **not** independently re-verified (the mid-measure repeat-
boundary editorial choice, and full note-by-note verification of every
measure beyond what's listed above).

## Files

- `zachary-taylors-grand-march-polka.mid` -- straight-through playback, no repeat expansion,
  120bpm (tempo not printed on the scan; same convention used throughout
  this catalog).
- `zachary-taylors-grand-march-polka-repeats-expanded.mid` -- the printed 1st/2nd-time repeat
  expanded (57 measures' worth of audio instead of 50).
- `zachary-taylors-grand-march-polka-combined.musicxml` -- the final,
  shipped score (Astra's delivered transcription, with title/composer
  metadata attached).
- `omr/00{1,2}.mxl` -- the real per-page Audiveris exports (kept for
  provenance even though the final score did not end up derived from
  them).
- `ocr/combine-musicxml-zachary-taylors-grand-march-polka.py` -- this
  project's own OMR-combine attempt, kept as documented history of why
  this piece needed full re-transcription (see its own
  `combine-known-issues.txt` for the exact per-measure dropout list).
- `external-review/astra-2027-01-01/` -- Astra's full delivered kit
  (`README.md`, `run.py`, `transcription.musicxml`, `zachary-taylors-grand-march-polka.mid`,
  `duration-check.json`, `diagnostics/`) plus `changes.csv` enumerating
  what changed vs. the original OMR attempt.
- `duration-check.json` -- 0 flagged measures.
- `cover-thumb.jpg` -- small derived cover thumbnail from the title page.
- `provenance.json` -- full sourcing, OMR, and review detail.

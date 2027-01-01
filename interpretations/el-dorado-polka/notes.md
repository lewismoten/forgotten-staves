# El Dorado Polka (1852)

**John H. Hewitt** -- published Baltimore, G. Willig Jr. (also listed:
W.C. Peters & Sons, Cincinnati; H.B. Hewitt, New Orleans), plate 2465.
Dedicated "to his friend Dr. Oliver Holmes of San Francisco, California."

Archive.org recorded only 6 all-time views for this scan before this
transcription, and no modern recording, performance, or re-engraving of
this specific piece was found anywhere on the web.

## Form

A through-composed polka: 68 measures, 2/4 throughout, marked
*Moderato.* No repeat signs, numbered endings, D.C., D.S., Fine, or
Trio markings were found anywhere on the 3 music pages -- the piece is
written out in full, start to finish, with no internal navigation
structure to expand. It modulates Bb major (2 flats, mm. 1-32) -> Eb
major (3 flats, mm. 33-48, marked *Dolce Legato.*) -> back to Bb major
(2 flats, mm. 49-68).

## Transcription

OMR via Audiveris 5.7.0 was attempted first, as usual, but came back
unreliable on 2 of the piece's 3 music pages: page 002 read cleanly, but
page 003 logged "No target duration for measures" warnings on every one
of its 6 systems AND its raw per-page export garbled the treble/bass
staff split for part of the page (one exported "Voice" part alternates
between carrying treble-register and bass-register content across
different measure ranges -- Audiveris appears to have lost track of the
staff-system boundary partway down the page), and page 004 logged the
same blanket "No target duration" warning on every one of its 5 systems.

This matches this project's documented triage signal for "blanket
low-confidence across most systems = escalate, don't patch
measure-by-measure" -- so rather than attempt to hand-fix Audiveris's
garbled page 003 output, this piece was escalated immediately to a full
independent manual re-transcription via the local `codex exec` CLI
(model gpt-6.3-astra, "Astra"), run with `-s workspace-write` so it wrote
its findings directly to real local files. Astra read all 3 scans
directly (no OMR) and delivered a rebuildable kit (`run.py` +
`requirements.txt`, stdlib-only + a `README.md` documenting every
editorial decision).

That kit was independently verified before being trusted: rebuilt from
scratch in a fresh venv, confirmed byte-identical (sha256) to Astra's
original output; its single highest-value disclosed uncertainty
(measure 28, an ambiguous treble mark -- sustained note vs. rest) was
independently cropped and vision-inspected against the real scan and
confirmed to be genuinely ambiguous, not a glossed-over mistake; and
this project's own automated checks (`check_measure_durations.py`,
`timing_check.py`, `zero_note_scan.py`, `score_check.py`) all ran clean
against the delivered score -- 0 of 68 measures flagged, no dropout
measures, no tie/key/voice-overlap issues found. See `provenance.json`
for the complete, honest accounting of what was and wasn't
independently re-verified.

## Files

- `el-dorado-polka.mid` -- derived MIDI, editorial tempo quarter=108 (no
  metronome mark printed on the scan; Astra's own choice, documented in
  its README), ~75.6 seconds. No repeats to expand -- the piece has none.
- `el-dorado-polka-combined.musicxml` -- the combined, two-part
  (treble/bass) score, produced by Astra's `run.py` and verified
  byte-identical on independent rebuild.
- `omr/00{2,3,4}.musicxml` -- the real per-page Audiveris exports (kept
  for reference; known unreliable on pages 003/004, see above).
- `duration-check.json` -- output of the measure-duration-balance QA
  check (0 of 68 measures flagged).
- `diagnostics/run.py`, `diagnostics/requirements.txt`,
  `diagnostics/ASTRA_REVIEW.md` -- the full rebuildable Astra kit and
  its own detailed README (editorial decisions, system-by-system map,
  and every measure-level uncertainty it disclosed).
- `diagnostics/ASTRA_REQUEST_PROMPT.md` -- the exact prompt/package
  handed to Astra for this escalation.
- `diagnostics/counts/` -- `ocr/count.py` output (its geometric
  bar-counter failed to detect real barlines on these particular scans
  and was not usable as an independent cross-check here -- disclosed
  honestly in `provenance.json` rather than omitted).
- `provenance.json` -- full sourcing, OMR, escalation, and review detail.

# Fifth Avenue Galop (1873)

**"Musicus"** (pseudonym; copyright registered to R. T. Musicus) --
published New York, Wm. A. Pond & Co., 547 Broadway & 39 Union Square.
Cover reads "Composed for the Piano Forte by Musicus."

Archive.org recorded 0 all-time views for this scan before this
transcription, and no modern recording, performance, or re-engraving of
this specific piece was found anywhere on the web. (Do not confuse with
a different, unrelated "Fifth Avenue Galop" by Myron A. Cooney, 1870,
J. N. Pattison & Co. -- this is specifically the 1873 Pond/"Musicus"
piece.)

## Form

An Introduction (marked *Brillante*) followed by a Galop, 2/4 throughout,
163 measures across 24 printed systems on 5 music pages (printed pages
3-7). The piece modulates repeatedly: E-flat major (mm. 1-46) -> A-flat
major (mm. 47-60) -> E-flat major (mm. 61-86) -> B-flat major (mm. 87-103)
-> A-flat major (mm. 104-131) -> E-flat major (mm. 132-163, closing). No
printed repeat barlines, alternate endings, D.C., D.S., or Trio heading
were found -- the repeated passages are engraved out in full each time,
usually with real variations (different bass notes, octave placements,
inner voicing) rather than being identical.

## Transcription

OMR via Audiveris 5.7.0 was attempted first, as usual, across all 5 music
pages. The result was unreliable on every single page:

- Audiveris never recognized the printed 2/4 time signature anywhere --
  every one of the 5 per-page exports has no `<time>` element on either
  staff.
- It logged "No target duration for measures ... please check time
  signatures" warnings on **every system of every page** (5/5 pages,
  100%) -- the strongest possible form of this project's documented
  triage signal.
- Its own detected key signatures disagreed wildly even within a single
  page (page 003's two staves independently guessed different flat
  counts at mismatched offsets), and direct vision inspection confirmed
  these guesses did not match where the piece actually modulates.

This matches the project's standing rule: blanket low-confidence across
every page means escalate immediately rather than patch measure-by-measure.
The piece was handed to the local `codex exec` CLI (model gpt-6.3-astra,
"Astra"), run with `-s workspace-write` so it wrote real local files. Astra
read all 5 scans directly, page by page and system by system, using the
Audiveris exports only as a rough secondary cross-reference, and delivered
a fully reproducible kit: `run.py` (stdlib-only) + `score.txt` (source
note data) + `requirements.txt` (none needed) + a detailed `README.md`
(scan-to-measure concordance, a full key-signature-change table with the
visual evidence behind every change, clef/voice/slur/pedal/8va handling,
and documented performance-tempo choices) + `changes.csv` (26 explicitly
flagged uncertain readings, each tied to an exact measure/scan/system/
staff).

That kit was independently verified before being trusted:

- **Rebuilt from scratch** in a fresh venv, in an isolated directory with
  only `run.py`/`score.txt` copied over -- the regenerated
  `fifth-avenue-galop-combined.musicxml` and `fifth-avenue-galop.mid` matched
  Astra's own `SHA256SUMS` exactly, byte for byte.
- **Spot-checked the single highest-value claim against the real scan**:
  the key-signature change claimed at measure 47 (page 003, third system,
  right at a "rit." marking). Cropped and vision-inspected the scan
  directly -- a real key-signature change is visible exactly where
  claimed, confirming the piece genuinely modulates there and that
  Audiveris's self-contradictory guesses were a real OMR failure, not a
  false alarm.
- **Ran this project's own automated checks** against the delivered
  score: `check_measure_durations.py` (0 of 163 measures flagged),
  `timing_check.py` (all 163 measures report "full" on both staves,
  independently agreeing with the first check), `score_check.py` (no
  issues found), and `zero_note_scan.py` (4 measures flagged -- 5, 47,
  61, 132 -- all explicitly documented in Astra's own README as
  intentional full-bar rests marking section lead-ins, confirmed
  directly against the scan's visible multi-measure-rest mark at m.5).

## Files

- `fifth-avenue-galop.mid` -- derived MIDI, performed once through (the piece
  has no repeat barlines to expand -- it's fully written out). Editorial
  tempo choices (no metronome mark printed on the scan) documented in
  `external-review/ASTRA_REVIEW.md`.
- `fifth-avenue-galop-combined.musicxml` -- the combined, two-staff piano
  score, produced by `external-review/run.py` and verified byte-identical
  on independent rebuild.
- `omr/*.mxl`, `omr/*.out.log` -- the real per-page Audiveris exports and
  run logs (kept for reference; confirmed unreliable for this piece, see
  above).
- `duration-check.json` -- output of the measure-duration-balance QA
  check (0 of 163 measures flagged).
- `external-review/run.py`, `external-review/score.txt`,
  `external-review/requirements.txt`, `external-review/ASTRA_REVIEW.md`,
  `external-review/changes.csv`, `external-review/SHA256SUMS` -- the full
  rebuildable Astra kit and its own detailed README.
- `external-review/ASTRA_REQUEST_PROMPT.md` -- the exact prompt handed to
  Astra for this escalation.
- `diagnostics/` -- this project's own check-script output
  (`duration-check-out.txt`, `timing_check.txt`, `score_check.json`,
  `zero_note_scan.txt`).
- `provenance.json` -- full sourcing, OMR, escalation, and review detail.

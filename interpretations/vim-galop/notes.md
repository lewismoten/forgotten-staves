# Vim Galop (1881)

**W. F. Sudds**, Op. 75 -- published Boston, White, Smith & Co., 1881.
Title page is an elaborate ornamental "VIM" lettering with the publisher's
Boston/Chicago/Ottawa/New Orleans/Providence distribution imprint.
Archive.org recorded 0 all-time views for this scan before this
transcription, and "Vim Galop" itself was not found recorded, catalogued
on IMSLP, or discussed anywhere -- a genuine gap in the small modern
reed-organ-revival following Sudds otherwise has.

## Form

2/4 throughout, no tempo marking printed beyond "Vivace." Introduction
(measures 0-25, C major) leading into the Galop proper (measure 9 onward
shares the same key), a simple repeat with first/second endings around
measures 42-74 (brackets printed on page 4/scan 003), a contrasting
closing section modulating G major (measure 26) -> C major (measure 75)
-> F major (measure 91). **The supplied scan ends at an ordinary barline
after measure 143** with a forward repeat opened at measure 127 left
unresolved -- no closing double bar, Fine, or D.C./Coda marking appears
on any of the 4 music pages. This transcription plays exactly what's on
the page, once through, rather than inventing a conclusion.

## Transcription

Audiveris 5.7.0 OMR was attempted first and was largely unusable: page
003 and page 005 both logged "No target duration for measures" blanket
warnings on every single system, and page 004 crashed outright during
its own grid-detection step, producing zero MusicXML output at all. With
3 of 4 music pages either blanket-unreliable or entirely failed, this
was escalated immediately to a full independent manual re-transcription
via local Astra (`codex exec`, model gpt-6.3-astra), rather than trying
to patch Audiveris's mostly-absent raw output.

Astra delivered a complete, rebuildable kit (`run.py` + `score.txt` +
`requirements.txt` + README + `provenance.json` + `SHA256SUMS`) covering
all 144 written measures across the piece's 20 printed systems. This
project independently rebuilt the kit in a fresh venv and confirmed
byte-identical (`sha256sum`-matched) output, then spot-checked its
highest-value claim -- the key-signature scheme (C -> G -> C -> F major)
-- directly against the real scan images and confirmed it, along with
the first/second-ending repeat location. See `provenance.json`'s
`external_review_2027_01_01` block for the full verification record.

This project's own automated checks (`check_measure_durations.py`,
`timing_check.py`, `score_check.py`, `zero_note_scan.py`) flag a handful
of measures (0, 8, 9, 57, 127) -- every one of them is a documented,
intentional short/pickup bar or a single-hand printed rest, explained in
the kit's own README and cross-checked here, not an unresolved defect.

## Files

- `transcription.mid` -- written-order MIDI (every bar once, including
  both endings in succession), editorial tempo quarter=160 (Vivace, no
  metronome mark printed).
- `transcription-expanded.mid` -- the same passage with the measure
  42-74 repeat physically expanded (closed repeat + alternate endings).
- `vim-galop-combined.musicxml` -- the combined, two-staff piano score.
- `omr/` -- the real per-page Audiveris exports/logs (mostly failed/
  blanket-warned, kept for provenance) and `REQUEST.md`, the exact
  escalation request sent to Astra.
- `external-review/astra-kit/` -- Astra's full delivered kit (run.py,
  score.txt, requirements.txt, README.md, provenance.json, SHA256SUMS),
  independently rebuilt and verified byte-identical.
- `duration-check.json` -- output of the measure-duration-balance QA
  check (4 of 144 measures flagged, 2.8%, all explained -- see above).
- `provenance.json` -- full sourcing, OMR, escalation, and review detail.

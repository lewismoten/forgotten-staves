# "Off for School" Galop (1882)

**Thos. P. Westendorf** -- published by W. F. Shaw, 1882. Westendorf is
best known for the enduring 1875 parlor song "I'll Take You Home Again,
Kathleen" -- this galop is a completely different, completely unknown
side of the same songwriter's output. Archive.org recorded 0 all-time
views for this scan before this transcription, and no existing
recording, performance, or modern edition was found anywhere.

## Form

2/4 time throughout, Allegro. F major (1 flat) for measures 1-40
(an 8-measure opening plus two 16-measure repeated sections), modulating
to B-flat major (2 flats) at measure 41 through the closing measure 80.
Matching segno-like signs appear at measure 9 and after the final
measure 80, but no D.C./D.S./Fine text direction is printed anywhere on
the three music pages to say what happens at the second sign -- the
shipped `off-for-school-galop.mid` plays measures 1-80 once, straight through,
without inventing a repeat back to measure 9.

Page 001.jpg is the ornate title/cover page (no music). Page 005.jpg is
**not** part of this piece -- it's a full-page advertisement for
"National School for the Piano-Forte" by W. F. Sudds, printed on the
back of this particular scanned copy, confirmed by direct visual
inspection and excluded from `pages_used`.

## Transcription

OMR via Audiveris 5.7.0 on pages 002-004 (downscaled first -- Audiveris
refuses inputs over 20 megapixels and the raw archive.org JPEGs are
~26MP). Audiveris logged blanket low-rhythm-confidence warnings
("No target duration for measures") across every system of pages 003
and 004, and a first-draft combine script
(`ocr/combine-musicxml-off-for-school-galop.py`) built on Audiveris's
own (partly spurious) key-signature detections had 34 of 80 measures
(42.5%) failing this project's duration-balance check -- well above the
usual escalation threshold.

An independent AI review (local Astra via `codex exec`) was requested
and delivered a complete, byte-reproducible, from-scratch manual
re-transcription of all 80 measures. Its central claims -- a single key
change at measure 41 (F major to B-flat major, no further change) and
matching segno signs at measure 9 and measure 80 with no written return
instruction -- were verified directly against the real scans and held
up (this also caught that Audiveris's raw output had invented two
*extra*, spurious key-signature changes on page 004 that the
first-draft combine script had mistakenly encoded). The review was
**accepted** and merged as the shipped transcription. See
`provenance.json`'s `external_review_2027_01_01` block for the full
verification record, including an unrelated operational hiccup (a
shared-scratch-file race overwrote the first review prompt with a
different piece's prompt; that run was discarded entirely and is not
part of the shipped result).

Post-merge diagnostics: `check_measure_durations.py` 0/80 flagged,
`timing_check.py` 80/80 "full", `score_check.py` empty (no issues),
`zero_note_scan.py` flags 2 bass measures (8, 40) that are confirmed
intentional full-measure rests, not dropouts.

## Files

- `off-for-school-galop.mid` -- derived MIDI, 120bpm (tempo not printed on the
  scan beyond "Allegro"; same galop-tempo convention used throughout
  this project), 80 seconds, playing straight through once.
- `off-for-school-galop-combined.musicxml` -- the combined, two-part
  (treble/bass) score, from Astra's accepted manual re-transcription.
- `omr/` -- the raw per-page Audiveris exports and logs (kept for
  reproducibility/reference; superseded by the accepted re-transcription).
- `duration-check.json` -- output of the measure-duration-balance QA
  check (empty -- no flagged measures).
- `external-review/astra-accepted-2027-01-01/` -- the accepted Astra
  review's rebuildable kit (`build.py`, `check.py`, `audit.py`,
  `score.txt`, `requirements.txt`), its `README.md`/`changes.csv`/
  `balance.csv`, and a `SHA256SUMS` confirming reproducibility.
- `provenance.json` -- full sourcing, OMR, and review detail.
- `cover-thumb.jpg` -- small derived cover thumbnail for the site.

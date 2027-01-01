# Gramercy Park Polka (1852)

**Giovanni A. Sconcia** -- published New York, S. Pearson (78 Bleecker
Street), 1852.

A hyper-local novelty: written just 21 years after Gramercy Park itself
was laid out in Manhattan. Archive.org recorded only 1 all-time view for
this scan before this transcription, and the only trace found anywhere
on the web is a 2020s-era Gramercy Park neighborhood-history blog post
mentioning the title -- no recording, performance, or modern edition of
this piece exists as far as this project could determine.

## Form

A single continuous section (page 1, ending "Fine"), followed by a
second section (page 2) with an internal repeat and a genuine 1st/2nd
ending, ending "D.C. al fine" -- i.e. the piece repeats from the very
top back through to the "Fine" marking at the end of page 1 (the last
measure of page 1), so the D.C. replays the whole first section again
in full.

Eb major (3 flats) for most of the piece, with a real, printed
modulation to Bb major (2 flats) for a short passage (combined measures
12-16, page 1's third system) before returning to Eb major. Time
signature 2/4 throughout.

## Transcription

OMR via Audiveris 5.7.0, one page at a time (both scans downscaled to
fit Audiveris's 20-megapixel limit), combined with a custom music21
script (`ocr/combine-musicxml-gramercy-park-polka.py`). This is a short,
simple 2-page/48-measure piece with only one Audiveris part per page
(treble+bass staves, no multi-part disambiguation needed) -- but the
OMR read itself came back noticeably less confident than most pieces in
this project: Audiveris logged blanket "No target duration for
measures" warnings on every system of page 2, and the measure-duration-
balance check flags 15 of 48 measures (31%), a meaningfully higher
fraction than most already-shipped pieces here.

A local independent AI review pass (codex exec / "Astra") was run
against this piece. It correctly caught a real mistake in an earlier
draft of the combine script (a genuine key-signature modulation that had
been wrongly "corrected away"), which is now fixed and merged. Its other
claims (a possibly-missing measure, specific clef errors, several
"unsupported" ties) could not be independently verified -- its review
package reported the workspace as read-only and pointed at an external
link with a "copy-and-run" extraction command instead of writing its
findings locally as instructed, so nothing from that link was opened,
downloaded, or executed. See `provenance.json` and
`diagnostics/ASTRA_REVIEW.md` for the full, honest accounting of what
was checked, what was fixed, and what remains an open, disclosed
uncertainty (including the one system where an independent geometric
bar-counter and the Astra review both separately suspect a possible
missing measure, but neither this project nor the review could pin down
its exact content from the available scan).

## Files

- `transcription.mid` -- derived MIDI, 112bpm (tempo not printed on the
  scan; moderate polka-tempo convention), repeat and D.C. al fine fully
  expanded in the audio.
- `gramercy-park-polka-combined.musicxml` -- the combined, two-part
  (treble/bass) score (repeat barlines/ending brackets render once,
  normally, via the player's notation renderer).
- `omr/00{1,2}.musicxml` -- the real per-page Audiveris exports.
- `duration-check.json` -- output of the measure-duration-balance QA
  check (15 of 48 measures flagged).
- `diagnostics/` -- geometric bar-count cross-check (`ocr/count.py`),
  `ocr/page_check.py`/`ocr/score_check.py` output, and the local Astra
  review writeup.
- `provenance.json` -- full sourcing, OMR, and review detail.

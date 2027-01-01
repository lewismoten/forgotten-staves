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

A single continuous section (page 1, measures 1-24, ending "Fine" at
measure 24), followed by a second section (page 2, measures 25-49) with
an internal repeat and a genuine 1st/2nd ending, ending "D.C. al fine" --
i.e. the piece repeats from the very top back through to the "Fine"
marking at measure 24, playing the whole first section again in full
(without re-observing page 1's own internal repeats on the D.C. replay,
per standard convention).

**2027-01-01 re-transcription update:** the piece is **49 measures**, not
48. A full measure (new measure 17, a note-for-note repeat of the opening
phrase) was missing from the original Audiveris OMR export of page 1 and
is now restored -- confirmed directly against the scan (see
`external-review/` for the full evidence trail). Two independent AI
reviews ("Astra"/codex and "Fable"/Claude Code) and this project's own
direct vision inspection of the scan all agree. Measure numbers from 17
onward are shifted by +1 versus the originally-shipped file.

The key-signature progression is also corrected:
- Measures 1-8: Eb major (3 flats).
- Measures 9-16: **Bb major (2 flats)** -- the modulation starts at
  measure 9 (right after the first internal repeat barline on page 1),
  NOT at measure 12 as originally documented. Vision-confirmed directly
  against the scan (page 1, system 2, the repeat barline + new key
  signature are clearly visible mid-system).
- Measures 17-24: back to Eb major (3 flats), ending "Fine."
- Measures 25-49 (all of page 2): **Ab major (4 flats)**, not Eb major
  as originally assumed -- vision-confirmed directly against the scan
  (4 flats visible at the start of every system on page 2). This was a
  genuine transcription error in the original shipped piece, not just an
  open uncertainty; Audiveris's own raw page-2 export had actually read
  4 flats correctly, but the combine script's key-signature handling
  dropped it back to 3.

Time signature 2/4 throughout.

## Transcription

OMR via Audiveris 5.7.0, one page at a time (both scans downscaled to
fit Audiveris's 20-megapixel limit), originally combined with a custom
music21 script (`ocr/combine-musicxml-gramercy-park-polka.py`). The
initial OMR read came back noticeably less confident than most pieces in
this project: Audiveris logged blanket "No target duration for measures"
warnings on every system of page 2, the measure-duration-balance check
flagged 15 of 48 measures (31%), and a geometric (pixel-based) bar-count
cross-check disagreed with Audiveris's own declared measure count on
page 1 system 3.

**2027-01-01: full re-transcription via two independent AI reviews.**
Two fresh, independently-run local reviews were dispatched against the
real scan pages: "Astra" (`codex exec -s workspace-write`, model
gpt-6.3-astra) and "Fable" (`claude -p`, Claude Code CLI), per this
project's standing two-reviewer cross-verification procedure. Both
reviewers read `scans/001.jpg`/`scans/002.jpg` directly and worked from
the same prompt, without seeing each other's findings beforehand
(although see the honest caveat in `provenance.json` about a directory
setup mistake that briefly let their output files land in the same
folder -- it was caught and the final conclusions were independently
re-verified by direct vision inspection regardless).

Both reviewers reached the same conclusions on every major point:
- A 49th measure is genuinely missing from the OMR (new measure 17),
  with matching proposed pitch/rhythm content for both staves.
- The Bb modulation actually starts at measure 9, not measure 12.
- Page 2 is printed in Ab major (4 flats), not Eb major.
- All 15 duration-check-flagged measures are genuine OMR errors (not
  pickups, ties, or ending artifacts).
- 16 of the shipped file's ties have no real printed tie in the scan at
  all (the scan has no ties anywhere -- every repeated note is
  re-struck) and should be removed.
- Several clef errors exist on page 2 (the bass clef written at system
  1, and the treble clef partly misread through a bass/octave-shifted
  clef at systems 4-5).
- No tempo marking is printed anywhere on either page; 112bpm is a
  reasonable, disclosed playback choice (matching the piece's own MIDI
  and the combine script's historical TEMPO_BPM constant), now made
  explicit via a `<sound tempo="112"/>` element in the shipped MusicXML
  (there previously was none).

Every one of these claims was independently verified against the real
scan image directly (not just accepted because the reviewers agreed --
see `provenance.json`'s `human_review` section for exactly what was
checked). The corrected file was built from this cross-verified content;
see `external-review/` for both reviewers' full writeups, the merged
changes list, and before/after diagnostic output.

## Files

- `gramercy-park-polka.mid` -- derived MIDI, 112bpm, D.C. al fine and all
  written repeats/endings fully expanded in the audio (104 measures'
  worth of playback from the 49 written/printed measures).
- `gramercy-park-polka-combined.musicxml` -- the corrected, two-part
  (treble/bass), 49-measure score (repeat barlines/ending brackets
  render once, normally, via the player's notation renderer; the MIDI
  separately expands them for playback).
- `omr/00{1,2}.musicxml` -- the original, now-superseded-in-part
  per-page Audiveris exports (measure 17 is still missing from these;
  kept for historical/reproducibility reference).
- `duration-check.json` -- output of the measure-duration-balance QA
  check: **0 of 49 measures flagged** (was 15 of 48 before this pass).
- `diagnostics/` -- the original (pre-fix) geometric bar-count
  cross-check (`ocr/count.py`) and page/score-check output.
- `external-review/` -- both independent AI reviews (Astra + Fable) in
  full, the merged/cross-verified changes list, scan-crop evidence for
  every high-value claim, and before/after diagnostic script output.
- `provenance.json` -- full sourcing, OMR, and review detail.

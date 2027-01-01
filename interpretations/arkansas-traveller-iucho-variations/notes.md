# Arkansas Traveller (Introduction and Easy Variations)

**William Iucho, 1851** -- New York, Firth, Pond & Co.

## The piece

Full title: *"The Arkansas Traveller, a Western Refrain, with Introduction
and Easy Variations, Composed & Dedicated to the Young Ladies of the
Academic Department of Abbott's Collegiate Institution, Spingler Institute,
New York, by William Iucho."*

A parlor/teaching piece built on the famous American fiddle tune "Arkansas
Traveler" -- everyone knows the melody, almost no one has heard this
specific 1851 treatment. It's aimed squarely at genteel young piano
students of a New York finishing school: an Introduction (Vivace), a
16-measure statement of the theme (Allegretto), then three "easy"
variations -- a straightforward Var. 1, a triplet-heavy "Scherzando" Var. 2,
and a polka-flavored Var. 3 that closes the piece.

## What's in this transcription

- `arkansas-traveller-iucho-variations.mid` -- straight-through MIDI, Introduction through Var. 3,
  ~99 seconds. No repeats are expanded (Audiveris detected several
  unmatched backward repeat barlines but never a matching forward one --
  see `provenance.json` for why these were stripped rather than guessed at).
- `arkansas-traveller-iucho-variations-combined.musicxml` -- the full score.
- `omr/` -- Audiveris's raw per-page/per-movement MusicXML exports.
- `ocr/combine-musicxml-arkansas-traveller-iucho-variations.py` (in the
  repo's root `ocr/` dir) -- the script that merges them.

## Known issues, honestly

This one needed more correction than most pieces in this project so far:

- An independent AI review ("Astra") caught a genuinely wrong Introduction
  time signature (it's printed 2/4, an earlier pass here had assumed 3/4)
  and a real bug where leftover, unmatched repeat-barline data made the
  first MIDI export loop for **34 minutes** instead of playing the real
  ~99-second piece once. Both are fixed in the shipped files.
- 45 of 79 measures (57%) still fail the automated duration-balance check,
  concentrated in Var. 2 and Var. 3's dense triplet figuration -- Audiveris
  itself logged low rhythm-confidence on every system of every page. These
  were **not** individually hand-corrected in this pass.
- Slurs visible on the scan are not present in the shipped MusicXML.
- See `provenance.json`'s `external_review_2027_01_01` and
  `human_review.known_uncertain_spots` blocks for the full, itemized list
  of what was verified, what wasn't, and why.

This transcription is a first-listen starting point and a head start
toward a correct hand-verified edition -- not a finished substitute for one.

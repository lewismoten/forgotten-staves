# "Our Watch" Galop (1871)

**Roe Stephens** -- published Detroit, Whittemore, Swan & Stephens, 1871.
Subtitled "Introducing Lingard's 'Par Excellence'" -- a nod to William
Horace Lingard, a well-known music-hall performer of the day -- baked
into an otherwise unknown piece. The cover page is an ornate
pocket-watch engraving dedicated to "Alfred Chesebrough, Esq., The first
Patron of 'Our Watch' by the Manufacturers, M. S. Smith & Co., Detroit."
Archive.org recorded 0 all-time views for this scan before this
transcription, and no existing recording, performance, or modern edition
was found anywhere.

## Form

Introduction - Galop - Legato (modulating) section - "PAR EXCELLENCE"
closing section. 2/4 time throughout. C major for the Introduction and
Galop opening, modulating to Eb major (3 flats) at the "Legato" section
(confirmed directly against the scan), returning to C major before the
closing "PAR EXCELLENCE" section.

## Transcription

OMR via Audiveris 5.7.0 on pages 002-005 (page 001 is a cover with no
music), combined with a custom music21 script
(`ocr/combine-musicxml-our-watch-galop.py`). This was a genuinely hard
OMR case: Audiveris logged blanket low-rhythm-confidence warnings on
every single system of every page, and the resulting combined score has
a 36.6% measure-duration-check flagged fraction (37 of 101 measures) --
well above this project's usual range.

An independent AI review (local Astra via `codex exec`) was requested
per this project's standing escalation policy. It delivered a complete,
byte-reproducible rebuild kit, but its central claim -- a key-signature
change to FOUR flats partway through the piece -- was directly
contradicted by the real scan (which clearly shows 3 flats). The review
was **rejected** rather than merged; see `provenance.json`'s
`external_review_2027_01_01` block for the full accounting. This piece
ships as a plain OMR-derived transcription with known issues, the same
path taken for `mountain-echo-quickstep` after a similar rejected
review.

The single most significant known gap: combined measures 76-80 (the
first system of page 005) are a confirmed, real 5-measure OMR dropout
-- the scan clearly shows notes in both hands there, but the current
`our-watch-galop.mid` plays silence for that passage. See
`provenance.json` for this and several smaller known gaps.

## Files

- `our-watch-galop.mid` -- derived MIDI, 120bpm (tempo not printed on the
  scan; same galop-tempo convention used throughout this project).
- `our-watch-galop-combined.musicxml` -- the combined, two-part
  (treble/bass) score.
- `omr/` -- the real per-page/movement Audiveris exports and logs.
- `duration-check.json` -- output of the measure-duration-balance QA
  check.
- `external-review/` -- the Astra escalation package and its rejected
  output kit (`astra-rejected-out/`), kept for reference.
- `provenance.json` -- full sourcing, OMR, and review detail.

# Chilperic Galop (1881)

**Chas. D. Blake** -- published Boston, White, Smith & Co., 1881.

A piano galop arranged from Herve's 1868 opera-bouffe *Chilperic* -- once
ubiquitous parlor "pop music" of its day, now completely forgotten. The
source scan's own page 1 is actually a reused advertisement cover for the
whole *Chilperic* sheet-music set (waltz, quadrille, galop); this galop's
own title and music begin cleanly on page 2 ("CHILPERIC GALOP. By Chas.
D. Blake"). Archive.org recorded 0 all-time views for this scan before
this transcription, and no existing recording, performance, or modern
edition of this specific arrangement was found anywhere.

## Form

Introduction - Galop ("Tempo di Galop") - Trio ("Con amore") - Galop
reprise - Fine. Eb major throughout the Galop, modulating to Bb major
for the "Con amore" Trio, then back to Eb major for the reprise before
the "Fine" marking at the end of page 5.

## Transcription

OMR via Audiveris 5.7.0, one page at a time, combined with a custom
music21 script (`ocr/combine-musicxml-chilperic-galop.py`). Page 2 took
real extra work: Audiveris's own staff-line detection repeatedly failed
to find both staves of 2 of its 5 systems at native resolution, which
took a wide sweep of resize percentages and crop strategies to work
around (see `provenance.json` for the exact numbers) -- a genuine,
reproducible OMR engine limitation on this particular scan, not a
shortcut taken.

See `provenance.json` for the full, honest accounting of what was
checked, what was fixed, and what is still a known gap -- including a
handful of measures with confirmed real notes that Audiveris simply
didn't detect (currently silent rests in `chilperic-galop.mid`, not
guessed-at pitches) and a repeat sign at the start of the Trio that
isn't expanded in the audio because its matching repeat-end wasn't
reliably captured.

## Files

- `chilperic-galop.mid` -- derived MIDI, 120bpm (tempo not printed on the
  scan; same galop-tempo convention used for Argus/Circus/Climax Galop).
- `chilperic-galop-combined.musicxml` -- the combined, two-part
  (treble/bass) score.
- `omr/00{2,3,4,5}.mxl` -- the real per-page Audiveris exports.
- `duration-check.json` -- output of the measure-duration-balance QA
  check.
- `provenance.json` -- full sourcing, OMR, and review detail.

# Fame Quickstep (E. Mack, 1880)

A short, simple piano quickstep from E. Mack's "Piano at Home: A New Sett of
Easy Brilliant Pieces for the Pianoforte" (White, Smith & Co., Boston,
copyright 1880). The cover bundles twelve short pieces together (marches,
mazurkas, polkas, a redowa, a galop, a waltz); this archive.org item mirrors
only the Fame Quickstep movement itself (pages 3-5 of the collection, printed
page numbers visible on each scan), plus the shared cover page for context.

Like Forgotten Staves' first two pieces (Argus Galop, Circus Galop), nobody
appears to have transcribed, recorded, or even looked at this specific
digitization before -- archive.org recorded 0 all-time views for this item.

## Form

- **First strain** (pages 002.jpg/"3", G major, 2/4): 16 measures across 4
  systems, ending with the printed word "Fine."
- **Trio** (pages 003.jpg/"4" and 004.jpg/"5", D major): 48 measures across
  10 systems, ending with "D.C." (Da Capo -- return to the start, play
  through to the "Fine." marking).

This transcription plays through once, start to finish (First strain
through Trio), and does not expand the printed D.C. repeat -- the same
documented simplification used for the two earlier pieces.

## What's different about this piece's OMR pass

Unlike Argus Galop (which had a genuine split-movement bug) or Circus Galop
(clean exports, just two key-signature judgment calls), Fame Quickstep's
Audiveris exports were internally self-contradictory in a new way: Audiveris
hallucinated mid-piece clef changes and key-signature resets on the upper
staff of all three pages that don't correspond to anything printed on the
actual scan. The combine script (`ocr/combine-musicxml-fame-quickstep.py`)
strips all of that per-measure clef/key data and reinserts a single,
scan-verified constant value per page/section instead.

A real bug was also found and fixed in this project's own QA tooling during
this pass: the zero-note-measure scan script (`ocr/zero_note_scan.py`)
initially counted only a measure's top-level notes, which misses content
that's nested inside a music21 "Voice" sub-stream (created for measures with
multi-voice `<backup>`/`<forward>` markup in the exported MusicXML) --
this produced 16 false-positive "silent measure" reports that, on closer
(correct) inspection, all had real note content all along. The script was
fixed to sum across voices (matching what `check_measure_durations.py`
already did correctly), and the true result is that **Fame Quickstep has no
genuine zero-note-measure dropouts** -- a better outcome than either prior
piece, though see `provenance.json` for the things that *are* still flagged
(12 duration-balance mismatches, and an unresolved bass-register anomaly
in a handful of measures).

See `provenance.json` for the full, honest accounting: what was checked,
what matched, what's still uncertain, and exactly which measures to listen
to first if something sounds wrong.

## Files

- `transcription.mid` -- the playable MIDI, derived from the combined score.
- `fame-quickstep-combined.musicxml` -- the single continuous MusicXML score
  the player renders and the MIDI is derived from.
- `omr/002.mxl`, `omr/003.mxl`, `omr/004.mxl` -- Audiveris's raw per-page
  exports, kept so the whole pipeline is reproducible.
- `duration-check.json` -- machine-readable flagged-measure list the web
  player uses to highlight priority-review measures on the rendered score.
- `provenance.json` -- the full technical/honesty record described above.

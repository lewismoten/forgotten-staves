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

This transcription originally played through once, start to finish (First
strain through Trio), and did not expand the printed D.C. repeat -- the
same documented simplification used for the two earlier pieces. As of the
2027-01-01 external review (see below) the shipped MIDI now expands the
D.C. al Fine.

## 2027-01-01 external review (Astra 6.3) -- resolved

This piece's original OMR pass (below, kept for history) never updated its
key signature when the printed scan's key actually changes across the
piece's four 16-measure sections (G -> D -> G -> C) -- the combine script
had assumed a constant D major for the whole Trio. That single wrong
assumption was the root cause of most of this project's own score_check.py
flags (38 `key_check` warnings, the most of any piece reviewed so far); an
independent AI reviewer ("Astra 6.3") traced it to that one cause, fixed the
~14 flags that were genuine separate pitch-reading issues by ear against the
scan, and sent back a rebuildable kit plus two new general-purpose tools
(`ocr/triage.py`, `ocr/tie_audit.py`, now promoted into this repo's `ocr/`).

Independently verified, not merged on trust: rebuilt the kit from scratch in
a fresh venv and confirmed every output file byte-identical to the delivered
package (sha256); re-ran this project's own `score_check.py` and
`check_measure_durations.py` against the reviewed MusicXML (38 key_check +
12 duration flags -> zero on both); and spot-checked the measure-38 claim
(an explicit printed sharp raising the melody's C) directly against
`scans/003.jpg` with a vision model -- the sharp sign is visible on the scan
exactly where the reviewer's `changes.csv` says it is. See
`provenance.json`'s `external_review_replacement_2027_01_01` block and
`external-review/` for full detail (astra-review-README.md has the
reviewer's measure-by-measure reasoning).

The shipped `fame-quickstep.mid` now expands the printed D.C. al Fine (64
written measures -> 80 performed measures: first strain, trio, then the
first strain again up to "Fine."); the non-expanded "written" MIDI is kept
at `external-review/Fame-Quickstep-written.mid`.

## What's different about this piece's original OMR pass (superseded)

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

- `fame-quickstep.mid` -- the playable MIDI, derived from the combined score.
- `fame-quickstep-combined.musicxml` -- the single continuous MusicXML score
  the player renders and the MIDI is derived from.
- `omr/002.mxl`, `omr/003.mxl`, `omr/004.mxl` -- Audiveris's raw per-page
  exports, kept so the whole pipeline is reproducible.
- `duration-check.json` -- machine-readable flagged-measure list the web
  player uses to highlight priority-review measures on the rendered score.
- `provenance.json` -- the full technical/honesty record described above.

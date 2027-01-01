# Bijou Waltz-Quadrille

Frank V. Beggs, piano solo, published 1892 by F. E. Stevens, Brooklyn, N.Y.
Library of Congress historic sheet music collection, mirrored to
archive.org as `loc-historic-sheet-mus-2023788284-bijou-waltz-quadrille`.
Public domain (printed copyright notice 1892, LOC's own pre-1930 rights
statement).

## What this piece is

A "waltz-quadrille" medley popular in the late 19th century: a set of
numbered dance figures strung together, each with its own internal
repeat via a segno mark and printed "D.S." (Dal Segno) text. This one has
three numbered figures ("1.", "2.", "3."), a FINALE, and an 8-measure
CODA -- 201 measures total across 5 printed pages (pp. 3-7 of the scan;
page 1 is the cover, not included). The time signature alternates
between 3/4, 6/8, and 2/4 within each figure, and the key signature
alternates between 1 flat (Bb major) and 2 flats (Bb/Eb) as the figures
progress -- this is NOT a simple single-meter, single-key piece like most
of the waltzes and galops already in this catalog.

## Why this one got escalated to Astra immediately

Audiveris's own OMR run logged "no correct rhythm"/"Time
inconsistency"/"No target duration for measures" warnings scattered
across every one of the 5 music pages, and its own per-page/movement
exports disagreed with each other at page-turn boundaries about the
current time/key signature. Rather than build a combine script on top
of unreliable, internally-inconsistent raw OMR output, this was handed
straight to a full independent re-transcription (codex exec, model
gpt-6.3-astra, run locally with `-s workspace-write`) -- reading the
scan images directly, not the OMR.

The result (`interpretations/bijou-waltz-quadrille/out/`) was rebuilt
byte-for-byte in a fresh virtualenv before being trusted, and its single
highest-value claim (the opening measure 1-8 carries NO key signature,
just 3/4 time) was independently confirmed against the real scan.

## What's solid, what's not

**Solid:** the overall 201-measure structure, page/system layout, and the
full time/key signature map (documented measure-by-measure in
`out/README.md`) were read directly off the scans, not inferred from
OMR. Duration/rhythm balance is clean: only 7 of 201 measures (3.5%) are
flagged by the automated duration checker, and every one of those 7 was
directly inspected and confirmed to be an intentional printed short
bar (a single eighth-note pickup into the next figure, or a
quarter-chord + rests closing a figure) -- not an error.

**Disclosed, not independently re-verified by this project beyond the
one spot-check above:**
- The exact number of times each figure/the Finale repeats in
  performance is NOT resolved by the print itself (typical for a
  quadrille medley, where a live bandleader/caller would decide). The
  shipped MIDI plays the whole piece ONCE, straight through in printed
  page order, measures 1-201 -- it does not attempt to expand the
  segno/D.S. jumps into a specific repeat count.
- A handful of crowded chords, close ledger-line passages, and one
  ambiguous unbarred cadence around measures 67-68 remain the external
  reviewer's own disclosed editorial judgment calls (see
  `provenance.json`'s `external_review_2027_01_01` block for the full,
  itemized list) -- genuinely hard passages on a 130-year-old engraving,
  honestly flagged rather than silently resolved.

## Files

- `bijou-waltz-quadrille-combined.musicxml` / `bijou-waltz-quadrille.mid` --
  the shipped transcription, adopted wholesale from the external
  review's output.
- `omr/*.mxl` -- Audiveris's raw per-page/movement exports, kept as an
  honest record of the OMR attempt that was bypassed (never used as an
  input to the final transcription).
- `out/` -- the external reviewer's complete delivered package (README,
  changes.csv, run.py, requirements.txt, verify.py, compare.py).
- `duration-check.json` -- automated duration-balance check output.

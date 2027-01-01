# Mazurka, Op. 58 ("Poland") — Franz Wald (1891)

No. 4 ("Mazurka. Poland.") of Wald's ten-piece teaching anthology *Dances
of the Nations* — a piano solo collection pairing each of ten dance forms
with its supposed country of origin (Waltz/German, Czárdás/Hungarian,
Polka/Bohemian, Mazurka/Polish, Gavotte/French, Moresca/Spanish,
Passamezzo-Saltarello/Italian, Jig/Irish, Contra Dance/English,
Reel/Scottish). Published by The John Church Co., Cincinnati, 1891
("Copyright, 1891, by The John Church Co.", printed directly on the music).

The scan itself (page 2) carries Wald's own prose note on the dance form:

> The Mazurka, also Masúr, Mazuek, a fanciful National dance of the Poles
> in the Province of Masovia, has become popular since 1840. [...] The
> distinguishing characteristic is the accent upon the second beat of each
> measure [...] The Mazurka has been ennobled, nay almost idealised in its
> music by Chopin.

## This transcription

Audiveris OMR logged blanket low-rhythm-confidence warnings ("No target
duration for measures, please check time signatures") on 8 of the piece's
9 scanned music pages — only the opening page came back clean. Per this
project's standing triage policy, no OMR-based combine was attempted;
the piece went straight to an independent manual re-transcription by
local Astra (codex exec), which read all 9 scans directly.

The piece opens with an unaccompanied, virtuosic bass-clef "Introduction.
Maestoso." flourish (the treble staff rests for the first four measures)
before the treble enters and the "Tempo di Mazurka" proper begins in 3/4.
It modulates through 2 sharps (B minor) → 5 sharps → 4 flats → back to
2 sharps, ending in D major with a fermata-capped final cadence. There
are no repeat barlines, numbered endings, or D.C./D.S./segno/Fine
markings anywhere in the piece — it is shipped as a single straight-through
178-measure, 43-system MIDI/MusicXML.

See `provenance.json` for the full verification record — including one
genuinely interesting finding: this pipeline run's own FIRST vision
spot-check of the opening key signature initially (and wrongly) looked
like 3 sharps, contradicting Astra's claim of 2; a tighter, cleaner crop
resolved it in Astra's favor. Worth remembering for future pieces: a
crop that also captures a tuplet-bracket numeral or an accidental
crowded near the clef can visually read as part of the key signature at
first glance.

## Known issues / disclosed uncertainty

- 26 of 178 measures carry Astra's own per-measure confidence/review
  notes (dense ledger-line passages, ambiguous rhythmic notation at a
  couple of spots) — see `external-review/astra-2027-01-01/measures.csv`
  and `README.md` for the exact list and reasoning.
- 3 of the 6 measures flagged by `zero_note_scan.py` (measures 55, 147,
  151) were not individually re-vision-checked by this pipeline run
  beyond Astra's own documented review; the other 3 (measures 1-4 as a
  block, 8, and 51) were individually confirmed against the real scan as
  genuine intentional rests, not dropouts.
- No second independent OMR/AI pass, and no `ocr/count.py` geometric
  bar-count cross-check, was run against this piece.

## Files

- `mazurka-op-58-combined.musicxml` / `mazurka-op-58.mid` — the shipped
  transcription (Astra's output, adopted unchanged after verification).
- `omr/*.mxl` + `omr/*.log` — the raw, unreliable Audiveris per-page
  output, kept for reproducibility/record even though it was not used.
- `external-review/astra-2027-01-01/` — Astra's full rebuildable kit
  (`run.py`, `score.txt`, `measures.csv`, `README.md`, `validation.txt`,
  `key-signature-check.pdf`, `SHA256SUMS`).
- `duration-check.json` — the player's measure-highlight data (5/178
  flagged, all disclosed/explained above).
- `cover-thumb.jpg` — small derived cover thumbnail for the homepage card.

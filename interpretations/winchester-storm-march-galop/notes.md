# The Winchester Storm March Galop (1875)

**Composer:** Chas. D. Pape
**Publisher:** Oliver Ditson & Co., Boston (plate 28718)
**Dedication:** "To the Ladies of Winchester, Va."

A localized, occasion-specific galop from post-Civil-War Winchester,
Virginia, opening with a notated "Bugle" introduction (a bugle-call motif
played on piano) before launching into a standard two-step galop in
Eb major. Apparently unperformed and undiscussed since its 1875
publication -- no recordings, modern editions, or web discussion were
found.

## Automated OMR was rejected for this piece

Audiveris 5.7.0 was run on all three music pages and logged blanket
rhythm/time-signature-confidence failures ("No target duration for
measures") on *every single system of every page* -- 42 raw measures,
zero of them confidently read. This project's own standing rule treats
that pattern as a signal the OMR read itself is unreliable for the whole
piece, not a backlog of individually patchable measures, so this piece
skipped straight to an independent manual re-transcription (see
`provenance.json`'s `omr` and `human_review` blocks for the full detail)
rather than being shipped as a patched Audiveris export.

## What's here

- `winchester-storm-march-galop-combined.musicxml` / `winchester-storm-march-galop.mid` /
  `winchester-storm-march-galop-written.mid` -- the shipped transcription, hand-entered
  by an independent AI reviewer ("Astra") reading the scans directly, not
  derived from OMR at all.
- `omr/` -- Audiveris's rejected raw output and logs, kept as the record
  of why this piece was escalated.
- `external-review/` -- Astra's full review package (README, rebuildable
  kit), independently rebuilt in a fresh venv and sha256-verified by this
  project before merging.
- `duration-check.json` -- 2 of 122 measures flagged by the automated
  duration-balance check, both explained as intentional short bars
  (an opening pickup/anacrusis and a fermata-shortened measure) in
  Astra's own notes.

## Known open questions

- The piece has real internal repeats with no printed forward-repeat
  dots; the reviewer made an explicit, documented editorial call on
  where each repeat starts.
- Measure 121's bass clef is an editorial restoration -- the scan shows
  an unresolved treble-clef marking just before it with no visible
  change back. See `provenance.json` for the full list of flagged
  uncertainties.

A corrected note: the original research entry for this piece
(`docs/research/candidate-pieces.md`, row 19) listed "Pages: 6" from
stale archive.org metadata; the real item only has 4 scanned page images
(cover + 3 music pages). Fixed as part of this transcription.

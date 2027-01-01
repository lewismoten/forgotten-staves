# Source scans: not stored in this repo

Original page scans (e.g. `interpretations/<piece>/scans/*.jpg`) are
**not committed to git** — a single piece's scans run 5-10MB+ (individual
pages are commonly 1.5-2MB each), and this repo is meant to grow to many
pieces. `interpretations/*/scans/` is gitignored.

Instead, each piece's `provenance.json` records the exact archive.org
identifier and direct per-page download URLs (e.g.
`https://archive.org/download/<identifier>/<page>.jpg`), so anyone can
re-fetch the original scans to re-run or re-review the OMR.

If you're actively working on a piece, keep a local working copy of its
scans at `interpretations/<piece>/scans/` (matches the path scripts/docs
already reference) — it just won't be tracked by git.

## Decorative flourishes found on scans

Old sheet music covers sometimes carry genuine engraved ornamental art
(title lettering, calligraphic flourishes, borders) separate from the
music itself — public domain along with the rest of the piece. When one
is worth keeping as a reusable decorative asset (matching Barrelwright's
Organ-Print-Room toolkit pattern), crop it from the full-res scan *before*
deleting the local scan copy, and stage it under `assets-staging/<piece>/`
with a short note of which scan/region it came from. These staged crops
are small enough to commit (unlike the full scans) but are raw raster
crops, not yet cleaned up or vectorized — that's a separate, deliberate
pass (e.g. tracing to SVG), not automatic.

First example: `assets-staging/argus-galop-flourishes/` — cropped from
`interpretations/argus-galop/scans/001.jpg` (the cover page):
`title-argus-galop.png` (the ornate "Argus Galop" display lettering),
`composed-by-banner.png` (the swirling calligraphic "Composed by" banner),
`dedication-oval.png` (the "To E.J. Case Esq." dedication flourish).

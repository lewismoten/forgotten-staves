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

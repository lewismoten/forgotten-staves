# Magic Polka (1852) — Henry G. Thunder

Forgotten Staves' 15th transcribed piece. A piano-solo polka, published in
Baltimore by Henry McCaffrey and dedicated "to Miss Cecelia Cunningham" in
ornate period calligraphy — a good example of the era's personal-dedication
convention. Despite the composer (Henry G. Thunder) having a sliver of
modern catalog presence via a companion fire-themed piece, this specific
polka has no existing recording, discussion, or modern edition anywhere.

- **Source:** Library of Congress "Music for the Nation" collection,
  mirrored to archive.org
  (`loc-american-sheet-mus-2023805450-magic-polka`). Entered for copyright
  26 April 1852.
- **Form:** Introduction (5 measures) — Polka (24 measures, two repeated
  strains) — Trio, printed with **no key signature** despite the
  surrounding sections being in G major (24 measures, two repeated
  strains) — Coda al Fine (34 measures, back in G major, written out once,
  ending at the printed "FINE").

## Why the Trio and Coda needed a second opinion

Audiveris's raw OMR read the Introduction and Polka cleanly, but for
roughly half the systems in the Trio and Coda, it made a specific and
unusual mistake: it read **one printed measure's two staves (treble +
bass) as two separate, consecutive measures** in a single part object,
leaving that part's sibling completely empty for the same stretch. This
isn't the usual "rhythm confidence" failure — each malformed measure it
produced still added up correctly on its own — so this project's
duration-balance checkers alone wouldn't have caught it. It's a real
structural misread: Audiveris's own raw measure counts (34 for the Trio,
4+39=43 for the Coda) didn't match the real printed bar counts (24 and 34).

Per this project's escalation practice, the Trio and Coda were
re-transcribed from scratch by reading the real scans directly — this
time by the project's local independent-review tool ("Astra," the `codex
exec` CLI running on this same machine, not an external service). Before
merging its output: its rebuild kit was run in a completely separate,
fresh venv and its output hashed byte-for-byte against what it delivered
(matched), and its single highest-value, most checkable claim — that the
Trio carries **no printed key signature at all**, unlike the G major
Polka right before it — was confirmed directly against the scan image.

## Listening notes

The combined score is Introduction → Polka (G major) → Trio (unsigned /
C major) → Coda al Fine (back to G major). The Polka and Trio each have
genuine printed repeat signs (both strains played twice); the Coda is
written out once and ends at "FINE," so the straight-through MIDI doesn't
need a "da capo" — the printed form already is the complete performance.

One measure (the Trio's opening grace-note figure) is flagged by this
project's own duration check and by Astra's own notes as its single least
certain reading. The Introduction's very first measure sums short of a
full 2/4 bar — plausibly an intentional pickup, but this wasn't confirmed
against the scan at higher resolution in this pass; flagged honestly in
`provenance.json` for a future look.

## Files

- `magic-polka-combined.musicxml` — the shipped, full transcription.
- `transcription.mid` — straight through, each repeated strain once.
- `transcription-repeats-expanded.mid` — repeats physically expanded.
- `omr/` — the original Audiveris per-page exports. `002.mvt1.mxl` and
  `002.mvt2.mxl` (Introduction, Polka) are what ships. `003.mvt1.mxl`,
  `003.mvt2.mxl`, and `004.mxl` (raw Trio/Coda) are kept for transparency
  but were DISCARDED — see `provenance.json`'s `omr`/`escalation` sections.
- `astra-review/` — the independent re-transcription's handoff package
  (`README.md`) and delivered kit (`out/run.py`, `out/Trio.musicxml`,
  `out/Coda.musicxml`, `out/concordance.csv`, `out/FINDINGS.md`).
- `ocr/combine-musicxml-magic-polka.py` (repo root `ocr/`) — the script
  that merges all 4 sections into the shipped file.

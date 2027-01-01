# Key West March (1883) — Sep. Winner

Forgotten Staves' piece from the `loc-american-sheet-mus-2023850520-key-west-march-and-madge-s-polka`
archive.org scan — a short 1883 piano march by Sep. Winner (best known,
under a pseudonym, as the author of "Listen to the Mocking Bird").

**This scan bundles two separate, independent pieces on one 4-page item:**
"Key West March" and "Madge's Polka". They share nothing musically (different
keys, different meters, different thematic material) beyond being printed
back-to-back by the same publisher in the same year — see
`provenance.json`'s `bundling_note` for the full reasoning, but in short:
**this project ships them as two separate catalog entries**
(`key-west-march` and `madges-polka`), because each is a complete,
independently titled, independently copyrighted musical work in its own
right. Look for "Madge's Polka" as its own catalog entry.

- **Source:** Library of Congress "Music for the Nation" collection,
  mirrored to archive.org. Published 1883 by Sep. Winner & Son,
  Philadelphia.
- **Form:** Marziale, common time (4/4), C major — A, A (repeat), B,
  B (repeat), Fine, then a Trio, ending D.C. (Da Capo back to the
  opening).
- **Instrumentation:** The printed edition is piano, with a separate
  optional violin/flute part "for Small Orchestra" accompaniment
  (page 003 of the scan). Only the self-contained piano part is
  transcribed here, matching this project's established piano-solo
  scope; the violin/flute accompaniment part is not transcribed.

## Why this needed a second opinion

Audiveris's first OMR pass logged BLANKET "No target duration for
measures" warnings across every single system of this page's music (all
3 systems), plus numerous rhythm-reconstruction conflicts. Per this
project's triage rule, a blanket failure across every system — not a
handful of isolated measures — means the underlying OMR read itself is
unreliable, so it was escalated immediately to a full independent manual
re-transcription (the project's local "Astra" review, `codex exec` /
gpt-6.3-astra) rather than patched measure-by-measure.

That re-transcription was independently verified before shipping, not
trusted on its own report: rebuilt from its own kit in a fresh venv
(sha256-identical output confirmed), and its highest-value claim —
that measure 1 is a pickup rest, not the note Audiveris's discarded
export had hallucinated there — was confirmed directly against the real
scan image. This project's own `check_measure_durations.py`,
`timing_check.py`, `score_check.py`, and `zero_note_scan.py` all ran
against the delivered file: 6 of 35 measures are flagged by the
duration-balance check, and every one of them is a short measure
intentionally paired with a pickup at a section boundary (the opening
pickup, the Fine-close/Trio-pickup pair, and the final D.C. close) —
documented, not hidden.

## Known open questions

- The printed score doesn't specify whether the internal A/B repeats
  should be taken again after the D.C. return — the shipped file takes
  one pass through on the return, a reasonable editorial choice, not a
  printed certainty.
- Full measure-by-measure, note-by-note hand verification beyond
  measure 1 and the structural checks above was not performed in this
  pass (see `provenance.json`).

## Files

- `key-west-march-combined.musicxml` — the shipped transcription (Astra's
  delivered file, independently rebuilt and verified).
- `key-west-march.mid` — straight-through performance, ~2:17.
- `omr/` — the original, discarded Audiveris export, kept for transparency.
- `external-review/` — Astra's own README, changes log, and rebuildable
  kit (`run.py` + `requirements.txt`).
- `scans/001-cover.jpg` — the shared "First Class Duets" collection cover
  (not specific to this piece); `scans/003-violin-part.jpg` — the
  un-transcribed violin/flute accompaniment part for both bundled pieces.

# Clicquot Galop — H. Herman, arr. H. Maylath (1874)

The first **piano four-hands** piece in this catalog — a documented
exception, not a mistake: see below.

## The piece

A showy 1874 galop by H. Herman, published here in H. Maylath's piano-duet
("Primo"/"Secondo") arrangement, one of five pieces bundled in "Popular
Compositions Arranged for Four Hands by Henry Maylath" (New York: S. T.
Gordon & Son, plate 5903). 2/4 time throughout (Introduzione marked
Presto), with a through-written Galop in three repeated strains and a
final "Da Capo e poi al Coda" direction leading to a short Coda.

**This is a duet, not a solo.** `docs/research/candidate-pieces.md` row #4
flags this specific scan as a caution case: a public-domain melody
bundled inside a *duet* arrangement, not the piano-solo instrumentation
this project otherwise ships. It was transcribed anyway, on purpose, as
a genuinely obscure complete piece and a useful first test of this
pipeline against a non-solo four-hands layout — see `provenance.json`'s
`instrumentation` field for the explicit disclosure every reader of
`catalog.json` also sees.

## Page layout (the part that's easy to get wrong)

This print does **not** show Primo and Secondo together on one page.
Instead it's the standard "open book, players face each other" four-hands
layout: Secondo (bass-register part) is printed on each **even** page
(2, 4, 6) and Primo (treble-register, 8va-marked) on the facing **odd**
page (3, 5, 7) of the same musical opening — the two facing pages sound
*simultaneously*, not one after the other. Page 8 is an unrelated ad page
bound into the same pamphlet and was excluded.

## Why this piece needed a full re-transcription, not a patch

Audiveris logged blanket "No target duration for measures" rhythm
warnings across **every system** of 4 of the 6 music pages (004, 005,
006, 007), plus multiple explicit "Time inconsistency" conflicts and
part-fragmentation artifacts on the other two. Per this project's own
pipeline guide, that blanket pattern (not a handful of isolated flagged
measures) is the signal to escalate to an independent manual
re-transcription rather than hand-patch the OMR output measure by
measure. Astra (the local `codex exec` CLI, run with `-s workspace-write`
so it could write real files directly rather than returning an
unreachable chatgpt.com link) produced a from-scratch reading of all 6
music pages, delivered as a reproducible kit
(`external-review/notes.txt` + `run.py` + `requirements.txt`).

## What was independently verified before merging

- **Reproducibility**: re-ran the kit from a fresh throwaway venv in an
  isolated directory — the regenerated `clicquot-galop.mid` and
  `clicquot-galop-combined.musicxml` were byte-identical (sha256) to what
  was delivered.
- **The single highest-value scan spot-check**: `ocr/zero_note_scan.py`
  flagged Secondo's left hand as silent in measure 97 (inside the Coda)
  — the classic OMR-dropout signature. Opened the real scan
  (`scans/006.jpg`) directly and confirmed the printed Coda's second
  measure genuinely carries an explicit half-rest in the bass staff while
  Primo is active above it — a real printed rest, not a dropped note.
- The opening measure's duration-balance flag (measure 0, all 4 parts)
  was also checked directly against the scan: the Introduzione's very
  first measure is a 3-note tied triplet figure crossing into measure 1,
  visually confirmed on `scans/003.jpg`.

Full note-by-note verification of every one of the 107 measures across
all 4 simultaneous parts was **not** performed — see `provenance.json`
for the complete, honest accounting of what was and wasn't checked.

## What's not done

The piece's internal repeats and its final "Da Capo e poi al Coda"
direction are **not expanded** in `clicquot-galop.mid` — it plays through
once, start to finish, in printed order. This is the same documented
choice made for every other piece in this catalog that carries an
unexpanded repeat/D.C. marking.

## Files in this folder

- `clicquot-galop.mid` — the playable MIDI: 4 tracks (Secondo RH, Secondo
  LH, Primo RH, Primo LH).
- `clicquot-galop-combined.musicxml` — the combined 4-part score used for
  both the MIDI and the player's on-screen notation.
- `provenance.json` — full sourcing, PD basis, OMR log, and verification
  detail.
- `duration-check.json` — the automated measure-duration-balance check's
  output (1 of 107 measures flagged, explained above).
- `omr/` — the raw, per-page Audiveris exports (kept for reference; not
  trusted for rhythm/measure boundaries, see `provenance.json`).
- `external-review/` — Astra's delivered re-transcription kit
  (`notes.txt`, `run.py`, `requirements.txt`) for anyone who wants to
  rebuild or audit this piece's transcription from scratch.

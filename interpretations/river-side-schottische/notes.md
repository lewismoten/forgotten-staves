# River-side Schottische (1870) — Phebe A. Little

Forgotten Staves' 8th transcribed piece. A piano-solo schottische, credited
on the cover to "Phebe A. Little, Author of Flour City March" — an uncommon
female-composer credit for the genre and era, and (as far as this project's
research could find) a totally unrecorded piece by a totally unrecorded
composer beyond this one cross-reference.

- **Source:** Library of Congress "Music for the Nation" collection, mirrored
  to archive.org (`loc-american-sheet-mus-2023812784-river-side-schottische`).
  Published in Rochester, NY, by Joseph P. Shaw, entered for copyright in 1870.
- **Form:** five 8- or 16-measure strains, most of them printed with a
  repeat sign (A, A' "Scherzando", B "Leggiero", B', C "Animato" — each
  played twice), closing with a written-out 8-measure "Poco piano" coda
  played once, straight through.

## Why this one needed a second opinion

A first OMR pass (Audiveris) badly mis-read the piece's rhythm on 2 of its
3 music pages — 73% of measures failed this project's own duration-balance
check. The root cause turned out to be structural, not a string of small
misreads: Audiveris had missed several real printed REPEAT BARLINES
entirely and effectively tried to read the whole piece as one long,
unrepeated stretch, which threw off its rhythm reconstruction for
everything downstream.

Per this project's established escalation practice, the Audiveris combine
was discarded (kept in the repo for transparency, but not shipped) and the
piece was re-transcribed from scratch by reading the real scans directly —
this time by the project's local independent-review tool ("Astra," which
is the `codex exec` CLI running on this same machine, not an external
service). That pass found the real repeat structure, and two of its most
consequential claims (the printed repeat barlines themselves) were
independently confirmed by zooming into the actual scan image before being
trusted. The result: 0 of 56 measures now fail the duration-balance check,
versus 49 of 67 before.

One real, unresolved disagreement remains: a direct look at the scan shows
what appears to be a single-flat key signature at the start of the
"Leggiero" section (around measure 25), but the re-transcription's actual
note content there is written consistently as if the key were two flats.
Rather than guess and silently rewrite two dozen individual note pitches,
this is shipped as-is (internally consistent, matching what was actually
transcribed) and flagged honestly in `provenance.json` as the single
biggest open question on this piece — a good place for a future pass (or a
second printed copy of the scan, if one turns up) to look first.

## Listening notes

The "2d time 8va." markings printed above several strains (`Scherzando.
2d time 8va.` at m.9, `Leggiero. 2d time 8va. pp` at m.25) are a period
convention: the right hand jumps up an octave (and often softer) the
*second* time through a repeated strain. That's encoded in the
repeat-expanded MIDI (`river-side-schottische-repeats-expanded.mid`) but not in the
straight-through one (`river-side-schottische.mid`), since the straight-through file
by definition only plays each strain once.

## Files

- `river-side-schottische-combined.musicxml` — the shipped, full transcription.
- `river-side-schottische.mid` — straight through, each strain once.
- `river-side-schottische-repeats-expanded.mid` — repeats physically expanded (104
  measures), including the octave-up second passes.
- `omr/` — the original, discarded Audiveris per-page exports, kept for
  transparency (see `provenance.json`'s `omr`/`escalation` sections).
- `external-review/` — the independent re-transcription's own README and
  changes log (every measure where its reading differs from a naive
  note-for-note read, with the scan evidence and reasoning), plus
  before/after diagnostic output.

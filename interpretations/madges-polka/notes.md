# Madge's Polka (1883) — Sep. Winner

Forgotten Staves' piece from the `loc-american-sheet-mus-2023850520-key-west-march-and-madge-s-polka`
archive.org scan — a short 1883 piano polka by Sep. Winner (best known,
under a pseudonym, as the author of "Listen to the Mocking Bird").

**This scan bundles two separate, independent pieces on one 4-page item:**
"Key West March" and "Madge's Polka". They share nothing musically (different
keys, different meters, different thematic material) beyond being printed
back-to-back by the same publisher in the same year — see
`provenance.json`'s `bundling_note` for the full reasoning, but in short:
**this project ships them as two separate catalog entries**
(`key-west-march` and `madges-polka`), because each is a complete,
independently titled, independently copyrighted musical work in its own
right. Look for "Key West March" as its own catalog entry.

- **Source:** Library of Congress "Music for the Nation" collection,
  mirrored to archive.org. Published 1883 by Sep. Winner & Son,
  Philadelphia.
- **Form:** Moderato, 2/4, G major — A, A (repeat), B, B (repeat), Fine,
  then a Trio, ending D.C. (Da Capo back to the opening).
- **Instrumentation:** The printed edition is piano, with a separate
  optional violin/flute part "for Small Orchestra" accompaniment
  (page 003 of the scan, shared with Key West March). Only the
  self-contained piano part is transcribed here, matching this project's
  established piano-solo scope; the violin/flute accompaniment part is
  not transcribed.

## Why this needed a second opinion

Unlike its sibling piece, Audiveris did NOT log blanket rhythm-confidence
warnings on this page — but this project's own `check_measure_durations.py`
independently flagged 26 of 40 measures (65%) as not balancing against the
printed 2/4 time signature, a dense syncopated polka rhythm Audiveris's
engine was clearly struggling with throughout. Per this project's triage
rule (roughly a quarter or more of measures flagged = re-transcribe, don't
patch), this was escalated to a full independent manual re-transcription
(the project's local "Astra" review, `codex exec` / gpt-6.3-astra) rather
than patched measure-by-measure.

That re-transcription was independently verified before shipping: rebuilt
from its own kit in a fresh venv (sha256-identical output confirmed), and
its measure-1 content was cross-checked directly against the real scan
image and independently parsed from the delivered MusicXML with
`music21` — both show the scan's printed oom-pah G-major-chord opening.
This project's own `check_measure_durations.py`, `score_check.py`, and
`zero_note_scan.py` all ran clean against the delivered file: 0 of 40
measures flagged (down from 26/40, 65%, in the discarded OMR read), no
dropouts.

## Known open questions

- The "D.C. al Fine" return is an editorial interpretation of the scan's
  standard period shorthand ("Fine" at the first close, "D.C." at the
  Trio's end) — not a literal printed phrase.
- The 108 BPM playback tempo is an editorial choice (the scan's
  "Moderato" marking carries no metronome number).
- Full measure-by-measure, note-by-note hand verification beyond
  measure 1 and the structural checks above was not performed in this
  pass (see `provenance.json`).

## Files

- `madges-polka-combined.musicxml` — the shipped transcription (Astra's
  delivered file, independently rebuilt and verified).
- `transcription.mid` — straight-through performance, ~1:29.
- `omr/` — the original, discarded Audiveris export, kept for transparency.
- `external-review/` — Astra's own README, changes log, and rebuildable
  kit (`run.py` + `requirements.txt`).
- `scans/004.jpg` — the piano part used as this piece's cover thumbnail
  source (no dedicated illustrated cover exists for this piece alone).

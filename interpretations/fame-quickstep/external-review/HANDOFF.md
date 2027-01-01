# Fame Quickstep — transcription review request

E. Mack, 1880. The 5th of "Piano at Home: A New Sett of Easy Brilliant
Pieces for the Pianoforte," published by White, Smith & Co., Boston. First
strain (G major), Trio (D major), D.C. al Fine. 3 music pages.

This piece has NOT yet been through a review like Argus/Climax/Circus/Devil's
Blast Galop (all four already fixed this way). It's the better-shaped of the
two pieces in this batch -- the duration check only flags 12 of 64 measures
(19%), not in the 50-80%+ range that triggered escalation on the other four.

## What we found ourselves, and where we're stuck

We now have our own tools for two classes of defect, thanks to your prior
reviews (ocr/score_check.py, ocr/timing_check.py, and -- new since Devil's
Blast Galop -- ocr/count.py, the image-based bar-counting tool you
contributed). We ran all three before deciding whether to escalate this one:

1. **Structural bar-count check (count.py): CLEAN.** We ran it against all 3
   scan pages and the raw Audiveris OMR exports -- every system's scan-
   detected bar count exactly matches what Audiveris's own XML declared
   (page 002: [4,4,4,4]=16, page 003: [5,5,5,5,5]=25, page 004:
   [4,4,5,5,5]=23, matching the known 64 measures). So we're confident this
   is NOT a missing/fused-measure problem like Devil's Blast Galop or Circus
   Galop turned out to be.

2. **Duration balance (check_measure_durations.py): 12 of 64 measures
   flagged**, split across treble (10) and bass (6), all small drift amounts
   (+/-0.17 to +2.0 quarter-notes) -- see diagnostics/duration-check-rich.json
   for the exact list. Nothing catastrophic like Devil's Blast Galop's 54/67.

3. **Richer diagnostic (score_check.py): this is where we're genuinely
   stuck and would like to learn your method, not just get a fixed file.**
   It reports **38 "key_check" warnings** -- far more than any piece we've
   sent you before (Climax Galop had exactly 1 real key-signature bug; this
   reports 38 individual note-level flags). We don't have a reliable way to
   tell from this report alone which of the 38 are genuine missing-
   accidental errors (like Climax Galop's real bug) versus benign chromatic
   passing tones the checker just isn't smart enough to recognize as
   intentional. Climax Galop's fix came from you actually looking at the
   scan and noticing the printed key signature itself was different from
   what our OMR pipeline assumed -- a whole-piece problem, not 38 separate
   ones. We genuinely don't know whether this piece has that same kind of
   single root cause (e.g. a wrong key signature assumption somewhere) that
   would resolve most of these 38 flags at once, or whether it really is 38
   separate small issues. **If you have a rule of thumb for telling those
   two cases apart quickly just from a report like this -- before opening
   the scan at all -- we'd like to learn it.** Also 11 duration_disagreement
   rows, 6 tie_gap, 4 early_voice, 2 unmatched_stop/start pairs, 2
   duplicate_chord_pitch.

## What to send back

Same shape as before: a rebuildable kit (run.py + requirements.txt +
README), new MusicXML + MIDI, and your own notes. If the 38 key_check flags
really do trace back to one or two root causes the way Climax Galop's did,
we'd appreciate you spelling that reasoning out in the README specifically
(not just the fix) -- that's the part we're trying to get better at doing
ourselves.

## Files in this package

- `scans/001.jpg`-`004.jpg` -- all 4 scanned pages (001 cover, 002-004
  music). Source:
  https://archive.org/details/loc-american-sheet-mus-2023838224-fame-quickstep
- `current/fame-quickstep-combined.musicxml`, `current/transcription.mid` --
  current shipped transcription.
- `current/provenance.json`, `current/duration-check.json`, `current/omr/` --
  full documentation and Audiveris's own raw per-page exports.
- `diagnostics/report.json`, `issues.csv`, `rows.csv` -- the score_check.py
  output described above.
- `diagnostics/duration-check-rich.json` -- check_measure_durations.py's
  exact flagged-measure list with per-measure drift amounts.
- `diagnostics/systems.csv` -- count.py's geometric bar-count cross-check
  (confirms no structural mismatch, described above).

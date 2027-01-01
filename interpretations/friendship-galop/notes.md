# Friendship Galop

**R. L. Apgar · 1877 · Piano solo**

Published in New York for sale by Wm. A. Pond & Co. (plate 0356), with a
dedication "To Miss Louisa Ogden, Elizabeth, N.J." This has 0 recorded
all-time views on archive.org and no evidence of any modern recording or
re-engraving -- a different, much older 1852 "Friendship Galop" by a
different composer also exists in the same LOC collection, kept distinct
from this one.

## What's here

A Galop in 2/4, marked "Allegro," in two sections:

- **Introduction** (mm. 1-12, E-flat major) opens the piece.
- **Galop** (from the pickup at m.13, marked with a segno-like sign) runs
  through a first strain, a key change to A-flat major around m.31, a
  written-out return to E-flat material, and a "2nd Time 8va" passage
  from m.97, closing with a "D.C." marking back at the Galop's own pickup.

## How this one was made

Audiveris's OMR pass was unreliable on this piece: it split one page
(the Introduction/Galop page) into two disconnected "movements" instead
of one continuous sheet, and logged blanket "No target duration for
measures" warnings on every system of both remaining pages. Rather than
patch that output measure by measure, it was escalated immediately to an
independent AI review (Astra, via the local `codex exec` CLI) for a full
from-scratch manual transcription read directly off the scans. That
transcription was then independently verified here: rebuilt byte-for-byte
from its own supplied kit, spot-checked against the real scan (confirming
the opening 3-flat key signature and the D.C. marking's structural
target), and run through every automated structural check this project
has (`check_measure_durations.py`, `timing_check.py`, `zero_note_scan.py`,
`score_check.py`) -- the small number of flagged measures all turned out
to be intentional printed short bars at section boundaries, already
explained in the reviewer's own notes. Full detail is in `provenance.json`.

**This is an automated/AI-assisted transcription and is known to have
errors.** It's a good first listen and a head start toward a real,
hand-verified edition -- not a substitute for one. See `provenance.json`
for the complete, honest accounting of what was checked, what wasn't, and
exactly where to look first if something sounds wrong.

## Playback note

This transcription's MIDI plays all three repeat-with-ending passages
printed in the score in full, but stops after the final "D.C." marking
rather than looping back through the Galop a second time -- the exact
scope of that final jump (back to the Galop's own pickup at m.13, not to
the very start of the Introduction) is an editorial interpretation,
corroborated against the scan but not settled beyond doubt. A listener
following the literal printed page would hear the Galop section twice in
total, which this transcription does not reproduce.

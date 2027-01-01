# Belles of the Kitchen Galop (Brilliant)

**J. S. Knight · 1876 · Piano solo**

Published in New York by C. H. Ditson & Co. (plate 29259), dedicated "To
the Vokes Family" -- a nod to the Vokes Family of comic performers whose
1873 transatlantic hit play *Belles of the Kitchen* spawned a small wave
of same-titled dance pieces (galops, polkas, schottisches) by different
composers across the 1870s. This one has 0 recorded all-time views on
archive.org and no evidence of any modern recording or re-engraving --
genuinely rediscovered for this project.

## What's here

A Galop Brilliant in 2/4, marked "Allegro vivace," in three sections:

- **Galop** (mm. 1-56, G major) opens directly into the main strain,
  builds to a "ff grandioso" climax, and carries a forward repeat / asterisk
  "go to Coda" cue near m.35 and a backward repeat after m.36.
- **Trio** (mm. 57-114, C major) is a lighter, syncopated contrast with a
  scherzando close and its own 1st/2nd ending.
- **Coda** (mm. 115-121) is reached via the matching asterisk, marked
  "ff con fuoco" with a closing accelerando and a final fermata.

## How this one was made

Audiveris's OMR pass failed completely on this piece -- blanket
"No target duration for measures" warnings on every single system of
all 4 music pages, the worst and most uniform failure this project has
logged. Rather than trying to patch that output measure by measure, it
was escalated immediately to an independent AI review (Astra, via the
local `codex exec` CLI) for a full from-scratch manual transcription
read directly off the scans. That transcription was then independently
verified here: rebuilt byte-for-byte from its own supplied kit, spot-checked
against the real scan image (confirming the Coda section genuinely prints
no key signature, which Astra's README explains and restores editorially),
and run through every automated structural check this project has
(`check_measure_durations.py`, `timing_check.py`, `zero_note_scan.py`,
`score_check.py`) -- all clean or fully explained. Full detail, including
one still-unresolved bar-count question on page 2, is in `provenance.json`.

**This is an automated/AI-assisted transcription and is known to have
errors.** It's a good first listen and a head start toward a real,
hand-verified edition -- not a substitute for one. See `provenance.json`
for the complete, honest accounting of what was checked, what wasn't, and
exactly where to look first if something sounds wrong.

## Playback note

This transcription plays a single straight-through pass in printed page
order (Galop once, Trio once with both its 1st and 2nd endings sounded
back to back, then the Coda) rather than expanding the printed repeat/
D.C./go-to-Coda convention, because no explicit "D.C." text was found
resolving exactly how the Trio connects back to a second Galop pass. A
listener comparing this to the physical sheet music will hear less
repetition than the page implies.

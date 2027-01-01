# Astra review request: El Dorado Polka (John H. Hewitt, 1852)

Forgotten Staves project. Audiveris OMR on this 3-page piano solo produced
unreliable results on 2 of its 3 music pages:

- Page 002 (system/measures 1-24): Audiveris read OK, no blanket warnings.
- Page 003 (measures ~1-31 of its own local numbering): Audiveris logged
  "No target duration for measures" WARN on every single system (6 of 6),
  plus several "Time inconsistency" warnings. Worse: Audiveris's own raw
  per-page export collapsed the two piano staves into 4 confusingly
  overlapping parts (P1-Staff1/P1-Staff2 active only for local measures
  17-21, two separate "Voice" parts active for local measures 1-16 and
  22-31) with ONE of those "Voice" parts alternating between carrying
  treble-register content (local measures 22-26) and bass-register content
  (local measures 27-31) -- i.e. Audiveris appears to have misdetected the
  staff-system boundary partway down this page and merged both hands into
  a single exported stream for part of it.
- Page 004 (24 measures, 5 systems): Audiveris logged "No target duration
  for measures" WARN on every single system (5 of 5).

This matches this project's own documented triage signal ("blanket
low-rhythm-confidence/duration failures across most systems = escalate,
don't patch measure by measure").

## What's attached

- scans/002.jpg, scans/003.jpg, scans/004.jpg -- the real page scans
  (page 001 is a cover/title page with no music, not attached).
- omr/002.musicxml, omr/003.musicxml, omr/004.musicxml -- Audiveris's own
  raw per-page exports, for reference only (known unreliable, see above).

## What's needed

A full independent, from-the-scan (NOT OMR) re-transcription of all three
music pages as ONE continuous piano solo (2 staves: treble + bass),
covering these three pages in page order, preserving:
- The real key signature per system (vision: page 002 prints 2 flats
  throughout; please confirm/correct this independently against page 003
  and 004 too -- Audiveris's own page 004 export disagreed, reading 3
  flats, which may or may not be a real modulation; state explicitly
  which you found).
- Time signature 2/4 (vision-confirmed on page 002's first system; not
  reprinted on every page in this period engraving).
- Any repeat barlines, 1st/2nd endings, D.C./Fine/Trio markings actually
  printed on the scans (my own vision pass found a thick final double bar
  at the end of page 003's system 3 -- likely a section boundary into a
  new "Dolce Legato" section starting page 003's system 4 -- and a plain
  final barline at the end of page 004 with no D.C./repeat marks found,
  but please verify/correct this independently).
- Tempo marking "Moderato" printed over the first system of page 002.

## Deliverable shape (same as prior reviews for this project)

A rebuildable kit: `run.py` + `requirements.txt` + `README.md` explaining
every editorial choice, producing a combined MusicXML + MIDI, written to
real local files in this same directory (this environment's workspace is
writable -- please write files directly here, not to an external/hosted
link). Please also state explicitly anything you were NOT confident about
(measure-by-measure, if possible) so it can be spot-checked and flagged
honestly rather than presented as note-perfect.

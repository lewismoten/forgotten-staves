# Astra review request: Friendship Galop (R. L. Apgar, 1877)

Forgotten Staves project. Piano solo, 3 music pages (the archive.org item's
page 001.jpg is a cover/title page with no music — dedication "To Miss
Louisa Ogden, Elizabeth, N.J.", "Copyright 1877 by R.L. Apgar", published
New York, for sale by Wm. A. Pond & Co.). The 3 music pages are the printed
pages numbered 3, 4, 5 at the top/bottom of each page (plate number 0356).

Audiveris OMR (after downscaling each page to ~19 megapixels to fit its
20-megapixel limit) produced UNRELIABLE results on this piece:

- Page 002.jpg (printed p.3): Audiveris split this single page into TWO
  separate "movements" at an internal section break (Introduction ends,
  Galop begins) — exported as 002.mvt1.mxl (12 measures) and 002.mvt2.mxl
  (18 measures) instead of one continuous sheet. This project's own
  pipeline guide flags this exact failure mode (splitting one page into
  multiple movements, which can duplicate/drop a system if concatenated
  naively) as something to root-cause, not patch around.
- Page 003.jpg (printed p.4): Audiveris logged "No target duration for
  measures" WARN on EVERY system (5 of 5: systems covering local measures
  1-9, 10-18, 19-26, 27-35, 36-44), plus several "Time inconsistency"
  warnings (e.g. measures local #17, #19, #23, #27, #29).
- Page 004.jpg (printed p.5): same blanket failure — "No target duration
  for measures" WARN on every one of 5 systems (local measures 1-9,
  10-17, 18-26, 27-34, 35-43).

This matches this project's own documented triage signal ("blanket
low-rhythm-confidence/duration failures across every page = escalate,
don't patch measure by measure").

## What's attached

- scans/002.jpg, scans/003.jpg, scans/004.jpg — the real page scans
  (page 001.jpg, the cover, is not attached — no music on it).
- omr/002.mvt1.musicxml, omr/002.mvt2.musicxml, omr/003.musicxml,
  omr/004.musicxml — Audiveris's own raw per-page exports, for reference
  only (known unreliable per above).

## What's needed

A full independent, from-the-scan (NOT OMR) re-transcription of all three
music pages as ONE continuous piano solo (2 staves: treble + bass),
covering page 002 -> 003 -> 004 in order, preserving:

- The real key signature (vision pass found 3 flats, i.e. Eb major, on
  page 002's opening system — please confirm/correct independently on
  every system across all 3 pages; key changes in galops of this era are
  common, don't assume it's constant without checking).
- Time signature 2/4 (vision-confirmed on page 002's first system,
  marked "Allegro.").
- The printed structure: "INTRODUCTION" (labelled, page 002 top) leading
  into "GALOP." (labelled, page 002 partway down). Repeat barlines with
  1st/2nd endings appear at the bottom of page 002 AND at the bottom of
  page 003 (both show "1." / "2." bracket markings over the final two
  bars of their last system). Page 004 (printed p.5) ends with a final
  "1."/"2." bracket pair followed by "D.C." text with a segno-like/repeat
  dots mark — please read this final marking carefully and state exactly
  what it says and where in the piece it indicates returning to (Da Capo
  = return to the very beginning, i.e. the Introduction, unless the mark
  indicates otherwise — read it directly off the scan, don't assume).
- Dynamics/articulation markings you can read confidently (f, p, accents,
  "dolce", "8va" octave markings — page 004 has an "8va" marking with a
  dashed bracket, and page 005 has "2nd Time 8va" over one system).

## Deliverable shape (same as prior reviews for this project)

A rebuildable kit: `run.py` + `requirements.txt` + `README.md` explaining
every editorial choice, producing a combined MusicXML + MIDI, written to
real local files in this same directory (this environment's workspace is
writable — please write files directly here, not to an external/hosted
link). Please also state explicitly anything you were NOT confident about
(measure-by-measure, if possible) so it can be spot-checked and flagged
honestly rather than presented as note-perfect. Please also state plainly
whether your delivered MIDI plays the D.C. repeat back to the
Introduction (full "as the audience would hear it" performance) or plays
straight through once without expanding the D.C. — either is fine, just
state which explicitly.

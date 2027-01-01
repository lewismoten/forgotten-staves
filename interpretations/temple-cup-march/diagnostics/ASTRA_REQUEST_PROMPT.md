# Astra review request: Temple Cup March (M. Johnson, 1896)

Forgotten Staves project. Audiveris OMR on this 3-page piano solo produced
blanket, every-system "No target duration for measures" warnings on 2 of
its 3 music pages (page 0004: all 5 systems; page 0005: all 5 systems),
consistent with this project's own documented triage signal to escalate
rather than patch measure-by-measure. Only page 0003 came back clean.

## What's attached

- scans/0003.jpg, scans/0004.jpg, scans/0005.jpg -- the real page scans,
  in page order (page 0001 is a cover; page 0002 and 0006 are BLANK pages,
  not part of this piece -- do not transcribe them).
- omr/0003.mxl, omr/0004.mxl, omr/0005.mxl -- Audiveris's own raw per-page
  exports, for reference only (known unreliable on pages 0004/0005 per
  the above).

## What's needed

A full independent, from-the-scan (NOT OMR) re-transcription of all three
music pages as ONE continuous piano solo (2 staves: treble + bass),
covering these three pages in page order, preserving:

- Key signature: vision-confirmed 3 flats (E-flat major) printed on page
  0003's header; please confirm/correct independently whether this is
  constant across pages 0004/0005 too, or whether there's a real
  modulation (page 0004 in our own quick look appeared to still show 3
  flats at its own header -- please verify).
- Time signature: common time (C), vision-confirmed on page 0003's header.
- Tempo/expression markings if printed (we saw "ff" at the opening and
  scattered dynamic markings throughout; please capture them as you find
  them, not exhaustively required).
- Any repeat barlines, 1st/2nd endings, D.C./Fine/Segno markings actually
  printed on the scans -- our own vision pass saw 1st/2nd endings near the
  end of page 0003 and again near the end of page 0004/start of page 0005,
  and a final thick double bar at the very end of page 0005 with no
  further D.C./repeat beyond that -- please verify/correct this
  independently, since repeat structure is exactly the kind of thing
  Audiveris's blanket duration-warning failure mode tends to scramble.

## Deliverable shape (same as prior reviews for this project)

A rebuildable kit: `run.py` + `requirements.txt` + `README.md` explaining
every editorial choice, producing a combined MusicXML + MIDI, written to
real local files in this same directory (this environment's workspace is
writable -- please write files directly here, not to an external/hosted
link). Please also state explicitly anything you were NOT confident about
(measure-by-measure, if possible) so it can be spot-checked and flagged
honestly rather than presented as note-perfect.

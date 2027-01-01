# Astra review request: Over the Fence Is Out Waltz (Horace R. Basler, 1896)

Forgotten Staves project. Audiveris OMR on this 3-page piano solo produced
a real, substantial duration-balance backlog: this project's own
`ocr/check_measure_durations.py` flags 27 of 93 combined measures (29%,
all in the bass staff) as not summing to the declared 3/4 time signature,
plus 9 zero-note-measure flags in the treble staff and 5 in the bass
(`ocr/zero_note_scan.py`). Audiveris also hallucinated inconsistent,
non-printed mid-piece key-signature drift on every page (flats count
wandering between -1/-2/-3 page to page) that direct vision inspection
does not support -- the scan shows a CONSTANT 2-flat (B-flat major) key
signature on every system of all 3 pages, no courtesy changes anywhere.

This matches this project's own documented triage signal for when to
escalate rather than patch measure-by-measure.

## What's attached

- scans/0003.jpg, scans/0004.jpg, scans/0005.jpg -- the real page scans,
  in page order (page 0001 is a cover, page 0002 and 0006 are unrelated
  publisher ad pages for OTHER pieces -- "Dance of the Harvesters" and
  "Parlor Waltz" respectively -- NOT part of this piece, do not transcribe
  them).
- omr/0003.mxl, omr/0004.mxl, omr/0005.mxl -- Audiveris's own raw per-page
  exports, for reference only (known unreliable per the above).
- over-the-fence-is-out-waltz-combined.musicxml -- this project's own
  current best-effort combine of the raw OMR output (the one with the
  29% duration-imbalance backlog described above) -- for reference only,
  not to be trusted.

## What's needed

A full independent, from-the-scan (NOT OMR) re-transcription of all three
music pages as ONE continuous piano solo (2 staves: treble + bass),
covering these three pages in page order, preserving:

- Key signature: please confirm/correct independently per system whether
  it really is a constant 2 flats (B-flat major) throughout, or whether
  there's a real modulation we missed.
- Time signature 3/4 (a waltz), confirmed printed on page 0003's header;
  please confirm it is not restated/changed anywhere on pages 0004/0005.
- Tempo marking, if any is printed (none was seen in our own vision pass,
  but please check).
- Any repeat barlines, 1st/2nd endings, D.C./Fine/Segno markings actually
  printed on the scans -- our own vision pass saw 1st/2nd endings on page
  0003 (end of its 4th system) and a final thick double bar at the very
  end of page 0005 (no further D.C./repeat beyond that), but please
  verify/correct this independently.

## Deliverable shape (same as prior reviews for this project)

A rebuildable kit: `run.py` + `requirements.txt` + `README.md` explaining
every editorial choice, producing a combined MusicXML + MIDI, written to
real local files in this same directory (this environment's workspace is
writable -- please write files directly here, not to an external/hosted
link). Please also state explicitly anything you were NOT confident about
(measure-by-measure, if possible) so it can be spot-checked and flagged
honestly rather than presented as note-perfect.

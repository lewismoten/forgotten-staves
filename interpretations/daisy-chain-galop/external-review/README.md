# Daisy Chain Galop (1870, J. M. Lander) — Astra review request

## Source
- archive.org id: loc-american-sheet-mus-2023813876-daisy-chain-galop
- Published New York, Wm. A. Pond & Co., copyright 1870 (confirmed printed on p.3: "Entered according to Act of Congress in the year 1870 by Wm. A. Pond & Co.")
- 6 scanned pages total; 001.jpg is the cover (no music). Music pages: 002.jpg (p.3, start of Galop), 003.jpg (p.4, Galop continues), 004.jpg (p.5, Trio begins, with 1st/2nd endings), 005.jpg (p.6, Trio continues, ends "Galop D.C.").
- Piano solo, 2 staves throughout.
- Printed time signature is 2/4 throughout (confirmed by direct vision inspection of p.3 m.1 and the Trio's first measure on p.5). Printed key signature: 1 flat (B-flat major/G minor) for the Galop section (pp.3-4), 2 flats (E-flat major/C minor) for the Trio section (pp.5-6).
- Structure: Galop (pp.3-4) -> Trio with first/second endings (pp.5-6) -> "Galop D.C." at the very end (Da Capo back to the start of the Galop).

## The problem
Audiveris 5.7.0 batch OMR (`omr/00{2,3,4,5}.mxl`, attached) produced a
**blanket rhythm-confidence failure on literally every system of every
page** — this is the documented triage signal this project escalates on
(see its own pipeline-guide.md section 5). Specifically:
- `MeasureFixer` logged `WARN ... No target duration for measures local
  IDs [...], please check time signatures` for EVERY system on ALL 4
  pages (20 systems total, 114 measures).
- A direct `music21` parse of all 4 per-page exports confirms NO part on
  any page has a `TimeSignature` element at all — Audiveris never once
  recognized the printed 2/4 time signature anywhere in the piece, even
  though it correctly read the key signatures (1 flat Galop, 2 flats Trio).
- `ocr/count.py` (geometric bar-counting from the raw scan pixels) was
  run and agrees with Audiveris's own per-system measure counts on every
  page (32+32+25+25=114 measures, no discrepancy) — so this does NOT look
  like a missing/fused-measure structural defect, just a total failure to
  reconstruct rhythm/time signature. This project's own
  `check_measure_durations.py`/`timing_check.py` would report `unknown
  meter` for all 114 measures given no part has a declared time signature
  — i.e. the automated duration checks currently check NOTHING on this
  piece, which is itself the same "silently checking only half/none of
  the piece" blind spot this project has hit before (see Climax Galop).

## What's requested
A full independent manual re-transcription (visual reading against the
scans, validated programmatically, not OMR) of all 114 measures across
the 4 music pages, producing:
- A combined MusicXML for the whole piece (Galop, pp.3-4; Trio with
  1st/2nd endings, pp.5-6; a Da Capo text direction back to the start of
  the Galop — decide and document whether the derived MIDI expands the
  D.C. or plays once through linearly, either is fine per this project's
  own pipeline-guide.md section 4).
- `transcription.mid` derived from it.
- A rebuildable kit: `run.py` + `requirements.txt` + a README explaining
  every editorial choice and any passage you're not fully confident about
  (dense chordal/syncopated writing is expected and fine to flag, not a
  blocker).
- Explicitly flag the Trio's first/second-ending passage (measures with
  "1." / "2." printed above them on p.5) and confirm which measures you
  treated as first-ending-only vs. second-ending-only vs. common to both.

Printed 2/4 time signature throughout, 1 flat (Galop)/2 flats (Trio) key
signatures, and the Da Capo marking are all directly confirmed by vision
inspection of the real scans — not assumptions from the broken OMR output.

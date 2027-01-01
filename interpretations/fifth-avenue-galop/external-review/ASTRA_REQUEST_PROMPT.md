You are reviewing/transcribing a piece for the Forgotten Staves public-domain
sheet-music project. Piece: "Fifth Avenue Galop" (1873), composed "by Musicus"
(pseudonym), published New York, Wm. A. Pond & Co., piano solo.

You are working inside this exact directory:
  ~/dev/fs-worktrees/fifth-avenue-galop/interpretations/fifth-avenue-galop/

It already contains:
  scans/002.jpg .. scans/006.jpg   -- the 5 real printed music pages (page 1
                                       is a cover, not included; these 5 scans
                                       correspond to printed pages 3-7)
  omr/002.mxl .. omr/006.mxl       -- raw per-page Audiveris OMR exports
  omr/*.out.log                    -- Audiveris's own run logs

Audiveris's OMR read for this piece is UNRELIABLE across every single page:
  - It never once recognized the printed time signature. Every page's
    exported MusicXML has NO <time> element at all on either staff.
  - It logged "No target duration for measures ... please check time
    signatures" warnings on EVERY system of EVERY page (5/5 pages, 100%).
  - Its detected key signatures disagree wildly even within one staff of one
    page (e.g. page 003 detects -3, -2, -4 flats at different points within
    the same page; treble and bass staves of the same page disagree on where
    key changes happen).

Ground truth confirmed directly by visual inspection of the scans (you should
re-confirm this yourself against the scan images, don't just trust this
prompt):
  - The piece opens in Eb major (3 flats) at a clear Brillante tempo marking,
    time signature 2/4, printed identically in both treble and bass clefs on
    page 002 (printed page 3).
  - The piece DOES modulate through the middle pages (at minimum page 003/
    printed page 4 shows a real key-signature change partway through, with a
    "rit." and "a tempo" around it) -- do not flatten this to a single
    constant key for the whole piece; read each actual key change off the
    scan image directly, the way a human engraver would.
  - Final page (006, printed page 7) ends in a concluding cadence.

Task: produce a correct, single, continuous MusicXML transcription of the
whole piece (pages 002-006 in order, Eb major opening, faithfully following
every real key change and time signature you can confirm from the scan
images -- NOT from the Audiveris OMR output, which has already been shown
unreliable for both of those) plus a derived standard MIDI file. Specifically:

1. Read each scan image yourself, page by page, system by system. Work out
   the real measure-by-measure pitch/rhythm content primarily from the
   images, using the Audiveris .mxl exports only as a rough first draft/
   cross-reference, never as ground truth.
2. Produce `fifth-avenue-galop-combined.musicxml`: continuous measure
   numbering across all 5 pages, 2 staves (treble/bass) in one piano part,
   correct key signature at every point it actually changes on the scan,
   a single 2/4 time signature declared on measure 1 of BOTH staves (unless
   you find direct visual evidence the time signature itself changes
   somewhere -- state explicitly if so).
3. Produce `transcription.mid`: a straight-through performed rendering
   (no repeat expansion needed unless the scan has explicit repeat barlines
   -- if it does, handle it explicitly and say so).
4. Write `README.md` explaining every editorial choice, every key/time
   signature point and how you confirmed it against the scan, and a
   `changes.csv` or equivalent list of any passages you are NOT fully
   confident about (measure number + what's uncertain + why).
5. Ship this as a reproducible kit: `run.py` (or equivalent) + a
   `requirements.txt` that regenerates the MusicXML/MIDI output from your
   own source data/notes, plus the README. This must be genuinely re-runnable
   by someone else to reproduce your exact output byte-for-byte.
6. Write all of this into a new `out/` subdirectory right here in this
   directory (you have workspace-write access -- write real files, do not
   describe output or use any external link).

Work directly in this directory. Do not touch anything outside
interpretations/fifth-avenue-galop/ in this worktree.

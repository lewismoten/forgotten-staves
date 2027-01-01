# Sounds from the Sea Shore Galop (1878)

**Composer:** Chas. N. Weisenborn
**Published:** H. Weisenborn, Cincinnati, Ohio, 1878
**Source:** [Library of Congress / Internet Archive](https://archive.org/details/loc-american-sheet-mus-2023831634-sounds-from-the-sea-shore-galop)

A piano-solo galop dedicated "to Chas. A. Brutting", in the same carnival/
circus-organ vein as this project's other galops. As far as this project
could determine, nobody alive has heard it played -- the archive.org scan
had 0 all-time views before this transcription, and no recording,
re-engraving, or discussion of the piece was found anywhere.

The scan itself is visibly aged: foliated/browned paper, a faint
rubber-stamp overprint, a torn corner, and generally lower contrast/fainter
ink than most of this project's other sources. It was contrast-corrected
(autocontrast) and downscaled below Audiveris's pixel limit before OMR --
see `provenance.json`'s `omr.preprocessing_note` for the exact process.

## Known issues (see `provenance.json` for full detail)

- The final 6 measures were **hand-reconstructed directly from the scan
  image**, not taken from Audiveris's own OMR output -- its export for that
  passage (the piece's last, narrow system) merged both hands into one
  mis-registered staff and could not be trusted. The overall shape (4
  staccato tonic chords, two accented-chord-plus-rest bars, a final ff tied
  tonic chord) is clearly legible on the scan; exact inner chord voicing is
  a best-effort approximation, not a letter-exact certainty.
- The scan shows a printed 1st/2nd-ending repeat bracket on page 4 (of the
  piece's own pagination). Audiveris captured a forward-repeat barline but
  no matching backward-repeat -- rather than guess, the unmatched forward
  marking was stripped and this transcription plays straight through once,
  without performing the repeat.
- Audiveris logged "Time inconsistency" / "No target duration for measures"
  warnings on every page. An automated duration-balance check
  (`ocr/check_measure_durations.py`) flags 32 of 97 measures as not summing
  to their 2/4 time signature -- independently cross-checked with
  `ocr/timing_check.py` (a separate, stdlib-only implementation), which
  flags the exact same 32 measures and confirms every measure in the piece
  was actually evaluated (no "unknown meter" coverage gaps).
- A zero-note-measure scan flagged 7 measures where one hand goes silent for
  a full bar while the other continues. Only one (bass measure 25) was
  directly re-verified against the scan -- confirmed as a real printed rest,
  not a dropout. The rest share the identical pattern (consistent with a
  deliberate "melody rests over a continuing bass figure" device used
  repeatedly through the piece) but were not individually re-checked one by
  one.
- Page 3's key signature (per Audiveris's own export) oscillates between 2
  sharps and 1 sharp several times; kept as Audiveris reported it rather than
  flattened to a guess, but not independently re-verified.

See `provenance.json` for the complete, itemized review (sources, PD basis,
OMR process, every correction made, and exactly what was and wasn't
verified).

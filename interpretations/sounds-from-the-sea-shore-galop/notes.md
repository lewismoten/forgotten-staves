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

## 2027-01-01: externally reviewed and replaced

This piece's transcription, MusicXML and MIDI were rebuilt by an external
AI reviewer ("Astra 6.3") after this project's own `ocr/count.py` found a
real structural defect (page 4, system 3/old combined measure 61: the scan
geometrically shows 5 bars where Audiveris's OMR only captured 4) and
flagged an open question about this project's own earlier hand-reconstructed
final system. **Both findings were independently verified before merging,
not accepted on trust** -- see `external-review/` and
`provenance.json`'s `external_review_replacement_2027_01_01` block for the
full writeup, including this project's own fresh rebuild, sha256/determinism
check, and a direct vision-based recount of the actual scan image for both
the repeat-ending fusion and the final system's bar count.

Headline outcomes:
- **The piece's final system is 7 measures, not 6** -- this project's own
  earlier hand-reconstruction (described below, now superseded) was short
  one measure. Independently confirmed by re-examining the scan directly:
  a short G chord, a full-measure rest, a higher-inversion G chord, another
  full-measure rest, then two G chords tied across the final barline under
  fermatas -- 7 bars total, matching the reviewer's claim measure-for-measure.
- The page-4 repeat-ending fusion is fixed: old combined measure 61 (which
  mixed material from both sides of the repeat barline into one bar) is now
  correctly split into 4 segments, and **the printed 1st/2nd-ending repeat is
  now expanded in `sounds-from-the-sea-shore-galop.mid`** for the first time (previously it
  played straight through, unperformed).
- The duration-balance backlog dropped from 32 of 97 measures to 2 (the
  remaining 2 -- old measures 24/25 -- are an intentional complementary
  pickup pair spanning a page/key-signature boundary, explicitly documented
  in `external-review/astra-review-README.md`, not residual errors).
- The key-signature handling, previously oscillating confusingly across
  pages, now reads cleanly G (m1) -> D (m25) -> G (m42) -- confirmed against
  the new file with this project's own `ocr/triage.py` key-changes check,
  not just the reviewer's say-so.
- Tie-continuity flags dropped from 102 individual playback-tie endpoints
  (in the old file) to 6 (the three sustained pitches tying the final two
  measures together) -- confirmed with `ocr/tie_audit.py`.

### Previously known issues (now superseded, kept here for history)

- The final 6 measures were previously **hand-reconstructed directly from
  the scan image** rather than taken from Audiveris's own OMR output for
  that passage. This has been replaced; see above -- the corrected reading
  is 7 measures, independently verified against the scan.
- The printed 1st/2nd-ending repeat on page 4 was previously not performed
  in the audio at all. It is now expanded in `sounds-from-the-sea-shore-galop.mid`.
- Audiveris logged "Time inconsistency" / "No target duration for measures"
  warnings on every page, and an automated duration-balance check flagged
  32 of 97 measures as not summing to their 2/4 time signature. Resolved
  above (down to 2, both explained).
- A zero-note-measure scan flagged 7 measures where one hand goes silent for
  a full bar while the other continues; only one (bass measure 25) was
  directly re-verified against the scan at the time, confirmed as a real
  printed rest rather than a dropout.
- Page 3's key signature previously oscillated confusingly across the page;
  resolved above.

See `provenance.json` for the complete, itemized review (sources, PD basis,
OMR process, every correction made, and exactly what was and wasn't
verified), and `external-review/` for the reviewer's rebuildable kit, notes,
and machine-readable before/after diagnostics.

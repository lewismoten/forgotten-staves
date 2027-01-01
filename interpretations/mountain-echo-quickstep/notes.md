# Mountain Echo Quickstep (1880)

**Composer:** J. A. Buxton
**Publisher:** John Church & Co., Cincinnati (also sold in Cleveland, Chicago,
and New York by affiliated houses, per the title page)
**Source:** Library of Congress, *Music for the Nation: American Sheet Music,
ca. 1870-1885*, mirrored on archive.org
([loc-american-sheet-mus-2023835681-mountain-echo-quickstep](https://archive.org/details/loc-american-sheet-mus-2023835681-mountain-echo-quickstep))

## About the piece

A piano quickstep published in 1880 with a charming illustrated title page
(two figures pointing across a mountain valley toward a rocky peak, evoking
the "echo" of the title). The music itself is a fairly involved example of
the genre for this project — beyond the usual Introduction and main
Allegretto/Quickstep strain, it modulates through several additional keys in
its Trio and closing sections rather than staying in one or two keys like
most of this project's prior galops.

Like the rest of this project's catalog, no recording, modern edition, or
existing transcription of this specific piece could be found anywhere — it
had 0 recorded views on archive.org before this transcription.

## ⚠️ Known limitations — read before trusting every note

This is an automated, OMR-derived transcription with real, documented gaps.
It's a good first listen and a head start toward a correct hand-verified
edition — **not** a finished, note-perfect score. **Updated 2027-01-01**
after a follow-up fix pass (see `provenance.json`'s `rhythm_fix_pass_2027_01_01`
for full evidence):

- The Trio section's key is now **resolved**: directly confirmed on the real
  scan as E major (4 sharps), matching what was already shipped.
- Treble measure 1's confirmed OMR dropout now has real content (F4, Ab4,
  read directly off the scan pixel-by-pixel) instead of a plain rest — though
  the exact note VALUES (not pitches) are a duration-constrained best fit,
  not 100% certain. **Newly found**: bass measure 1 is *also* an OMR dropout
  (real content on the scan, not silence) and is *not yet* fixed.
- The printed 1st/2nd-ending repeat (measures 51-58) is now expanded in the
  audio, confirmed by direct scan inspection. A **second, previously
  undocumented** 1st/2nd ending was found in the Trio (page 4) and is not
  yet implemented.
- A notation defect (3 notes with a leftover beam on a full quarter note,
  which can break score rendering) was found and fixed.
- **Major new finding**: a geometric bar-count check against the real scan
  (`ocr/count.py`) found that 8 whole measures (4 on page 3, 4 on page 5)
  are physically drawn on the page but were never extracted by OMR at all —
  the piece's true measure count is closer to 171 than the shipped 163. This
  is now believed to be the single biggest real cause of the high
  duration-flag rate, and is the clear next step for a future pass.
- The duration-balance check still flags 45 of 163 measures (~28%) — this
  pass's fixes did not touch those measures, so this number is unchanged and
  reported honestly.
- `score_check.py` still reports 312 key-signature-consistency disagreements
  (mostly OMR cross-page noise, not 312 individual wrong notes) plus many
  duration/tie/voice flags, all still unresolved.

Full, itemized detail — every measure number, every check's raw output, and
the exact evidence behind each fix above — is in `provenance.json`. If you
play an instrument and want to help fix any of this, this is exactly the
kind of piece that benefits from a real human pass against the scan.

## Files

- `mountain-echo-quickstep.mid` — the written-out MIDI rendering (no repeats expanded).
- `mountain-echo-quickstep-combined.musicxml` — the full combined score.
- `omr/00{2,3,4,5}.mxl` — raw per-page Audiveris exports.
- `duration-check.json` — the 45 measure numbers flagged by the
  duration-balance check.
- `provenance.json` — full sourcing, licensing, and honest-issues detail.

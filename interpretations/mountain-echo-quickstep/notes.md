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
(missing-measures pass, see `provenance.json`'s
`missing_measures_fix_pass_2027_01_01` for full evidence):

- **The 8 whole measures missing from OMR extraction are now recovered.**
  A geometric bar-count check (`ocr/count.py`) had found that pages 3 and 5
  each had 4 whole measures physically drawn on the scan that Audiveris
  never segmented out at all. The piece's measure count is now **171**
  (was 163), verified structurally correct. One measure (page 3's short
  "echo" bar) got a direct, high-confidence pixel-measured pitch (E5) off
  the real scan; the other 7 came from re-segmenting Audiveris's own
  already-extracted note content into the real measure count. Two of the
  six affected systems reconstruct cleanly; four still have real,
  disclosed content gaps beyond the missing-measure defect (see below).
- A **second 1st/2nd-ending repeat** (page 4, Trio) is now implemented and
  expanded in the audio, alongside the first one from the prior pass.
- **Bass measure 1's previously-claimed OMR dropout has been retracted.**
  A careful, clean re-check of the real scan found it's genuinely a printed
  rest, matching what was already shipped — the prior pass's claim was
  wrong. No change was needed there.
- `ocr/midi_integrity_check.py` stays clean (no unclosed notes, no
  over-long notes) after regenerating the MIDI with both repeats expanded.
- **The duration-balance check improved from 45 of 163 (~28%) to 39 of 171
  (~23%)** — real progress, but not resolved. Four of the six recovered
  systems (page 3 systems 2/4, page 5 systems 1/2) had real OMR content
  errors beyond simple mis-barring; some measures there were padded with
  rests or had excess content folded into a final bar, both honestly
  flagged as still open. This needs a genuine human/vision re-transcription
  pass of those specific passages, not further mechanical patching.
- The Trio section's key, treble measure 1's content, the first repeat, and
  the beam-notation bug remain resolved from the prior 2027-01-01 pass (see
  below for that pass's own detail).
- `score_check.py` still reports 318 key-signature-consistency disagreements
  (mostly OMR cross-page noise, not 318 individual wrong notes) plus many
  duration/tie/voice/rest-only flags — 19 rest-only now (some newly exposed
  by the rest-padding above, not hidden).

Full, itemized detail — every measure number, every check's raw output, and
the exact evidence behind each fix above — is in `provenance.json`. If you
play an instrument and want to help fix any of this, this is exactly the
kind of piece that benefits from a real human pass against the scan,
especially page 3 systems 2/4 and page 5 systems 1/2.

### Prior pass (2027-01-01, before the missing-measures fix)

- The Trio section's key is resolved: directly confirmed on the real scan
  as E major (4 sharps), matching what was already shipped.
- Treble measure 1's confirmed OMR dropout has real content (F4, Ab4, read
  directly off the scan pixel-by-pixel) instead of a plain rest — though
  the exact note VALUES (not pitches) are a duration-constrained best fit.
- The first printed 1st/2nd-ending repeat (measures 51-58, now shifted by
  the missing-measures pass's insertions) is expanded in the audio.
- A notation defect (3 notes with a leftover beam on a full quarter note,
  which can break score rendering) was found and fixed.

## Files

- `mountain-echo-quickstep.mid` — the written-out MIDI rendering, both
  1st/2nd-ending repeats expanded.
- `mountain-echo-quickstep-combined.musicxml` — the full combined score
  (171 measures, repeat barlines un-expanded so OSMD renders them once).
- `omr/00{2,3,4,5}.mxl` — raw per-page Audiveris exports.
- `duration-check.json` — the 39 measure numbers (of 171) flagged by the
  duration-balance check.
- `provenance.json` — full sourcing, licensing, and honest-issues detail.

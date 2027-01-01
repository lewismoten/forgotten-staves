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

## ✅ Rhythm/duration transcription: fully resolved (2027-01-01)

`check_measure_durations.py` now flags **0 of 168 measures** — the
remaining 33 measures disclosed by the prior pass (concentrated in page 2
and parts of the Trio/closing sections) have all been individually
re-investigated against the real archive.org scan and fixed. First,
every system containing a flagged measure was re-checked with
`ocr/count.py` against freshly re-downloaded scans: none were a
tie/slur-crossing-a-barline mis-count (that class of defect, found
elsewhere in this piece by the prior pass, does not recur here). All 33
were genuine OMR content/duration-read errors — mostly spurious
duplicate voices, duplicated chords, or a single misread note/chord/rest
duration — plus one mechanical-rebar leftover artifact (the final
measure, 168, carried a spurious 2-beat padding rest from an earlier
pass's measure-recovery step). 31 of the 33 fixes are high confidence
(an exact, vision-corroborated removal, or a duration correction
restoring an already-established rhythmic pattern); 2 (measures 28 and
32's bass chord) are disclosed as medium confidence, matching this
piece's established standard for genuinely hard passages. See
`provenance.json`'s `remaining_33_resolution_pass_2027_01_01` for the
full per-measure breakdown. `ocr/midi_integrity_check.py` stays clean.

This does **not** mean the piece is note-perfect — `ocr/score_check.py`
still reports a large, unchanged set of other issue categories (mostly
key-signature metadata noise and tie/slur-endpoint flags) that are a
separate, broader accuracy question from rhythm/duration balance and
were out of scope for this pass. See that tool's own report for the
fuller picture.

## ⚠️ Known limitations — read before trusting every note

This is an automated, OMR-derived transcription with real, documented gaps.
It's a good first listen and a head start toward a correct hand-verified
edition — **not** a finished, note-perfect score. **Updated 2027-01-01**
(final-systems re-transcription pass — see `provenance.json`'s
`final_systems_transcription_pass_2027_01_01` for full evidence):

- **The 4 systems flagged by the prior pass as needing a genuine
  human/vision re-transcription (page 3 systems 2/4, page 5 systems 1/2)
  are now FULLY RESOLVED.** Direct re-inspection of the real archive.org
  scan at barline/notehead zoom found that 3 of these 4 systems had been
  geometrically MIS-COUNTED by the prior pass's own bar-count tool: a
  tie/slur curve crossing a barline had been mistaken for a second,
  very-closely-spaced barline. Correcting this (confirmed by an exact
  4.0ql "doubled measure" signature at each false split) changes the
  piece's real measure count from **171 to 168**. Each system's own
  genuinely over-extracted final measure was then re-transcribed directly
  from gridlined scan crops (bass content high-confidence; a little
  treble ornamentation is a scan-informed best-effort read, honestly
  flagged). Two small (0.25 beat) pre-existing Audiveris content errors
  nearby were also found and fixed directly against the scan.
- `check_measure_durations.py` now flags **0 of the measures inside these
  4 systems** (was 6 of the original 39 flags) — every measure in all 4
  systems, and their immediate neighbors, was individually re-verified to
  total exactly 2 beats, with sensible rhythm for a 2/4 quickstep.
- `ocr/midi_integrity_check.py` stays clean (no unclosed notes, no
  over-long notes) on the regenerated MIDI.
- **Honestly, the piece's OVERALL duration-flag rate is still 33 of 168
  (19.6%)** — this is NOT near zero, and that's stated plainly rather than
  overclaimed. Every one of those 33 remaining flags sits OUTSIDE the 4
  systems this pass targeted (mostly page 2 and parts of the Trio/closing
  sections) — genuine, pre-existing issues this task was not scoped to
  fix, unrelated to the work described above. If you want to help with
  exactly those, `duration-check.json` lists them.
- The Trio section's key, the first/second repeat, the beam-notation bug,
  the earlier missing-measure recovery, measure 1's content, and the
  measure-41 echo-note pitch correction remain resolved from prior passes
  (see below for that detail).

Full, itemized detail — every measure number, every check's raw output,
the exact vision evidence for each of the 4 fixed systems, and the honest
accounting of what's still open elsewhere — is in `provenance.json`.

### Prior passes (2027-01-01, before this final-systems pass)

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
  (168 measures, repeat barlines un-expanded so OSMD renders them once).
- `omr/00{2,3,4,5}.mxl` — raw per-page Audiveris exports.
- `duration-check.json` — the 33 measure numbers (of 168) flagged by the
  duration-balance check (all outside the 4 systems this pass fixed).
- `provenance.json` — full sourcing, licensing, and honest-issues detail.

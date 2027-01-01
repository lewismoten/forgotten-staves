# Magic Polka (Henry G. Thunder, 1852) -- OMR review request

Piano solo, public domain (1852, Baltimore, Henry McCaffrey). 3 music pages,
archive.org `loc-american-sheet-mus-2023805450-magic-polka`, pages 002.jpg
(Introduction + Polka, printed page "3"), 003.jpg (Trio + start of Coda,
printed page "4"), 004.jpg (rest of Coda al Fine, printed page "5").

Printed form: Introduction (2/4, G major, 1 sharp) -- Polka (same key) --
TRIO (no printed key signature visible at the trio's own clef, heavy
accidentals used instead) -- "CODA AL FINE" (returns to G major, 1 sharp,
printed mid-page-003 and continuing through all of page 004, ending at a
printed "FINE").

## What's wrong (found directly, not guessed)

Audiveris 5.7.0 (`-batch -export`) exported 5 MusicXML movements
(002.mvt1=Introduction, 002.mvt2=Polka, 003.mvt1=Trio, 003.mvt2=first 4
measures of Coda, 004.mxl=rest of Coda to Fine). The Introduction and Polka
(002.mvt1/mvt2) look structurally clean -- every measure has non-zero
note content in both parts.

But 003.mvt1 (Trio, 34 measures) and 004.mxl (Coda, 39 measures) both show
the same defect class: for many systems, Audiveris merged BOTH staves'
notes into a single part object (spanning treble AND bass pitches in the
same part, e.g. measure 1 of 004.mxl: 'C5 D5 C5 D4 C5 D5 C5 D4' in one part
while its sibling part is entirely empty; measure 6 of 004.mxl: 'F#2/F#3,
D3/A3/C4' -- clearly bass register -- again in the part whose sibling is
empty), while the OTHER staff's part for those same measures is completely
empty (not a printed rest -- a real printed staff with no corresponding
OMR content at all).

Affected ranges:
- 003.mvt1 (Trio): measures 1-4 actually came from a different pair of
  parts (P3-Staff1/P3-Staff2, correctly split); measures 5-14 and 20-29
  have this merged-into-one-part defect (~20 of 34 measures, ~59%);
  measures 15-19 and 30-34 are correctly split into 2 real parts.
- 004.mxl (Coda): measures 1-20 of 39 (~51%) have this defect; measures
  21-39 are correctly split.

This is NOT simply "low rhythm confidence" -- per-measure duration sums may
still look locally plausible since the merged part's duration track is
self-consistent, but an entire staff's real content is missing for roughly
half of both the Trio and Coda sections. We need real bass (or treble,
wherever the empty part sits) content recovered from the actual scan for
these measure ranges, not just a duration-balance patch.

## What we're asking for

Please read the 3 real scan pages directly (manual visual transcription,
not OMR) for measures 5-14+20-29 of page 003.jpg (TRIO section, all 7
systems) and measures 1-20 of page 004.jpg (first ~5 systems of the Coda),
cross-checking against the already-good 002.mvt1/mvt2 and the already-good
003.mvt1 mm.15-19/30-34 and 004.mxl mm.21-39 for key signature / time
signature continuity (2/4 throughout, G major/1-sharp resumes at the Coda
after an unsigned Trio).

Deliver, as a rebuildable kit (`run.py` + `requirements.txt` + README
explaining every editorial choice), corrected MusicXML for the Trio and
Coda covering the full measure ranges, plus a note on what key signature
you read for the Trio passage itself (we see no printed sharps/flats in
the Trio's own key area, but please confirm against the scan -- it's not
simply inherited from the Polka).

Attached: astra-review/scans/{002,003,004}.jpg (real page scans),
astra-review/omr/*.mxl (current Audiveris exports, for reference only --
don't trust their rhythm, they're provided so you can see exactly which
measures are empty).

# Un de Plus Galop

**Carrie Uhlmann, 1887.** Published by Wm. A. Pond & Co., New York (25
Union Square), with a Chicago distribution credit (Chicago Music Co.,
148-150 Wabash Ave.) also printed on the cover. A 2/4 piano galop, four
music pages, no printed key signature (the piece's chromaticism is
carried entirely by accidentals rather than a fixed key), D.C. back to
the opening after a second strain, with a Coda.

## Source

Library of Congress, *Music for the Nation: American Sheet Music after
1885* collection, mirrored to the Internet Archive by the Hessel Digital
Library:
<https://archive.org/details/loc-american-sheet-mus-2024749157-un-de-plus-galop>

Public domain: printed "Copyright 1887 by Wm. A. Pond & Co." on the
cover, plus a Library of Congress copyright-receipt stamp (registration
number 5248) also visible on the cover scan. Pre-1929 US publication --
the project's standard bright-line rule.

## Obscurity

No match found on IMSLP or the Mutopia Project. A general web search for
the title, and separately for the composer's name alone, turned up only
this item's own LOC/archive.org catalog record -- no recording,
re-engraving, or discussion of the piece anywhere. Archive.org recorded
zero all-time views for this scan before this transcription. An honest
absence finding, not a certainty nothing has ever existed.

Carrie Uhlmann is a genuinely obscure figure even by this project's own
standards: no biographical trace was found beyond her credit on this
piece and one other Wm. A. Pond & Co. publication already logged in this
project's search records. Her inclusion continues this project's
deliberate effort to seek out under-represented women composers from
this era, alongside Phebe A. Little, Vienna Demorest, and Louisa
Morrison.

## Transcription

Real OMR via Audiveris 5.7.0, run against all 4 music pages (downsampled
~18% to fit Audiveris's per-image size limit). Every page exported
cleanly as a single 2-staff part -- no page-split reassembly was needed
this time (unlike several recent pieces in this project).

This project's own `check_measure_durations.py` flags 23 of 124 measures
(18.5%) as not summing cleanly to the 2/4 time signature, concentrated
most heavily on page 5 (the Coda, where Audiveris logged blanket
low-confidence warnings across every system -- its densest, most
tremolo-like figuration). This pass ships Audiveris's raw best-effort
reading for those measures rather than hand-re-transcribing each one
against the scan, consistent with this project's own precedent for a
moderate (not blanket-catastrophic) flag rate -- see Gramercy Park
Polka's "reviewed, known issues" status for the template this follows.
A follow-up pass should prioritize page 5's cluster of flagged measures
first.

The shipped MIDI plays a single straight linear pass through all 124
printed measures. It does **not** expand the piece's visible
D.C./1st-2nd-ending/Coda repeat structure -- music21's repeat-expansion
step rejected the raw OMR-derived barline data as malformed, and rather
than hand-patch ambiguous barline data this pass ships the simpler,
honestly-disclosed linear version.

## What to check next

- Page 5 (the Coda)'s 10 flagged measures first -- this is where
  Audiveris's own confidence was lowest (blanket warnings on all 5
  systems).
- The key signature itself: checked visually against the scan, but not
  confirmed at full pixel-level zoom this pass. The piece appears to
  have no printed key signature (accidentals carry the chromaticism
  throughout), consistent with what both the OMR output and a moderate-
  zoom visual check show, but this should be independently re-confirmed.
- Whether the D.C./1st-2nd-ending/Coda structure can be hand-encoded
  explicitly from a direct scan read, to ship a repeat-expanded variant
  alongside the current linear one (see `docs/pipeline-guide.md`'s
  file-naming convention for `<slug>-repeats-expanded.mid`).

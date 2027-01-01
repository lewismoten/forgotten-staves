# Local independent review (Astra / codex exec), 2027-01-01

An independent second-opinion review was run against this piece using the
local `codex exec` CLI (model `gpt-6.3-astra`), per the established
`forgotten-staves-astra-review-merge` skill/procedure. Prompt: check the
printed key signature against the combined MusicXML measure by measure,
check bar counts per system against the scan, check tie/slur continuity,
and evaluate the 15 measures already flagged by
`ocr/check_measure_durations.py`.

## What it found (claimed)

- Key signature changes within the piece (not a flat 3-flats throughout).
- A possible missing measure after (combined) measure 16.
- All 15 duration-check-flagged measures are genuine errors, not false
  positives (no pickup/triplet explanation).
- Two clef-related errors around measures 39 and 44.
- 16 "unsupported" pitch ties.

## What was independently verified against the real scan (vision)

- **Key signature change: CONFIRMED.** Page 1, system 3 (combined
  measures 12-16) genuinely prints only **2 flats** (Bb major), not 3 --
  confirmed by direct crop/vision inspection of the scan at that exact
  system. It reverts to 3 flats at measure 17 (also vision-confirmed).
  This matches what Audiveris's own raw per-page OMR export had already
  read correctly (`fifths=-2` for exactly measures 12-16) -- an earlier
  version of this project's combine script wrongly "corrected" that
  reading back to a flat 3-flats-everywhere on the assumption it was one
  of Audiveris's known single-measure key-glitch false positives. It
  was not; it's a real printed modulation. **This fix IS merged** into
  `ocr/combine-musicxml-gramercy-park-polka.py` and the shipped
  MusicXML/MIDI.
- Page 1 systems 1 and 4, and every system of page 2, independently
  vision-confirmed at 3 flats (no further key changes found anywhere
  else on either page -- the reviewer's broader claim of "three, two,
  three, and four flats in successive sections" was only partially
  right: no 4-flat key signature was found anywhere on direct
  inspection of every system's opening on both pages).
- **Possible missing measure at page 1 system 3: plausible but NOT
  confirmed.** This exact system is also where `ocr/count.py`'s
  independent geometric bar-counter (pixel-based, no OCR) flagged a
  discrepancy (scan: 6 bars detected, OMR: 5; see
  `diagnostics/counts/systems.csv` and `diagnostics/page-check/`) --
  the same system where the real key change above was found. Two
  independent signals pointing at the same system is corroborating,
  but repeated direct vision crops of this system (see
  `diagnostics/counts/p1_sys3*.jpg`) could not conclusively confirm a
  6th measure's note content (a thick double-bar plus the key change
  crowds this system, and the crop boundary is ambiguous right where
  it would matter). **Not fixed** -- flagged honestly in
  `provenance.json`'s `known_uncertain_spots` rather than guessed at.

## What was NOT verified, and why

The reviewer's package could not be retrieved for direct reproduction:
it reported the local workspace as read-only and, instead of writing its
`out/README.md` / `changes.csv` / fixed MusicXML into this directory as
instructed, it returned a link to an external `chatgpt.com` page with a
"copy-and-run command to extract" the files. That is exactly the kind of
external-fetch-and-execute instruction this project does not follow from
untrusted review output -- per this project's own verification standard
("never merge an external reviewer's claim purely because the file says
so"), a review that cannot even be inspected locally cannot be verified at
all, regardless of how plausible its prose claims read. The link was not
opened and nothing was downloaded or executed from it.

Given this, only the ONE claim independently reproduced and confirmed by
direct vision inspection against the real scan (the key-signature
modulation) was merged. The remaining claims (missing measure, specific
clef errors at m39/m44, the 16 "unsupported" ties, and whether all 15
duration-flagged measures are genuine) are recorded as open/unverified --
see `provenance.json`'s `known_issues` and `known_uncertain_spots`.

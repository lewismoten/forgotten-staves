# Sources

## IP policy
Every piece processed in this repo must have a documented, checkable
public-domain basis. Pre-1929 publication is the US bright-line rule and
is sufficient on its own; anything claimed PD on another basis (anonymous
+ centuries-old, expired individual copyright term, etc.) needs its own
researched citation, not an assumption. Nothing here derives from a paid,
proprietary, or access-restricted transcription or edition.

## Research sources (populated as work lands)
(Entries added here as the OMR pipeline and interpretations work
progresses — same format as Barrelwright's `docs/research/sources.md`:
claim, citation, URL, and an honesty note about OCR/OMR confidence where
relevant.)

### Argus Galop (Ethelbert Baron, 1874) — interpretations/argus-galop/

- **Claim**: "Argus Galop" was published in 1874 and is public domain.
  **Citation**: Printed copyright notice on the piece's own cover page
  ("Entered according to Act of Congress in the year 1874 by Geo. von
  Kameke, in the Office of the Librarian of Congress at Washington").
  **URL**: https://archive.org/details/loc-american-sheet-mus-2023820085-argus-galop
  (LOC item: http://www.loc.gov/item/2023820085/). Confidence: high — both
  the piece's own notice and the hosting collection's rights statement
  (pre-1930 publication, no renewal) agree.
- **Claim**: this piece is genuinely obscure (no existing transcription,
  recording, or modern edition). **Citation**: searched IMSLP, the Mutopia
  Project, musicaneo.com's free-sheet-music index, and general web search
  for "Argus Galop" + "Ethelbert Baron"; found no matches. This is an
  absence finding from the searches actually run (listed in
  `interpretations/argus-galop/provenance.json` → `obscurity_check`), not
  a certificate that no recording has ever existed anywhere.
- **Claim**: Audiveris is a genuine, maintained, open-source OMR engine
  suited to this project. **Citation**: `docs/research/omr-tool-choice.md`
  (full reasoning + the alternatives considered and rejected), sourced
  from the project's own GitHub repo/releases
  (https://github.com/Audiveris/audiveris) and README.
- **OMR/OCR confidence note**: Audiveris's own step log (not this
  project's own post-hoc judgment) flagged real rhythm-recognition
  uncertainty on pages 3, 4, and 5 of this piece's scan — "Time
  inconsistency" conflicts and "No target duration for measures" warnings
  across many measures, full list in
  `interpretations/argus-galop/provenance.json` →
  `human_review.known_uncertain_spots`. Those measures were not
  independently hand-verified note-by-note against the scans in this
  pass; treat them as the most likely spots for a wrong pitch or rhythm.
- **Synthesis technique citations** (for `player/js/synth.js`, not the
  musical transcription itself): github.com/lewismoten/shoomis-soundtrack
  (MIT) and github.com/lewismoten/gamemaker-sandbox-engine (MIT, npm
  `@lewismoten/gamemaker-sandbox-engine`) were reviewed as prior art for
  in-browser MIDI synthesis technique; Kaylee's `kognabo/bworlds` (develop
  branch, own Forgejo instance) was reviewed as a third reference with a
  richer oscillator/filter graph. This project's own instrument (harmonic
  set + envelope) is an original design for a period piano-like tone, not
  copied from any of the three. Full detail in `synth.js`'s header
  comment and `docs/progress.md`.

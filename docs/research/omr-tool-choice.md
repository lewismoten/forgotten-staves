# OMR tool choice

## Decision: Audiveris 5.7.0

[Audiveris](https://github.com/Audiveris/audiveris) is the optical music
recognition (OMR) engine used for this project's first real pipeline pass.

## Why Audiveris

- **Actually open source and maintained.** Audiveris is AGPLv3, developed
  in the open on GitHub (`Audiveris/audiveris`, created 2016, 3000+ stars,
  66 watchers, regular releases — 5.7.0 released 2024, still the most
  recent stable `.deb` available at the time of this work). Most
  alternatives in this space are either abandoned (early OMR research
  tools from the 2000s–2010s), commercial-only (PhotoScore, SmartScore),
  or cloud-API-gated (making "run it for real, locally, for free" harder
  to honor).
- **Designed for exactly this input.** Its own description: "allow the
  end-user to transcribe a score image into its symbolic counterpart,"
  built around a Java pipeline of well-documented steps (LOAD → BINARY →
  SCALE → GRID → HEADERS → STEM_SEEDS → BEAMS → LEDGERS → HEADS → STEMS →
  REDUCTION → TEXTS → MEASURES → CHORDS → CURVES → SYMBOLS → LINKS →
  RHYTHMS → PAGE), each step individually inspectable and its own source
  of warnings when recognition is uncertain — which matters for this
  project's honesty requirement: Audiveris tells you, in its own log
  output, when it isn't confident (e.g. "Time inconsistency," "No
  recognized header clef," "No target duration for measures"), rather
  than silently guessing.
- **Exports a standard, inspectable intermediate format.** Audiveris
  exports MusicXML (`.mxl`), which can be opened, corrected, and
  re-exported with ordinary tools (here: `music21`) rather than a
  proprietary project file. The underlying OMR data itself is also
  documented and available (XML-based `.omr` project files / Java API),
  per the project's own README.
- **Runs headless/batch on Linux without a GUI session**, via
  `Audiveris -batch -export -output <dir> -- page1.jpg page2.jpg ...`,
  which is what this environment needed (no desktop session to drive a
  GUI OMR tool interactively).

## What was installed

- `Audiveris-5.7.0-ubuntu24.04-x86_64.deb`, downloaded from the project's
  own GitHub Releases page (`github.com/Audiveris/audiveris/releases/tag/5.7.0`),
  installed via `apt install ./audiveris.deb` → `/opt/audiveris`.
- Bundled JRE (OpenJDK 25 was also present on the host and used to invoke
  the jar directly where convenient).
- No Tesseract language pack was installed for this pass — Audiveris logs
  `WARN TesseractOCR | The collection of supported languages is empty`
  for the `TEXTS` step (lyrics/caption OCR). This project's first piece
  is an instrumental galop with no lyrics, so missing text-OCR language
  data did not block note/rhythm recognition; it is a known gap for any
  future piece that has sung text under the staff (see
  `docs/progress.md`).

## Alternatives considered and rejected for this pass

- **SharpEye / PhotoScore / SmartScore** — commercial, proprietary,
  Windows-oriented; would require a paid license this project does not
  have, and their output can't be verified as "not derived from a
  proprietary edition" the way an open-source tool's behavior can be.
- **Oemer** (`BreezeWhite/oemer`, a newer deep-learning OMR tool) —
  considered, but immature/less battle-tested on period 19th-century
  engravings specifically (most public examples and training data skew
  toward modern clean engravings); Audiveris has a longer track record
  and more tunable classical-era recognition (its own docs discuss tuning
  for older/lower-quality scans). Worth a future comparison pass per
  `docs/progress.md`.
- **Homebrewed text-OCR-as-OMR** — explicitly out of scope: this project
  distinguishes text OCR from OMR in its own README; running Tesseract
  directly on a score image would not recognize noteheads, stems, or
  rhythm at all.

## Honesty note on recognition quality

Audiveris's own step log for this project's piece (`argus-galop`, see
`interpretations/argus-galop/provenance.json`) recorded real rhythm
uncertainty ("Time inconsistency" warnings, "No target duration" on
several measures per page) on a densely chorded, syncopated 1870s piano
galop. That is not a tuning failure on this project's part — it's
Audiveris being honest about a genuinely hard recognition case, which is
exactly the failure mode this project's OMR step is supposed to surface
rather than hide. See the provenance record for exactly which measures
are flagged and what was/was not hand-corrected.

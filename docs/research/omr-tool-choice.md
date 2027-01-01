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

## Update, 2027-01-01: homr beat Audiveris on a real head-to-head test

A direct comparison (same page, `argus-galop` 002.jpg, measures 1-3 — the
exact passage where a real user caught transcription errors) tested
**homr** (`github.com/liebharc/homr`, AGPL-3.0, a fully deep-learning
UNet-segmentation + transformer OMR tool) against Audiveris 5.7.0 on the
same input:

| Issue | Audiveris | homr |
|---|---|---|
| Missing sharp on a bass octave chord | Wrong — dropped on one note of the chord | Right |
| Spurious slur the user saw in rendering | Wrong — Audiveris actually invented a slur across 2 measures that isn't on the scan | Right — emits none |
| Measure-2 treble pitches (key-signature sharp) | Wrong — exported as natural, dropping the implied G-major sharp | Right — correctly carries alter=1 |

Audiveris also mis-segmented this page structurally (split one system into
3 garbage parts: an all-rests part, a treble-only part, a bass-only part) —
worse than any of the 3 specific complaints. homr produced a single
coherent note stream and ran in 26s/page with no crashes once its
(undeclared) `onnxruntime` dependency was installed manually and its ~150MB
of ONNX/PyTorch models were downloaded via `homr --init`.

**This does not replace Audiveris outright** — one page/passage isn't
enough to generalize, and homr's flattened single-voice output (it
interleaves both staves sequentially rather than a clean per-staff/part
split) is a real integration cost against the existing combine/MIDI-export
scripts, which assume Audiveris's part structure. The practical next step:
run homr as a **second-opinion cross-check** on already-transcribed pages,
flagging disagreements into `provenance.json` for human review, rather than
swapping the whole pipeline. See the repo's OMR cross-check runs for
results as they land.

## Update, 2027-01-01: Maple Leaf Rag calibration — a bigger, partly-verified gap

A follow-up calibration (standalone, not committed to this repo — see the
orchestrating session's notes) ran Audiveris and homr against **Maple Leaf
Rag** (Joplin, 1899), which has an independently-produced, edition-faithful
modern MusicXML ground truth (the Mutopia Project engraving) to score
against directly, not just a handful of manually spot-checked measures.

Headline result: homr scored far higher than Audiveris on every sub-metric
(positional pitch accuracy 99.4% vs 50.4%; order-insensitive "bag" pitch
overlap 97.1% vs 63.8%; rest accuracy 98.1% vs 81.6%; accidental accuracy
100% vs 92.3%). **The exact 50.4%/99.4% positional-pitch figures should be
treated as provisional, not final** — an independent re-check (by the
orchestrating session, not the calibration task itself) found the
calibration's own narrative example (claiming Audiveris dropped 100% of
treble content in two specific measures) does NOT match a fresh parse of
the same Audiveris export file, which has substantial treble content in
both measures. This means the scoring script's per-measure GT-to-candidate
mapping has at least one real bug for that page, of unknown extent —
possibly inflating Audiveris's apparent miss rate. The **bag-overlap
metric is less likely to be affected** by this specific kind of
positional-mapping bug and still shows a large, real gap (63.8% vs 97.1%),
so the *direction* of the finding (homr meaningfully more accurate on this
piece) stands even though the *exact magnitude* doesn't yet, pending a
fix to the scorer and a re-run.

**Acted on now, regardless of the exact magnitude** (both are clearly
correct practices on their own merits, independent of this specific
number):
- Audiveris's per-page export must be merged by each exported part's own
  clef, never by its declared part ID — Audiveris is confirmed (again, on
  a second, unrelated piece) to sometimes split one page into extra
  "garbage" dummy parts (all-rests) alongside the real staff parts.
- Any measure where one hand's note count drops to zero while the
  measures immediately before and after it are non-empty is a near-certain
  OMR dropout for either tool and should be flagged for mandatory human
  review automatically, not found by chance during a spot-check.

**Not yet acted on** (needs the scorer bug fixed and a re-run first): making
homr the default/primary OMR pass for dense syncopated pieces. The
recommendation is plausible and leans toward "yes" given the bag-overlap
number alone, but a pipeline-wide policy change deserves a number that's
actually been verified end to end, not provisionally trusted.



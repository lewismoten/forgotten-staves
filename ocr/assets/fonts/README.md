# ocr/assets/fonts/

## ArgusGalopTitle.ttf

This project's house display face, used for the title-page lettering on
every piece's generated PDF (`ocr/generate_piece_pdf.py`).

- **Source:** github.com/lewismoten/type-workshop, `families/argus-galop`
  (MIT license; copyright Lewis Moten).
- **What it is:** a genuine engraved-lettering *revival*, reverse-engineered
  (OCR/vectorization of the printed letterforms, not hand-drawn from
  scratch) from the real hand-engraved cover lettering on Argus Galop's own
  1874 cover scan:
  https://archive.org/details/loc-american-sheet-mus-2023820085-argus-galop/001.jpg
  (the same archive.org source this project already cites for that piece).
  Letters absent from that one scan are interpolated/interpreted by the
  type designer -- see `families/argus-galop/README.md` and `font.json` in
  the type-workshop repo for full build/rebuild notes.
- **Used for all 41 pieces' title lettering**, not just Argus Galop's own
  PDF -- this is the project's own consistent house display face for the
  cover title across the whole PDF rollout, replacing an earlier
  placeholder use of Google Fonts' "Rye" (Sorkin Type Co, SIL OFL 1.1),
  which this project no longer uses anywhere.
- Companion cuts exist in the source repo (`ArgusGalop.ttf`,
  `ArgusGalopSpaced.ttf`, `ArgusGalopPress.ttf`) but only the primary
  `ArgusGalopTitle.ttf` cut is vendored/used here.
- Embedded as a SUBSET (only the glyphs actually used per piece) via
  reportlab's `TTFont` embedding -- the full font file is not distributed
  inside any generated PDF.

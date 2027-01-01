# ocr/assets/ornaments/

Decorative flourish/ornament artwork used by `ocr/generate_piece_pdf.py` on
the title page it generates. All four corner ornaments and the center
fleuron divider are from Wikimedia Commons, CC0 1.0 Universal (public
domain dedication) -- no attribution legally required, but recorded here
and in the generator script's own doc comment for provenance.

| File | Source | License |
| --- | --- | --- |
| `Corner_Ornament_Black_Up_Left.svg` | https://commons.wikimedia.org/wiki/File:Corner_Ornament_Black_Up_Left.svg | CC0 1.0 |
| `Corner_Ornament_Black_Up_Right.svg` | https://commons.wikimedia.org/wiki/File:Corner_Ornament_Black_Up_Right.svg | CC0 1.0 |
| `Corner_Ornament_Black_Down_Left.svg` | https://commons.wikimedia.org/wiki/File:Corner_Ornament_Black_Down_Left.svg | CC0 1.0 |
| `Corner_Ornament_Black_Down_Right.svg` | https://commons.wikimedia.org/wiki/File:Corner_Ornament_Black_Down_Right.svg | CC0 1.0 |
| `Fleuron2-mirroredFlowers.svg` | https://commons.wikimedia.org/wiki/Category:Fleurons (file page: `Fleuron2-mirroredFlowers.svg`) | CC0 1.0 |

Downloaded via Wikimedia Commons' `Special:FilePath` redirect
(`curl -sL -o <name> "https://commons.wikimedia.org/wiki/Special:FilePath/<name>"`).
Rasterized to PNG at build time by `cairosvg` (BSD) inside
`ocr/generate_piece_pdf.py` -- no raster copies are committed here, only
the source SVGs.

The Rye typeface used for the cover title (`ocr/assets/fonts/Rye-Regular.ttf`)
is separately licensed: SIL Open Font License 1.1, Sorkin Type Co, via
Google Fonts (`github.com/google/fonts/tree/main/ofl/rye`). Embedded as a
glyph subset (not the full font) by reportlab's TTFont embedding.

# Music notation symbols — `player/assets/music-symbols/`

253 standalone SVG staff-notation glyphs (clefs, noteheads, accidentals,
rests, articulation, dynamics, key signatures, meter, ornaments,
directions, staff/staves primitives), extracted from Steinberg's
**Bravura** font (SIL OFL 1.1) using the SMuFL (Standard Music Font
Layout) codepoint/metadata convention. Lewis built the extraction
toolkit himself (`SOURCE-README.md` is its own README, kept verbatim
for attribution) — these are the same kind of real, licensed vector
assets as the Organ-Print-Room toolkit already integrated into the
sibling Barrelwright project's book.

## License
SIL OFL 1.1, inherited from Bravura. `licenses/Bravura-OFL.txt` must
stay next to the glyphs. Bravura is a reserved font name — don't name a
modified version of this symbol set "Bravura" or sell the glyphs by
themselves. Using them in this project's player/book output does **not**
require releasing this project's own code under OFL (font assets and
application code are licensed separately — see `SOURCE-README.md`'s own
"Licensing and attribution" section for the full explanation, sourced
from the toolkit's real upstream citations: steinbergmedia/bravura,
w3c/smufl, openfontlicense.org).

## `catalog.json` coordinate convention
- SVG units, **positive Y downward**.
- One staff space = 250 units.
- Glyph origin `(0,0)` follows the SMuFL anchor convention — it can sit
  outside the glyph's own visible bounds.
- Each entry's `bounds` is `[minX, minY, maxX, maxY]` in those units.
- `viewBox` on each individual SVG already adds 50 units of padding
  around the glyph's own bounds — don't add extra padding when
  positioning glyphs on a staff, or spacing will drift.

## Intended use here
For `player/`: render a real staff (using the `staff`/`staves` category
glyphs for the five-line system + the `clefs`/`notes`/`accidentals`
categories for the actual transcription) next to the WebAudio playback,
so a visitor can see the score, not just hear it. This is asset
integration only in this commit — no rendering code added yet, so as
not to collide with the in-flight player build; wire the catalog up
once `player/index.html` exists.

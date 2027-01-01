# Barrelwright · A Cabinet of Music Type

Open Barrelwright-Music-Symbols.html offline. Search by English name, file ID or SMuFL code point. Choose an ink color and the distance between adjacent lines. Save a transparent SVG or copy its markup. The cards enlarge each mark independently for inspection. Exported files preserve musical proportions. No installed fonts, server, account or network access needed.

## Files

- svg contains 253 standalone symbols and arrangements in 14 categories. The Staff category contains individual rules and repeat marks. Staves contains blank systems and clef placements. On staff includes placement examples, including the distinction between whole and half rests.
- manuscript has blank A4 and US Letter sheets for single or paired staves. Print at actual size. The examples folder shows an exported grand staff page with a key and meter.
- The staff builder changes clef, time signature, number of empty measures and paper format. Keys are available for treble, bass and grand staff. Key names use the major convention. The same signature serves the relative minor. The builder is a stationery tool, with no playback or song content.
- catalog.json lists all 253 assets. Coordinates are SVG units with positive Y downward. One staff space is 250 units. Original font marks have their SMuFL origin at (0,0), even if the origin is outside the visible shape. The viewBox adds 50 units of padding around bounds. Default space is 2 mm. Preserve the SVG's physical proportions when combining symbols.
- index.html and src are the unbundled workshop. Run node build.cjs from this folder to rebuild the SVGs, manuscript paper, metadata and standalone HTML. The icon data is already included. No npm dependencies required.

## Licensing and attribution

The 150 source glyphs are drawn from Steinberg's Bravura, an open music font under SIL OFL 1.1. The font itself is not bundled. This package distributes the extracted glyph outlines under the OFL, including their use in src/marks.js. Keep licenses/Bravura-OFL.txt with them. The same license notice is included as metadata in each SVG. Bravura is a reserved font name. Do not use it as the name of a modified font or sell the font or its components by themselves. Using the symbols in a manual does not require releasing the manual under the OFL.

The workshop code and original layout routines are separate from the font data. The OFL does not apply to your existing application code merely because you use the assets.

- https://github.com/steinbergmedia/bravura
- https://github.com/w3c/smufl
- https://openfontlicense.org/ofl-faq/

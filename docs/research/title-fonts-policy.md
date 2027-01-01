# Title-page font policy: when a piece gets its own type-workshop font

Standing policy from the project owner (2027-01-01): **any time a new
type-workshop (`github.com/lewismoten/type-workshop`) font family exists
that was literally derived from a specific Forgotten Staves piece's own
cover lettering, that font may be used for that piece's generated PDF
title page.** Every piece that doesn't have its own matching font yet
keeps using the house display face (today: `ArgusGalopTitle.ttf`).

## Why "literally derived from," not "thematically related"

type-workshop families are named after, and built by OCR/vectorizing,
one specific piece of public-domain sheet music's own printed cover
lettering. A family named "Phonograph" is derived from the 1878 cover of
*The Phonograph* (Francis Mueller) -- a real, physical engraving that
only exists on that one cover. It must never be applied to a different
piece just because the two are related some other way (same publisher,
same collection, similar subject, a shared composer). Concretely:

- `argus-galop` (in `catalog.json`) <-> the `argus-galop` type-workshop
  family <-> Argus Galop's own 1874 cover. Correct, 1:1 match -- this is
  the one real mapping that exists today.
- `circus-galop` (also in `catalog.json`) is **not** mapped to the
  `Phonograph` family, even though *The Phonograph* and *Circus Galop*
  are sibling pieces from the same 5-piece 1878 collection. `Phonograph`
  was derived from *The Phonograph*'s own cover, not Circus Galop's --
  and *The Phonograph* isn't even a `catalog.json` piece yet. `circus-galop`
  stays on the house font until (if ever) a font literally derived from
  **Circus Galop's own cover** ships in type-workshop.

If a font's own name matches a piece's slug/title but you haven't
confirmed it was built from that exact piece's own cover scan (not a
sibling, not a reprint, not a "series" cover), don't map it. Check the
font's own `README.md`/`font.json` in type-workshop for its stated
source scan before adding an entry.

## The mapping file: `ocr/piece_fonts.json`

This is the ONE place to update -- `ocr/generate_piece_pdf.py` never
hardcodes a font name; it reads this file via `resolve_title_font(slug)`.

```jsonc
{
  "house_font": { "font_id": "...", "family": "...", "file": "...",
                  "source": "...", "derived_from": "..." },
  "fonts": {
    "<slug>": { "font_id": "...", "family": "...", "file": "...",
                "source": "...", "derived_from": "..." }
  }
}
```

- `house_font` is the universal fallback, used for any slug with no entry
  under `fonts`.
- `fonts.<slug>` is only present for a piece that has its own confirmed
  type-workshop font. `generate_piece_pdf.py` uses it for that piece's
  title page AND generates the PDF's font-credit footer line to name
  that specific family + its `derived_from` description, instead of
  always crediting the house font.
- `font_id` is the name reportlab registers the TTFont under; `file` is
  the vendored filename under `ocr/assets/fonts/`.

`argus-galop`'s entry is present explicitly (not just relying on the
house-font fallback) even though it happens to point at the exact same
file as `house_font` -- the house font *is* Argus Galop's own font; the
explicit entry makes that fact visible in the mapping rather than
implicit, and keeps the file consistent for every other piece that
later gets a real, different piece-specific font.

## How to add a new piece-specific font (checklist)

1. Confirm the type-workshop family's own docs state it was derived from
   THIS piece's own cover scan (not a sibling/related cover) -- and that
   this piece already has (or will get) a `catalog.json` entry with a
   matching slug.
2. Vendor the `.ttf` into `ocr/assets/fonts/`, and add/extend
   `ocr/assets/fonts/README.md` with the same entry shape already used
   for `ArgusGalopTitle.ttf` (source repo + path, license, what it is,
   that it's embedded as a glyph subset).
3. Add one line to `ocr/piece_fonts.json`'s `"fonts"` map: the piece's
   slug -> `{font_id, family, file, source, derived_from}`.
4. Regenerate ONLY that one piece's PDF:
   `python3 ocr/generate_piece_pdf.py --slug <slug>`.
5. Confirm the title renders in the new font and the footer credit line
   now names that font (not the house font), and that no other piece's
   PDF changed (`git status` / `git diff --stat` should show only that
   one piece's `.pdf`).

## What NOT to do

- Don't apply a piece-specific font globally "since it looks nice" --
  it's reserved for the one piece it was derived from.
- Don't guess a mapping from title/name similarity alone.
- Don't leave the credit footer hardcoded to the house font's name when a
  piece-specific font is in use, or vice versa -- `generate_piece_pdf.py`
  builds that line from the same `resolve_title_font()` call that picked
  the actual rendered font, specifically to prevent this drifting apart.

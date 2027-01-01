"""Shared 'Featured Pieces' picks, used by both generate_homepage_list.py
(index.html) and generate_category_pages.py (category/index.html).

These are editorial picks, not an algorithm (not "most viewed," not
"most recent") -- each slug below is chosen because that piece's OWN
notes.md/provenance.json already documents something genuinely unusual
about it (a printed musical novelty, a catalog first, a historical tie),
not because it scored well on some metric. The owner explicitly asked
for "Evening Star March" by name; the other three were picked by scanning
every piece's notes.md/provenance.json for a similarly distinctive,
already-documented fact (see git history for that scan) rather than
picked arbitrarily. Keep this list short (the point is hand-picked
surfacing, not a second copy of the full catalog) and keep each REASON
grounded in that piece's own notes.md -- don't invent a reason here that
isn't already written down somewhere in the piece's own files.

To add a piece: add its slug below with a one-line REASON citing the
specific documented fact, in the order you want it displayed.
"""

FEATURED_SLUGS_AND_REASONS = [
    (
        "evening-star-march",
        "Its cover is drawn as a mock newspaper front page of The Evening "
        "Star, dated \u201cThursday, August 3, 1893\u201d \u2014 and the Trio carries a "
        "cue-size \u201cVariante\u201d line for clarinets, a printed alternate melody.",
    ),
    (
        "mountain-echo-galop",
        "Built around 11 printed \u201cECHO.\u201d cues \u2014 a loud phrase immediately "
        "answered at a softer dynamic, usually an octave higher \u2014 a "
        "call-and-response effect baked directly into the 1872 score.",
    ),
    (
        "clicquot-galop",
        "The first piano four-hands piece in this catalog \u2014 every other "
        "transcription here is a solo piano part, so this one needed its "
        "own explicit instrumentation disclosure and combine logic.",
    ),
    (
        "zachary-taylors-grand-march-polka",
        "One of the oldest pieces in this catalog (published 1848, 81 "
        "years before the public-domain cutoff) and a presidential-"
        "campaign novelty tied to Zachary Taylor's 1848 election run.",
    ),
]


def load_featured(catalog):
    """Return featured pieces (full catalog dicts + reason), in picked
    order, skipping (with a printed warning) any slug not actually in
    catalog.json so a typo here fails loud instead of silently."""
    by_slug = {p["slug"]: p for p in catalog}
    out = []
    for slug, reason in FEATURED_SLUGS_AND_REASONS:
        piece = by_slug.get(slug)
        if not piece:
            print(f"WARNING: featured slug '{slug}' not found in catalog.json -- skipped")
            continue
        out.append((piece, reason))
    return out


FEATURED_CSS = """
  .featured-section { margin: 1.4rem 0 1.8rem; }
  .featured-section h2 { font-size: 1.15rem; margin: 0 0 0.6rem; }
  .featured-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: 1rem; }
  .featured-card { display: flex; gap: 0.8rem; border: 1px solid #d8b370; border-radius: 6px; padding: 0.8rem 1rem; background: #fffaf0; }
  .featured-card .cover-thumb { width: 64px; height: auto; aspect-ratio: 420 / 543; object-fit: cover; align-self: flex-start; display: block; border: 1px solid #ccc; border-radius: 3px; background: #f3f1ea; flex: 0 0 auto; }
  .featured-card h3 { margin: 0 0 0.15rem; font-size: 1.02rem; }
  .featured-card h3 a { color: #1a1a1a; text-decoration: none; }
  .featured-card h3 a:hover { text-decoration: underline; }
  .featured-card .byline { color: #7a3b2e; font-size: 0.82rem; margin-bottom: 0.35rem; }
  .featured-card .reason { font-size: 0.85rem; color: #4a3a10; font-style: italic; margin: 0 0 0.5rem; }
  .featured-card .links-row { margin-top: 0.4rem; display: flex; align-items: center; gap: 0.7rem; }
  .featured-card .links-row button.play-toggle { font: inherit; font-size: 0.85rem; padding: 0.15rem 0.7rem; border: 1px solid #7a3b2e; border-radius: 4px; background: #fff; color: #7a3b2e; cursor: pointer; }
  .featured-card .links-row button.play-toggle:hover { background: #f3e9e4; }
  .featured-card .links-row button.play-toggle.playing { background: #7a3b2e; color: #fff; }
  .featured-card .links-row button.play-toggle:disabled { opacity: 0.6; cursor: wait; }
  .featured-card .links-row .pdf-link-small { font-size: 0.78rem; color: #7a3b2e; }
"""


def featured_card_html(piece, reason, player_href_prefix=""):
    thumb = ""
    if piece.get("cover_thumbnail"):
        thumb = (
            f'<img class="cover-thumb" src="{player_href_prefix}{piece["cover_thumbnail"]}" '
            f'alt="{piece["title"]} \u2014 sheet music cover" loading="lazy" '
            f'onerror="this.remove()">'
        )
    player_href = f"{player_href_prefix}player/{piece['slug']}.html"
    pdf_href = f"{player_href_prefix}interpretations/{piece['slug']}/{piece['slug']}.pdf"
    return f"""
    <div class="featured-card">
      {thumb}
      <div>
        <h3><a href="{player_href}">{piece['title']}</a></h3>
        <div class="byline">{piece['composer']} \u00b7 {piece['year']}</div>
        <p class="reason">{reason}</p>
        <div class="links-row">
          <button type="button" class="play-toggle" data-slug="{piece['slug']}">\u25b6 Play</button>
          <a class="pdf-link-small" href="{pdf_href}">PDF</a>
        </div>
      </div>
    </div>"""


def featured_section_html(catalog, player_href_prefix=""):
    featured = load_featured(catalog)
    cards = "\n".join(
        featured_card_html(piece, reason, player_href_prefix) for piece, reason in featured
    )
    return f"""
  <div class="featured-section">
    <h2>\u2605 Featured pieces</h2>
    <div class="featured-grid">
      {cards}
    </div>
  </div>"""

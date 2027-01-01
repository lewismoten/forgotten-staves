#!/usr/bin/env python3
"""Generates category/local-connections.html -- a secondary grouping of
pieces with a verified, real connection to Warren County, VA / Front Royal.

This is deliberately SEPARATE from ocr/generate_category_pages.py's
genre-based PIECE_CATEGORY system (galop/polka/march/etc.) -- genre is
each piece's primary classification and that script must not be touched
or repurposed. A piece's local-connection tag is a secondary fact about
it, not a replacement for its genre category; a piece can appear in both
its genre page and here.

Data lives in docs/research/local-connections.json as a simple list of
{"slug": ..., "reason": ...} objects. `reason` should be one line stating
the real, verified connection (composer lived/worked there, dedicatee was
local, publisher was local, etc.) -- don't add a piece here on a guess or
a coincidental name match; the project's own research log
(docs/research/candidate-pieces.md) is where that kind of speculative
lead gets written up first, and it only gets promoted into this JSON file
once the connection is independently corroborated.

HOW TO ADD A PIECE ONCE IT'S TRANSCRIBED AND LIVE:
1. Confirm the piece already has a catalog.json entry and a player page
   (run after ocr/generate_piece_pages.py, same as any other new piece).
2. Add one object to docs/research/local-connections.json:
   {"slug": "<catalog-slug>", "reason": "<one-line reason>"}
3. Re-run this script: `python3 ocr/generate_local_connections_page.py`.
   It cross-checks every slug against catalog.json and skips (with a
   printed warning) any slug that isn't a real, live catalog entry --
   it will never silently link a piece that doesn't exist yet.
4. Commit the updated JSON + regenerated HTML together.

No code changes are ever needed in this script itself to add a piece --
only the JSON data file.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

CATALOG_PATH = "catalog.json"
DATA_PATH = "docs/research/local-connections.json"
OUT_DIR = "category"
OUT_PATH = os.path.join(OUT_DIR, "local-connections.html")

HEAD_FONT_LINK = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
    '<link href="https://fonts.googleapis.com/css2?family=Rye&display=swap" rel="stylesheet">'
)

# Same palette/class names as category/index.html and category/*.html --
# deliberately reusing, not inventing a new design language.
STYLE = """
  body { font-family: Georgia, 'Times New Roman', serif; max-width: 900px; margin: 2rem auto; padding: 0 1rem; color: #1a1a1a; background: #fbfaf7; }
  h1 { font-size: 1.8rem; margin-bottom: 0.2rem; }
  h1 .cat-title { font-family: 'Rye', Georgia, serif; letter-spacing: 0.02em; }
  .tagline { color: #555; margin-top: 0; }
  a { color: #7a3b2e; }
  .cat-blurb { background: #fff; border: 1px solid #ddd; border-radius: 6px; padding: 1rem 1.2rem; margin: 1.2rem 0; }
  .card { display: flex; gap: 1rem; border: 1px solid #ddd; border-radius: 6px; padding: 1rem 1.2rem; margin-bottom: 1rem; background: #fff; }
  .card:hover { box-shadow: 0 2px 8px rgba(0,0,0,0.12); }
  .card .cover-thumb { width: 84px; height: auto; display: block; border: 1px solid #ccc; border-radius: 3px; background: #f3f1ea; }
  .card h2 { margin: 0 0 0.2rem; font-size: 1.15rem; }
  .card h2 a { text-decoration: none; }
  .card h2 a:hover { text-decoration: underline; }
  .card .byline { color: #7a3b2e; font-size: 0.88rem; margin-bottom: 0.4rem; }
  .card .reason { font-size: 0.9rem; color: #4a3a10; font-style: italic; margin: 0.3rem 0 0; }
  .coming-soon { background: #fff; border: 1px solid #ddd; border-radius: 6px; padding: 1.2rem; margin: 1.2rem 0; color: #555; font-style: italic; }
  .repo-links { margin-top: 2.5rem; font-size: 0.85rem; color: #555; border-top: 1px solid #ddd; padding-top: 1rem; }
"""


def load_catalog():
    with open(CATALOG_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def load_connections():
    if not os.path.exists(DATA_PATH):
        return []
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def card_html(piece, reason):
    thumb = ""
    if piece.get("cover_thumbnail"):
        thumb = (
            f'<img class="cover-thumb" src="../{piece["cover_thumbnail"]}" '
            f'alt="{piece["title"]} — sheet music cover" loading="lazy" '
            f'onerror="this.remove()">'
        )
    return f"""
    <div class="card">
      {thumb}
      <div class="card-body">
        <h2><a href="../player/{piece['slug']}.html">{piece['title']}</a></h2>
        <div class="byline">{piece['composer']}, {piece['year']}</div>
        <p class="reason">{reason}</p>
      </div>
    </div>"""


def page_html(body):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Warren County / Front Royal local connections — Forgotten Staves</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="canonical" href="https://lewismoten.github.io/forgotten-staves/category/local-connections.html">
{HEAD_FONT_LINK}
<style>{STYLE}</style>
</head>
<body>
{body}
<div class="repo-links">
  <p><a href="index.html">&larr; All categories</a> ·
  <a href="../index.html">Back to all pieces</a> ·
  Source: <a href="https://github.com/lewismoten/forgotten-staves">github.com/lewismoten/forgotten-staves</a> (MIT)</p>
</div>
</body>
</html>
"""


def generate():
    catalog = load_catalog()
    by_slug = {p["slug"]: p for p in catalog}
    connections = load_connections()

    cards = []
    for entry in connections:
        slug = entry.get("slug")
        reason = entry.get("reason", "")
        piece = by_slug.get(slug)
        if not piece:
            print(f"WARNING: local-connections.json has slug '{slug}' not found "
                  f"in catalog.json -- skipped (not yet transcribed/published?)")
            continue
        cards.append(card_html(piece, reason))

    os.makedirs(OUT_DIR, exist_ok=True)

    if cards:
        list_html = f"""
  <p>{len(cards)} piece{'s' if len(cards) != 1 else ''} with a verified Warren County / Front Royal connection:</p>
  {''.join(cards)}
"""
    else:
        # Ship a clear, honest "coming soon" state -- do NOT fabricate a
        # piece count or imply more is here than actually is.
        list_html = """
  <div class="coming-soon">
    No pieces in this category yet. The first piece with a verified Warren
    County / Front Royal connection ("The Baton Rouge Grand March and Quick
    Step," composer Charles Eckardt -- a Front Royal music teacher,
    1860-65) has been identified as a candidate but not yet transcribed.
    This page will populate as that and any future local-connection
    pieces are transcribed and published.
  </div>
"""

    body = f"""
  <h1><span class="cat-title">Warren County / Front Royal</span></h1>
  <p class="tagline">A secondary grouping, alongside the genre categories, for pieces with a
  real, verified connection to Warren County, Virginia / Front Royal -- a composer who lived
  or taught there, a dedicatee from there, or similar. This is not a genre; a piece listed
  here also appears under its own genre category.</p>
  <div class="cat-blurb">
    <p>Most pieces in this collection are here simply because they're obscure public-domain
    sheet music worth bringing back to sound -- no local tie is required or implied for the
    collection as a whole. This page exists specifically for the handful that DO have a real,
    independently-verified connection to this project's own home area.</p>
  </div>
  {list_html}
"""

    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(page_html(body))

    print(f"Wrote {OUT_PATH} ({len(cards)} of {len(connections)} logged connections "
          f"resolved to a live catalog entry)")


if __name__ == "__main__":
    generate()

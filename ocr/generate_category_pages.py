#!/usr/bin/env python3
"""Generates category index + per-category pages from catalog.json.

Run after catalog.json changes (new piece added): `python3
ocr/generate_category_pages.py`. Writes category/index.html and
category/<category-slug>.html, in the same plain-HTML, no-build-step style
as player/*.html (no templating engine, just an f-string). Also writes
category/categories.json (slug -> category name) so other tooling -- the
PDF generator included -- can group pieces by category without
re-deriving the mapping.

CATEGORY assignment rule: each piece's PRIMARY category is the genre word
actually printed in its own title (Galop, Polka, March, Quickstep, Waltz,
Quadrille, Schottische, Gavotte, Mazurka), not a guess from its musical
form -- these 19th-century publishers used those words deliberately and
consistently, and the project already treats printed text as a source of
truth elsewhere (see e.g. provenance.json's `form` field, which is
usually consistent with the title's genre word). A few titles name two
genres (e.g. "Grand March Polka", "Winchester Storm March Galop",
"Bijou Waltz-Quadrille") -- these get ONE primary category (documented
per-piece below with a one-line reason) plus a secondary mention in that
category's own description, rather than appearing twice in the nav.
"Arkansas Traveller: Introduction and Easy Variations" isn't a dance at
all -- it's a theme-and-variations teaching/showpiece piece, so it gets
its own "Variations" category rather than being forced into a dance genre
it doesn't belong to.

IMPORTANT for future maintainers/agents: when you add a new piece to
catalog.json, add its slug to PIECE_CATEGORY below (or it will be silently
omitted from every category page -- this script does NOT guess a category
for an unmapped slug, it skips it and prints a warning so the gap is
visible rather than hidden).
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from featured_pieces import FEATURED_CSS, featured_section_html

CATALOG_PATH = "catalog.json"
OUT_DIR = "category"

CATEGORIES = {
    "galop": {
        "name": "Galop",
        "blurb": (
            "A breathless, leaping 2/4 ballroom dance that swept out of Germany and "
            "Bohemia in the 1820s and became a Parisian and Viennese ballroom craze, "
            "then a staple of American parlor sheet music by the mid-to-late 1800s."
        ),
        "features": (
            "Brisk tempo (often marked \u201cAllegro\u201d or \u201cTempo di Galop\u201d), a bouncy "
            "galloping chass\u00e9 step that gives the dance its name, simple 2/4 meter, "
            "usually a contrasting Trio section that returns to the opening Galop via "
            "Da Capo, and a bold, \u201cbrilliant\u201d dynamic character throughout."
        ),
        "settings": (
            "Traditionally the final, most energetic dance of a formal ball program "
            "(often literally billed as \u201cthe last galop\u201d of the evening); also printed "
            "by the hundreds as cheap, accessible parlor-piano sheet music, and a natural "
            "fit for circus and variety-show accompaniment thanks to its breathless pace."
        ),
    },
    "polka": {
        "name": "Polka",
        "blurb": (
            "A lively couple dance in 2/4 time that originated in Bohemia in the 1830s "
            "and became a ballroom sensation across Europe and America within a decade."
        ),
        "features": (
            "A characteristic hop-step-close-step dance pattern, moderate-to-brisk tempo, "
            "simple song form (commonly A-A-B-B-Trio-D.C.), and a cheerful, straightforward "
            "melodic character -- less frantic than a galop, less stately than a march."
        ),
        "settings": (
            "Social and ballroom dancing, and parlor entertainment at home; publishers "
            "frequently named polkas after a person, address, or occasion being "
            "celebrated (several pieces in this collection do exactly that)."
        ),
    },
    "march": {
        "name": "March",
        "blurb": (
            "Music in strict, steady duple or compound meter, written originally for "
            "troops marching in step but equally at home by the 19th century as a "
            "concert and parlor genre marking patriotic, military, or civic occasions."
        ),
        "features": (
            "Strong, regular accentuation suited to a marching pace (often marked "
            "\u201cMarziale\u201d or similar), usually a central Trio section in a contrasting "
            "key, and frequent dedication to a specific military unit, campaign, ship, "
            "or public figure named right on the title page."
        ),
        "settings": (
            "Parades, civic ceremonies, and political campaigns (several marches here "
            "honor specific military units or figures of their day), alongside everyday "
            "use as home piano repertoire."
        ),
    },
    "quickstep": {
        "name": "Quickstep",
        "blurb": (
            "A brisk march/dance hybrid in 2/4 or 6/8, faster than a standard march, "
            "tied to quick-time military marching and later to an energetic ballroom "
            "dance of the same name."
        ),
        "features": (
            "A sprightly tempo and march-like rhythmic drive paired with more dance-like "
            "melodic phrasing than a straight march -- splitting the difference between "
            "the two genres."
        ),
        "settings": (
            "Military drill and parade, and as energetic parlor or ballroom showpieces."
        ),
    },
    "waltz": {
        "name": "Waltz",
        "blurb": (
            "The archetypal 19th-century ballroom dance in 3/4 time, of Austrian and "
            "German origin, that became the dominant couple dance of the Victorian era."
        ),
        "features": (
            "Smooth triple meter built for a turning, gliding step, lyrical melodic "
            "writing, and often a multi-section form (introduction, several waltz "
            "strains, sometimes a closing coda)."
        ),
        "settings": (
            "The emotional centerpiece of a formal ball, and equally popular for private "
            "parlor dancing at home; frequently dedicated to friendship, romance, or "
            "comradeship, as with this collection's own waltz."
        ),
    },
    "quadrille": {
        "name": "Quadrille",
        "blurb": (
            "A square-dance form for four couples, danced as a set sequence of named "
            "figures, each figure often borrowing the meter and character of a different "
            "dance (a waltz, a galop, a march) arranged for that one figure."
        ),
        "features": (
            "Multiple distinct, internally-repeated \u201cfigures\u201d within one piece of sheet "
            "music, changing meter and key signature figure to figure, typically ending "
            "with a Finale section."
        ),
        "settings": (
            "Formal balls, where a complete quadrille set structured an entire segment "
            "of the evening's dancing -- unlike the single-dance pieces most of this "
            "collection represents."
        ),
    },
    "schottische": {
        "name": "Schottische",
        "blurb": (
            "A partnered round dance in 4/4 time, related to the polka but at a more "
            "moderate tempo, fashionable in ballrooms from the 1850s onward -- despite "
            "the name, more a German/Bohemian ballroom import than a Scottish dance."
        ),
        "features": (
            "A moderate, \u201cwalking\u201d tempo, a hop-step dance pattern, and a gently "
            "lyrical character -- calmer and less frantic than the polka or galop it's "
            "often programmed alongside, usually built from several repeated strains."
        ),
        "settings": (
            "Ballroom and parlor dancing, often serving as a calmer contrast to the "
            "faster dances on the same ball program."
        ),
    },
    "gavotte": {
        "name": "Gavotte",
        "blurb": (
            "An elegant French court dance in moderate 4/4 time, originally Baroque, "
            "revived in the 19th century as a genteel, deliberately old-fashioned-"
            "flavored parlor and concert genre."
        ),
        "features": (
            "A moderate tempo, phrases that characteristically begin mid-measure (on "
            "the half-bar, a Baroque-derived fingerprint), a graceful rather than "
            "boisterous character, and often a musette-like contrasting middle section."
        ),
        "settings": (
            "Genteel parlor performance, and theatrical or ballroom scenes deliberately "
            "evoking an earlier, more refined era."
        ),
    },
    "mazurka": {
        "name": "Mazurka",
        "blurb": (
            "A Polish folk-derived dance in triple meter, carried into mainstream "
            "European and American ballrooms partly on the fame of Chopin's concert "
            "mazurkas."
        ),
        "features": (
            "3/4 time with a characteristic accent often falling on the second or third "
            "beat rather than the first (unlike a waltz's strong downbeat), a proud, "
            "somewhat rustic character, and frequent modal or chromatic color."
        ),
        "settings": (
            "Ballroom dancing and parlor/concert performance as a slightly more "
            "\u201cexotic\u201d alternative to the ubiquitous waltz; multi-nation dance "
            "anthologies of the period often included one to represent Poland, as with "
            "this collection's own example."
        ),
    },
    "variations": {
        "name": "Variations",
        "blurb": (
            "Not a dance at all but a concert and parlor showpiece genre: a simple, "
            "often already-familiar theme, followed by a set of variations that "
            "progressively display technical figuration while the underlying tune "
            "stays recognizable."
        ),
        "features": (
            "A plain statement of the theme, then increasingly elaborate variations "
            "(scales, triplets, ornamental passagework) layered over the same harmonic "
            "skeleton, often building to a showier final variation."
        ),
        "settings": (
            "Home piano instruction and parlor recitals -- a format well suited to "
            "teaching a student progressively harder figuration on a tune they already "
            "know by ear."
        ),
    },
}

# slug -> (category key, one-line reason -- required for every hybrid-titled
# piece so a future maintainer can see why it landed where it did, not just
# that it did).
PIECE_CATEGORY = {
    "over-the-fence-is-out-waltz": ("waltz", None),
    "temple-cup-march": ("march", None),
    "argus-galop": ("galop", None),
    "un-de-plus-galop": ("galop", None),
    "circus-galop": ("galop", None),
    "climax-galop": ("galop", None),
    "fame-quickstep": ("quickstep", None),
    "devils-blast-galop": ("galop", None),
    "sounds-from-the-sea-shore-galop": ("galop", None),
    "chilperic-galop": ("galop", None),
    "comrades-waltz": ("waltz", None),
    "zachary-taylors-grand-march-polka": (
        "march",
        "titled \u201cGrand March Polka\u201d \u2014 \u201cMarch\u201d leads the title, so it's filed as a "
        "march with a polka-like trio, not duplicated into both lists.",
    ),
    "gramercy-park-polka": ("polka", None),
    "mountain-echo-quickstep": ("quickstep", None),
    "mountain-echo-galop": ("galop", None),
    "arkansas-traveller-iucho-variations": ("variations", None),
    "river-side-schottische": ("schottische", None),
    "young-pupils-second-galop": ("galop", None),
    "daisy-chain-galop": ("galop", None),
    "el-dorado-polka": ("polka", None),
    "clicquot-galop": ("galop", None),
    "light-fantastic-galop": ("galop", None),
    "magic-polka": ("polka", None),
    "key-west-march": ("march", None),
    "madges-polka": ("polka", None),
    "picadilly-galop": ("galop", None),
    "winchester-storm-march-galop": (
        "galop",
        "titled \u201cMarch Galop\u201d \u2014 \u201cGalop\u201d is the title's final, defining word and "
        "the piece is a continuous galop in form, so it's filed here rather than "
        "under March.",
    ),
    "carnival-march-brillante": ("march", None),
    "fifth-avenue-galop": ("galop", None),
    "belles-of-the-kitchen-galop": ("galop", None),
    "our-watch-galop": ("galop", None),
    "night-spirit-polka": ("polka", None),
    "friendship-galop": ("galop", None),
    "company-b-galop": ("galop", None),
    "vim-galop": ("galop", None),
    "off-for-school-galop": ("galop", None),
    "evening-star-march": ("march", None),
    "bijou-waltz-quadrille": (
        "quadrille",
        "titled \u201cWaltz-Quadrille\u201d \u2014 filed as a quadrille since its defining "
        "structure is 3 numbered figures + Finale + Coda, the quadrille form; the "
        "individual figures borrow waltz/galop meters internally.",
    ),
    "butterflys-wooing-gavotte": ("gavotte", None),
    "dragoons-march": (
        "march",
        "subtitled \u201cTwo Step\u201d on the cover, but \u201cMarch\u201d leads the main title and "
        "the piece is a continuous 6/8 march in form.",
    ),
    "mazurka-op-58": ("mazurka", None),
    "nestor-march": ("march", None),
}

NAV_ORDER = [
    "galop", "polka", "march", "quickstep", "waltz", "quadrille",
    "schottische", "gavotte", "mazurka", "variations",
]

STYLE = """
  body { font-family: Georgia, 'Times New Roman', serif; max-width: 900px; margin: 2rem auto; padding: 0 1rem; color: #1a1a1a; background: #fbfaf7; }
  h1 { font-size: 1.8rem; margin-bottom: 0.2rem; }
  h1 .cat-title { font-family: 'Rye', Georgia, serif; letter-spacing: 0.02em; }
  .tagline { color: #555; margin-top: 0; }
  a { color: #7a3b2e; }
  .cat-blurb { background: #fff; border: 1px solid #ddd; border-radius: 6px; padding: 1rem 1.2rem; margin: 1.2rem 0; }
  .cat-blurb dt { font-weight: bold; margin-top: 0.7rem; color: #7a3b2e; }
  .cat-blurb dd { margin: 0.2rem 0 0; }
  .card { display: flex; gap: 1rem; border: 1px solid #ddd; border-radius: 6px; padding: 1rem 1.2rem; margin-bottom: 1rem; background: #fff; }
  .card:hover { box-shadow: 0 2px 8px rgba(0,0,0,0.12); }
  .card .cover-thumb { width: 84px; height: auto; display: block; border: 1px solid #ccc; border-radius: 3px; background: #f3f1ea; }
  .card h2 { margin: 0 0 0.2rem; font-size: 1.15rem; }
  .card h2 a { text-decoration: none; }
  .card h2 a:hover { text-decoration: underline; }
  .card .byline { color: #7a3b2e; font-size: 0.88rem; margin-bottom: 0.4rem; }
  .cat-nav { margin: 1.2rem 0; font-size: 0.95rem; }
  .cat-nav a { margin-right: 1rem; }
  .cat-index-list { list-style: none; padding: 0; }
  .cat-index-list li { border: 1px solid #ddd; border-radius: 6px; padding: 1rem 1.2rem; margin-bottom: 1rem; background: #fff; }
  .cat-index-list h2 { margin: 0 0 0.3rem; }
  .cat-index-list .count { color: #7a3b2e; font-size: 0.9rem; }
  .repo-links { margin-top: 2.5rem; font-size: 0.85rem; color: #555; border-top: 1px solid #ddd; padding-top: 1rem; }
""" + FEATURED_CSS

HEAD_FONT_LINK = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
    '<link href="https://fonts.googleapis.com/css2?family=Rye&display=swap" rel="stylesheet">'
)


def load_catalog():
    with open(CATALOG_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def build_groups(catalog):
    by_slug = {p["slug"]: p for p in catalog}
    groups = {k: [] for k in CATEGORIES}
    for slug, (cat_key, _reason) in PIECE_CATEGORY.items():
        piece = by_slug.get(slug)
        if not piece:
            print(f"WARNING: PIECE_CATEGORY has slug '{slug}' not found in catalog.json -- skipped")
            continue
        groups[cat_key].append(piece)
    for slug in by_slug:
        if slug not in PIECE_CATEGORY:
            print(f"WARNING: '{slug}' is in catalog.json but has no entry in PIECE_CATEGORY -- "
                  f"omitted from every category page. Add it to ocr/generate_category_pages.py.")
    for cat_key, pieces in groups.items():
        pieces.sort(key=lambda p: (p.get("year") or 0, p["title"]))
    return groups


def card_html(piece):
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
        <div class="desc">{piece.get('description', '')}</div>
      </div>
    </div>"""


def nav_html(current=None):
    links = []
    for key in NAV_ORDER:
        label = CATEGORIES[key]["name"]
        if key == current:
            links.append(f"<strong>{label}</strong>")
        else:
            links.append(f'<a href="{key}.html">{label}</a>')
    return f'<div class="cat-nav"><a href="index.html">All categories</a> · {" · ".join(links)}</div>'


def page_html(title, body, canonical):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title} — Forgotten Staves</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="canonical" href="{canonical}">
{HEAD_FONT_LINK}
<style>{STYLE}</style>
</head>
<body>
{body}
<div class="repo-links">
  <p><a href="../index.html">&larr; Back to all pieces</a> ·
  Source: <a href="https://github.com/lewismoten/forgotten-staves">github.com/lewismoten/forgotten-staves</a> (MIT)</p>
</div>
</body>
</html>
"""


def generate():
    catalog = load_catalog()
    groups = build_groups(catalog)
    os.makedirs(OUT_DIR, exist_ok=True)

    index_items = []
    for key in NAV_ORDER:
        info = CATEGORIES[key]
        pieces = groups[key]
        index_items.append(
            f'<li><h2><a href="{key}.html">{info["name"]}</a></h2>'
            f'<div class="count">{len(pieces)} piece{"s" if len(pieces) != 1 else ""}</div>'
            f'<p>{info["blurb"]}</p></li>'
        )
    index_body = f"""
  <h1>Browse by category</h1>
  <p class="tagline">Every piece grouped by its own printed genre — what kind of music it is,
  what to listen for, and where it would have been played or danced.</p>
  {featured_section_html(catalog, player_href_prefix="../")}
  <ul class="cat-index-list">
    {''.join(index_items)}
  </ul>
  <p><a href="local-connections.html">Warren County / Front Royal local connections</a> — pieces with a verified real-world tie to this project's own home area (coming soon: no pieces transcribed yet).</p>
"""
    with open(os.path.join(OUT_DIR, "index.html"), "w", encoding="utf-8") as f:
        f.write(page_html(
            "Categories",
            index_body,
            "https://lewismoten.github.io/forgotten-staves/category/index.html",
        ))

    for key in NAV_ORDER:
        info = CATEGORIES[key]
        pieces = groups[key]
        cards = "\n".join(card_html(p) for p in pieces)
        body = f"""
  <h1><span class="cat-title">{info['name']}</span></h1>
  {nav_html(current=key)}
  <div class="cat-blurb">
    <dt>What it is</dt><dd>{info['blurb']}</dd>
    <dt>Distinctive features</dt><dd>{info['features']}</dd>
    <dt>Typical settings</dt><dd>{info['settings']}</dd>
  </div>
  <p>{len(pieces)} piece{'s' if len(pieces) != 1 else ''} in this collection:</p>
  {cards}
"""
        with open(os.path.join(OUT_DIR, f"{key}.html"), "w", encoding="utf-8") as f:
            f.write(page_html(
                info["name"],
                body,
                f"https://lewismoten.github.io/forgotten-staves/category/{key}.html",
            ))

    with open(os.path.join(OUT_DIR, "categories.json"), "w", encoding="utf-8") as f:
        json.dump(
            {slug: cat_key for slug, (cat_key, _reason) in PIECE_CATEGORY.items()},
            f,
            indent=2,
        )

    total = sum(len(v) for v in groups.values())
    print(f"Wrote category/index.html + {len(NAV_ORDER)} category pages + categories.json "
          f"({total} of {len(catalog)} catalog pieces categorized)")


if __name__ == "__main__":
    generate()

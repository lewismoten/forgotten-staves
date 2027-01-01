#!/usr/bin/env python3
"""Generate a static, SEO- and archive-friendly HTML page per catalog piece.

Why this exists: the original player/index.html?piece=<slug> pattern is a
single shared template -- every piece's page has the exact same <title>,
no per-piece meta description, no Open Graph/structured data, and its
actual content (title, composer, audio file link) only appears after JS
runs and fetches catalog.json. That's invisible to crawlers/bots that
don't execute JS (most share-link preview generators, many archival
crawlers, some search engines) and gives nothing per-piece for SEO.

This script reads catalog.json and, for each piece, writes
player/<slug>.html: a copy of player/index.html's live page (same
controls, same player/js/main.js -- nothing about the interactive
experience changes) with:
  - a real per-piece <title> and <meta name="description">
  - Open Graph + Twitter Card tags (title, description, type=music.song,
    image=cover thumbnail, audio=<slug>.mid, url)
  - a JSON-LD schema.org MusicComposition + MusicRecording block, with an
    associatedMedia AudioObject pointing at the real, downloadable
    <slug>.mid -- this is the concrete signal a preservation
    crawler (e.g. Internet Archive's) or a rich-results search engine
    needs to identify "there is an audio artifact here worth saving",
    without running any JS.
  - a <body data-piece="<slug>"> attribute so player/js/main.js knows
    which piece to load without needing a ?piece= query string (see
    main.js's loadAndRender(), which checks this first).
  - a static "Files" list with plain <a href> links to the MIDI, the
    combined MusicXML, provenance.json, and notes.md -- all real files
    already in the repo, now crawlable without JS (JS still also adds a
    couple of these dynamically inside #provenance for in-page
    wording/flow; the static copy here exists purely so a non-JS crawler
    sees them too).

These files live at player/<slug>.html (flat, same directory as
player/index.html) rather than player/<slug>/index.html specifically so
every relative path in the existing shared template (js/..., ../catalog.json,
../index.html, ../interpretations/...) keeps working unchanged -- no path
rewriting needed, the generated page is genuinely just index.html's markup
plus a <head> swap and one small </body> addition.

Usage: python3 ocr/generate_piece_pages.py
Run after any change to catalog.json or player/index.html's live template.
"""
import html
import json
import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
TEMPLATE_PATH = REPO_ROOT / "player" / "index.html"
CATALOG_PATH = REPO_ROOT / "catalog.json"
SITE_BASE_URL = "https://lewismoten.github.io/forgotten-staves"


def esc(s):
    return html.escape(str(s), quote=True)


def build_head_block(piece):
    slug = piece["slug"]
    title = f"{piece['title']} ({piece['year']}) — Forgotten Staves"
    desc = piece["description"]
    page_url = f"{SITE_BASE_URL}/player/{slug}.html"
    midi_url = f"{SITE_BASE_URL}/interpretations/{slug}/{slug}.mid"
    musicxml_url = f"{SITE_BASE_URL}/interpretations/{slug}/{slug}-combined.musicxml"
    pdf_url = f"{SITE_BASE_URL}/interpretations/{slug}/{slug}.pdf"
    cover_url = (
        f"{SITE_BASE_URL}/{piece['cover_thumbnail']}"
        if piece.get("cover_thumbnail")
        else None
    )

    json_ld = {
        "@context": "https://schema.org",
        "@type": "MusicComposition",
        "name": piece["title"],
        "composer": {"@type": "Person", "name": piece["composer"]},
        "dateCreated": str(piece["year"]),
        "description": desc,
        "sameAs": piece["source_url"],
        "url": page_url,
        "recordedAs": {
            "@type": "MusicRecording",
            "name": f"{piece['title']} — OCR transcription playback",
            "byArtist": {"@type": "Organization", "name": "Forgotten Staves"},
            "associatedMedia": {
                "@type": "AudioObject",
                "contentUrl": midi_url,
                "encodingFormat": "audio/midi",
                "name": f"{piece['title']} — MIDI transcription",
            },
        },
    }

    lines = [
        f'<meta name="description" content="{esc(desc)}">',
        f'<link rel="canonical" href="{esc(page_url)}">',
        f'<meta property="og:title" content="{esc(title)}">',
        f'<meta property="og:description" content="{esc(desc)}">',
        '<meta property="og:type" content="music.song">',
        f'<meta property="og:url" content="{esc(page_url)}">',
        f'<meta property="og:audio" content="{esc(midi_url)}">',
        '<meta property="og:audio:type" content="audio/midi">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{esc(title)}">',
        f'<meta name="twitter:description" content="{esc(desc)}">',
    ]
    if cover_url:
        lines.append(f'<meta property="og:image" content="{esc(cover_url)}">')
        lines.append(f'<meta name="twitter:image" content="{esc(cover_url)}">')
    lines.append(
        '<script type="application/ld+json">'
        + json.dumps(json_ld, indent=2).replace("</", "<\\/")
        + "</script>"
    )
    return "\n".join(lines), midi_url, musicxml_url, pdf_url


def build_static_files_block(piece, midi_url, musicxml_url, pdf_url):
    slug = piece["slug"]
    return f"""
  <div class="static-files" id="static-files">
    <p>Files for this piece:
    <a href="../interpretations/{esc(slug)}/{esc(slug)}.mid">{esc(slug)}.mid</a> ·
    <a href="../interpretations/{esc(slug)}/{esc(slug)}-combined.musicxml">{esc(slug)}-combined.musicxml</a> ·
    <a href="{esc(pdf_url)}">{esc(slug)}.pdf</a> (title page, back-story + credits, engraved sheet music) ·
    <a href="../interpretations/{esc(slug)}/provenance.json">provenance.json</a> ·
    <a href="../interpretations/{esc(slug)}/notes.md">notes.md</a></p>
  </div>"""


def build_sitemap(catalog):
    """Plain sitemap.xml (standard page-discovery protocol, not the image/
    video sitemap extensions) listing the homepage and every piece page.
    Direct asset links (MIDI/MusicXML/provenance.json) aren't listed here
    -- they're reachable via the static <a href> block generate_piece_pages
    already writes into every piece page, and a sitemap entry is meant for
    HTML pages, not arbitrary binary files. robots.txt points crawlers at
    this file and explicitly allows the whole site."""
    urls = [(f"{SITE_BASE_URL}/index.html", None)]
    for piece in catalog:
        urls.append((f"{SITE_BASE_URL}/player/{piece['slug']}.html", None))
    lines = ['<?xml version="1.0" encoding="UTF-8"?>']
    lines.append('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">')
    for loc, lastmod in urls:
        lines.append("  <url>")
        lines.append(f"    <loc>{esc(loc)}</loc>")
        if lastmod:
            lines.append(f"    <lastmod>{esc(lastmod)}</lastmod>")
        lines.append("  </url>")
    lines.append("</urlset>")
    return "\n".join(lines) + "\n"


def main():
    template = TEMPLATE_PATH.read_text(encoding="utf-8")
    catalog = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))

    # The shared template's generic head block: everything from <title> up
    # to (not including) the closing </head>'s preceding </style> is kept;
    # only the few lines below are swapped per piece. Matching these two
    # specific tags keeps this script resilient to style-block edits.
    head_pattern = re.compile(
        r"<title>.*?</title>\n<meta name=\"viewport\"[^>]*>", re.S
    )

    written = []
    for piece in catalog:
        slug = piece["slug"]
        head_block, midi_url, musicxml_url, pdf_url = build_head_block(piece)
        new_head = (
            f'<title>{esc(piece["title"])} ({piece["year"]}) — Forgotten Staves</title>\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            + head_block
        )
        # Use a replacement FUNCTION, not a string -- re.sub interprets
        # backslashes in a string replacement as group references, and the
        # JSON-LD block contains plenty (\u2014 em dashes, \/ from the
        # </script>-escaping above).
        page = head_pattern.sub(lambda _m: new_head, template, count=1)
        page = page.replace("<body>", f'<body data-piece="{esc(slug)}">', 1)
        static_block = build_static_files_block(piece, midi_url, musicxml_url, pdf_url)
        page = page.replace("</body>", static_block + "\n</body>", 1)

        out_path = REPO_ROOT / "player" / f"{slug}.html"
        out_path.write_text(page, encoding="utf-8")
        written.append(out_path)

    print(f"Wrote {len(written)} static piece pages:")
    for p in written:
        print(" ", p.relative_to(REPO_ROOT))

    sitemap_path = REPO_ROOT / "sitemap.xml"
    sitemap_path.write_text(build_sitemap(catalog), encoding="utf-8")
    print(f"Wrote {sitemap_path.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()

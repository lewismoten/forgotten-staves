#!/usr/bin/env python3
"""Generates how-it-was-made.html -- a standalone, visitor-facing
background page explaining how 19th-century sheet music covers and
notation were actually produced (engraving, lithography, hand-punched
notation, proof-pulling, and retail sheet-music shops).

This is a general-interest page, not a per-piece page: it does not
describe this project's own pipeline or process, it describes the
historical print-production process the pieces in this catalog were
originally made by. Keep the prose here visitor-friendly and about the
1800s subject matter -- no "agents did X" / internal-dev-process
narration, same rule as everywhere else visitor-facing in this repo.

Illustrated with six images vendored in assets/how-it-was-made/ -- see
that folder's README.md for full provenance. EVERY image on this page
must be captioned, plainly and every time, as a modern AI-generated
illustration made for this project, not a historical photograph or a
real period engraving/lithograph. That caption text is the exact thing
that gets spot-checked for honesty, so do not soften or drop it if this
script is edited later.

This script only writes how-it-was-made.html. It does not touch
catalog.json, any player/<slug>.html page, or any piece's PDF -- purely
additive, same as ocr/generate_local_connections_page.py.

Run: python3 ocr/generate_how_it_was_made_page.py
"""
import os

OUT_PATH = "how-it-was-made.html"
ASSET_DIR = "assets/how-it-was-made"

HEAD_FONT_LINK = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
    '<link href="https://fonts.googleapis.com/css2?family=Rye&display=swap" rel="stylesheet">'
)

# Same palette/class names as index.html and category/*.html -- reusing
# the established house style rather than inventing a new one.
STYLE = """
  body { font-family: Georgia, 'Times New Roman', serif; max-width: 900px; margin: 2rem auto; padding: 0 1rem; color: #1a1a1a; background: #fbfaf7; }
  h1 { font-size: 1.8rem; margin-bottom: 0.2rem; }
  h1 .page-title { font-family: 'Rye', Georgia, serif; letter-spacing: 0.02em; }
  h2 { font-size: 1.25rem; margin-top: 2.2rem; color: #4a2a1a; }
  .tagline { color: #555; margin-top: 0; }
  a { color: #7a3b2e; }
  .disclaimer { background: #fff7e6; border: 1px solid #e0c98a; border-radius: 6px; padding: 0.8rem 1rem; margin: 1.2rem 0; font-size: 0.92rem; color: #5a4a20; }
  .disclaimer strong { color: #7a3b2e; }
  .step { display: flex; gap: 1.4rem; align-items: flex-start; margin: 1.6rem 0; }
  .step img { width: 340px; max-width: 42%; height: auto; border: 1px solid #ccc; border-radius: 4px; background: #fff; flex: 0 0 auto; }
  .step .step-body { flex: 1; min-width: 0; }
  .step .step-body p { margin: 0 0 0.6rem; }
  .step figcaption, .img-caption { font-size: 0.82rem; color: #6a5a30; font-style: italic; margin: 0.4rem 0 0; }
  @media (max-width: 640px) {
    .step { flex-direction: column; }
    .step img { width: 100%; max-width: 100%; }
  }
  .repo-links { margin-top: 2.5rem; font-size: 0.85rem; color: #555; border-top: 1px solid #ddd; padding-top: 1rem; }
"""


def img_block(filename, alt, caption, step_text):
    return f"""
  <div class="step">
    <figure style="margin:0">
      <img src="{ASSET_DIR}/{filename}" alt="{alt}" loading="lazy">
      <figcaption class="img-caption">{caption}</figcaption>
    </figure>
    <div class="step-body">
      {step_text}
    </div>
  </div>"""


def build_body():
    intro = """
  <h1><span class="page-title">How it was made</span></h1>
  <p class="tagline">Before anyone could buy sheet music off a rack, someone had to draw, cut,
  punch and print it by hand. Here's roughly how a 19th-century cover and its notation actually
  got from an idea to a shop window.</p>

  <div class="disclaimer">
    <strong>The six illustrations on this page are modern, AI-generated artwork made for this
    project in 2027 — not historical photographs, scans, or real period engravings or
    lithographs.</strong> They're stylized to evoke the period process for explanatory purposes
    only. See <a href="assets/how-it-was-made/README.md">assets/how-it-was-made/README.md</a>
    for full generation details.
  </div>

  <p>Two processes dominated American sheet-music printing in the 1800s: <strong>engraving</strong>
  (cutting lines directly into a metal or stone plate) and <strong>lithography</strong> (drawing
  with a greasy crayon on a flat stone, which chemically held ink only where it was drawn). Many
  publishers used both on the same piece — an engraved, punched set of music notation paired with
  a lithographed cover illustration.</p>
"""

    step1 = img_block(
        "01-engraver.png",
        "An engraver cutting music notation into a metal plate, engraving tools nearby",
        "AI-generated illustration (not a historical photo) made for this project, "
        "depicting an engraver at work.",
        """<h2>Cutting the plate</h2>
      <p>Music engraving meant cutting or stamping notation directly into a soft metal plate
      (often pewter) in mirror image, so the plate printed right-reading. It was slow, skilled
      work done with small hand tools, and a single mistake usually meant re-cutting rather than
      erasing.</p>""",
    )

    step2 = img_block(
        "02-cover-on-stone.png",
        "An artist drawing a cover illustration directly onto a flat lithographic stone",
        "AI-generated illustration (not a historical photo) made for this project, "
        "depicting an artist drawing on a lithographic stone.",
        """<h2>Drawing the cover on stone</h2>
      <p>Cover art was usually done differently from the music itself: an artist drew straight
      onto a polished limestone slab with a greasy crayon or ink. Because the drawing and the
      lettering shared one surface, cover titles could curve, interlock, or wind through vines
      and scrollwork in ways that rigid metal type couldn't easily match.</p>""",
    )

    step3 = img_block(
        "03-punching-notes.png",
        "Hands using a hand punch and mallet to stamp noteheads into a plate",
        "AI-generated illustration (not a historical photo) made for this project, "
        "depicting notes being punched into a plate.",
        """<h2>Punching the notes</h2>
      <p>Rather than cutting every notehead by hand, engravers often used steel punches struck
      with a small mallet to stamp repeated symbols — noteheads, clefs, accidentals — quickly and
      consistently into the plate. Stems, beams, and staff lines were still cut by hand around
      the punched marks.</p>""",
    )

    step4 = img_block(
        "04-cutting-lines.png",
        "A close-up of a hand cutting fine staff lines and note stems into a plate",
        "AI-generated illustration (not a historical photo) made for this project, "
        "depicting the fine line-cutting work.",
        """<h2>Cutting the lines</h2>
      <p>The staff lines, stems, and fine ruling came from a separate, steadier pass with a
      graver or ruling tool. This close, careful work is why engraved notation so often has a
      crisp, slightly tapered look quite different from a modern printed score.</p>""",
    )

    step5 = img_block(
        "05-pulling-a-proof.png",
        "Two printers operating a hand press and hanging freshly printed sheet-music pages to dry",
        "AI-generated illustration (not a historical photo) made for this project, "
        "depicting a proof being pulled off a hand press.",
        """<h2>Pulling a proof</h2>
      <p>Once a plate or stone was finished, the shop inked it and pulled a proof sheet on a hand
      press to check for errors before committing to a full print run. Approved sheets were then
      printed in quantity and hung to dry, the same way the proof itself was checked.</p>""",
    )

    step6 = img_block(
        "06-music-shop.png",
        "A Victorian-era couple browsing sheet music in a shop window display, a pianist playing inside",
        "AI-generated illustration (not a historical photo) made for this project, "
        "depicting a sheet-music shop window display.",
        """<h2>Selling it</h2>
      <p>Finished sheets were sold through music shops, often displayed in the front window to
      catch passersby — which is part of why covers were drawn to be eye-catching rather than
      purely functional. A shop might also have a piano inside for customers to hear a new piece
      played before buying it.</p>""",
    )

    outro = """
  <p>Every piece in this catalog started life printed by some version of this process. The
  OCR/OMR pipeline that turns these old scans back into playable MIDI is a completely separate,
  modern step — see the <a href="index.html">homepage</a> for how that part works today.</p>
"""

    return intro + step1 + step2 + step3 + step4 + step5 + step6 + outro


def page_html(body):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>How it was made: engraving, lithography and sheet-music printing — Forgotten Staves</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="How 19th-century sheet music covers and notation were actually produced -- engraving, lithography, hand-punched notation, proof-pulling, and retail music shops. Illustrated with AI-generated, clearly labeled artwork made for this project.">
<link rel="canonical" href="https://lewismoten.github.io/forgotten-staves/how-it-was-made.html">
{HEAD_FONT_LINK}
<style>{STYLE}</style>
</head>
<body>
{body}
<div class="repo-links">
  <p><a href="index.html">&larr; Back to all pieces</a> ·
  Source: <a href="https://github.com/lewismoten/forgotten-staves">github.com/lewismoten/forgotten-staves</a> (MIT)</p>
</div>
</body>
</html>
"""


def generate():
    body = build_body()
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(page_html(body))
    print(f"Wrote {OUT_PATH}")


if __name__ == "__main__":
    generate()

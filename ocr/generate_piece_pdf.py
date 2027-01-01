#!/usr/bin/env python3
"""
generate_piece_pdf.py -- build a downloadable, printable PDF for one
Forgotten Staves piece: an ornate Victorian-cover title page, a back-story
page (the piece/composer history + sources, researched in provenance.json's
"story" field), then compact engraved sheet music pages.

PAGE ORDER (fixed, 2027-01-01 restructure): page 1 = title/cover, page 2
(and, for an unusually long story, page 3) = back-story, pages after that =
sheet music. This is deliberate so double-sided printing always lands the
back-story on the physical back of the title page -- never interleave
anything else between title and back-story.

DESIGN PROTOTYPE (2027-01-01): built and visually reviewed for ONE piece,
argus-galop, before being rolled out to the other 38 pieces. Parameterized
by --slug so it can be re-pointed once the look is approved, but layout
constants below (measures-per-system, systems-per-page, staff size) were
tuned by eye for this one piece's measure density and may need per-piece
tuning later -- don't assume they generalize unchanged.

BACK-STORY PAGE (added 2027-01-01): renders provenance.json's
story.paragraphs in a plain readable body serif (Times-Roman, NOT the
display 'Argus Galop' title font -- that stays reserved for the cover title only)
followed by a labeled "Sources" list, and -- only where a real, checkable
public-domain portrait/engraving of the composer could be confirmed (see
PORTRAITS dict below and ocr/assets/portraits/README.md for the exact
source/rationale per piece) -- a small portrait image with a one-line
credit. Built with reportlab's Platypus flowables (not raw canvas
drawImage/drawString calls like the title page) specifically so long
story text reliably wraps and overflows onto a genuine second back-story
page instead of being shrunk to an unreadable size or silently clipped.

Every back-story page ends with a fixed disclaimer block (horizontal rule,
smaller italic text, a plain repo link, and its own QR code) stating this
piece's MIDI/back-story text came from an automated OCR/OMR + AI-research
pipeline and inviting pencil corrections, GitHub issues, or pull requests.
This block is wrapped in a single KeepTogether flowable appended at the end
of each piece's back-story content -- if it doesn't fit under a long story
on page 2, Platypus pushes the WHOLE block (never just part of it) onto a
genuine page 3 rather than letting it run off the bottom or compressing its
type. This is a standing, required element of every back-story page, not
optional filler -- don't drop it to save space.

Third-party tools/assets used by this script, and their license:
  - LilyPond 2.24.4 (GPL-2.0-or-later) -- the real engraving tool used to
    typeset the sheet-music pages. Per this project's standing rule (see
    forgotten-staves-omr-pipeline skill, "OMR tool itself is GPL, but
    that's fine"): only LilyPond's OUTPUT (a plain PDF of engraved notes)
    ships in this repo, not LilyPond itself -- the tool runs at build time
    only. https://lilypond.org
  - LilyPond's bundled `musicxml2ly` converter (same GPL-2.0-or-later,
    same output-only rule) turns the piece's real MusicXML into LilyPond
    source, which this script then edits for compact paper/page settings.
  - music21 (BSD-3-Clause) -- used only to read the piece's MusicXML for
    metadata; not used for the final engraving (see REBUILD NOTES below
    for why the lily/midi path through music21 was abandoned for this).
  - Title-page display typeface: resolved per piece via ocr/piece_fonts.json
    (see docs/research/title-fonts-policy.md for the full policy writeup).
    Today every piece maps to the house face, 'Argus Galop' (Lewis Moten /
    Type Workshop, 2027, MIT license, github.com/lewismoten/type-workshop,
    families/argus-galop) -- a genuine engraved-lettering REVIVAL, reverse-
    engineered (via OCR/vectorization of the printed letterforms, not hand-
    drawn from scratch) from the real hand-engraved cover lettering on
    Argus Galop's own 1874 scan (the same archive.org source this project
    already cites: loc-american-sheet-mus-2023820085-argus-galop/001.jpg).
    Letters absent from that one scan are interpolated/interpreted by the
    type designer; see families/argus-galop/README.md and font.json in the
    type-workshop repo for full build/rebuild notes. `ArgusGalopTitle.ttf`
    is the primary cut used here (supports standard ligatures, contextual
    alternates, kerning; lowercase keys give small capitals; zero tracking
    recommended). Vendored into ocr/assets/fonts/ArgusGalopTitle.ttf and
    embedded as a SUBSET (only the glyphs actually used) via reportlab's
    TTFont embedding, not the full font file. Replaces an earlier
    placeholder use of Google Fonts' 'Rye' (Sorkin Type Co, SIL OFL 1.1),
    which this project no longer uses anywhere. argus-galop's own entry in
    piece_fonts.json happens to point at this same file (it IS the piece
    this font was derived from) -- every other piece falls back to it as
    the house style until/unless it gets its own matching type-workshop
    font, at which point only ocr/piece_fonts.json needs a new line.
  - Four corner-ornament SVGs, "Corner Ornament Black {Up,Down}_{Left,Right}"
    -- Wikimedia Commons, CC0 1.0 Universal (public domain dedication),
    author unknown / "dingbat fonts", uploaded 2011-10-24. See e.g.
    https://commons.wikimedia.org/wiki/File:Corner_Ornament_Black_Up_Left.svg
  - One center-divider ornament SVG, "Fleuron2-mirroredFlowers.svg" --
    Wikimedia Commons, CC0 1.0 (public domain), from the "Fleurons in SVG"
    category. https://commons.wikimedia.org/wiki/Category:Fleurons
  - qrcode (BSD) + Pillow (HPND/MIT-like) -- QR code generation/rasterizing.
  - reportlab (BSD) -- title-page PDF composition and font embedding.
  - pymupdf/PyMuPDF (AGPL-3.0 for the library itself, but again only its
    OUTPUT -- the merged final PDF bytes -- ships; the library is a
    build-time tool, same as LilyPond/Audiveris) -- used to merge the
    title page and music pages into one PDF and set /Title, /Author.
  - Composer portrait photos/engravings, ocr/assets/portraits/ -- used
    ONLY where a real, checkable public-domain source/rationale exists
    (composer died 70+ years ago AND/OR the specific image is a confirmed
    pre-1929/pre-1931 US publication, with an explicit Wikimedia Commons
    PD tag). See ocr/assets/portraits/README.md for the exact source URL
    and rationale for each portrait actually used, and which composers
    were checked and found to have no confirmable PD portrait (those
    pieces' back-story pages render without one -- never substitute a
    generic/unrelated stock image).
All four corner ornaments and the center fleuron are CC0/public domain,
so there is no attribution requirement, but the source and file names are
recorded here and in ocr/assets/ornaments/README.md for provenance.

REBUILD NOTES (why musicxml2ly, not music21's own lily writer):
music21's `score.write('lily', ...)` embeds a large number of per-note
`\\set stemRightBeamCount`/`\\with {...}` directives and, empirically,
its generated `\\score` would not respect a mid-page `\\break` as "start a
new SYSTEM on the same page" -- every manual `\\break` forced a brand new
PAGE regardless of how much blank vertical space remained (confirmed with
a minimal hand-written reproduction of the same `\\score`/`\\paper`
structure that did NOT show the bug, isolating it to something in
music21's own generated note-level markup, not a general LilyPond/
environment problem). LilyPond's own bundled `musicxml2ly` converter
produces much plainer, idiomatic LilyPond source from the same MusicXML
and does not have this problem (confirmed: its own log reports
"Finding the ideal number of pages... Fitting music on N pages" and
correctly packs multiple systems per page). Use musicxml2ly for the
engraving step; music21 is kept only for simple metadata reads elsewhere
in this pipeline.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import date, datetime, timezone

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE_BASE = "https://lewismoten.github.io/forgotten-staves"
REPO_URL = "https://github.com/lewismoten/forgotten-staves"

LILYPOND = shutil.which("lilypond") or "/usr/bin/lilypond"
MUSICXML2LY = shutil.which("musicxml2ly") or "/usr/bin/musicxml2ly"

PORTRAITS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "portraits")

# Only pieces with a real, checkable public-domain portrait/engraving of
# their composer, confirmed by direct research (see
# ocr/assets/portraits/README.md for the exact source URL + rationale for
# each). Every other slug deliberately renders its back-story page WITHOUT
# a portrait -- do not add a generic/unrelated stand-in image here.
PORTRAITS = {
    "el-dorado-polka": {
        "filename": "john-hill-hewitt-1852.jpg",
        "caption": "John Hill Hewitt, c. 1852 engraving (Wikimedia Commons, "
                   "public domain; Henry Mcaffrey, Baltimore, publisher).",
    },
    "off-for-school-galop": {
        "filename": "thomas-westendorf-1880.jpg",
        "caption": "Thomas Payne Westendorf, 1880 (Wikimedia Commons, public "
                   "domain; published pre-1931).",
    },
    "comrades-waltz": {
        "filename": "felix-mcglennon-1897.jpg",
        "caption": "Felix McGlennon, 1897 (New York Public Library Digital "
                   "Collections via Wikimedia Commons, public domain).",
    },
}


# --------------------------------------------------------------------------
# Provenance / git metadata
# --------------------------------------------------------------------------

def load_provenance(slug):
    path = os.path.join(REPO_ROOT, "interpretations", slug, "provenance.json")
    with open(path) as f:
        return json.load(f)


def git_dates(slug):
    """Return (initial_transcription_date, latest_revision_date) as ISO
    strings, read from real git history -- never invented."""
    piece_dir = os.path.join("interpretations", slug)

    def run(args):
        r = subprocess.run(
            ["git", "log", "--format=%ad", "--date=short"] + args,
            cwd=REPO_ROOT, capture_output=True, text=True, check=True,
        )
        lines = [l for l in r.stdout.strip().splitlines() if l]
        return lines

    all_dates = run(["--", piece_dir])
    if not all_dates:
        raise RuntimeError(f"No git history found for {piece_dir}")
    latest = all_dates[0]
    initial = all_dates[-1]
    return initial, latest


def tools_used(provenance):
    """Report exactly what this SPECIFIC piece's provenance says was used
    -- never assume a standard tool list."""
    tools = []
    omr = provenance.get("omr") or {}
    if omr.get("tool"):
        status = ""
        if "external_review_replacement_2027_01_01" in provenance:
            status = " (initial pass; superseded, see below)"
        tools.append(f"{omr['tool']} {omr.get('version', '')}{status}".strip())
    ext = provenance.get("external_review_replacement_2027_01_01")
    if ext:
        what = ext.get("what_happened", "")
        # Record exactly what provenance.json says, not an assumed label --
        # per this piece's own record it was "ChatGPT (Astra 6.3)" doing
        # an independent manual transcription, not OMR.
        m = re.search(r"(ChatGPT \(Astra[^)]*\)|local codex exec[^.,]*)", what)
        label = m.group(0) if m else "ChatGPT/Astra (see provenance.json)"
        tools.append(f"{label} -- final shipped transcription")
    return tools


# --------------------------------------------------------------------------
# QR codes
# --------------------------------------------------------------------------

def make_qr(url, out_path, box_size=4):
    import qrcode
    qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=box_size, border=2)
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white").convert("L")
    img.save(out_path, optimize=True)
    return out_path


def verify_qr(png_path, expected_url):
    from pyzbar.pyzbar import decode
    from PIL import Image
    results = decode(Image.open(png_path))
    if not results:
        raise RuntimeError(f"QR at {png_path} did not decode at all")
    got = results[0].data.decode("utf-8")
    if got != expected_url:
        raise RuntimeError(f"QR at {png_path} decoded to {got!r}, expected {expected_url!r}")
    return got


# --------------------------------------------------------------------------
# Ornament rasterization
# --------------------------------------------------------------------------

ORNAMENTS_DIR = os.path.join(REPO_ROOT, "ocr", "assets", "ornaments")
FONTS_DIR = os.path.join(REPO_ROOT, "ocr", "assets", "fonts")
PIECE_FONTS_PATH = os.path.join(REPO_ROOT, "ocr", "piece_fonts.json")


def rasterize_svg(svg_path, out_path, width_px):
    import cairosvg
    cairosvg.svg2png(url=svg_path, write_to=out_path, output_width=width_px)
    return out_path


# --------------------------------------------------------------------------
# Per-piece title font mapping (see ocr/piece_fonts.json +
# docs/research/title-fonts-policy.md for the standing policy this
# implements). A piece only gets its OWN font here when a type-workshop
# family was literally derived from THAT piece's own cover lettering --
# every other piece falls back to house_font (today: ArgusGalopTitle,
# used as the universal house style since the PDF rollout in cb162bd).
# --------------------------------------------------------------------------

def load_piece_fonts():
    with open(PIECE_FONTS_PATH) as f:
        return json.load(f)


def resolve_title_font(slug, piece_fonts=None):
    """Return (font_entry, is_piece_specific) for slug's title page.

    font_entry always has font_id/family/file/source/derived_from.
    is_piece_specific is True only when `slug` has its own explicit entry
    in piece_fonts.json's "fonts" map (even if, as with argus-galop today,
    that entry happens to point at the same .ttf as house_font) -- it is
    False for every piece that falls back to house_font by omission, e.g.
    circus-galop, which must NOT be mapped to the unrelated 'Phonograph'
    family (that font is derived from 'The Phonograph', a different,
    not-yet-catalogued piece from the same collection)."""
    data = piece_fonts or load_piece_fonts()
    house = data["house_font"]
    entry = data["fonts"].get(slug)
    if entry is not None:
        return entry, True
    return house, False


# --------------------------------------------------------------------------
# Title page (reportlab)
# --------------------------------------------------------------------------

def build_title_page(slug, provenance, workdir, dpi_for_raster=140):
    from reportlab.pdfgen import canvas
    from reportlab.lib.pagesizes import letter
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.pdfbase import pdfmetrics
    from reportlab.lib.utils import ImageReader

    page_w, page_h = letter  # 612 x 792 pt

    font_entry, is_piece_specific_font = resolve_title_font(slug)
    title_font_path = os.path.join(FONTS_DIR, font_entry["file"])
    pdfmetrics.registerFont(TTFont(font_entry["font_id"], title_font_path))

    out_pdf = os.path.join(workdir, "title_page.pdf")
    c = canvas.Canvas(out_pdf, pagesize=letter)

    # Aged-paper background
    c.setFillColorRGB(0.975, 0.965, 0.93)
    c.rect(0, 0, page_w, page_h, fill=1, stroke=0)

    # Thin double-rule border, a bit inset from the edge
    c.setStrokeColorRGB(0.25, 0.18, 0.12)
    c.setLineWidth(1.4)
    c.rect(28, 28, page_w - 56, page_h - 56, fill=0, stroke=1)
    c.setLineWidth(0.5)
    c.rect(34, 34, page_w - 68, page_h - 68, fill=0, stroke=1)

    # Corner ornaments, rasterized from CC0 Wikimedia Commons SVGs
    corner_px = int(1.6 * dpi_for_raster)  # ~1.6in square corners
    corners = {
        "Corner_Ornament_Black_Up_Left.svg": (40, page_h - 40 - corner_px / dpi_for_raster * 72),
        "Corner_Ornament_Black_Up_Right.svg": (page_w - 40 - corner_px / dpi_for_raster * 72, page_h - 40 - corner_px / dpi_for_raster * 72),
        "Corner_Ornament_Black_Down_Left.svg": (40, 40),
        "Corner_Ornament_Black_Down_Right.svg": (page_w - 40 - corner_px / dpi_for_raster * 72, 40),
    }
    for fname, (x, y) in corners.items():
        svg_src = os.path.join(ORNAMENTS_DIR, fname)
        png_path = os.path.join(workdir, fname.replace(".svg", ".png"))
        rasterize_svg(svg_src, png_path, corner_px)
        size_pt = corner_px / dpi_for_raster * 72
        c.drawImage(ImageReader(png_path), x, y, width=size_pt, height=size_pt, mask="auto")

    # Center fleuron divider under the main title
    fleuron_png = os.path.join(workdir, "fleuron.png")
    rasterize_svg(os.path.join(ORNAMENTS_DIR, "Fleuron2-mirroredFlowers.svg"), fleuron_png, int(2.2 * dpi_for_raster))
    fl_w = 2.2 * 72
    fl_h = fl_w * (190 / 475)  # Fleuron2's native aspect ratio
    # (the large copy that used to sit at y=592, right under the title, is
    # now the small divider placed after the title is drawn below -- it
    # collided with the composer line there; kept only the one above
    # "Provenance" near the bottom of the page.)
    c.drawImage(ImageReader(fleuron_png), (page_w - fl_w) / 2, 210, width=fl_w, height=fl_h, mask="auto")

    title = provenance["title"]
    composer = provenance.get("composer", "")
    publisher = provenance.get("publisher", "")
    pub_year = provenance.get("publication_year", "")
    dedication = provenance.get("dedication", "")

    # Title, in this piece's resolved title font (piece-specific if one
    # exists, else the house display face) -- see resolve_title_font()
    c.setFillColorRGB(0.12, 0.08, 0.05)
    c.setFont(font_entry["font_id"], 46)
    c.drawCentredString(page_w / 2, 700, title.upper())

    # A small fleuron divider directly under the title, ABOVE the subtitle
    # line (sized small enough, and far enough from both, not to overlap
    # either -- a full-width copy overlapping "by <composer>" was the first
    # attempt here and visually covered the text; verified by re-rendering
    # and cropping this exact region before shipping).
    small_fl_w = 70
    small_fl_h = small_fl_w * (190 / 475)
    c.drawImage(ImageReader(fleuron_png), (page_w - small_fl_w) / 2, 675, width=small_fl_w, height=small_fl_h, mask="auto")

    c.setFont("Times-Italic", 15)
    c.drawCentredString(page_w / 2, 650, "A Galop, for the Piano-Forte")

    c.setFont("Times-Roman", 16)
    c.drawCentredString(page_w / 2, 620, f"by {composer}")

    if dedication:
        c.setFont("Times-Italic", 11)
        c.drawCentredString(page_w / 2, 592, dedication)

    # Publisher block (as printed on the original cover, per provenance.json)
    c.setFont("Times-Roman", 11)
    y = 558
    for line in [
        publisher,
        f"Entered according to Act of Congress in the year {pub_year}",
    ]:
        if line:
            c.drawCentredString(page_w / 2, y, line)
            y -= 15

    # Two-column block: this edition's web page (left) vs. original source (right)
    col_y_top = 470
    left_x = 110
    right_x = page_w - 110

    c.setFont("Times-Bold", 11)
    c.drawCentredString(left_x, col_y_top, "This Digital Edition")
    c.drawCentredString(right_x, col_y_top, "Original Source Scan")

    web_url = f"{SITE_BASE}/player/{slug}.html"
    archive_url = provenance["source"]["archive_org_url"]

    qr_web = os.path.join(workdir, "qr_web.png")
    qr_src = os.path.join(workdir, "qr_source.png")
    make_qr(web_url, qr_web, box_size=4)
    make_qr(archive_url, qr_src, box_size=4)

    qr_size = 95
    c.drawImage(ImageReader(qr_web), left_x - qr_size / 2, col_y_top - 20 - qr_size, width=qr_size, height=qr_size, mask="auto")
    c.drawImage(ImageReader(qr_src), right_x - qr_size / 2, col_y_top - 20 - qr_size, width=qr_size, height=qr_size, mask="auto")

    # Cover-thumbnail placed near the source URL/QR, as requested
    thumb_path = os.path.join(REPO_ROOT, "interpretations", slug, "cover-thumb.jpg")
    if os.path.exists(thumb_path):
        from PIL import Image
        im = Image.open(thumb_path)
        thumb_w = 62
        thumb_h = thumb_w * im.height / im.width
        c.drawImage(
            ImageReader(thumb_path),
            right_x - qr_size / 2 - thumb_w - 10,
            col_y_top - 20 - qr_size / 2 - thumb_h / 2,
            width=thumb_w, height=thumb_h, mask="auto",
        )

    c.setFont("Times-Roman", 7.5)
    c.drawCentredString(left_x, col_y_top - 20 - qr_size - 12, web_url)
    c.drawCentredString(right_x, col_y_top - 20 - qr_size - 12, archive_url[:48] + ("…" if len(archive_url) > 48 else ""))

    # Dates + tools provenance block (bottom)
    initial_date, latest_date = git_dates(slug)
    access_date = date.today().isoformat()
    tools = tools_used(provenance)

    c.setFont("Times-Bold", 9.5)
    c.drawCentredString(page_w / 2, 190, "Provenance")
    c.setFont("Times-Roman", 8.5)
    lines = [
        f"Generated/accessed: {access_date}",
        f"First transcribed: {initial_date}    \u00b7    Latest revision: {latest_date}",
        "Tools used: " + "; ".join(tools),
        "Engraving: LilyPond 2.24.4 (via musicxml2ly) from the real MusicXML transcription.",
        "Transcription source: Internet Archive / Library of Congress \u2014 public domain (pre-1929 publication).",
    ]
    yy = 172
    for line in lines:
        c.drawCentredString(page_w / 2, yy, line)
        yy -= 12

    # Ornament/font credit footer (small print, exact source + license).
    # Font credit line is generated from the SAME font_entry/is_piece_
    # specific_font used above, so it always names whichever font was
    # actually set on the title -- never hardcodes 'Argus Galop'.
    c.setFont("Times-Italic", 6.3)
    if is_piece_specific_font:
        font_credit_line = (
            f"Title lettering: \u2018{font_entry['family']}\u2019 by Lewis Moten / Type Workshop, MIT license "
            f"(github.com/lewismoten/type-workshop) \u2014 derived from {font_entry['derived_from']} (subset-embedded)."
        )
    else:
        font_credit_line = (
            f"Title lettering: this project's house display face, \u2018{font_entry['family']}\u2019 by Lewis Moten / "
            "Type Workshop, MIT license (github.com/lewismoten/type-workshop) \u2014 used here because this piece "
            f"has no matching type-workshop font of its own yet; derived from {font_entry['derived_from']} (subset-embedded)."
        )
    credit_lines = [
        "Corner flourishes & center fleuron: Wikimedia Commons, CC0 1.0 Universal (public domain) \u2014 "
        "\u201cCorner Ornament Black *.svg\u201d and \u201cFleuron2-mirroredFlowers.svg\u201d.",
        font_credit_line,
        f"This PDF: Forgotten Staves project, MIT license. See {SITE_BASE}/player/{slug}.html and provenance.json.",
    ]
    yy = 48
    for line in credit_lines:
        c.drawCentredString(page_w / 2, yy, line)
        yy -= 9

    c.showPage()
    c.save()
    return out_pdf, web_url, archive_url, qr_web, qr_src


# --------------------------------------------------------------------------
# Back-story page (reportlab Platypus: wraps/paginates real body text)
# --------------------------------------------------------------------------

def build_backstory_pdf(slug, provenance, workdir):
    """One (or, for a long story, two+) back-story page(s): the piece's
    researched story.paragraphs in plain body serif, a Sources list, an
    optional confirmed-PD composer portrait, and a fixed disclaimer+QR
    block at the end. Uses Platypus so text wraps/paginates for real
    rather than being shrunk to fit a fixed canvas."""
    from reportlab.platypus import (
        SimpleDocTemplate, Paragraph, Spacer, Image as RLImage,
        ListFlowable, ListItem, Table, TableStyle, HRFlowable, KeepTogether,
    )
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib.pagesizes import letter
    from reportlab.lib.units import inch
    from reportlab.lib import colors
    from PIL import Image as PILImage

    story_data = provenance.get("story") or {}
    paragraphs = story_data.get("paragraphs") or []
    sources = story_data.get("sources") or []
    composer = provenance.get("composer", "")
    title = provenance["title"]

    out_pdf = os.path.join(workdir, "backstory_page.pdf")
    page_w, page_h = letter

    def on_page(canvas, doc):
        canvas.saveState()
        canvas.setFillColorRGB(0.975, 0.965, 0.93)
        canvas.rect(0, 0, page_w, page_h, fill=1, stroke=0)
        canvas.setStrokeColorRGB(0.25, 0.18, 0.12)
        canvas.setLineWidth(1.0)
        canvas.rect(34, 34, page_w - 68, page_h - 68, fill=0, stroke=1)
        canvas.restoreState()

    doc = SimpleDocTemplate(
        out_pdf, pagesize=letter,
        topMargin=0.85 * inch, bottomMargin=0.7 * inch,
        leftMargin=0.95 * inch, rightMargin=0.95 * inch,
    )

    ink = colors.HexColor("#1f150c")
    heading_style = ParagraphStyle(
        "BSHeading", fontName="Times-Bold", fontSize=16, leading=19,
        alignment=1, textColor=ink, spaceAfter=3,
    )
    sub_style = ParagraphStyle(
        "BSSub", fontName="Times-Italic", fontSize=11, leading=14,
        alignment=1, textColor=ink, spaceAfter=10,
    )
    body_style = ParagraphStyle(
        # Plain readable body serif for the researched story text -- NOT
        # the display 'Rye' font, which is reserved for the cover title.
        "BSBody", fontName="Times-Roman", fontSize=11, leading=15.5,
        textColor=ink, spaceAfter=10, alignment=4,  # justified
    )
    sources_head_style = ParagraphStyle(
        "BSSourcesHead", fontName="Times-Bold", fontSize=11.5, leading=14,
        textColor=ink, spaceBefore=6, spaceAfter=6,
    )
    source_style = ParagraphStyle(
        "BSSource", fontName="Times-Italic", fontSize=9, leading=12,
        textColor=ink, spaceAfter=4,
    )
    credit_style = ParagraphStyle(
        "BSCredit", fontName="Times-Italic", fontSize=8, leading=10,
        alignment=1, textColor=ink, spaceAfter=12,
    )
    disclaimer_style = ParagraphStyle(
        "BSDisclaimer", fontName="Times-Italic", fontSize=8, leading=10.8,
        textColor=ink,
    )

    elements = [
        Paragraph("The Story Behind This Piece", heading_style),
        Paragraph(f"<i>{title}</i> &mdash; {composer}" if composer else f"<i>{title}</i>", sub_style),
    ]

    portrait = PORTRAITS.get(slug)
    if portrait:
        img_path = os.path.join(PORTRAITS_DIR, portrait["filename"])
        pim = PILImage.open(img_path)
        w, h = pim.size
        disp_w = 1.55 * inch
        disp_h = disp_w * h / w
        rl_img = RLImage(img_path, width=disp_w, height=disp_h)
        rl_img.hAlign = "CENTER"
        elements.append(rl_img)
        elements.append(Paragraph(portrait["caption"], credit_style))

    for para in paragraphs:
        elements.append(Paragraph(para, body_style))

    if sources:
        elements.append(Paragraph("Sources", sources_head_style))
        items = [ListItem(Paragraph(s, source_style), leftIndent=8) for s in sources]
        elements.append(ListFlowable(items, bulletType="bullet", leftIndent=14, bulletFontSize=8))

    # Fixed disclaimer + repo QR block, always the last element. Wrapped in
    # KeepTogether so it lands wholly on one page (pushing to a genuine
    # extra back-story page if a long story leaves no room on page 2,
    # rather than splitting or shrinking it).
    qr_repo = os.path.join(workdir, "qr_repo.png")
    make_qr(REPO_URL, qr_repo, box_size=3)
    verify_qr(qr_repo, REPO_URL)
    disclaimer_text = (
        "This MIDI arrangement and the biography above were produced by an automated "
        "pipeline (OCR/OMR scan-to-notation transcription plus AI research) and may "
        "contain errors or not exactly match the original scan. Found a mistake? Mark "
        "it up by hand on this printout, or help fix it for everyone: file an issue or "
        f"pull request at {REPO_URL}."
    )
    qr_img = RLImage(qr_repo, width=0.62 * inch, height=0.62 * inch)
    disclaimer_table = Table(
        [[Paragraph(disclaimer_text, disclaimer_style), qr_img]],
        colWidths=[doc.width - 0.75 * inch, 0.75 * inch],
    )
    disclaimer_table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
    ]))
    elements.append(KeepTogether([
        HRFlowable(width="100%", thickness=0.6, color=colors.HexColor("#40331f"),
                   spaceBefore=12, spaceAfter=6),
        disclaimer_table,
    ]))

    doc.build(elements, onFirstPage=on_page, onLaterPages=on_page)
    return out_pdf


# --------------------------------------------------------------------------
# Music engraving (musicxml2ly + lilypond), compact paper
# --------------------------------------------------------------------------

def build_music_pdf(slug, workdir, staff_size=16, line_width_mm=170,
                     measures_per_system=5, systems_per_page=5):
    xml_path = os.path.join(REPO_ROOT, "interpretations", slug, f"{slug}-combined.musicxml")
    if not os.path.exists(xml_path):
        raise FileNotFoundError(xml_path)

    ly_path = os.path.join(workdir, f"{slug}.ly")
    r = subprocess.run([MUSICXML2LY, "-o", ly_path, xml_path], capture_output=True, text=True)
    if not os.path.exists(ly_path):
        raise RuntimeError(f"musicxml2ly failed:\n{r.stderr}")

    text = open(ly_path).read()

    # Strip musicxml2ly's own \header (the ornate cover page is the real
    # title page; the music pages stay header-free) and its autoBeaming-off
    # \layout wrapper.
    text = re.sub(r"\\header \{.*?\n    \}\n", "", text, count=1, flags=re.S)
    text = re.sub(r"\\layout \{\s*\\context \{ \\Score\s*autoBeaming = ##f\s*\}\s*\}\n", "", text, count=1)

    # Drop musicxml2ly's own breaks (they mirror the ORIGINAL scan's system/
    # page layout) and re-insert our own, tuned for a compact page count.
    text = re.sub(r"\\break\b", "", text)
    text = re.sub(r"\\pageBreak\b", "", text)

    measures_per_page = measures_per_system * systems_per_page

    def repl(m):
        n = int(m.group(1) or m.group(2))
        tok = m.group(0)
        if n % measures_per_page == 0:
            return tok + " \\pageBreak"
        if n % measures_per_system == 0:
            return tok + " \\break"
        return tok

    text = re.sub(r"% (\d+)\b|\\barNumberCheck #(\d+)\b", repl, text)

    paper_block = (
        f"#(set-global-staff-size {staff_size})\n"
        "\\paper {\n"
        '  #(set-paper-size "a4")\n'
        "  top-margin = 10\\mm\n"
        "  bottom-margin = 10\\mm\n"
        "  left-margin = 12\\mm\n"
        "  right-margin = 12\\mm\n"
        "  indent = 0\\mm\n"
        f"  line-width = {line_width_mm}\\mm\n"
        "  system-system-spacing = #'((basic-distance . 11) (minimum-distance . 8) (padding . 1))\n"
        "}\n"
        "\\header { tagline = ##f }\n"
    )
    text = paper_block + text
    with open(ly_path, "w") as f:
        f.write(text)

    # lilypond's ghostscript PDF step needs a genuinely writable TMPDIR --
    # and specifically NOT this host's default scratch dir
    # ($TMPDIR=~/.hermes/cache/scratch): confirmed directly that gs 10.06
    # gets an OS-level "Permission denied" reading its own just-written
    # temp file there (an AppArmor/sandboxing restriction on that path,
    # not a gs software policy -- reproduced with plain `gs` run by hand,
    # independent of lilypond). Force a fresh dir under plain /tmp instead.
    env = dict(os.environ)
    lily_tmp = tempfile.mkdtemp(prefix="lily-tmp-", dir="/tmp")
    env["TMPDIR"] = lily_tmp
    out_base = os.path.join(workdir, f"{slug}-music")
    r = subprocess.run([LILYPOND, "-o", out_base, ly_path], capture_output=True, text=True, env=env)
    shutil.rmtree(lily_tmp, ignore_errors=True)
    out_pdf = out_base + ".pdf"
    if not os.path.exists(out_pdf):
        raise RuntimeError(f"lilypond failed:\n{r.stderr[-4000:]}")
    return out_pdf


# --------------------------------------------------------------------------
# Merge + metadata + size report
# --------------------------------------------------------------------------

def merge_and_finalize(pdf_paths, out_path, title, composer):
    """Merge a list of PDFs, in order, into one final file. Caller is
    responsible for ordering (title, then back-story, then music) so
    double-sided printing lands the back-story on the physical back of
    the title page."""
    import fitz  # pymupdf
    doc = fitz.open(pdf_paths[0])
    for p in pdf_paths[1:]:
        with fitz.open(p) as extra:
            doc.insert_pdf(extra)
    doc.set_metadata({
        "title": title,
        "author": composer,
        "subject": "Public-domain sheet music, OMR/AI-assisted transcription (Forgotten Staves project)",
        "creator": "ocr/generate_piece_pdf.py (Forgotten Staves)",
    })
    # Garbage-collect + deflate to keep the embedded font subset/images compact.
    doc.save(out_path, garbage=4, deflate=True)
    doc.close()
    return out_path, len(fitz.open(out_path))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--slug", default="argus-galop")
    ap.add_argument("--out", default=None, help="output PDF path (default: interpretations/<slug>/<slug>.pdf)")
    ap.add_argument("--staff-size", type=int, default=16)
    ap.add_argument("--line-width-mm", type=int, default=170)
    ap.add_argument("--measures-per-system", type=int, default=5)
    ap.add_argument("--systems-per-page", type=int, default=5)
    ap.add_argument("--keep-workdir", action="store_true")
    ap.add_argument("--backstory-only", action="store_true",
                     help="build only title + back-story pages, skip the LilyPond "
                          "music engraving step (for pieces without a full sheet-music "
                          "PDF yet, to prove the back-story template)")
    args = ap.parse_args()

    provenance = load_provenance(args.slug)
    out_path = args.out or os.path.join(REPO_ROOT, "interpretations", args.slug, f"{args.slug}.pdf")

    workdir = tempfile.mkdtemp(prefix=f"pdfgen-{args.slug}-")
    try:
        title_pdf, web_url, archive_url, qr_web, qr_src = build_title_page(args.slug, provenance, workdir)
        backstory_pdf = build_backstory_pdf(args.slug, provenance, workdir)
        pdf_paths = [title_pdf, backstory_pdf]
        if not args.backstory_only:
            music_pdf = build_music_pdf(
                args.slug, workdir,
                staff_size=args.staff_size, line_width_mm=args.line_width_mm,
                measures_per_system=args.measures_per_system, systems_per_page=args.systems_per_page,
            )
            pdf_paths.append(music_pdf)
        final_path, page_count = merge_and_finalize(
            pdf_paths, out_path,
            title=provenance["title"], composer=provenance.get("composer", ""),
        )
        size_bytes = os.path.getsize(final_path)
        print(f"Wrote {final_path}")
        print(f"Pages: {page_count}")
        print(f"Size: {size_bytes} bytes ({size_bytes/1024:.1f} KiB)")
        print(f"Web URL QR:    {qr_web} -> {web_url}")
        print(f"Archive URL QR: {qr_src} -> {archive_url}")
    finally:
        if not args.keep_workdir:
            shutil.rmtree(workdir, ignore_errors=True)
        else:
            print("workdir kept at", workdir)


if __name__ == "__main__":
    main()

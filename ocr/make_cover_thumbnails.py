"""Generate small, crisp cover thumbnails from sheet-music title-page scans.

Not the full page scan (those are intentionally gitignored per
interpretations/*/scans/ -- Lewis asked not to commit multi-megabyte scans
to the repo, see 2027-01-01 git-history purge). This produces a small,
separately-named derived asset instead: trimmed to the real page content
(scanner-bed black borders cropped out), contrast-stretched for a crisper
look on old, sometimes-faded paper, resized down, and saved as a modest
JPEG -- meant to be committed, unlike the source scans.

Usage: python3 make_cover_thumbnails.py <slug>:<source.jpg> [<slug>:<source.jpg> ...]
Writes interpretations/<slug>/cover-thumb.jpg
"""
import sys
from pathlib import Path
from PIL import Image, ImageOps

THUMB_WIDTH = 420
JPEG_QUALITY = 82
# How much of the image's darkest/lightest pixels to clip before stretching
# the rest across the full 0-255 range (PIL's own autocontrast cutoff,
# percent per side). A modest cutoff avoids blowing out deep blacks from
# ink while still flattening a scan's grey/brown cast.
AUTOCONTRAST_CUTOFF = 1.5


def trim_scanner_border(im):
    """Crop out the near-black margin the scanner bed leaves around the
    actual page (visible on several of these scans). Finds the bounding
    box of everything above a low brightness threshold instead of pure
    black so it survives JPEG noise right at the border."""
    gray = im.convert("L")
    # Anything darker than this is treated as "still border", not content.
    bw = gray.point(lambda p: 255 if p > 25 else 0)
    bbox = bw.getbbox()
    if bbox:
        # Small inward margin so we don't clip a trimmed-but-still-dark
        # deckle edge right back into frame.
        left, top, right, bottom = bbox
        pad = 4
        left = max(0, left + pad)
        top = max(0, top + pad)
        right = min(im.width, right - pad)
        bottom = min(im.height, bottom - pad)
        if right > left and bottom > top:
            return im.crop((left, top, right, bottom))
    return im


def make_thumbnail(src_path, out_path):
    im = Image.open(src_path)
    im = ImageOps.exif_transpose(im)
    im = trim_scanner_border(im)
    gray = im.convert("L")
    gray = ImageOps.autocontrast(gray, cutoff=AUTOCONTRAST_CUTOFF)
    w, h = gray.size
    new_h = round(h * (THUMB_WIDTH / w))
    gray = gray.resize((THUMB_WIDTH, new_h), Image.LANCZOS)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    gray.save(out_path, "JPEG", quality=JPEG_QUALITY, optimize=True)
    return out_path.stat().st_size


if __name__ == "__main__":
    repo_root = Path(__file__).resolve().parent.parent
    for arg in sys.argv[1:]:
        slug, src = arg.split(":", 1)
        out = repo_root / "interpretations" / slug / "cover-thumb.jpg"
        size = make_thumbnail(Path(src), out)
        print(f"{slug}: {out} ({size} bytes)")

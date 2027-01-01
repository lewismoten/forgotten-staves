"""Clean up cover-page scans before thumbnailing them.

This is a drop-in successor to ``make_cover_thumbnails.py`` that additionally
fixes three real defect classes the owner reported in the live thumbnails:

 1. Scanner-bed black borders and slivers of an adjacent page bleeding into
    the frame (e.g. "Chilperic Galop").
 2. Rotated/skewed scans, sometimes with rounded or damaged page corners
    (e.g. "Argus Galop").
 3. A large excess white margin around the real page content, plus visible
    scanner specks/dust (e.g. "Devil's Blast Galop").

Pipeline, in order:
  1. EXIF-transpose.
  2. Robust page-boundary crop: finds where the real paper starts on each
     of the 4 sides via a RUN-LENGTH scan of each row/column's paper
     (bright-pixel) fraction, not a single global bounding box of "any
     pixel brighter than N". A plain bbox is fooled by even one stray
     bright JPEG-noise pixel sitting out in the solid black scanner-bed
     border (found directly on a raw Chilperic Galop scan: a single pure
     white pixel at the literal image corner, row 0, inside an otherwise
     solid-black ~180px border, was enough to make a naive bbox refuse to
     crop that whole border away). Requiring a sustained run of
     high-paper-fraction rows/columns before calling it "the page started
     here" survives that kind of one-pixel outlier.
  3. Hairline/sliver trim: a thin, near-solid-dark vertical or horizontal
     line well inside the detected page area (an adjacent page's edge
     bleeding through, or a scanner-bed gutter shadow) is excluded from
     the later content-crop step by flagging any column/row whose dark
     pixel fraction is implausibly high for real sheet-music content
     (empirically, real engraved content never exceeds roughly 30% dark
     coverage in a single column/row; a persistent border line runs
     90%+) -- see EXCLUDE_LINE_DARK_FRACTION.
  4. Deskew: projection-profile angle search against the page's own
     horizontal text/engraving lines, run on the already page-boundary-
     cropped image (keeps the huge solid border block, when present, from
     dominating the alignment score before it's been cropped away).
  5. Re-run the page-boundary crop once more after rotating (rotation
     introduces new fill-colored corner triangles that need trimming too).
  6. Denoise: a small median filter kills isolated dust specks without
     smearing real printed strokes.
  7. Content-aware crop: finds the real ink/engraving bounding box with
     the same run-length approach as step 2 (speck-tolerant), excluding
     hairline/sliver columns per step 3, then pads it out a bit so we
     don't clip glyphs.
  8. Pad (never stretch) to a consistent portrait aspect ratio with a
     plain paper-toned fill.
  9. Autocontrast (same ~1.5% cutoff as the original -- keeps the
     faded-paper look), resize down, save as a modest JPEG.

Usage: python3 clean_cover_thumbnails.py <slug>:<source.jpg> [...]
       python3 clean_cover_thumbnails.py --review-dir <dir> <slug>:<source.jpg> [...]
Writes interpretations/<slug>/cover-thumb.jpg (same output path/format as
make_cover_thumbnails.py) and, with --review-dir, a side-by-side
before/after PNG per piece for human spot-checking.

Any piece where the automatic cleanup can't find confident bounds (no
sustained paper/content run found at all, implying a fully dark or fully
blank scan) or picks a suspiciously extreme deskew angle or suspiciously
tiny content fraction is FLAGGED in the printed report and the returned
result list, rather than silently shipped -- see the FLAG_* constants
below and each result's `flags` field.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageOps, ImageFilter, ImageDraw

THUMB_WIDTH = 420
JPEG_QUALITY = 82
AUTOCONTRAST_CUTOFF = 1.5

# Target portrait aspect ratio (width / height) to normalize every
# thumbnail to. Chosen from surveying the actual scanned covers in this
# catalog (period octavo-ish sheet-music title pages): raw full-page
# scans (which still include scanner-bed border) measure ~0.72-0.83
# width/height, and a tight content-only crop lands close to a plain
# US-letter portrait ratio. 0.773 = 8.5/11.
TARGET_ASPECT = 0.773

# -- Page-boundary detection (replaces the old single-bbox border trim) --
PAGE_BRIGHT_THRESHOLD = 140   # 0-255; brighter than this counts as "paper"
PAGE_MIN_PAPER_FRACTION = 0.15  # row/col must clear this paper fraction
PAGE_RUN_LENGTH = 15           # consecutive qualifying rows/cols needed
PAGE_EDGE_PAD = 4              # small inward pad so a dark deckle edge doesn't reappear

# -- Hairline/sliver exclusion (adjacent-page edge, gutter shadow) --
HAIRLINE_DARK_THRESHOLD = 100   # 0-255; darker than this counts toward a hairline's density
EXCLUDE_LINE_DARK_FRACTION = 0.5  # column/row dark fraction above this = border line, not content

# -- Deskew --
DESKEW_MAX_DEGREES = 8.0
DESKEW_STEP_DEGREES = 0.2
FLAG_DESKEW_AT_LIMIT = DESKEW_MAX_DEGREES - DESKEW_STEP_DEGREES

# -- Denoise --
DENOISE_MEDIAN_SIZE = 3

# -- Content-aware crop --
CONTENT_DARK_PIXEL_THRESHOLD = 150  # 0-255 grayscale; darker than this = "ink"
CONTENT_ROW_INK_FRACTION = 0.004    # fraction of row/col that must be ink to count
CONTENT_RUN_LENGTH = 6              # consecutive qualifying rows/cols needed
CONTENT_PAD_FRACTION = 0.035        # pad the found content bbox outward by this fraction of its own size
FLAG_MIN_CONTENT_FRACTION = 0.12    # content bbox smaller than this fraction of page area is suspicious


def _find_run_bounds(mask_1d, run_length):
    """Given a 1D boolean array, return (first, last) index of the
    outermost True values that are each part of a run of >= run_length
    consecutive True values, scanning in from both ends. Returns None if
    no such run exists."""
    n = len(mask_1d)

    def scan_forward():
        count = 0
        for i in range(n):
            if mask_1d[i]:
                count += 1
                if count >= run_length:
                    return i - run_length + 1
            else:
                count = 0
        return None

    def scan_backward():
        count = 0
        for i in range(n - 1, -1, -1):
            if mask_1d[i]:
                count += 1
                if count >= run_length:
                    return i + run_length - 1
            else:
                count = 0
        return None

    first = scan_forward()
    if first is None:
        return None
    last = scan_backward()
    if last is None or last < first:
        return None
    return first, last


def find_page_bounds(im):
    """Robustly find where the real paper starts on each side, via a
    run-length scan of each row/column's bright-pixel (paper) fraction --
    survives a handful of stray bright/dark outlier pixels in the border
    that would fool a naive global bounding box."""
    gray = np.asarray(im.convert("L"), dtype=np.float64)
    bright = gray > PAGE_BRIGHT_THRESHOLD
    row_frac = bright.mean(axis=1)
    col_frac = bright.mean(axis=0)
    row_bounds = _find_run_bounds(row_frac > PAGE_MIN_PAPER_FRACTION, PAGE_RUN_LENGTH)
    col_bounds = _find_run_bounds(col_frac > PAGE_MIN_PAPER_FRACTION, PAGE_RUN_LENGTH)
    if row_bounds is None or col_bounds is None:
        return None
    top, bottom = row_bounds
    left, right = col_bounds
    return left, top, right, bottom


def crop_to_page(im):
    bounds = find_page_bounds(im)
    if bounds is None:
        return im, None
    left, top, right, bottom = bounds
    left = max(0, left + PAGE_EDGE_PAD)
    top = max(0, top + PAGE_EDGE_PAD)
    right = min(im.width, right - PAGE_EDGE_PAD)
    bottom = min(im.height, bottom - PAGE_EDGE_PAD)
    if right > left and bottom > top:
        return im.crop((left, top, right, bottom)), bounds
    return im, bounds


def strip_hairlines(im):
    """Erase (paint over with a local paper-tone fill) any column or row
    whose dark-pixel fraction crosses EXCLUDE_LINE_DARK_FRACTION -- a
    persistent near-solid border/gutter/adjacent-page-sliver line, using
    the exact same density signature `content_crop` already uses to
    EXCLUDE such a line from counting as content.

    This must run BEFORE deskew rotation, not just rely on content_crop's
    post-rotation exclusion. Found directly on Chilperic Galop: a hairline
    sliver that reads as ~95% dark-pixel-fraction in a single column
    *before* rotation (an easy, confident exclusion) gets smeared across
    dozens of columns by even a small (~1.6 degree) deskew rotation --
    each individual post-rotation column's dark fraction drops well below
    the exclusion threshold (diluted to ~10-15%), so content_crop's
    column-density check alone no longer recognizes it as a border line
    at all and happily includes it (and the white sliver beyond it) as if
    it were real content. Erasing the defect here, while it is still
    reliably a clean near-vertical/near-horizontal line in the
    pre-rotation scanner-bed coordinate frame, removes it before rotation
    can ever smear it -- content_crop's own exclusion (and the
    pad-clamping in _clamp_pad_outward) still run afterwards as a second,
    independent line of defense for anything this pass doesn't catch.
    """
    gray_im = im.convert("L")
    arr_gray = np.asarray(gray_im, dtype=np.float64)
    hairline = arr_gray < HAIRLINE_DARK_THRESHOLD
    col_dark_frac = hairline.mean(axis=0)
    row_dark_frac = hairline.mean(axis=1)
    bad_cols = np.where(col_dark_frac >= EXCLUDE_LINE_DARK_FRACTION)[0]
    bad_rows = np.where(row_dark_frac >= EXCLUDE_LINE_DARK_FRACTION)[0]
    if bad_cols.size == 0 and bad_rows.size == 0:
        return im, False

    fill = estimate_paper_fill(gray_im)
    arr = np.asarray(im).copy()
    if arr.ndim == 2:
        if bad_cols.size:
            arr[:, bad_cols] = fill
        if bad_rows.size:
            arr[bad_rows, :] = fill
    else:
        if bad_cols.size:
            arr[:, bad_cols, :] = fill
        if bad_rows.size:
            arr[bad_rows, :, :] = fill
    return Image.fromarray(arr, mode=im.mode), True


def deskew_angle(gray_im):
    """Find the rotation angle (degrees, PIL convention) that best aligns
    this page's horizontal lines, via a projection-profile search: rotate
    a downsampled binary (ink) mask over a range of candidate angles and
    score each by the variance of its row-sum profile -- horizontal
    text/rule lines produce sharp, aligned peaks (high variance) only
    when the rotation is correct; a crooked scan's lines smear across
    several rows (low variance)."""
    small = gray_im.copy()
    small.thumbnail((600, 800))
    arr = np.asarray(small, dtype=np.float64)
    ink = (arr < 180).astype(np.float64)
    if ink.sum() < 50:
        return 0.0  # essentially blank page, nothing to align to

    best_angle = 0.0
    best_score = -1.0
    n_steps = int(DESKEW_MAX_DEGREES / DESKEW_STEP_DEGREES)
    for i in range(-n_steps, n_steps + 1):
        angle = i * DESKEW_STEP_DEGREES
        if angle == 0.0:
            rotated = ink
        else:
            im_ink = Image.fromarray((ink * 255).astype(np.uint8))
            im_ink = im_ink.rotate(angle, resample=Image.BILINEAR, expand=False, fillcolor=0)
            rotated = np.asarray(im_ink, dtype=np.float64) / 255.0
        row_sums = rotated.sum(axis=1)
        score = row_sums.var()
        if score > best_score:
            best_score = score
            best_angle = angle
    return best_angle


def _clamp_pad_outward(bound_idx, pad_target, dark_frac_1d, step):
    """Walk outward from a found content bound (`bound_idx`) towards the
    padded target (`pad_target`), one row/col at a time in the given
    `step` direction (+1 growing right/down, -1 growing left/up), and
    stop BEFORE the first row/col whose own dark-pixel fraction crosses
    EXCLUDE_LINE_DARK_FRACTION.

    This exists because plain outward padding (see CONTENT_PAD_FRACTION)
    is otherwise blind to the same hairline/border exclusion content_crop
    just applied to find `bound_idx` in the first place: if a hard
    border/sliver line sits just outside the detected content edge (well
    within the padding distance), a flat pad re-admits exactly the pixels
    the dark-fraction check was meant to keep out, instead of padding with
    plain page background. Found directly on Chilperic Galop: the
    excluded border line sat ~50px past the detected right content edge,
    inside a ~160px pad -- padding alone put it right back in the crop."""
    i = bound_idx
    while i != pad_target:
        nxt = i + step
        if dark_frac_1d[nxt] >= EXCLUDE_LINE_DARK_FRACTION:
            return i
        i = nxt
    return pad_target


def content_crop(im):
    """Crop tightly to the real printed content (engraving/text ink),
    removing an oversized white margin, using a speck-tolerant density
    scan rather than a single darkest-pixel bounding box -- and
    explicitly excluding hairline border/sliver columns or rows (an
    adjacent page's edge bleeding through, a gutter shadow) from counting
    as real content, since those read as persistent near-solid dark
    lines that cover far more of a single row/column than any genuine
    engraved content does."""
    gray = np.asarray(im.convert("L"), dtype=np.float64)
    h, w = gray.shape
    ink = gray < CONTENT_DARK_PIXEL_THRESHOLD

    row_ink_frac = ink.mean(axis=1)
    col_ink_frac = ink.mean(axis=0)

    hairline = gray < HAIRLINE_DARK_THRESHOLD
    row_dark_frac = hairline.mean(axis=1)
    col_dark_frac = hairline.mean(axis=0)

    row_mask = (row_ink_frac > CONTENT_ROW_INK_FRACTION) & (row_dark_frac < EXCLUDE_LINE_DARK_FRACTION)
    col_mask = (col_ink_frac > CONTENT_ROW_INK_FRACTION) & (col_dark_frac < EXCLUDE_LINE_DARK_FRACTION)

    row_bounds = _find_run_bounds(row_mask, CONTENT_RUN_LENGTH)
    col_bounds = _find_run_bounds(col_mask, CONTENT_RUN_LENGTH)

    if row_bounds is None or col_bounds is None:
        return im, None

    top, bottom = row_bounds
    left, right = col_bounds

    pad_h = int((bottom - top) * CONTENT_PAD_FRACTION) + 2
    pad_w = int((right - left) * CONTENT_PAD_FRACTION) + 2
    top_target = max(0, top - pad_h)
    bottom_target = min(h - 1, bottom + pad_h)
    left_target = max(0, left - pad_w)
    right_target = min(w - 1, right + pad_w)

    # Pad outward, but never let the pad cross back into a hairline/border
    # band that the exclusion masks above already flagged as not-content --
    # see _clamp_pad_outward's own docstring for why this is necessary.
    top = _clamp_pad_outward(top, top_target, row_dark_frac, -1)
    bottom = _clamp_pad_outward(bottom, bottom_target, row_dark_frac, +1)
    left = _clamp_pad_outward(left, left_target, col_dark_frac, -1)
    right = _clamp_pad_outward(right, right_target, col_dark_frac, +1)
    bottom = min(h, bottom + 1)
    right = min(w, right + 1)

    if right <= left or bottom <= top:
        return im, None
    bbox = (left, top, right, bottom)
    return im.crop(bbox), bbox


def pad_to_aspect(im, target_aspect, fill):
    """Pad (never stretch) the image out to target_aspect (width/height)
    by adding a plain border of `fill` on the shorter dimension, split
    evenly. Keeps the real content undistorted."""
    w, h = im.size
    cur_aspect = w / h
    if abs(cur_aspect - target_aspect) < 0.005:
        return im
    if cur_aspect > target_aspect:
        new_h = round(w / target_aspect)
        pad_total = new_h - h
        top_pad = pad_total // 2
        bottom_pad = pad_total - top_pad
        canvas = Image.new(im.mode, (w, new_h), fill)
        canvas.paste(im, (0, top_pad))
        return canvas
    else:
        new_w = round(h * target_aspect)
        pad_total = new_w - w
        left_pad = pad_total // 2
        right_pad = pad_total - left_pad
        canvas = Image.new(im.mode, (new_w, h), fill)
        canvas.paste(im, (left_pad, 0))
        return canvas


def estimate_paper_fill(gray_im):
    """Sample the lightest percentile of pixels to get a plausible
    paper-tone fill color for padding, rather than pure white (keeps the
    old-paper look instead of an artificial hard white border)."""
    arr = np.asarray(gray_im, dtype=np.uint8)
    p = np.percentile(arr.flatten(), 92)
    return int(max(200, min(255, p)))


def clean_thumbnail(src_path, out_path, review_dir=None, slug=""):
    flags = []
    orig = Image.open(src_path)
    orig = ImageOps.exif_transpose(orig)

    before_preview = orig.copy()
    before_preview.thumbnail((600, 800))

    im, page_bounds1 = crop_to_page(orig)
    if page_bounds1 is None:
        flags.append("page-boundary detection found no confident bounds (fully dark/blank scan?)")

    # Erase any hairline border/gutter/adjacent-page-sliver line HERE, while
    # it is still a clean, reliably-detectable near-solid line in the
    # pre-rotation scanner-bed coordinate frame -- deskew rotation below
    # smears a thin straight line across many columns/rows, diluting its
    # per-column/row dark-pixel density below EXCLUDE_LINE_DARK_FRACTION
    # and letting it slip past content_crop's own (post-rotation) exclusion
    # check. See strip_hairlines' docstring (found directly on Chilperic
    # Galop's residual right-edge sliver).
    im, hairline_removed = strip_hairlines(im)
    if hairline_removed:
        flags.append(
            "removed a persistent hairline border/sliver line before deskew "
            "(pre-rotation dark-fraction exclusion) -- verify by eye the real "
            "page content wasn't clipped"
        )

    gray_for_angle = im.convert("L")
    angle = deskew_angle(gray_for_angle)
    if abs(angle) >= FLAG_DESKEW_AT_LIMIT:
        flags.append(
            f"deskew angle hit search limit ({angle:+.1f} deg) -- almost certainly a false "
            "positive (the search range was too narrow to contain a real rotation this large "
            "for these scans), not a genuinely crooked page; skipped rotating and shipped the "
            "un-rotated crop instead -- a human should confirm the page is actually straight"
        )
        angle = 0.0  # don't trust an edge-of-range angle enough to actually rotate by it

    if abs(angle) > 0.05:
        fill = (0, 0, 0) if im.mode == "RGB" else 0
        im = im.rotate(angle, resample=Image.BICUBIC, expand=True, fillcolor=fill)
        im, _ = crop_to_page(im)  # trim the new fill-colored corners

    im = im.filter(ImageFilter.MedianFilter(size=DENOISE_MEDIAN_SIZE))

    cropped, content_bbox = content_crop(im)
    page_area = im.width * im.height
    if content_bbox is not None:
        cw = content_bbox[2] - content_bbox[0]
        ch = content_bbox[3] - content_bbox[1]
        content_area = cw * ch
        if page_area and content_area / page_area < FLAG_MIN_CONTENT_FRACTION:
            flags.append(
                f"content crop is only {content_area / page_area:.1%} of the page area -- verify by eye"
            )
        im = cropped
    else:
        flags.append("content-aware crop found no confident ink bounds -- used page-boundary crop only")

    gray = im.convert("L")
    fill = estimate_paper_fill(gray)
    gray = pad_to_aspect(gray, TARGET_ASPECT, fill)

    gray = ImageOps.autocontrast(gray, cutoff=AUTOCONTRAST_CUTOFF)
    w, h = gray.size
    new_h = round(h * (THUMB_WIDTH / w))
    gray = gray.resize((THUMB_WIDTH, new_h), Image.LANCZOS)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    gray.save(out_path, "JPEG", quality=JPEG_QUALITY, optimize=True)

    if review_dir is not None:
        review_dir.mkdir(parents=True, exist_ok=True)
        after_preview = gray.copy()
        bw, bh = before_preview.size
        aw, ah = after_preview.size
        canvas_h = max(bh, ah) + 30
        canvas = Image.new("RGB", (bw + aw + 20, canvas_h), (255, 255, 255))
        canvas.paste(before_preview.convert("RGB"), (0, 25))
        canvas.paste(after_preview.convert("RGB"), (bw + 20, 25))
        draw = ImageDraw.Draw(canvas)
        draw.text((5, 5), f"{slug}: BEFORE", fill=(200, 0, 0))
        draw.text((bw + 25, 5), f"{slug}: AFTER (angle={angle:+.1f} deg)", fill=(0, 120, 0))
        canvas.save(review_dir / f"{slug}-before-after.png")

    return out_path.stat().st_size, angle, flags


if __name__ == "__main__":
    repo_root = Path(__file__).resolve().parent.parent
    args = sys.argv[1:]
    review_dir = None
    if args and args[0] == "--review-dir":
        review_dir = Path(args[1])
        args = args[2:]

    report = []
    for arg in args:
        slug, src = arg.split(":", 1)
        out = repo_root / "interpretations" / slug / "cover-thumb.jpg"
        size, angle, flags = clean_thumbnail(Path(src), out, review_dir=review_dir, slug=slug)
        status = "FLAGGED" if flags else "ok"
        print(f"{slug}: {out} ({size} bytes, deskew={angle:+.2f} deg) [{status}]")
        for f in flags:
            print(f"    ! {f}")
        report.append({"slug": slug, "size": size, "angle": angle, "flags": flags})

    flagged = [r for r in report if r["flags"]]
    print(f"\n{len(report)} processed, {len(flagged)} flagged for manual review.")
    if flagged:
        print("Flagged:", ", ".join(r["slug"] for r in flagged))

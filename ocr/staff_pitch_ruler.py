#!/usr/bin/env python3
"""Pixel-calibrated staff-line pitch ruler for hand-transcription vision work.

Built 2027-01-02 while attempting to hand-transcribe Signal Corps
Schottische's page 003 (the Trio) -- a page with dense, fast 16th-note
chordal writing that has twice defeated prior hand-transcription
attempts under time pressure (see docs/research/search-log.csv).

What this does: detects the 5 real staff-line pixel rows for a treble
and bass staff directly from the scan (by finding rows with a high
fraction of dark pixels across a clean x-band, e.g. an open measure
area with few note stems), then builds an exact y -> pitch-name lookup
(every line AND space, by half the line-spacing in pixels) and renders
it as a small labelled ruler strip attached to the right edge of a
measure crop -- so a human/vision reader can read a notehead's pitch by
horizontal eye-line to the ruler instead of counting lines/spaces by eye
on a noisy 150-year-old scan. This is meaningfully more reliable than
plain eyeballing (confirmed directly: the ruler caught the difference
between e.g. B4 and C5 at a glance where an unaided look was genuinely
ambiguous) but it does NOT solve chord-stack disambiguation, grace-note/
ornament reading, or rhythm/duration reading by itself -- those still
need careful direct vision inspection per notehead, this just removes
the "which line is this" uncertainty.

Usage sketch (see bottom of file for a runnable example):

    from staff_pitch_ruler import find_staff_lines, composite_measure

    treble = find_staff_lines(arr, y0=300, y1=500, xb=(850,900))
    bass   = find_staff_lines(arr, y0=560, y1=700, xb=(850,900))
    # xb should be an x-band that's staff-lines-only (few/no notes) --
    # an early-measure clean column works well; sample a couple of bands
    # and confirm they agree before trusting the result.
    composite_measure(scan_path, x0, x1, y0, y1, treble, bass,
                       t_spacing, b_spacing, out_path, scale=2)

Known limits / things to check before trusting the detected lines:
- `find_staff_lines` assumes exactly 5 lines in the given y-window and
  an x-band with no heavy beam/stem clutter. Sample 2-3 different xb
  values and confirm they agree (same 5 y's +-1px) before using.
- A 6th spurious "line" can appear if the y-window bleeds into the next
  system or a text annotation (e.g. a dynamics marking) -- always pass
  `max_lines=5` (the default) and a tight y-window.
- Octave anchors are hardcoded to standard treble (bottom line = E4) and
  bass (top line = A3) clefs -- doesn't handle clef changes mid-system.
"""
import numpy as np
from PIL import Image, ImageDraw


def find_staff_lines(arr, y0, y1, xb, max_lines=5):
    """Find up to `max_lines` staff-line row centers within arr[y0:y1, xb[0]:xb[1]]."""
    x0, x1 = xb
    sub = arr[y0:y1, x0:x1]
    rowdark = (sub < 140).mean(axis=1)
    peaks = []
    y = 0
    n = len(rowdark)
    while y < n:
        if rowdark[y] > 0.35:
            start = y
            while y < n and rowdark[y] > 0.2:
                y += 1
            end = y
            seg = rowdark[start:end]
            center = start + np.argmax(seg)
            peaks.append(center + y0)
        y += 1
    return peaks[:max_lines]


def make_ruler_strip(height, treble, bass, t_spacing, b_spacing, width=110):
    """Build a labelled pitch-ruler image strip aligned to the staff's own y-coordinates.

    treble/bass are 5-element lists of line y's (top line first), already
    offset into the SAME coordinate space as the crop this strip will be
    pasted next to (i.e. subtract the crop's y0 first).
    """
    strip = Image.new('RGB', (width, height), (255, 255, 255))
    draw = ImageDraw.Draw(strip)
    treble_labels = {
        treble[4]: 'E4', treble[4] - t_spacing / 2: 'F4',
        treble[3]: 'G4', treble[3] - t_spacing / 2: 'A4',
        treble[2]: 'B4', treble[2] - t_spacing / 2: 'C5',
        treble[1]: 'D5', treble[1] - t_spacing / 2: 'E5',
        treble[0]: 'F5', treble[0] - t_spacing / 2: 'G5',
        treble[0] - t_spacing: 'A5', treble[0] - 1.5 * t_spacing: 'B5',
        treble[4] + t_spacing / 2: 'D4', treble[4] + t_spacing: 'C4',
        treble[4] + 1.5 * t_spacing: 'B3', treble[4] + 2 * t_spacing: 'A3',
    }
    bass_labels = {
        bass[0]: 'A3', bass[0] - b_spacing / 2: 'B3',
        bass[0] - b_spacing: 'C4', bass[0] - 1.5 * b_spacing: 'D4',
        bass[0] - 2 * b_spacing: 'E4',
        bass[1]: 'F3', bass[1] + b_spacing / 2: 'E3',
        bass[2]: 'D3',
        bass[3]: 'B2', bass[3] + b_spacing / 2: 'A2',
        bass[4]: 'G2', bass[4] + b_spacing / 2: 'F2',
        bass[4] + b_spacing: 'E2', bass[4] + 1.5 * b_spacing: 'D2',
        bass[4] + 2 * b_spacing: 'C2',
    }
    for y, label in list(treble_labels.items()) + list(bass_labels.items()):
        yy = int(round(y))
        if 0 <= yy < height:
            draw.line([(0, yy), (15, yy)], fill=(0, 0, 0), width=1)
            draw.text((18, yy - 6), label, fill=(0, 0, 0))
    return strip


def composite_measure(scan_path, x0, x1, y0, y1, treble, bass,
                       t_spacing, b_spacing, out_path, scale=2):
    """Crop one measure region from `scan_path`, attach a labelled pitch ruler, save."""
    orig = Image.open(scan_path).convert('RGB')
    crop = orig.crop((x0, y0, x1, y1))
    h = crop.size[1]
    strip = make_ruler_strip(h, [t - y0 for t in treble], [b - y0 for b in bass],
                              t_spacing, b_spacing)
    combo = Image.new('RGB', (crop.size[0] + strip.size[0], h), (255, 255, 255))
    combo.paste(crop, (0, 0))
    combo.paste(strip, (crop.size[0], 0))
    if scale != 1:
        combo = combo.resize((combo.size[0] * scale, combo.size[1] * scale), Image.LANCZOS)
    combo.save(out_path, quality=95)


def find_barline_x(arr, y0, y1, darkness_threshold=0.6):
    """Return x-columns that look like full-height barlines in arr[y0:y1, :]."""
    band = arr[y0:y1, :]
    coldark = (band < 140).mean(axis=0)
    return [x for x in range(len(coldark)) if coldark[x] > darkness_threshold]


if __name__ == '__main__':
    import sys
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(0)
    scan = sys.argv[1]
    im = Image.open(scan).convert('L')
    arr = np.array(im)
    print('image size', im.size)
    print('sample this script\'s functions interactively -- see module docstring')

"""Rebuild the comparison edition without writing into the original repo."""

from pathlib import Path
from subprocess import run
import sys

if not __debug__:
    raise RuntimeError("Enable Python assertions for this build")

root = Path(__file__).resolve().parent
(root / "out").mkdir(exist_ok=True)
for cmd in [
    "ocr/test_score_check.py",
    "ocr/test_review.py",
    "ocr/count.py scans/002.jpg scans/003.jpg scans/004.jpg --omr current/omr --plan plan.json",
    "ocr/page_check.py current/omr --plan plan.json --out preflight",
    "ocr/score_check.py current/devils-blast-galop-combined.musicxml --out before",
    "ocr/review.py current/omr --plan plan.json --out preflight",
    "build.py",
    "play.py",
    "ocr/score_check.py out/Devils-Blast-Galop.musicxml --plan plan.json --out after --strict",
    "render.py",
    "compare.py",
    "verify.py",
]:
    print(cmd, flush=True)
    run([sys.executable, "-B", "-X", "utf8", *cmd.split()], cwd=root, check=True)

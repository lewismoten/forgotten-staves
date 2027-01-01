"""Rebuild the comparison edition without writing into the original repo."""

from pathlib import Path
from subprocess import run
import sys

root = Path(__file__).resolve().parent
(root / "out").mkdir(exist_ok=True)
for cmd in [
    "ocr/test_score_check.py",
    "ocr/test_review.py",
    "ocr/page_check.py current/omr --plan plan.json --out preflight",
    "ocr/score_check.py current/circus-galop-combined.musicxml --out before",
    "ocr/review.py current/omr --plan plan.json --out preflight",
    "build.py",
    "play.py",
    "ocr/score_check.py out/Circus-Galop.musicxml --plan plan.json --out after --strict",
    "render.py",
    "compare.py",
]:
    print(cmd, flush=True)
    run([sys.executable, "-B", "-X", "utf8", *cmd.split()], cwd=root, check=True)

"""Rebuild the comparison edition without writing into the original repo."""

from pathlib import Path
from subprocess import run
import sys

root = Path(__file__).resolve().parent
(root / "out").mkdir(exist_ok=True)
for cmd in [
    "ocr/test_score_check.py",
    "ocr/page_check.py raw --plan plan.json --out preflight",
    "ocr/score_check.py original.musicxml --out before",
    "play.py",
    "ocr/score_check.py out/Climax-Galop.musicxml --plan plan.json --out after --strict",
    "render.py",
    "compare.py",
]:
    print(cmd, flush=True)
    run([sys.executable, "-B", "-X", "utf8", *cmd.split()], cwd=root, check=True)

"""Rebuild from the reviewed ledger. Keep input files intact."""

from pathlib import Path
from subprocess import run
import sys, shutil
from ledger import plan, base

root = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Assertions required")
for d in ["out", "preflight/raw"]:
    (root / d).mkdir(parents=True, exist_ok=True)


def call(*args):
    run([sys.executable, "-B", "-X", "utf8", *args], cwd=root, check=True)


for page in plan["pages"]:
    src = root / "current/omr" / page
    if not src.exists():
        src = src.with_suffix(".mvt1.mxl")
    shutil.copyfile(src, root / "preflight/raw" / page)
call("build.py")
call(
    "ocr/count.py",
    *["scans/" + k[:3] + ".jpg" for k in plan["pages"]],
    "--omr",
    "preflight/raw",
    "--plan",
    "plan.json"
)
for script in ["page_check", "review"]:
    call(
        "ocr/" + script + ".py",
        "preflight/raw",
        "--plan",
        "plan.json",
        "--out",
        "preflight",
    )
call(
    "ocr/score_check.py",
    str(next((root / "current").glob("*combined.musicxml"))),
    "--out",
    "before",
)
call("ocr/triage.py")
call("play.py")
call(
    "ocr/score_check.py",
    base + ".musicxml",
    "--plan",
    "plan.json",
    "--out",
    "after",
    "--strict",
)
call("render.py")
call("proof.py")
call(
    "ocr/tie_audit.py",
    str(next((root / "current").glob("*combined.musicxml"))),
    "triage/old-ties.csv",
)
call("ocr/tie_audit.py", base + ".musicxml", "triage/new-ties.csv")
import csv

with (root / "triage/new-ties.csv").open() as f:
    assert all(r["result"] == "paired" for r in csv.DictReader(f))

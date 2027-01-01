"""Check system boundaries and page-level recognition before combining MusicXML."""

from pathlib import Path
from score_check import parse, scan
import argparse, json, csv, sys
from fractions import Fraction


def systems(part):
    result = []
    for measure in part.findall("measure"):
        if not result or any(
            p.get("new-system") == "yes" or p.get("new-page") == "yes"
            for p in measure.findall("print")
        ):
            result.append(0)
        result[-1] += 1
    return result


def review(folder, plan):
    table = []
    reports = {}
    for name, expected in plan["pages"].items():
        root = parse(Path(folder) / name)
        reports[name] = scan(root, {"meter": plan.get("meter")})
        for p in root.findall("part"):
            counts = systems(p)
            for ix in range(max(len(expected), len(counts))):
                real = counts[ix] if ix < len(counts) else 0
                target = expected[ix] if ix < len(expected) else 0
                table.append([name, p.get("id"), ix + 1, real, target, real - target])
    return table, reports


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("directory")
    p.add_argument("--plan", required=True)
    p.add_argument("--out", default="page-check")
    p.add_argument(
        "--strict",
        action="store_true",
        help="fail if system counts disagree or score errors occur",
    )
    a = p.parse_args()
    table, reports = review(a.directory, json.loads(Path(a.plan).read_text()))
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    with (out / "systems.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["file", "part", "system", "recognized", "expected", "difference"])
        w.writerows(table)
    (out / "pages.json").write_text(json.dumps(reports, indent=2))
    bad = [r for r in table if r[-1]]
    for name, part, system, n, t, d in bad:
        print(f"{name} {part} system {system} has {n} segments, expected {t} ({d:+})")
    if a.strict and (
        bad
        or any(x["severity"] == "error" for r in reports.values() for x in r["issues"])
    ):
        sys.exit(1)

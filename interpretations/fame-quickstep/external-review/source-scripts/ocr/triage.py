"""Run after score_check and count. All results are review cues, never edits."""

import csv, json, re, argparse
from collections import Counter, defaultdict
from pathlib import Path
from PIL import Image
import numpy as np
from count import runs


def brackets(layout, scans):
    # Look for near-continuous strokes at a shared height, snapped to barlines.
    first = 1
    for page, lines in layout.items():
        with Image.open(scans / (Path(page).stem + ".jpg")) as im:
            ink = (
                np.asarray(
                    im.convert("L").resize((1900, round(1900 * im.height / im.width)))
                )
                < 165
            )
        for s, line in enumerate(lines, 1):
            xs = line["x"]
            y = line["top"][0]
            gap = round((line["top"][-1] - y) / 4)
            candidates = []
            for lo, hi in zip(xs, xs[1:]):
                x = np.arange(lo + gap, hi - gap)
                if not len(x):
                    candidates.append({})
                    continue
                yrange = np.arange(-6 * gap, -gap)
                scores = {}
                for slope in (line["slope"], 0):
                    idx = y + yrange[:, None] + np.rint((x - 950) * slope).astype(int)
                    bands = ink[np.clip(idx, 0, len(ink) - 1), x]
                    strength = np.logical_or.reduce(
                        [bands[0:-4], bands[1:-3], bands[2:-2], bands[3:-1], bands[4:]]
                    ).mean(1)
                    for dy, f in zip(yrange[2:-2], strength):
                        if f > 0.76:
                            scores[int(dy)] = max(scores.get(dy, 0), round(float(f), 3))
                candidates.append(scores)
            for j, points in enumerate(candidates):
                if points:
                    dy = max(points, key=points.get)
                    yield [page, s, first + j, xs[j], xs[j + 1], dy, points[dy]]
            first += len(xs) - 1


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for k, v in dict(
        report="before", layout="counts/layout.json", scans="scans", out="triage"
    ).items():
        p.add_argument("--" + k, type=Path, default=Path(v))
    a = p.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)

    def save(name, cols, rows):
        with (a.out / (name + ".csv")).open("w", newline="") as f:
            w = csv.writer(f)
            w.writerow(cols.split())
            w.writerows(rows)

    report = json.loads((a.report / "report.json").read_text())
    hits = defaultdict(list)
    ties = defaultdict(list)
    for issue in report["issues"]:
        code = issue["code"]
        num = issue["number"]
        part = issue["part"]
        if code == "key_check":
            m = re.match(
                r"([A-G]).*changes alteration from (\S+) to (\S+)", issue["detail"]
            )
            if m:
                hits[m.groups()].append(str(num))
        if code in ("tie_gap", "restarted_tie", "unmatched_start", "unmatched_stop"):
            ties[str(num), part].append(code)
    save(
        "alterations",
        "step from to flags distinct_measures measures",
        [
            [*k, len(v), len(set(v)), " ".join(dict.fromkeys(v))]
            for k, v in hits.items()
        ],
    )
    save(
        "tie-clusters",
        "measure part flags breakdown",
        [[*k, len(v), dict(Counter(v))] for k, v in ties.items()],
    )
    states = {}
    changes = []
    for r in report["rows"]:
        key = r["part"]
        if key not in states or states[key] != r["fifths"]:
            changes.append([key, r["position"], r["number"], r["fifths"]])
            states[key] = r["fifths"]
    save("key-changes", "part position measure fifths", changes)
    if a.layout.exists():
        save(
            "overhead-lines",
            "page system segment left right offset coverage",
            brackets(json.loads(a.layout.read_text()), a.scans),
        )


if __name__ == "__main__":
    main()

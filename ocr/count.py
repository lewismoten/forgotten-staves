"""Locate five-line piano staff pairs and the vertical strokes joining them."""

import numpy as np
from PIL import Image
from pathlib import Path
import json, sys


def runs(mask):
    return np.flatnonzero(np.diff(np.r_[False, mask, False])).reshape(-1, 2)


def detect(path):
    im = Image.open(path).convert("L")
    w = 1900
    h = round(im.height * w / im.width)
    b = np.array(im.resize((w, h))) < 155
    # Estimate skew by concentrating horizontal ink into staff-line peaks.
    strips = b[:, 190:-190].reshape(h, 40, 38).sum(2)

    def profile(s):
        return sum(
            np.roll(v, -round(s * (j - 19.5) * 38)) for j, v in enumerate(strips.T)
        )

    def quality(s):
        z = profile(s)
        return np.maximum(z - 350, 0).dot(np.maximum(z - 350, 0))

    slope = max(np.arange(-40, 41) * 0.001, key=quality)
    profiles = np.array([profile(slope + d * 0.001) for d in range(-14, 15)])
    scores = np.array(
        [
            np.convolve(np.maximum(v - 350, 0) ** 2, np.ones(115), mode="same")
            for v in profiles
        ]
    )
    z = profiles[scores.argmax(0), np.arange(h)]
    centers = [
        a + int(z[a:b1].argmax())
        for a, b1 in runs(z > max(300, np.percentile(z, 99.5) * 0.46))
        if b1 - a < 10
    ]
    groups = []
    for y in centers:
        if not groups or y - groups[-1][-1] > 19:
            groups.append([])
        groups[-1].append(y)
    staffs = [
        g for g in groups if len(g) == 5 and max(np.diff(g)) - min(np.diff(g)) <= 5
    ]
    if (
        len(staffs) % 2
        or not staffs
        or len(staffs) != len([g for g in groups if len(g) >= 4])
    ):
        raise ValueError(
            f"{path}: check staff grouping manually {len(staffs)} complete staves"
        )
    result = []
    for top, bot in zip(staffs[::2], staffs[1::2]):
        gap = (top[-1] - top[0]) / 4
        a = top[0]
        c = bot[-1]
        x = np.arange(w)
        frame = b[
            np.clip(
                np.arange(a, c)[:, None] + np.rint((x - w / 2) * slope).astype(int),
                0,
                h - 1,
            ),
            x,
        ]
        best = np.zeros(w)
        for slant in range(-6, 7, 2):
            m = frame[
                np.arange(c - a)[:, None],
                (
                    x
                    + np.rint(np.linspace(-slant / 2, slant / 2, c - a)).astype(int)[
                        :, None
                    ]
                )
                % w,
            ]
            best = np.maximum(best, (m | np.roll(m, 1, 1) | np.roll(m, -1, 1)).mean(0))
        best[:130] = best[-130:] = 0
        xs = []
        for lo, hi in runs(best > 0.935):
            u = (lo + hi) // 2
            if (
                b[a - 60 : a - 20, u - 5 : u + 6].any(axis=1).mean() > 0.8
                and b[c + 20 : c + 60, u - 5 : u + 6].any(axis=1).mean() > 0.8
            ):
                continue
            if xs and u - xs[-1] < gap * 1.6:
                xs[-1] = (xs[-1] + u) // 2
            else:
                xs.append(u)
        result.append(
            dict(
                top=top,
                bottom=bot,
                x=xs,
                slope=round(float(slope), 4),
                weak=[
                    (int(lo) + int(hi)) // 2
                    for lo, hi in runs(best > 0.83)
                    if not any(lo - 18 < t < hi + 18 for t in xs)
                    and best[lo:hi].max() <= 0.935
                ],
            )
        )
    return result


def main():
    import argparse, base64, io, csv
    from page_check import systems, parse

    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("images", nargs="+")
    p.add_argument("--omr")
    p.add_argument("--out", default="counts")
    p.add_argument("--plan")
    p.add_argument("--strict", action="store_true")
    opt = p.parse_args()
    out = Path(opt.out)
    out.mkdir(exist_ok=True, parents=True)
    data = {}
    images = {}
    summary = {}
    rows = []
    offset = 0
    bad = False
    for path in map(Path, opt.images):
        lines = detect(path)
        key = path.stem + ".mxl"
        summary[key] = [len(line["x"]) - 1 for line in lines]
        data[key] = lines
        original = Image.open(path)
        stream = io.BytesIO()
        original.resize((1900, round(1900 * original.height / original.width))).save(
            stream, "JPEG", quality=91
        )
        images[key] = base64.b64encode(stream.getvalue()).decode()
        raw = []
        if opt.omr:
            f = Path(opt.omr) / key
            if not f.exists():
                f = f.with_suffix(".musicxml")
            raw = systems(parse(f).find("part"))
            bad |= raw != summary[key]
        for j, r in enumerate(lines):
            n = len(r["x"]) - 1
            if n <= 0:
                raise ValueError(f"Check {key} system {j+1}")
            expected = raw[j] if j < len(raw) else None
            rows.append(
                [
                    key,
                    j + 1,
                    offset + 1,
                    offset + n,
                    n,
                    expected,
                    n - expected if expected != None else "",
                    len(r["weak"]),
                ]
            )
            offset += n
        print(key, summary[key], sum(summary[key]), "XML", raw)
    print("Written bars", offset)
    with (out / "systems.csv").open("w", newline="") as f:
        c = csv.writer(f)
        c.writerow("page system first last scan xml difference borderline".split())
        c.writerows(rows)

    def js(obj):
        return json.dumps(obj, default=int, indent=2)

    (out / "layout.json").write_text(js(data))
    (out / "counts.json").write_text(js(dict(segments=offset, pages=summary)))
    (out / "Count.html").write_text(
        Path(__file__)
        .with_name("count.html")
        .read_text(encoding="utf8")
        .replace("DATA_HERE", js(data).replace("<", "\\u003c"))
        .replace("IMAGES_HERE", js(images).replace("<", "\\u003c")),
        encoding="utf8",
    )
    if opt.plan:
        plan = json.loads(Path(opt.plan).read_text())
        if plan["pages"] != summary or offset != plan["segments"]:
            raise ValueError("Review scan counts against plan")
    if opt.strict and bad:
        sys.exit(1)


if __name__ == "__main__":
    main()

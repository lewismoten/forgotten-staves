"""Staff-aware checks for piano score-partwise exports. No repairs are inferred."""

from fractions import Fraction as F
from pathlib import Path
import argparse, csv, json, sys
from score_check import parse


def read(root):
    rows = {}
    keys = []
    flags = []
    for part, p in enumerate(root.findall("part"), 1):
        div = None
        state = {}
        count = max(
            [int(n.text) for n in p.findall(".//staff") + p.findall(".//staves")] + [1]
        )
        for i, m in enumerate(p.findall("measure"), 1):
            t = F(0)
            on = None
            events = rows.setdefault(i, [])
            for n in m:
                if n.tag == "attributes":
                    if n.find("divisions") is not None:
                        div = F(n.findtext("divisions"))
                    for k in n.findall("key"):
                        if k.find("fifths") is None:
                            continue
                        for staff in (
                            [int(k.get("number"))]
                            if k.get("number")
                            else range(1, count + 1)
                        ):
                            state[staff] = int(k.findtext("fifths"))
                    continue
                if n.tag not in ("backup", "forward", "note"):
                    continue
                if n.find("grace") is not None:
                    continue
                if not div:
                    raise ValueError(f"No divisions at part {part}, position {i}")
                d = F(n.findtext("duration", "0")) / div
                if n.tag != "note":
                    t += d if n.tag == "forward" else -d
                    on = None
                    continue
                if n.find("chord") is None:
                    on = t
                    t += d
                if on is None:
                    raise ValueError(f"Orphan chord at {i}")
                staff = int(n.findtext("staff", "1"))
                lane = staff if len(root.findall("part")) == 1 else part
                typ = n.findtext("type")
                types = {
                    "whole": 4,
                    "half": 2,
                    "quarter": 1,
                    "eighth": F(1, 2),
                    "16th": F(1, 4),
                    "32nd": F(1, 8),
                    "64th": F(1, 16),
                    "128th": F(1, 32),
                }
                if typ in types and n.find("rest[@measure='yes']") is None:
                    expected = (
                        types[typ]
                        * (2 - F(1, 2 ** len(n.findall("dot"))))
                        * F(
                            int(n.findtext("time-modification/normal-notes", "1")),
                            int(n.findtext("time-modification/actual-notes", "1")),
                        )
                    )
                    if expected != d:
                        flags.append((i, part, staff, str(on), str(expected), str(d)))
                if n.find("pitch") is not None:
                    a = F(n.findtext("pitch/alter", "0"))
                    pitch = (
                        n.findtext("pitch/step")
                        + {0: "", 1: "#", -1: "b", 2: "##", -2: "bb"}.get(a, f"({a})")
                        + n.findtext("pitch/octave")
                    )
                    events.append(
                        (
                            lane,
                            on,
                            pitch,
                            d,
                            tuple(sorted(x.get("type") for x in n.findall("tie"))),
                        )
                    )
            for staff in range(1, count + 1):
                keys.append((i, part, staff, state.get(staff)))
    return rows, keys, flags


def fmt(events):
    return " ".join(
        f"{s}@{t}={p}[{d}]" + ("~" + ",".join(links) if links else "")
        for s, t, p, d, links in sorted(events)
    )


def review(plan, folder, dest):
    from page_check import systems

    dest = Path(dest)
    dest.mkdir(exist_ok=True, parents=True)

    def save(name, head, lines):
        with (dest / (name + ".csv")).open("w", newline="", encoding="utf8") as f:
            w = csv.writer(f)
            w.writerow(head.split())
            w.writerows(lines)

    result = []
    errors = []
    bypos = {}
    base = 0
    for name, want in plan["pages"].items():
        root = parse(Path(folder) / name)
        got = systems(root.find("part"))
        rows, keys, flags = read(root)
        errors.extend((name, *f) for f in flags)
        lookup = {}
        for j, count in enumerate(want):
            ids = list(range(1 + sum(got[:j]), 1 + sum(got[: j + 1])))
            override = plan.get("alignment", {}).get(name, {}).get(str(j + 1))
            if override is not None:
                ids = override
            elif len(ids) != count:
                ids = [None] * count
            assert len(ids) == count
            for k, local in enumerate(ids):
                base += 1
                if local is None:
                    result.append((name, j + 1, "", base, "", "", "", "", "unmapped"))
                    continue
                if local in lookup or local not in rows:
                    raise ValueError((name, local))
                lookup[local] = base
                bypos[base] = rows[local]
                expected = int(
                    plan["keys"][
                        str(max(int(x) for x in plan["keys"] if int(x) <= base))
                    ]
                )
                for pos, p, s, key in keys:
                    if pos == local:
                        result.append(
                            (
                                name,
                                j + 1,
                                pos,
                                base,
                                p,
                                s,
                                key,
                                expected,
                                (
                                    "unknown"
                                    if key is None
                                    else "ok" if key == expected else "conflict"
                                ),
                            )
                        )
    save(
        "key-map",
        "file system local reviewed part staff observed expected status",
        result,
    )
    save("rhythm", "file local part staff onset printed encoded", errors)
    pairs = []
    for a, b, n in plan.get("parallel", []):
        for i, j in zip(range(a, a + n), range(b, b + n)):
            status = (
                "unmapped"
                if i not in bypos or j not in bypos
                else "same" if fmt(bypos[i]) == fmt(bypos[j]) else "review"
            )
            pairs.append((i, j, status, fmt(bypos.get(i, [])), fmt(bypos.get(j, []))))
    save("parallels", "first second status first_events second_events", pairs)
    return bool(
        errors
        or any(r[-1] != "ok" for r in result)
        or any(r[2] != "same" for r in pairs)
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("directory")
    p.add_argument("--plan", required=True)
    p.add_argument("--out", default="review")
    p.add_argument("--strict", action="store_true")
    a = p.parse_args()
    bad = review(json.loads(Path(a.plan).read_text()), a.directory, a.out)
    if bad and a.strict:
        sys.exit(1)

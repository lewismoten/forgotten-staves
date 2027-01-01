"""Preflight a partwise piano score before merging pages or producing MIDI."""

import argparse, json, sys, csv
from collections import Counter, defaultdict
from fractions import Fraction as F
from xml.etree import ElementTree as ET
from pathlib import Path
from zipfile import ZipFile, is_zipfile


def parse(path):
    if is_zipfile(path):
        with ZipFile(path) as z:
            container = ET.fromstring(z.read("META-INF/container.xml"))
            name = container.find(".//{*}rootfile").get("full-path")
            root = ET.fromstring(z.read(name))
    else:
        root = ET.parse(path).getroot()
    for x in root.iter():
        x.tag = x.tag.split("}")[-1]
    if root.tag != "score-partwise":
        raise ValueError("Expected score-partwise XML")
    return root


def scan(root, plan=None):
    plan = plan or {}
    issues = []
    rows = []
    totals = defaultdict(list)
    boundaries = Counter()

    def flag(code, msg, bar="", part="", level="error"):
        issues.append(
            dict(severity=level, code=code, number=bar, part=part, detail=msg)
        )

    for index, part in enumerate(root.findall("part"), 1):
        pid = part.get("id", str(index))
        div = None
        meter = None
        staff_count = 1
        staff_keys = {}
        fifths = None
        elapsed = F(0)
        ties = {}
        repeat = False
        if plan.get("meter") and part.find("measure/attributes/time") is None:
            meter = F(plan["meter"])
            flag(
                "assumed_meter",
                f"Using {meter} quarter beats from the reviewed plan",
                part=pid,
                level="review",
            )
        measures = part.findall("measure")
        if "segments" in plan and len(measures) != plan["segments"]:
            flag(
                "segment_count",
                f"{len(measures)} vs {plan['segments']} expected",
                part=pid,
            )
        for pos, m in enumerate(measures, 1):
            label = m.get("number", str(pos))
            cursor = end = F(0)
            lanes = defaultdict(list)
            last = None
            group = set()
            accidentals = {}
            graces = 0
            pitches = 0
            rests = 0

            def warn(code, msg, level="error"):
                flag(code, msg, label, pid, level)

            for el in m:
                if el.tag == "attributes":
                    staff_count = int(el.findtext("staves", str(staff_count)))
                    if el.find("divisions") is not None:
                        div = F(el.findtext("divisions"))
                    for k in el.findall("key"):
                        if k.find("fifths") is None:
                            continue
                        if k.get("number"):
                            staff_keys[k.get("number")] = int(k.findtext("fifths"))
                        else:
                            fifths = int(k.findtext("fifths"))
                            staff_keys.clear()
                    for time in el.findall("time"):
                        meter = (
                            sum(
                                (
                                    F(4 * sum(map(int, x.text.split("+"))), int(y.text))
                                    for x, y in zip(
                                        time.findall("beats"), time.findall("beat-type")
                                    )
                                ),
                                F(0),
                            )
                            or None
                        )
                    continue
                if el.tag == "barline":
                    for r in el.findall("repeat"):
                        direction = r.get("direction")
                        if direction == "backward" and not repeat:
                            warn(
                                "implicit_repeat_start", "Check return point", "review"
                            )
                        repeat = direction == "forward"
                    continue
                if el.tag not in ("backup", "forward", "note"):
                    continue
                d = F(el.findtext("duration", "0")) / (div or 1)
                if not div:
                    warn("missing_divisions", "Cannot establish quarter lengths")
                if el.tag != "note":
                    cursor += d if el.tag == "forward" else -d
                    if cursor < 0:
                        warn("negative_cursor", str(cursor))
                    if el.tag == "forward":
                        end = max(end, cursor)
                    last = None
                    continue
                lane = (el.findtext("staff", "1"), el.findtext("voice", "1"))
                if el.find("grace") is not None:
                    graces += int(el.find("chord") is None)
                    last = None
                    continue
                if d <= 0:
                    warn("missing_duration", str(lane))
                chord = el.find("chord") is not None
                if not chord:
                    last = (cursor, d, lane)
                    group = set()
                    cursor += d
                if last is None:
                    warn("orphan_chord", str(lane))
                    continue
                onset, base, original = last
                if chord and (lane[1] != original[1] or d > base):
                    warn("chord_extent", str(lane))
                end = max(end, onset + d)
                if not chord or original != lane:
                    lanes[lane].append((onset, onset + d))
                if el.find("rest") is not None:
                    rests += 1
                    continue
                p = el.find("pitch")
                if p is None:
                    continue
                pitches += 1
                pitch = (
                    p.findtext("step"),
                    F(p.findtext("alter", "0")),
                    p.findtext("octave"),
                )
                if pitch in group:
                    warn("duplicate_chord_pitch", f"{pitch} at {onset}")
                group.add(pitch)
                key = (lane, pitch)
                links = {x.get("type") for x in el.findall("tie")}
                if "stop" in links:
                    if key not in ties:
                        warn("unmatched_stop", str(key), "review")
                    elif ties[key][0] != elapsed + onset:
                        warn("tie_gap", str(key), "review")
                    ties.pop(key, None)
                if "start" in links:
                    if key in ties:
                        warn("restarted_tie", str(key), "review")
                    ties[key] = (elapsed + onset + d, label)
                active_key = staff_keys.get(lane[0], fifths)
                if active_key is not None:
                    token = (lane[0], pitch[0], pitch[2])
                    default = (
                        (-1 if active_key < 0 else 1)
                        if pitch[0]
                        in ("BEADGCF" if active_key < 0 else "FCGDAEB")[
                            : abs(active_key)
                        ]
                        else 0
                    )
                    previous = accidentals.get(token, default)
                    if (
                        previous != pitch[1]
                        and el.find("accidental") is None
                        and "stop" not in links
                    ):
                        warn(
                            "key_check",
                            f"{pitch[0]}{pitch[2]} at {onset} changes alteration from {previous} to {pitch[1]} without a printed mark",
                            "review",
                        )
                    accidentals[token] = pitch[1]
            for staff in range(1, staff_count + 1):
                if not any(x[0] == str(staff) for x in lanes):
                    warn(
                        "silent_staff",
                        f"No durational notes or rests on staff {staff}",
                        "review",
                    )
            for lane, spans in lanes.items():
                edge = None
                for start, finish in sorted(spans):
                    if edge != None and start < edge:
                        warn("overlap", f"{lane} at {start}")
                    if edge != None and start > edge:
                        warn("gap", f"{lane} {edge} to {start}", "review")
                    edge = max(edge or finish, finish)
            if not pitches and not rests:
                warn("empty", "No notes or rests")
            elif not pitches:
                warn("rest_only", "Check against the source", "info")
            if not meter:
                warn("missing_meter", "No active time signature", "review")
            target = (
                F(plan["partial"][str(pos)])
                if str(pos) in plan.get("partial", {})
                else meter
            )
            if target and end > target:
                warn("over", f"{end} > {target}")
            if target and end < target:
                warn(
                    "short",
                    f"{end} < {target}",
                    "info" if not plan and m.get("implicit") == "yes" else "error",
                )
            active_keys = [
                staff_keys.get(str(i), fifths) for i in range(1, staff_count + 1)
            ]
            if len(set(active_keys)) > 1:
                warn("split_keys", f"Staff keys {active_keys}", "review")
            if str(pos) in plan.get("keys", {}) and any(
                k != plan["keys"][str(pos)] for k in active_keys
            ):
                warn("key_boundary", f"found {active_keys}")
            for lane, spans in lanes.items():
                if target and max(x[1] for x in spans) < target and len(lanes) > 1:
                    warn(
                        "early_voice",
                        f"{lane} ends at {max(x[1] for x in spans)} of {target}",
                        "review",
                    )
            totals[pos].append((elapsed, end, label))
            rows.append(
                dict(
                    part=pid,
                    position=pos,
                    number=label,
                    start=str(elapsed),
                    duration=str(end),
                    expected=str(target),
                    fifths=fifths,
                    graces=graces,
                    pitches=pitches,
                )
            )
            elapsed += end
        for key, (_, bar) in ties.items():
            flag("unmatched_start", str(key), bar, pid, "review")
        if repeat:
            flag("open_repeat", "No closing repeat", part=pid, level="review")
    for i, vals in totals.items():
        if len(vals) != len(root.findall("part")) or len({v[2] for v in vals}) > 1:
            flag("part_alignment", str(vals), i)
        if len({v[1] for v in vals}) > 1:
            flag("duration_disagreement", str([str(x[1]) for x in vals]), i)
        starts = [x[0] for x in vals]
        if max(starts) > min(starts):
            flag(
                "append_drift",
                f"{max(starts)-min(starts)} quarter beats if appended separately",
                i,
                level="review",
            )
    first = root.find("part")
    if first is None:
        raise ValueError("No parts")
    for tag, attr in [("repeat", "direction"), ("ending", "type")]:
        for el in first.iter(tag):
            boundaries[tag + "_" + el.get(attr, "")] += 1
    for key, value in plan.get("boundaries", {}).items():
        if boundaries[key] != value:
            flag("navigation", f"{key} {boundaries[key]} expected {value}")
    return dict(
        counts=dict(Counter(x["code"] for x in issues)),
        boundaries=dict(boundaries),
        issues=issues,
        rows=rows,
    )


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("score")
    p.add_argument("--plan")
    p.add_argument("--out", default="score-check")
    p.add_argument("--strict", action="store_true")
    a = p.parse_args()
    result = scan(
        parse(a.score), json.loads(Path(a.plan).read_text()) if a.plan else None
    )
    dest = Path(a.out)
    dest.mkdir(parents=True, exist_ok=True)
    for key, fields in [
        ("issues", "severity code number part detail"),
        ("rows", "part position number start duration expected fifths graces pitches"),
    ]:
        with (dest / (key + ".csv")).open("w", newline="", encoding="utf8") as f:
            w = csv.DictWriter(f, fields.split())
            w.writeheader()
            w.writerows(result[key])
    (dest / "report.json").write_text(json.dumps(result, indent=2))
    print(result["counts"])
    if a.strict and any(x["severity"] == "error" for x in result["issues"]):
        sys.exit(1)


if __name__ == "__main__":
    main()

from pathlib import Path
import csv, html, base64


def data(f):
    return base64.b64encode(Path(f).read_bytes()).decode()


rows = list(csv.DictReader(open("out/changes.csv")))
out = """<!doctype html><meta charset=utf-8><title>Devil’s Blast Galop | Reading desk</title>
<style>body{background:#f7f4ec;color:#182d36;margin:3vw;font:17px/1.5 system-ui}h1,h2{font-family:Georgia}header{z-index:2;position:sticky;top:0;background:#183542;padding:10px;color:white}button,select{font:inherit;margin:3px}section{background:white;overflow:hidden;margin:10px auto}img{display:block}section{display:flow-root}td,th{padding:6px;border-bottom:1px solid #b5b5b5;text-align:left}td{font:15px/1.6 monospace}table{width:100%}small{color:#416061}</style>
<h1>Devil’s Blast Galop</h1><header><button onclick="move(-1)">←</button><select onchange="show()" id="pick"></select><button onclick="move(1)">→</button> Scan above · new engraving below</header>"""
from ledger import title, base, plan
import re

out = out.replace("Devil’s Blast Galop", title)
i = 1
import json

layout = json.loads(Path("counts/layout.json").read_text())
for pg, lines in enumerate(layout.values(), 2):
    for j, l in enumerate(lines):
        n = len(l["x"]) - 1
        out += (
            f"<article hidden><h2>Scan {pg:03d} · System {j+1} · mm. {i}–{i+n-1}</h2>"
        )
        x = l["x"][0] - 34
        w = l["x"][-1] + 40 - x
        y = l["top"][0] - (142 if pg == 2 and j == 0 else 104)
        h = l["bottom"][-1] + 70 - y
        out += f'<section style="position:relative;aspect-ratio:{w}/{h}"><img style="position:absolute;width:{190000/w}%;margin-top:-{y*100/w}%;margin-left:-{x*100/w}%" src="../scans/{pg:03d}.jpg"></section>'
        svg = Path(f"out/page{pg}.svg").read_text()
        pairs = [
            (int(a) + 500, int(b) + 500)
            for a, b in re.findall(
                r'class="system">\s*<path d="M[0-9]+ ([0-9]+) L[0-9]+ ([0-9]+)', svg
            )
        ]
        assert len(pairs) == len(lines)
        limits = (
            [0]
            + [(u[1] + v[0]) // 2 for u, v in zip(pairs, pairs[1:])]
            + [pairs[-1][1] + 1800]
        )
        y = limits[j]
        h = limits[j + 1] - y
        out += f'<section style="position:relative;aspect-ratio:21000/{h}"><img width="100%" style="position:absolute;margin-top:-{100*y/21000}%" src="page{pg}.svg"></section>'
        out += "<small>Staff @ onset = pitch [length] in quarter beats. Grace notes are excluded. A tie is marked with ~. Differences include timing changes. A dash means no one-to-one old bar. Blank cells mean no change.</small><table><tr><th>New / old</th><th>Hand</th><th>Removed</th><th>Added</th></tr>"
        for r in rows[2 * (i - 1) : 2 * (i + n - 1)]:
            out += f"""<tr><td>{r['bar']} / {r['old_bar'] or '–'}</td><td>{'RH' if r['hand']=='1' else 'LH'}</td><td>{r['old_only']}</td><td>{r['new_only']}</td></tr>"""
        out += "</table></article>"
        i += n
out += """<script>const pages=[...document.querySelectorAll('article')],pick=document.getElementById('pick');pages.forEach(a=>pick.add(new Option(a.querySelector('h2').textContent)));function show(){pages.forEach((a,i)=>a.hidden=i!==pick.selectedIndex);scrollTo(0,0)}function move(n){pick.selectedIndex=(pick.selectedIndex+n+pages.length)%pages.length;show()} show()</script>"""
Path("out/Review.html").write_text(out, encoding="utf8")
import sys

sys.path.insert(0, "ocr")
from review import read, parse
from fractions import Fraction as F
from collections import Counter

events = read(parse(base + ".musicxml"))[0]
report = json.loads(Path("before/report.json").read_text())
parts = list(dict.fromkeys(r["part"] for r in report["rows"]))
with open("triage/key-review.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(
        "old_segment staff warning reviewed_segment reviewed_fifths signature_conflict reviewed_pitches_at_old_onset".split()
    )
    for issue in report["issues"]:
        if issue["code"] != "key_check":
            continue
        old = int(issue["number"])
        v = parts.index(issue["part"]) + 1
        pos = (
            old
            if len(events) == 64 or old < 61
            else old + 1 if 62 <= old <= 91 else None
        )
        if pos is None:
            w.writerow([old, v, issue["detail"], "", "", "", "unmapped"])
            continue
        k = plan["keys"][str(max(int(x) for x in plan["keys"] if int(x) <= pos))]
        letter, _, beat, *_ = issue["detail"].split()
        pitches = [p for s, t, p, d, l in events[pos] if s == v and t == F(beat)]
        w.writerow(
            [
                old,
                v,
                issue["detail"],
                pos,
                k,
                (
                    "yes"
                    if letter[0] not in "FC"[:k] and "from 1 to 0" in issue["detail"]
                    else "no"
                ),
                " ".join(pitches) or "no attack",
            ]
        )
if len(events) == 99:
    assert [
        int(r["segment"]) for r in csv.DictReader(open("triage/overhead-lines.csv"))
    ] == [60, 61, 62, 63]
    assert [i for i in events if not events[i]] == [95, 97]
    assert all("stop" in e[-1] for e in events[99])
else:
    assert (
        sum(
            r["signature_conflict"] == "yes"
            for r in csv.DictReader(open("triage/key-review.csv"))
        )
        == 24
    )

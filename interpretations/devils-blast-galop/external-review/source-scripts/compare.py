from pathlib import Path
import csv, html, base64


def data(f):
    return base64.b64encode(Path(f).read_bytes()).decode()


rows = list(csv.DictReader(open("out/changes.csv")))
out = """<!doctype html><meta charset=utf-8><title>Devil’s Blast Galop | Reading desk</title>
<style>body{background:#f7f4ec;color:#182d36;margin:3vw;font:17px/1.5 system-ui}h1,h2{font-family:Georgia}header{position:sticky;top:0;background:#183542;padding:10px;color:white}button,select{font:inherit;margin:3px}section{background:white;overflow:hidden;margin:10px auto}img{display:block}td,th{padding:6px;border-bottom:1px solid #b5b5b5;text-align:left}td{font:15px/1.6 monospace}table{width:100%}small{color:#416061}</style>
<h1>Devil’s Blast Galop · H. B. Hart</h1><header><button onclick="move(-1)">←</button><select onchange="show()" id="pick"></select><button onclick="move(1)">→</button> Scan above · new engraving below</header>"""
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
        out += f'<section style="aspect-ratio:{w}/{h}"><img style="width:{190000/w}%;margin-top:-{y*100/w}%;margin-left:-{x*100/w}%" src="../scans/{pg:03d}.jpg"></section>'
        limits = [
            [29, 167, 281, 402, 519],
            [21, 132, 249, 370, 485, 577],
            [21, 135, 247, 361, 481, 599],
        ][pg - 2]
        y = limits[j]
        h = limits[j + 1] - y
        out += f'<section style="aspect-ratio:550/{h}"><img width="100%" style="margin-top:-{100*y/550}%" src="page{pg}.svg"></section>'
        out += "<small>Staff @ onset = pitch [length] in quarter beats. Grace notes are excluded. A tie is marked with ~. Differences include timing changes. A dash means no one-to-one old bar. Blank cells mean no change.</small><table><tr><th>New / old</th><th>Hand</th><th>Removed</th><th>Added</th></tr>"
        for r in rows[2 * (i - 1) : 2 * (i + n - 1)]:
            out += f"""<tr><td>{r['bar']} / {r['old_bar'] or '–'}</td><td>{'RH' if r['hand']=='1' else 'LH'}</td><td>{r['old_only']}</td><td>{r['new_only']}</td></tr>"""
        out += "</table></article>"
        i += n
out += """<script>const pages=[...document.querySelectorAll('article')],pick=document.getElementById('pick');pages.forEach(a=>pick.add(new Option(a.querySelector('h2').textContent)));function show(){pages.forEach((a,i)=>a.hidden=i!==pick.selectedIndex);scrollTo(0,0)}function move(n){pick.selectedIndex=(pick.selectedIndex+n+14)%14;show()} show()</script>"""
Path("out/Review.html").write_text(out, encoding="utf8")

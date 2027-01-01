from pathlib import Path
import csv, html, base64


def data(f):
    return base64.b64encode(Path(f).read_bytes()).decode()


rows = list(csv.DictReader(open("out/changes.csv")))
out = """<!doctype html><meta charset=utf-8><title>Circus Galop | Reading desk</title>
<style>body{background:#f7f4ec;color:#182d36;margin:3vw;font:17px/1.5 system-ui}h1,h2{font-family:Georgia}header{position:sticky;top:0;background:#183542;padding:10px;color:white}button,select{font:inherit;margin:3px}section{background:white;overflow:hidden;margin:10px auto}img{display:block}td,th{padding:6px;border-bottom:1px solid #b5b5b5;text-align:left}td{font:15px/1.6 monospace}table{width:100%}small{color:#416061}</style>
<h1>Circus Galop · Francis Mueller</h1><header><button onclick="move(-1)">←</button><select onchange="show()" id="pick"></select><button onclick="move(1)">→</button> Scan above · new engraving below</header>"""
i = 1
for pg, counts, edges in [
    (2, [6] * 5, [63, 380, 670, 947, 1240, 1540]),
    (3, [5] * 4 + [6], [0, 313, 604, 932, 1251, 1540]),
]:
    for j, n in enumerate(counts):
        out += f"<article hidden><h2>Page {pg} · System {j+1} · mm. {i}–{i+n-1}</h2>"
        for src, width, x, y, h in [
            (f"scan{pg}.png", 1350, 0, edges[j], edges[j + 1] - edges[j]),
            (
                f"out/page{pg}.svg",
                495,
                0,
                [(12, 115, 215, 320, 430), (10, 115, 222, 333, 438)][pg - 2][j],
                104,
            ),
        ]:
            out += f'<section style="aspect-ratio:{width}/{h}"><img width="100%" style="margin-top:-{100*y/width}%" src="{src}"></section>'
        out += "<small>Staff @ onset = pitch [length] in quarter beats. A tie is marked with ~. Differences include timing changes. A dash means no corresponding old bar. Blank cells mean no change.</small><table><tr><th>New / old</th><th>Hand</th><th>Removed</th><th>Added</th></tr>"
        for r in rows[2 * (i - 1) : 2 * (i + n - 1)]:
            out += f"""<tr><td>{r['bar']} / {r['old_bar'] or '–'}</td><td>{'RH' if r['hand']=='1' else 'LH'}</td><td>{r['old_only']}</td><td>{r['new_only']}</td></tr>"""
        out += "</table></article>"
        i += n
for pg in (2, 3):
    for path, mime in [(f"scan{pg}.png", "png"), (f"out/page{pg}.svg", "svg+xml")]:
        out = out.replace(
            '"' + path + '"', '"data:image/' + mime + ";base64," + data(path) + '"'
        )
out += """<script>const pages=[...document.querySelectorAll('article')],pick=document.getElementById('pick');pages.forEach(a=>pick.add(new Option(a.querySelector('h2').textContent)));function show(){pages.forEach((a,i)=>a.hidden=i!==pick.selectedIndex);scrollTo(0,0)}function move(n){pick.selectedIndex=(pick.selectedIndex+n+10)%10;show()} show()</script>"""
Path("out/Review.html").write_text(out, encoding="utf8")

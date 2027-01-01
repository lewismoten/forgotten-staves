from build import *
from audit import read, show
import csv, base64, json
from fractions import Fraction as F


def ext(p):
    result = []
    for m in p.findall("measure"):
        div = int(m.findtext("attributes/divisions", locals().get("div", 1)))
        t = end = F(0)
        for n in m:
            d = F(int(n.findtext("duration", 0)), div)
            if n.tag == "backup":
                t -= d
            if n.tag == "forward":
                t += d
            if n.tag == "note":
                if n.find("chord") is None:
                    at = t
                    t += d
                end = max(end, at + d)
        result.append(end)
    return result


old = list(zip(*(ext(p) for p in E.parse("original.musicxml").findall("part"))))
a, b = read("original.musicxml")
new = read(base + ".musicxml")[0]
print("over", sum(max(x) > 2 for x in old), "mismatch", sum(x != y for x, y in old))
bounds = [
    [330, 635, 949, 1253, 1562],
    [33, 333, 631, 949, 1261, 1575],
    [44, 342, 661, 985, 1307, 1608],
    [30, 320, 602, 937, 1235, 1573],
]
xs = [(33, 1240), (40, 1260), (75, 1225), (37, 1240)]
data = []
i = 1


def uri(p, mime):
    return (
        "data:image/"
        + mime
        + ";base64,"
        + base64.b64encode(Path(p).read_bytes()).decode()
    )


assets = []
with open("out/measure-audit.csv", "w") as f:
    w = csv.writer(f)
    w.writerow(
        [
            "page",
            "system",
            "new",
            "old",
            "old RH extent in beats",
            "old LH extent in beats",
            "new beats each voice",
            "old RH",
            "old LH",
            "new RH",
            "new LH",
            "new additional voice",
        ]
    )
    for pg, bs in enumerate(bounds, 2):
        svg = "out/page%d.svg" % pg
        assets.append(
            [
                uri(["p2.png", "q3.png", "p4.png", "q5.png"][pg - 2], "png"),
                uri(svg, "svg+xml"),
            ]
        )
        for r, sys in enumerate(E.parse(svg).findall('.//*[@class="system"]')):
            ys = [
                int(re.search("M[0-9]+ ([0-9]+)", st[0].get("d"))[1])
                for st in sys.findall('.//*[@class="staff"]')
            ]
            rows = []
            for _ in sys.findall('./*[@class="measure"]'):
                o = (
                    i
                    if i <= 21
                    else (
                        i + 1
                        if i <= 29
                        else (
                            None
                            if i in (30, 39, 62, 76)
                            else (
                                i
                                if i <= 38
                                else i - 1 if i <= 61 else i - 2 if i <= 75 else i - 3
                            )
                        )
                    )
                )
                oldrow = (
                    [str(x) for x in old[o - 1]] + [show(a[o - 1]), show(b[o - 1])]
                    if o
                    else ["—"] * 4
                )
                vs = [
                    " ".join(("+".join(ps) or "rest") + ":" + str(d) for ps, d in seq)
                    for seq in bars[i]
                ]
                w.writerow(
                    [
                        pg,
                        r + 1,
                        i,
                        o,
                        *oldrow[:2],
                        str(F(length(i), 12)),
                        *oldrow[2:],
                        *vs,
                    ]
                )
                rows.append([i, o, *oldrow[:2], str(F(length(i), 12)), *vs])
                i += 1
            x, width = xs[pg - 2]
            data.append(
                [
                    pg,
                    r + 1,
                    [x, bs[r], width, bs[r + 1] - bs[r]],
                    [0, min(ys) - 650, 21000, max(ys) - min(ys) + 3100],
                    rows,
                ]
            )
assert i == 123
html = """<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Climax Galop · Reading desk</title>
<style>body{background:#f3efe6;color:#252729;font:16px system-ui;margin:2% auto;padding:0 3%;max-width:1280px}header,nav{display:flex;align-items:center;gap:10px;flex-wrap:wrap}h1{font:italic 38px Georgia;margin:0 auto 0 0}button,select{font:inherit;padding:8px 12px;background:white;border:1px solid #bcb6a9;border-radius:6px}button{background:#184f4d;color:white;cursor:pointer}small{display:block;font:bold 12px system-ui;text-transform:uppercase;letter-spacing:2px;margin:15px 0 6px;color:#86432b}svg{display:block;width:100%;background:white}section{overflow:auto}table{border-collapse:collapse;width:100%;background:white}td,th{padding:8px;border:1px solid #ddd;text-align:left}td:last-child{font:14px monospace}p{line-height:1.5}input{vertical-align:middle}</style>
<header><h1>Climax Galop</h1><button id=prev>←</button><select id=pick aria-label=System></select><button id=next>→</button><label>Zoom <input id=zoom type=range min=100 max=240 value=100></label></header>
<section><div id=desk></div></section><p>Beat counts use quarter notes. Old positions are approximate near splits and mergers. A dash means no independent counterpart. The original columns show the furthest note ending in each MusicXML part. The new count applies to each voice. Short bars are intentional.</p>
<section><table><thead><tr><th>New</th><th>Old</th><th>Old RH</th><th>Old LH</th><th>New beats</th><th>New pitches · duration in twelfths of a beat</th></tr></thead><tbody id=counts></tbody></table></section>
<p>Each line shows a voice, starting with right and left hand. A third line belongs to the left hand in bars 30–31 and the right hand in 76, 78, 84 and 86. A plus joins simultaneous notes. Zero denotes a grace note. Octaves are sounding pitches.</p>
<script>const data=DATA,assets=ASSETS;
data.forEach(([p,s,x,y,r],i)=>pick.add(new Option('Page '+p+' · System '+s+' · mm. '+r[0][0]+'–'+r.at(-1)[0],i)));
function draw(){let [p,s,x,y,r]=data[pick.selectedIndex];desk.innerHTML=[x,y].map((box,k)=>'<small>'+(k?'Transcription':'1881 engraving')+'</small><svg viewBox="'+box.join(' ')+'"><image href="'+assets[p-2][k]+'" width="'+(k?21000:[1300,1360,1300,1360][p-2])+'" height="'+(k?29700:[1700,1590,1700,1590][p-2])+'"/></svg>').join('');counts.innerHTML=r.map(([i,o,a,b,c,...notes])=>'<tr>'+[i,o||'—',a,b,c,notes.join('<br>')].map(v=>'<td>'+v+'</td>').join('')+'</tr>').join('');prev.disabled=!pick.selectedIndex;next.disabled=pick.selectedIndex===data.length-1}
prev.onclick=()=>{pick.selectedIndex--;draw()};next.onclick=()=>{pick.selectedIndex++;draw()};pick.onchange=draw;zoom.oninput=()=>desk.style.width=zoom.value+'%';draw()</script>"""
Path("out/Reading-desk.html").write_text(
    html.replace("DATA", json.dumps(data)).replace("ASSETS", json.dumps(assets))
)

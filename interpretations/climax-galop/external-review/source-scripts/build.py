from lxml import etree as E
from pathlib import Path
import re, mido

base = "out/Climax-Galop"
bars = {}
for i, line in enumerate(open("notes"), 1):
    bars[i] = []
    for j, v in enumerate(line.strip().split("/")):
        if v.isdigit():
            bars[i].append(bars[int(v)][j])
            continue
        if v.startswith("!"):
            v = " ".join(
                p + ":3 " + p[:-1] + str(int(p[-1]) + 1) + ":3"
                for p in re.findall("[A-G][#b]?\\d", v)
            )
        seq = []
        for x in v.split():
            chord, _, d = x.partition(":")
            seq.append(
                (
                    re.findall("[A-G][#b]?\\d", chord),
                    0 if x.startswith("^") else int(d or 6),
                )
            )
        bars[i].append(seq)


def length(i):
    return {54: 21, 55: 3}.get(i, 24)


def stave(i, j):
    return 1 if j == 0 or (j == 2 and i >= 75) else 2


def add(p, tag, val=None, **kw):
    n = E.SubElement(p, tag, kw)
    if val != None:
        n.text = str(val)
    return n


root = E.Element("score-partwise", version="4.0")
add(add(root, "work"), "work-title", "Climax Galop")
add(root, "movement-title", "Climax Galop")
idn = add(root, "identification")
add(idn, "creator", "Gaylord B. White", type="composer")
add(idn, "source", "Gaylord B. White, 1881. Printed pages 2–5.")
pl = add(add(root, "part-list"), "score-part", id="P1")
add(pl, "part-name", "Piano")
part = add(root, "part", id="P1")
starts = [1, 5, 11, 17, 22, 28, 35, 41, 48, 55, 63, 70, 77, 84, 92, 99, 106, 112, 117]
keys = {1: -3, 22: -4, 39: -3, 55: -4, 76: -1, 96: -2, 112: -3}
ending = {20: 1, 21: 2, 37: 1, 38: 2, 88: 1, 92: 2}


def tie(i, j, k, p):
    if i in (17, 51) and j == 1 and p in ["A3", "C4", "Eb4"]:
        return {1: ["start"], 2: ["stop", "start"], 3: ["stop"]}.get(k, [])
    if j == 0 and i == 121 and k == 1:
        return ["start"]
    if j == 0 and i == 122 and k == 0:
        return ["stop"]
    return []


def direction(tag, value=None, below=False, **kwargs):
    dr = add(m, "direction", placement="below" if below else "above")
    item = add(add(dr, "direction-type"), tag, value, **kwargs)
    add(dr, "staff", 1)
    return item


for i, voices in bars.items():
    m = add(part, "measure", number=str(i), implicit="yes" if length(i) != 24 else "no")
    if i in starts[1:]:
        add(m, "print", **{"new-page" if i in [22, 55, 92] else "new-system": "yes"})
    if i in [5, 22, 60, 96] or i in ending:
        b = add(m, "barline", location="left")
        if i in ending:
            add(b, "ending", number=str(ending[i]), type="start")
        else:
            add(b, "bar-style", "heavy-light")
            add(b, "repeat", direction="forward")
    if i in keys:
        flats = -keys[i]
        a = add(m, "attributes")
        if i == 1:
            add(a, "divisions", 12)
        add(add(a, "key"), "fifths", keys[i])
        if i == 1:
            t = add(a, "time")
            add(t, "beats", 2)
            add(t, "beat-type", 4)
        if i == 1:
            add(a, "staves", 2)
            for j, s in enumerate("GF", 1):
                c = add(a, "clef", number=str(j))
                add(c, "sign", s)
                add(c, "line", j + 1)
    if i in [1, 55, 96, 111, 112]:
        direction(
            "words",
            {
                1: "Gaylord B. White · 1881",
                55: "TRIO",
                96: "marcato",
                111: "D.C. Galop al Coda",
                112: "CODA",
            }[i],
        )
    if i in [54, 112]:
        direction("coda")
    for j, seq in enumerate(voices):
        s = stave(i, j)
        if j:
            add(add(m, "backup"), "duration", length(i))
        t = 0
        state = {}
        beams = {}
        for level in (1, 2):
            groups = {}
            clock = 0
            for ix, (ps, du) in enumerate(seq):
                if ps and du and du <= (9 if level == 1 else 3):
                    span = (
                        6
                        if du == 2
                        else 12 if any(dd in (2, 3, 9) for _, dd in seq) else 24
                    )
                    groups.setdefault((span, clock // span), []).append(ix)
                clock += du
            for group in groups.values():
                for pos, ix in enumerate(group):
                    left = pos > 0 and group[pos - 1] == ix - 1
                    right = pos + 1 < len(group) and group[pos + 1] == ix + 1
                    if left or right:
                        beams[ix, level] = (
                            "continue"
                            if left and right
                            else "begin" if right else "end"
                        )
                    elif level == 2 and (ix, 1) in beams:
                        beams[ix, 2] = (
                            "backward hook"
                            if beams[ix, 1] != "begin"
                            else "forward hook"
                        )

        for k, (ch, d) in enumerate(seq):
            if not j:
                dyn = {
                    4: "sfz",
                    5: "mf",
                    8: "f",
                    9: "mf",
                    12: "f",
                    13: "mf",
                    22: "f",
                    39: "mf",
                    42: "f",
                    43: "mf",
                    46: "f",
                    47: "mf",
                    55: "ff",
                    60: "mf",
                    72: "f",
                    76: "mf",
                }.get(i)
                if dyn and k == 0:
                    add(direction("dynamics", below=True), dyn)
                if i in [3, 4, 101, 103] and not k:
                    direction(
                        "wedge",
                        below=True,
                        type="crescendo" if i in [3, 101] else "stop",
                    )
            for h, p in enumerate(ch or [""]):
                n = add(m, "note")
                if i in (30, 31) and j == 1 and k == 0:
                    n.set("print-object", "no")
                if not d:
                    add(n, "grace", slash="yes")
                if h:
                    add(n, "chord")
                if p:
                    q = add(n, "pitch")
                    add(q, "step", p[0])
                    if len(p) > 2:
                        add(q, "alter", 1 if "#" in p else -1)
                    add(q, "octave", p[-1])
                else:
                    add(n, "rest")
                if d:
                    add(n, "duration", d)
                links = tie(i, j, k, p)
                for link in links:
                    add(n, "tie", type=link)
                add(n, "voice", j + 1)
                add(
                    n,
                    "type",
                    {
                        0: "eighth",
                        2: "16th",
                        3: "16th",
                        6: "eighth",
                        9: "eighth",
                        12: "quarter",
                        18: "quarter",
                        24: "half",
                    }[d],
                )
                if d in [9, 18]:
                    add(n, "dot")
                if p:
                    key = p[0] + p[-1]
                    alt = p[1:-1]
                    prev = state.get(key, "b" if p[0] in "BEADGCF"[:flats] else "")
                    if prev != alt:
                        add(
                            n,
                            "accidental",
                            {"#": "sharp", "b": "flat", "": "natural"}[alt],
                        )
                    state[key] = alt
                if d == 2:
                    tm = add(n, "time-modification")
                    add(tm, "actual-notes", 3)
                    add(tm, "normal-notes", 2)
                if len(voices) > 2 and (j == 2 or s == stave(i, 2)):
                    add(n, "stem", "down" if j == 2 else "up")
                add(n, "staff", s)
                if not h:
                    for level in [1, 2]:
                        if (k, level) in beams:
                            add(n, "beam", beams[k, level], number=str(level))
                no = E.Element("notations")
                for link in links:
                    add(no, "tied", type=link)
                if not h:
                    if d == 2 and t % 6 != 2:
                        add(no, "tuplet", type="start" if t % 6 == 0 else "stop")
                    if i == 59 and j == 1 and k == 0:
                        add(no, "arpeggiate")
                    if (
                        j == 0
                        and i in (8, 12, 25, 27, 29, 33, 42, 46, 56)
                        and k == len(seq) - 1
                        and d == 12
                    ):
                        add(add(no, "articulations"), "accent")
                    if (
                        j == 0
                        and i in (76, 78, 84, 86, 112, 114, 116)
                        and k in (len(seq) - 4, len(seq) - 1)
                    ):
                        add(no, "slur", type="stop" if k == len(seq) - 1 else "start")
                if len(no):
                    n.append(no)
            t += d
        assert t == length(i), (i, j, t)
    if i in [4, 20, 21, 37, 38, 54, 59, 75, 91, 95, 111, 122]:
        b = add(m, "barline", location="right")
        add(
            b,
            "bar-style",
            "light-heavy" if i in (20, 37, 91, 111, 122) else "light-light",
        )
        if i in (20, 21, 37, 38, 91, 95):
            add(
                b,
                "ending",
                number="1" if i in (20, 37, 91) else "2",
                type="stop" if i in (20, 37, 91) else "discontinue",
            )
        if i in (20, 37, 91, 111):
            add(b, "repeat", direction="backward")
E.ElementTree(root).write(
    base + ".musicxml", pretty_print=True, encoding="UTF-8", xml_declaration=True
)

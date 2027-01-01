from ledger import *
from xml.etree.ElementTree import Element, SubElement as sub, indent, ElementTree
import json, re

sea = plan["segments"] == 99
N = len(bars)
assert N == plan["segments"] == sum(map(sum, plan["pages"].values()))
if sea:
    plan["boundaries"] = dict(
        repeat_forward=1, repeat_backward=1, ending_start=2, ending_stop=2
    )


def duration(i):
    return 12 * int(plan.get("partial", {}).get(str(i), 2))


def unpack(s):
    for token in s.split():
        chord, _, d = token.partition(":")
        ns = re.findall(r"[A-G][b#]?\d|-", chord)
        assert "".join(ns) == chord
        yield ns, int(d or 6)


def val(node, tag, x, **kw):
    a = sub(node, tag, kw)
    a.text = str(x)
    return a


def pitch(note, n):
    p = sub(note, "pitch")
    val(p, "step", n[0])
    if len(n) > 2:
        val(p, "alter", 1 if n[1] == "#" else -1)
    val(p, "octave", n[-1])


def direction(m, x="", dynamic=False, **kw):
    d = sub(m, "direction", placement="below" if dynamic else "above")
    dt = sub(d, "direction-type")
    if dynamic:
        sub(sub(dt, "dynamics"), x)
    else:
        val(dt, "words", x)
    val(d, "staff", 1)
    if kw:
        sub(d, "sound", kw)


def write():
    root = Element("score-partwise", version="4.0")
    val(root, "movement-title", title)
    val(sub(root, "identification"), "creator", composer, type="composer")
    val(sub(sub(root, "part-list"), "score-part", id="P1"), "part-name", "Piano")
    p = sub(root, "part", id="P1")
    starts = {}
    k = 1
    for page, lines in plan["pages"].items():
        for j, n in enumerate(lines):
            starts[k] = "new-system" if j else "new-page"
            k += n
    for i in range(1, N + 1):
        m = sub(p, "measure", number=str(i))
        if duration(i) < 24:
            m.set("implicit", "yes")
        if i > 1 and i in starts:
            sub(m, "print", {starts[i]: "yes"})
        if str(i) in plan["keys"]:
            a = sub(m, "attributes")
            if i == 1:
                val(a, "divisions", 12)
            key = sub(a, "key")
            new = plan["keys"][str(i)]
            if i > 1 and new < fifths:
                val(key, "cancel", fifths)
            fifths = new
            val(key, "fifths", new)
            val(key, "mode", "major")
            if i == 1:
                t = sub(a, "time")
                val(t, "beats", 2)
                val(t, "beat-type", 4)
                val(a, "staves", 2)
                for v, s, l in [("1", "G", 2), ("2", "F", 4)]:
                    c = sub(a, "clef", number=v)
                    val(c, "sign", s)
                    val(c, "line", l)
        if sea and i in (58, 60, 62):
            bar = sub(m, "barline", location="left")
            if i == 58:
                sub(bar, "repeat", direction="forward")
            else:
                sub(bar, "ending", number=str((i - 58) // 2), type="start")
        if i in words:
            direction(m, words[i], **({"tempo": "120"} if i == 1 else {}))
        if i in dynamics:
            direction(m, dynamics[i], True)
        for v, seq in enumerate(bars[i], 1):
            if v == 2:
                val(sub(m, "backup"), "duration", duration(i))
            active = {}
            seq = list(unpack(seq))
            assert sum(d for ns, d in seq) == duration(i), i
            for j, (ns, d) in enumerate(seq):
                if v == 1 and (i, j) in grace:
                    g = sub(m, "note")
                    sub(g, "grace", slash="yes")
                    pitch(g, grace[i, j])
                    val(g, "voice", 1)
                    val(g, "type", "eighth")
                    val(g, "stem", "up")
                    val(g, "staff", 1)
                for z, n in enumerate(ns):
                    note = sub(m, "note")
                    if z:
                        sub(note, "chord")
                    if n == "-":
                        sub(note, "rest", {"measure": "yes"} if d == 24 else {})
                    else:
                        pitch(note, n)
                    val(note, "duration", d)
                    tie = ties.get((i, v, j))
                    if tie:
                        sub(note, "tie", type=tie)
                    val(note, "voice", v)
                    if n != "-" or d != 24:
                        val(
                            note,
                            "type",
                            {
                                3: "16th",
                                6: "eighth",
                                12: "quarter",
                                18: "quarter",
                                24: "half",
                            }[d],
                        )
                    if d == 18:
                        sub(note, "dot")
                    if n != "-":
                        token = n[0] + n[-1]
                        alt = n.count("#") - n.count("b")
                        if active.get(token, int(n[0] in "FC"[:fifths])) != alt:
                            val(
                                note,
                                "accidental",
                                {-1: "flat", 0: "natural", 1: "sharp"}[alt],
                            )
                        active[token] = alt
                    val(note, "staff", v)
                    if not z and n != "-":
                        for level, cap in [(1, 6), (2, 3)]:

                            def join(q):
                                return (
                                    0 <= q < len(seq)
                                    and seq[q][0] != ["-"]
                                    and seq[q][1] <= cap
                                )

                            if d <= cap:
                                l, r = join(j - 1), join(j + 1)
                                if l or r:
                                    val(
                                        note,
                                        "beam",
                                        (
                                            "continue"
                                            if l and r
                                            else "begin" if r else "end"
                                        ),
                                        number=str(level),
                                    )
                    nt = sub(note, "notations")
                    if tie:
                        sub(nt, "tied", type=tie)
                    if z == 0 and v == 1 and (i, j) in slurs:
                        sub(nt, "slur", type=slurs[i, j], number="1")
                    if sea and not z and n != "-":
                        if i >= 98:
                            sub(nt, "fermata")
                        if (i == 63 and j > 0) or (
                            (i, j) in grace and v == 1 and i < 98
                        ):
                            sub(sub(nt, "articulations"), "staccato")
                        if (
                            i in (94, 96)
                            or (i in (15, 48, 78) and j and v == 1)
                            or (i == 32 and v == 1)
                            or (86 <= i <= 93 and v == 2)
                        ):
                            sub(sub(nt, "articulations"), "accent")
                    if not len(nt):
                        note.remove(nt)
        if not sea and i in (16, 64):
            direction(
                m,
                "Fine" if i == 16 else "D.C.",
                **({"fine": "yes"} if i == 16 else {"dacapo": "yes"})
            )
        if i == N or i in ([8, 24, 41, 61, 63, 71] if sea else [16, 32, 48]):
            b = sub(m, "barline", location="right")
            val(b, "bar-style", "light-heavy" if i in (61, N) else "light-light")
            if sea and i in (61, 63):
                sub(b, "ending", number=str((i - 59) // 2), type="stop")
            if sea and i == 61:
                sub(b, "repeat", direction="backward", times="2")
    indent(root)
    ElementTree(root).write(base + ".musicxml", encoding="utf-8", xml_declaration=True)


if __name__ == "__main__":
    write()
    open("plan.json", "w").write(json.dumps(plan, indent=2))

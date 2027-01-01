"""Devil’s Blast Galop. Concert pitches, durations in twelfths of a quarter."""

import re, json
from xml.etree.ElementTree import Element, SubElement as sub, ElementTree, indent
from pathlib import Path

plan = json.loads(Path("plan.json").read_text())
bars = {}


def add(m, r, l):
    bars[m] = (r, *l.split("/"))


def hold(root, ch):
    return root + ":24/- " + " ".join([ch] * 3)


G = hold("G3", "B3D4G4")
D = hold("A3", "B3C4F#4")
V = "D3 " + "A3C4F#4 " * 3
add(1, "D5D6:12 A5A6 B5B6", "A3C4F#4A4:12 -:12")
add(2, "C6C7 A5A6 F#5F#6 E5E6", "-:24")
add(3, "D5D6:12 D5D6:12", "-:12 C3C4:12")
add(4, "D5D6:12 D5D6:12", "B2B3:12 A2G3:12")
add(5, "D5D6:24", G)
add(6, "B4B5:12 G5G6:12", G)
add(7, "F#5D6F#6 " * 4, D)
add(8, "F#5D6F#6:12 E5E6:12", D)
add(9, "D5D6 - D5D6 -", V)
add(10, "E5E6 D5D6 A5A6:12", V)
add(11, "A5A6:12 A5A6 A#5A#6", hold("F#3", "A3C4D4"))
add(12, "B5B6 G5G6 D5D6:12", G)
bars[13] = bars[5]
add(14, "B4B5:12 B5B6:12", G)
B = "B2 " + "F#3B3D#4 " * 3
add(15, "B5B6:24", B)
add(16, "F#5F#6:12 D#5D#6:12", B)
add(17, "G#5G#6:12 F#5F#6:12", hold("F#3", "A#3C#4E4"))
add(18, "G#4G#5:12 A#4A#5:12", "F#2 " + "F#3C#4E4 " * 3)
add(19, "B4B5:12 F#5:9 F#5:3", "B2 F#3B3D#4 F#3 A#3C#4E4")
add(20, "B4:12 -:12", "B3D4:12 B2:12")
b = "F#3 A3B3D#4 B2 A3B3D#4"
e = "E3 G#3B3E4 B2 G#3B3E4"
add(21, "B4B5 F#5 F#5F#6 B5", b)
add(22, "F#5F#6 B5 G#5G#6 B5", "D#3 A3B3D#4 B2 A3B3D#4")
add(23, "F#5F#6 B5 E5E6 B5", e)
add(24, "E5E6 G#5:2 A5:2 G#5:2 F##5 G#5", e)
add(25, "A#5 B5 D#6 A5", b)
add(26, "D#5:4 E5:4 D#5:4 A4:12", b)
add(27, "F##5 G#5 C#6 G#5", e)
add(28, "C#5:4 D#5:4 C#5:4 G#4:12", e)
bars[29] = bars[21]
add(30, bars[22][0], "F#3 A3B3D#4 B2 F#3A3B3D#4")
bars[31] = bars[23]
add(32, "E5E6 B5 B4B5:12", e)
add(33, "G4G5 G4G5 F#4F#5 E4E5", "A#2 " + "C#3E3G3 " * 3)
add(34, "G#4G#5 G#4G#5 F#4F#5 E4E5", "B2 " + "E3G#3B3 " * 3)
add(35, "B4B5 B4B5 D#4D#5 D#4D#5", "B2 " + "F#3A3B3 " * 3)
add(36, "E4E5:12 -:12", "E3G#3B3:12 -:12")
add(37, "B4 D5 G4 A4", hold("G3", "B3D4"))
add(38, "B4:24", "G3 D4 B3 G3")
add(39, "C5 F#5 A4 B4", hold("A3", "B3D4F#4"))
add(40, "C5:24", hold("A3", "C4D4F#4"))
add(41, "C#5 D5 B5 A5", hold("F#3", "A3C4D4"))
bars[42] = bars[41]
add(43, "A#4 B4 A5 G5", "G3B3D4G4:12 -:12")
add(44, "E#4 F#4 E5 D5", "A3C4D4:12 -:12")
bars[45] = bars[37]
add(46, "B4:24", "B3 D4 B3 G3")
add(47, "A4 F#5 B4 C#5", "A3 D4F#4 E4G4 E4G4")
add(48, "D5:24", "D4F#4 A4 F#4 D4")
add(49, "G5D6:4 E6:4 D6:4 G5C#6:12", "A2 " + "A3E4G4 " * 3)
add(50, "F#5B5 F#5A5 F#5A5:12", "D3 " + "A3D4F#4 " * 3)
add(51, "A5:2 B5:2 A5:2 G5 B4 C#5", "A3 " + "E4G4 " * 3)
add(52, "D5:12 -:12", "D4F#4 D4:3 D4:3 D4 D4")
add(53, "D5:12 B5:12", G)
add(54, "B5:12 A5 G5", G)
add(55, "C6:12 F#5F#6:12", hold("A3", "C4D4F#4"))
add(56, "F#5F#6:24", bars[55][1] + "/" + bars[55][2])
d = hold("D3", "F#3A3C4")
add(57, "D5:12 C6:12", d)
add(58, "C6:12 B5 A5", d)
add(59, "A#5 B5 E6 D6", "G3B3D4G4:12 -:12")
add(60, "C6 A5 F#5 E5", "A3C4F#4A4:12 -:12")
bars[61] = bars[53]
bars[62] = bars[54]
add(63, "F#5F#6:12 E5E6:12", hold("C3", "E3A3"))
add(64, "D5D6:12 C5C6:12", bars[63][1] + "/" + bars[63][2])
add(65, "A#5 B5 C6 B5", hold("D3", "G3B3"))
add(66, "G#5 A5 B5 A5", d)
add(67, "G5:12 D6:9 D6:3", "G3B3:12 D3F#3A3C4:12")
add(68, "G5G6:12 -:12", "G3B3:12 -:12")


def val(el, k, v, **attrs):
    x = sub(el, k, attrs)
    x.text = str(v)
    return x


def unpack(s):
    for word in s.split():
        pitch, _, dur = word.partition(":")
        notes = re.findall("[A-G][#b]{0,2}[0-9]|-", pitch)
        assert "".join(notes) == pitch
        yield notes, int(dur or 6)


def direction(m, kind, text="", **attrs):
    d = sub(m, "direction", placement="above" if kind == "words" else "below")
    t = sub(d, "direction-type")
    if kind == "dynamic":
        sub(sub(t, "dynamics"), text)
    elif kind == "wedge":
        sub(t, "wedge", type=text)
    else:
        val(t, kind, text)
    val(d, "staff", 1)
    if attrs:
        sub(d, "sound", attrs)


def write():
    root = Element("score-partwise", version="4.0")
    val(root, "movement-title", "Devil’s Blast Galop")
    val(
        sub(root, "identification"),
        "creator",
        "H. B. Hart (1880)",
        type="composer",
    )
    p = sub(sub(root, "part-list"), "score-part", id="P1")
    val(p, "part-name", "Piano")
    p = sub(root, "part", id="P1")
    start = 1
    breaks = {}
    for page, lines in enumerate(plan["pages"].values()):
        for j, n in enumerate(lines):
            breaks[start] = "new-page" if j == 0 else "new-system"
            start += n
    for i in range(1, 69):
        m = sub(p, "measure", number=str(i))
        if i > 1 and i in breaks:
            sub(m, "print", {breaks[i]: "yes"})
        if i in (1, 21, 37):
            a = sub(m, "attributes")
            if i == 1:
                val(a, "divisions", 12)
            k = sub(a, "key")
            if i == 37:
                val(k, "cancel", 4)
            val(k, "fifths", plan["keys"][str(i)])
            val(k, "mode", "major")
            if i == 1:
                t = sub(a, "time")
                val(t, "beats", 2)
                val(t, "beat-type", 4)
                val(a, "staves", 2)
                for num, sign, line in [("1", "G", 2), ("2", "F", 4)]:
                    cl = sub(a, "clef", number=num)
                    val(cl, "sign", sign)
                    val(cl, "line", line)
        if i == 37:
            sub(sub(m, "barline", location="left"), "repeat", direction="forward")
        if i == 1:
            direction(m, "words", "Tempo di Galop", tempo="120")
        if i in (1, 5, 29, 33, 37, 61, 67):
            direction(
                m,
                "dynamic",
                {1: "f", 5: "mf", 29: "f", 33: "ff", 37: "p", 61: "f", 67: "ff"}[i],
            )

        def shift(kind):
            d = sub(m, "direction", placement="above")
            sub(
                sub(d, "direction-type"),
                "octave-shift",
                type=kind,
                size="8",
                number="1",
            )
            val(d, "staff", 1)

        if i in (1, 63):
            shift("down")
        active = {}
        for v, s in enumerate(bars[i], 1):
            if v > 1:
                val(sub(m, "backup"), "duration", 24)
            if v == 1 and i in (53, 57, 61):
                g = sub(m, "note")
                sub(g, "grace", slash="yes")
                pch = sub(g, "pitch")
                val(pch, "step", "E")
                val(pch, "octave", 5)
                val(g, "voice", 1)
                val(g, "type", "eighth")
                val(g, "stem", "up")
                val(g, "staff", 1)
            seq = list(unpack(s))
            assert sum(d for _, d in seq) == 24, i
            for j, (ns, d) in enumerate(seq):
                for a, n in enumerate(ns):
                    note = sub(m, "note")
                    if a:
                        sub(note, "chord")
                    if n == "-":
                        sub(note, "rest")
                        if v == 3:
                            note.set("print-object", "no")
                    else:
                        pi = sub(note, "pitch")
                        val(pi, "step", n[0])
                        if "#" in n:
                            val(pi, "alter", n.count("#"))
                        val(pi, "octave", n[-1])
                    val(note, "duration", d)
                    val(note, "voice", v)
                    val(
                        note,
                        "type",
                        {
                            2: "16th",
                            3: "16th",
                            4: "eighth",
                            6: "eighth",
                            9: "eighth",
                            12: "quarter",
                            24: "half",
                        }[d],
                    )
                    if d == 9:
                        sub(note, "dot")
                    if n != "-":
                        token = (min(v, 2), n[0], n[-1])
                        old = active.get(
                            token, int(n[0] in ("FCGD" if 21 <= i <= 36 else "F"))
                        )
                        alt = n.count("#")
                        if (
                            alt != old
                            or (i == 34 and j == 0 and n[0] == "G")
                            or (i == 34 and j == 1 and n == "G#3")
                            or (i in (43, 44) and j == 2)
                        ):
                            val(
                                note,
                                "accidental",
                                ["natural", "sharp", "double-sharp"][alt],
                            )
                        active[token] = alt
                    if d in [2, 4]:
                        tm = sub(note, "time-modification")
                        val(tm, "actual-notes", 3)
                        val(tm, "normal-notes", 2)
                    if n != "-":
                        val(
                            note,
                            "stem",
                            "up" if v == 2 and len(bars[i]) == 3 else "down",
                        )
                    val(note, "staff", min(v, 2))
                    if a or n == "-":
                        continue
                    for level, maxd in [(1, 9), (2, 3)]:
                        if d > maxd:
                            continue

                        def join(q):
                            return (
                                0 <= q < len(seq)
                                and seq[q][0] != ["-"]
                                and seq[q][1] <= maxd
                                and not (
                                    v == 1
                                    and (
                                        (i == 24 and {q, j} == {3, 4})
                                        or (i == 51 and {q, j} == {3, 4})
                                    )
                                )
                            )

                        l, r = join(j - 1), join(j + 1)
                        if l or r:
                            val(
                                note,
                                "beam",
                                "continue" if l and r else "begin" if r else "end",
                                number=str(level),
                            )
                        elif d == 3:
                            val(note, "beam", "backward hook", number="2")
                    nt = sub(note, "notations")
                    if d in [2, 4]:
                        if j == 0 or seq[j - 1][1] != d:
                            sub(nt, "tuplet", type="start", placement="above")
                        if j == len(seq) - 1 or seq[j + 1][1] != d:
                            sub(nt, "tuplet", type="stop")
                    if v == 1 and i in (65, 66):
                        if j < 2:
                            sub(
                                nt,
                                "slur",
                                type="start" if j == 0 else "stop",
                                number="1",
                            )
                        else:
                            sub(sub(nt, "articulations"), "staccato")
                    if v == 1 and i == 63 and j == 0:
                        sub(sub(nt, "articulations"), "accent")
                    if not len(nt):
                        note.remove(nt)
            if v == 1 and i in (17, 64):
                shift("stop")
        if i in (4, 20, 36, 52, 68):
            bar = sub(m, "barline", location="right")
            val(bar, "bar-style", "light-heavy" if i in (52, 68) else "light-light")
            if i == 52:
                sub(bar, "repeat", direction="backward")
    indent(root)
    ElementTree(root).write(
        "out/Devils-Blast-Galop.musicxml", encoding="utf-8", xml_declaration=True
    )


if __name__ == "__main__":
    write()

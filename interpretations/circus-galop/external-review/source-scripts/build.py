"""Circus Galop, reading of printed pages 2 and 3. Durations in sixteenths."""

import re, json
from xml.etree.ElementTree import Element, SubElement as sub, ElementTree, indent
from pathlib import Path

plan = json.loads(Path("plan.json").read_text())
bars = {}


def add(m, r, l):
    bars[m] = (r, *l.split("/"))


def held(root, ch, last=False):
    return root + ":8/- " + (ch + " " + ch + ":4" if last else " ".join([ch] * 3))


c = "C4E4 G3 C4E4 G3"
g = "B3F4 G3 B3F4 G3"
for m, r, l in [
    (1, "E5 A5 G5:4", c),
    (2, "D5 A5 G5:4", g),
    (3, "E5 F5 D5:4", g),
    (4, "D5 E5 C5:4", c),
    (7, "G5 F5:1 E5:1 D5 E5:1 D5:1", g),
    (8, "C5:8", "C4E4 G3 C4E4:4"),
]:
    add(m, r, l)
bars[5] = bars[1]
bars[6] = bars[2]
for i in range(1, 9):
    bars[i + 8] = bars[i + 32] = bars[i]
G = held("G3", "B3D4")
A = held("A3", "C4D4")
add(17, "D5 B5 A5 G5", G)
add(18, "G5:4 F#5:4", A)
add(19, "- D5 E5 F#5", held("D3", "A3C4"))
add(20, "G5 B5 D6:4", G)
bars[21] = bars[17]
add(22, "G5:1 F#5:1 A5:1 G5:1 F#5:4", A)
bars[23] = bars[19]
add(24, "G5:8", held("G3", "B3D4", True))
for i in range(17, 24):
    bars[i + 8] = bars[i]
add(32, "A5:4 F5:4", "G3B3:8")
F = held("F3", "A3C4")
B = held("G3", "Bb3C4")
C = held("C3", "E3G3")
add(41, "C5A5 C5A5 C5A5 C5A5", F)
add(42, "C5A5:6 C5F5", F)
add(43, "C5F5 C5E5 C5E5 C5E5", B)
add(44, "Bb4E5:8", B)
add(45, "C5Bb5 C5Bb5 C5Bb5 C5Bb5", C)
add(46, "C5Bb5:6 C5E5", C)
add(47, "C5G5 C5F5 C5F5 C5F5", F)
add(48, "C5F5:8", F)
for i in range(41, 48):
    bars[i + 8] = bars[i]
add(51, "C5E5 C5E5 C5E5 C5E5", B)
add(52, "C5E5:8", B)
add(56, "C5F5:8", "F3A3C4:8")


def val(el, k, v, **attrs):
    x = sub(el, k, attrs)
    x.text = str(v)
    return x


def unpack(s):
    for word in s.split():
        pitch, _, dur = word.partition(":")
        notes = re.findall("[A-G][#b]?[0-9]|-", pitch)
        assert "".join(notes) == pitch
        yield notes, int(dur or 2)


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
    val(root, "movement-title", "Circus Galop")
    val(
        sub(root, "identification"),
        "creator",
        "Francis Mueller (1878)",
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
    for i in range(1, 57):
        m = sub(p, "measure", number=str(i))
        if i > 1 and i in breaks:
            sub(m, "print", {breaks[i]: "yes"})
        if i in (1, 17, 33, 41):
            a = sub(m, "attributes")
            if i == 1:
                val(a, "divisions", 4)
            k = sub(a, "key")
            if i == 33:
                val(k, "cancel", 1)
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
        if i == 41:
            sub(sub(m, "barline", location="left"), "repeat", direction="forward")
            direction(m, "words", "Trio")
        if i in (1, 17, 33, 41, 49):
            direction(m, "dynamic", "f" if i in (17, 49) else "p")
        if i == 32:
            direction(m, "wedge", "diminuendo")
        for v, s in enumerate(bars[i], 1):
            if v > 1:
                val(sub(m, "backup"), "duration", 8)
            staff = min(2, v)
            seq = list(unpack(s))
            assert sum(d for _, d in seq) == 8
            for j, (notes, d) in enumerate(seq):
                for a, n in enumerate(notes):
                    note = sub(m, "note")
                    if a:
                        sub(note, "chord")
                    tie = (
                        "start"
                        if (i, v, n) == (55, 2, "F3")
                        else "stop" if (i, v, n) == (56, 2, "F3") else ""
                    )
                    if n == "-":
                        sub(note, "rest")
                        if v == 3:
                            note.set("print-object", "no")
                    else:
                        pitch = sub(note, "pitch")
                        val(pitch, "step", n[0])
                        if len(n) == 3:
                            val(pitch, "alter", 1 if n[1] == "#" else -1)
                        val(pitch, "octave", n[-1])
                    val(note, "duration", d)
                    if tie:
                        sub(note, "tie", type=tie)
                    val(note, "voice", v)
                    val(
                        note,
                        "type",
                        {1: "16th", 2: "eighth", 4: "quarter", 6: "quarter", 8: "half"}[
                            d
                        ],
                    )
                    if d == 6:
                        sub(note, "dot")
                    if i == 32 and n == "F5":
                        val(note, "accidental", "natural")
                    if n != "-":
                        val(
                            note,
                            "stem",
                            "up" if v == 2 and len(bars[i]) == 3 else "down",
                        )
                    val(note, "staff", staff)
                    if a or n == "-":
                        continue
                    for level, maxd in [(1, 2), (2, 1)]:
                        if d > maxd:
                            continue

                        def joins(q):
                            return (
                                0 <= q < len(seq)
                                and seq[q][0] != ["-"]
                                and seq[q][1] <= maxd
                                and not (
                                    i in [7, 15, 39] and v == 1 and {j, q} == {2, 3}
                                )
                            )

                        left, right = joins(j - 1), joins(j + 1)
                        if left or right:
                            val(
                                note,
                                "beam",
                                (
                                    "continue"
                                    if left and right
                                    else "begin" if right else "end"
                                ),
                                number=str(level),
                            )
                    nt = sub(note, "notations")
                    if tie:
                        sub(nt, "tied", type=tie)
                    if i <= 16 or 33 <= i <= 40:
                        if v == 1 and i % 8 == 0:
                            sub(nt, "slur", type="stop", number="1")
                        elif j == 0:
                            sub(
                                nt,
                                "slur",
                                type="start",
                                number=str(v),
                                placement="above",
                            )
                        elif j == len(seq) - 1 and not (v == 1 and i % 8 == 7):
                            sub(nt, "slur", type="stop", number=str(v))
                    elif v == 1 and 17 <= i <= 32 and i != 24:
                        if j == (1 if seq[0][0] == ["-"] else 0):
                            sub(nt, "slur", type="start", number="1", placement="above")
                        if j == len(seq) - 1:
                            sub(nt, "slur", type="stop", number="1")
                    if v == 1 and (
                        (j == 0 and (i in [18, 26] or 41 <= i <= 55 and i != 49))
                        or (i == 32 and j == 1)
                    ):
                        sub(sub(nt, "articulations"), "strong-accent", type="up")
                    if i == 32 and v == 1:
                        sub(nt, "fermata")
                    if not len(nt):
                        note.remove(nt)
        if i == 32:
            direction(m, "wedge", "stop")
        if i == 40:
            direction(m, "words", "Fine", fine="yes")
        if i == 56:
            direction(m, "words", "D.C. al Fine", dacapo="yes", **{"time-only": "2"})
        if i in (16, 32, 40, 56):
            bar = sub(m, "barline", location="right")
            val(bar, "bar-style", "light-heavy" if i == 56 else "light-light")
            if i == 56:
                sub(bar, "repeat", direction="backward")
    indent(root)
    ElementTree(root).write(
        "out/Circus-Galop.musicxml", encoding="utf-8", xml_declaration=True
    )


if __name__ == "__main__":
    write()

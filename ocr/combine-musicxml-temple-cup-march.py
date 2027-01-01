#!/usr/bin/env python3
"""Rebuild the scan reading of M. Johnson's Temple Cup March (1896)."""

from pathlib import Path
import re
import struct
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
TITLE = "Temple Cup March"
STEM = "temple-cup-march"
DIV = 2                       # MusicXML units per quarter note
PPQ = 480                     # MIDI pulses per quarter note
BPM = 120                     # audition only, no tempo text in the print

# One line per printed measure, including partial measures. Fields are
# number | treble | bass | optional second treble voice. See README for key.
READING = """
# 0003, system 1
 1 | G4G5 G4G5/8 G4G5/8 G4G5 G4G5 | E2E3 G3B3E4 G3B3E4 G3B3E4
 2 | G4G5/2. B4 | E2E3 G3B3E4 G3B3E4 G3B3E4
 3 | E5 G5 B4 E5 | E2E3 G3B3E4 G3B3E4 G3B3E4
 4 | G5/2 r/8 G5/8( A5/8 G5/8) | E2E3 G3B3E4/8 G3B3E4/8 G3B3E4 G3B3E4
 5 | F5 F4F5/8 F4F5/8 F4F5 F4F5 | B1B2 A3B3D4 A3B3D4 A3B3D4
# 0003, system 2
 6 | F4F5/2. C5C6 | B1B2 A3B3D4/8 A3B3D4/8 A3B3D4 A3B3D4
 7 | B4B5 F5 C5C6 B4B5 | B1B2 A3B3D4 F3 A3B3D4
 8 | G5 G5/8(* F5/8*) En5/8( F5/8) G5/8(* A5/8*) | E3G3B3E4 r B2D3A3/2!
 9 | B5/8* A5/8* G5/8* A5/8* B5 B4 | E3 G3B3E4 G3B3E4 G3B3E4
10 | C5 D5 E5 B4En5! | F3 A3B3D4 G3B3E4 C3C4!
# 0003, system 3
11 | A4F5/8 Eb5/8 D5/8 E5/8 F5 C5C6 | F3 A3C4 A2 F3A3C4
12 | B4B5 A4A5 G4G5 F#4F#5 | F3 A3B3D4 B2 A3B3D4
13 | G4G5 A5/8 G5/8 En5/8( F5/8 G5/8 A5/8) | E3 G3B3E4 A2 F3A3C4
14 | B5/4. B5/8 C6 B5 | B2 G3B3E4 G3B3E4 G3B3E4
15 | An4G5/2 Ab4F5/2 | C3 F3An3E4 B2 Ab3B3D4
16 | G4E5/2~ G4E5 | E3 G3B3E4 G3B3E4
# 0003, system 4
17 | E5/8( F5/8) | r
18 | B4G5 B4G5 B4F5 B4F5 | E3 G3B3E4 B2 A3B3D4
19 | B4E5 B4E5 r E5/8 F5/8 | E3 G3B3E4 G3B3E4 G3B3E4
20 | G5 B4G5 Bn4F5 B4F5 | E3 G3B3E4 D3 F3G3Bn3
21 | C5E5 C5E5 r Bb4 | C3 E3G3C4 E3G3C4 r
22 | B4B5/4. An5/8 B5 B4 | F3 A3B3D4 B2 A3B3D4
23 | E5 G4G5 B4B5 B4 | E3 G3B3E4 B2 G3B3E4
# 0003, system 5
24 | E5 G5 A5 G5 | C3 E3G3C4 A2 F3C4
25 | F5/2. B4 | B2 A3B3D4/8 A3B3D4/8 A3B3D4 A3B3D4
26 | E5 D5/8 E5/8 F5 E5/8 F5/8 | E3 G3B3E4 B2 A3B3D4
27 | G4G5 B4G5! E5G5 B4 | E3 G3B3E4 G3B3E4 G3B3E4
28 | G5^ F5/8 G5/8 A5^ G5/8 A5/8 | E3 G3B3E4 F3 A3B3D4
29 | B5 E6 D6 C6 | G3 B3E4 A3 C4E4
# 0003, system 6
30 | B5/4. An5/8 B5 B4 | F3 A3B3D4 E3 G3B3E4
31 | C5 C5A5 B4G5 A4F5 | A2 A3C4 B2 A3B3D4
32 | G4E5/1~ | E3G3B3E4 C2C3 B1B2 G1G2
33 | G4E5 r r | E2 r G3B3E4
34 | G4E5/1~ | E3G3B3E4 C2C3 B1B2 G1G2
35 | G4E5 B4B5 B4B5 B4B5 | E2 r r/2

# 0004, system 1
36 | A5A6/2 F5F6/2 | B2 A3B3D4 B2 A3B3D4
37 | D5D6/2 B4B5/4. B5/8 | B2 A3B3D4 B2 A3B3D4
38 | C5C6 B4B5 G5/2~ | E3 G3B3E4 G3B3E4 G3B3E4
39 | G5 B4B5 B4B5 B4B5 | E3 G3B3E4 G3B3E4 G3B3E4
40 | B4B5 C5C6 B4B5/2 | E3 G3B3E4 B2 G3B3E4
41 | B4A5/2 B4G5/2 | D3 A3B3F4 E3 G3B3E4
# 0004, system 2
42 | B4F5/1~ | B2 D3F3B3 D3F3B3 D3F3B3
43 | B4F5 r B4/4. B4/8 | B2D3F3B3 r E3G3Db4/2
44 | C5/2 Dn5/2 | A2 E3A3C4 F3 A3B3Dn4
45 | E5 B4 An4 B4 | E3 G3B3E4 G3B3E4 G3B3E4
46 | C5 D5 E5 F5 | F3 A3B3D4 B2 A3B3D4
47 | G5 A5 B4G5/4. B4B5/8 | E3 G3B3E4 G3B3E4 G3B3E4
# 0004, system 3
48 | B4G5/2 B4E5/2 | B2 G3B3E4 G3B3E4 G3B3E4
49 | B4F5/2 C5 D5 | B2 A3B3D4 A3B3D4 A3B3D4
50 | G4E5/1~ | E3 G3B3E4 B2B3 G2G3
51 | G4E5 B4B5 B4B5 B4B5 | E2E3 r r/2
52 | G4E5/1~ | E3 G3B3E4 B2B3 G2G3
53 | G4E5 r E5G5B5E6 r | E2E3 r E3G3B3E4 r
# 0004, system 4. Four flats from here on.
54 | C5 D5 E5 F5 | A2 E3A3C4 E3A3C4 E3A3C4
55 | E5 C5 A4/2 | A2 E3A3C4 E3A3C4 E3A3C4
56 | A5/4. G5/8 A5/4. G5/8 | D3 F3A3D4 D3 F3A3D4 | A4/2 F5/2
57 | A5/2 F5/2 | D3 F3A3D4 F3A3D4 F3A3D4 | A4/1
58 | A4A5 B4B5 C5C6 D5D6 | A2 E3A3C4 A2 F3A3D4
59 | C5C6 B4B5 A4A5/2 | A2 E3A3C4 E3A3C4 E3A3C4
# 0004, system 5
60 | F5/4. E5/8 F5/4. E5/8 | A2 E3A3C4 A2 E3A3C4
61 | G4D5F5/2 G4B4E5/2 | B2 E3G3D4 E2E3 E3G3D4
62 | C5 D5 E5 F5 | A2 E3A3C4 E3A3C4 E3A3C4
63 | E5 C5 A4/2 | A2 E3A3C4 E3A3C4 E3A3C4
64 | A5/4. G5/8 B5 A5 | C2C3 E3A3 C3 E3A3
65 | G5 F5 E5/2 | D3 F3A3 A2 C3E3A3

# 0005, system 1
66 | F5 F5/2! E5 | E2 E3A3C4 E3A3C4 E3A3C4
67 | C5F5/2 B4G5/2 | E2 E3A3C4 E3 G3D4
68 | A4A5/1~ | A2 E3A3C4 E3A3C4 E3A3C4
69 | A4A5 r E4E5/2! | E3A3C4 r E3G3D4/2!
70 | A4A5/1~ | A2 E3A3C4 E3A3C4 E3A3C4
71 | A4A5 r r/2 | E3A3C4 C2C3! B1B2! A1A2!
# 0005, system 2. Opening repeat dots only.
72 | G4B4D5E5/4. G4B4D5E5/8 G4B4D5E5/2~ | E1E2 E3G3D4 E3G3D4 E3G3D4
73 | G4B4D5E5 r r/2 | E2E3! F2F3! G2G3! E2E3!
74 | F4A4E5/4. F4A4E5/8 F4A4E5/2~ | F2F3 A3E4 A3E4 A3E4
75 | F4A4E5 r r/2 | F2F3! G2G3! A2A3! F2F3!
76 | E5/4. E5/8 F5 E5 | G3 B3D4E4 E3 B3D4E4
# 0005, system 3
77 | D5/4. D5/8 E5 D5 | G3 B3D4E4 B3D4E4 B3D4E4
78 | C5 D5 E5 F5 | A2 E3A3C4 E3A3C4 E3A3C4
79 | E5/1 | A2 E3A3C4 E3A3C4 E3A3C4
80 | G4B4D5E5/4. G4B4D5E5/8 G4B4D5E5/2~ | E2E3 E3G3D4 E3G3D4 E3G3D4
81 | G4B4D5E5 r r/2 | E2E3! F2F3! G2G3! E2E3!
# 0005, system 4
82 | A4C5E5/4. A4C5E5/8 A4C5E5/2~ | A2 E3A3C4 E3A3C4 E3A3C4
83 | A4C5E5 r r/2 | A1A2! B1B2! C2C3! A1A2!
84 | G5 F5/2! B4 | D2D3 F3B3D4 F3B3D4 F3B3D4
85 | F5 E5/2! A4A5 | E2E3 E3A3C4 E3A3C4 E3A3C4
86 | G4G5 A4A5 B4B5 Bn4Bn5 | E2E3 E3G3D4 E3G3D4 E3G3D4
# 0005, system 5
87 | C5C6 D5D6 Dn5Dn6 E5E6 | A2 E3A3C4 A2 E3A3C4
88 | G5 F5/2! B4 | D2D3 D3F3B3 D3F3B3 D3F3B3
89 | F5 E5/2! C5C6 | E2E3 E3A3C4 E3A3C4 E3A3C4
90 | F5F6* E5E6* D5D6* B4B5* | E2E3 E3G3D4 E2E3 E3G3D4
91 | A4A5 r A5C6E6A6 r | A3C4 r A2C3E3A3 r
"""

PAGES = {3: (1, 6, 11, 17, 24, 30), 4: (36, 42, 48, 54, 60),
         5: (66, 72, 77, 82, 87)}
SHORT = {16: 6, 17: 2, 33: 6}  # eighths
KEYS = {1: -3, 54: -4}
# First bar, beginning of first ending, beginning of second ending, last bar.
REPEATS = [(17, 32, 34, 35), (36, 50, 52, 53), (54, 68, 70, 71)]
OPEN = {start for start, *_ in REPEATS} | {72}
ENDINGS = {a: "1" for _, a, _, _ in REPEATS} | {b: "2" for _, _, b, _ in REPEATS}
# (printed bar, zero-based offset in eighths): (staff, marking).
DYNAMICS = {(1, 0): (1, "ff"), (33, 4): (2, "sfz"), (35, 2): (1, "ff"),
            (36, 0): (1, "ff"), (53, 4): (1, "fz"), (54, 0): (1, "p"),
            (72, 0): (1, "ff"), (91, 4): (1, "fz")}

TOKEN = re.compile(r"(r|(?:[A-G][nb#]?\d)+)(?:/([1248])(\.)?)?([*!^~()]*)")
PITCH = re.compile(r"([A-G])([nb#]?)(\d)")
ALTER = {"n": 0, "b": -1, "#": 1}
SIGN = {-1: "flat", 0: "natural", 1: "sharp"}
LENGTHS = {"1": "whole", "2": "half", "4": "quarter", "8": "eighth"}
SEMITONE = dict(zip("CDEFGAB", [0, 2, 4, 5, 7, 9, 11]))


def check(condition, message):
    if not condition:
        raise ValueError(message)


def element(parent, tag, content=None, **attrs):
    node = ET.SubElement(parent, tag, attrs)
    if content is not None:
        node.text = str(content)
    return node


def score_header():
    score = ET.Element("score-partwise", version="4.0")
    element(element(score, "work"), "work-title", TITLE)
    info = element(score, "identification")
    element(info, "creator", "M. Johnson", type="composer")
    element(info, "rights", "Copyright 1896 by M. Johnson.")
    enc = element(info, "encoding")
    element(enc, "software", "Forgotten Staves — scan transcription")
    for attr in ("new-system", "new-page"):
        element(enc, "supports", type="yes", element="print", attribute=attr, value="yes")
    element(info, "source", "1896 print, music pages 3–5 (0003.jpg through 0005.jpg)")
    defaults = element(score, "defaults")
    scaling = element(defaults, "scaling")
    element(scaling, "millimeters", 7)
    element(scaling, "tenths", 40)
    layout = element(defaults, "page-layout")
    element(layout, "page-height", 1680)
    element(layout, "page-width", 1300)
    margins = element(layout, "page-margins", type="both")
    for side in ("left", "right", "top", "bottom"):
        element(margins, side + "-margin", 65)
    element(element(defaults, "staff-layout", number="2"), "staff-distance", 75)
    sp = element(element(score, "part-list"), "score-part", id="P1")
    element(sp, "part-name", "Piano", **{"print-object": "no"})
    inst = element(sp, "score-instrument", id="P1-I1")
    element(inst, "instrument-name", "Piano")
    midi = element(sp, "midi-instrument", id="P1-I1")
    element(midi, "midi-channel", 1)
    element(midi, "midi-program", 1)
    return score, element(score, "part", id="P1")


def start_bar(part, n):
    m = element(part, "measure", number=str(n))
    if n in SHORT:
        m.set("implicit", "yes")
    for starts in PAGES.values():
        if n in starts and n != 1:
            element(m, "print", **{"new-page" if n == starts[0] else "new-system": "yes"})
    if n in OPEN or n in ENDINGS:
        left = element(m, "barline", location="left")
        if n in ENDINGS:
            k = ENDINGS[n]
            element(left, "ending", k, number=k, type="start")
        if n in OPEN:
            element(left, "bar-style", "heavy-light")
            element(left, "repeat", direction="forward")
    if n in KEYS:
        att = element(m, "attributes")
        if n == 1:
            element(att, "divisions", DIV)
        key = element(att, "key")
        element(key, "fifths", KEYS[n])
        element(key, "mode", "major")
        if n == 1:
            time = element(att, "time", symbol="common")
            element(time, "beats", 4)
            element(time, "beat-type", 4)
            element(att, "staves", 2)
            element(att, "part-symbol", "brace")
            for staff, sign, line in [(1, "G", 2), (2, "F", 4)]:
                clef = element(att, "clef", number=str(staff))
                element(clef, "sign", sign)
                element(clef, "line", line)
    return m


def finish_bar(m, n):
    first = n in {b - 1 for _, _, b, _ in REPEATS}
    second = n in {end for _, _, _, end in REPEATS}
    if first or second or n in (16, 91):
        right = element(m, "barline", location="right")
        element(right, "bar-style", "light-heavy" if first or n == 91 else "light-light")
        if first or second:
            element(right, "ending", number="1" if first else "2", type="stop")
        if first:
            element(right, "repeat", direction="backward", times="2")


def pitches(token, key, state):
    result = []
    for step, sign, octave in PITCH.findall(token):
        default = -1 if step in "BEAD"[:-key] else 0
        if sign:
            state[step, octave] = ALTER[sign]
        alt = state.get((step, octave), default)
        result.append((step, alt, octave, SIGN[alt] if sign else None))
    return result


def notations(note, ties, flags):
    if not (ties or flags):
        return
    marks = element(note, "notations")
    for tie in ties:
        element(marks, "tied", type=tie)
    if "(" in flags:
        element(marks, "slur", type="start", number="1", placement="above")
    if ")" in flags:
        element(marks, "slur", type="stop", number="1")
    if "^" in flags:
        element(element(marks, "ornaments"), "inverted-mordent", placement="above")
    if "*" in flags or "!" in flags:
        art = element(marks, "articulations")
        if "*" in flags:
            element(art, "staccato", placement="above")
        if "!" in flags:
            element(art, "accent", placement="above")


def write_voice(m, n, staff, voice, line, key, pending):
    pos = 0
    state = {}
    tokens = [TOKEN.fullmatch(t) for t in line.split()]
    check(all(tokens), f"Bad token in m. {n}: {line}")
    beamable = [t[1] != "r" and t[2] == "8" for t in tokens]
    for i, t in enumerate(tokens):
        symbol, value, dot, flags = t.groups()
        value = value or "4"
        dur = 8 // int(value)
        if dot:
            dur += dur // 2
        mark = DYNAMICS.get((n, pos))
        if mark and staff == mark[0] and voice != 2:
            d = element(m, "direction", placement="below" if staff == 1 else "above")
            element(element(element(d, "direction-type"), "dynamics"), mark[1])
            element(d, "staff", staff)
        chord = pitches(symbol, key, state)
        sounds = [p[:3] for p in chord]
        ties = []
        if voice in pending:
            check(pending.pop(voice) == sounds, f"Unmatched tie at m. {n}")
            ties.append("stop")
        if "~" in flags:
            pending[voice] = sounds
            ties.append("start")
        for j, pitch in enumerate(chord or [None]):
            note = element(m, "note")
            if j:
                element(note, "chord")
            if pitch:
                step, alt, octave, accidental = pitch
                p = element(note, "pitch")
                element(p, "step", step)
                if alt or accidental:
                    element(p, "alter", alt)
                element(p, "octave", octave)
            else:
                element(note, "rest")
            element(note, "duration", dur)
            for tie in ties:
                element(note, "tie", type=tie)
            element(note, "voice", voice)
            element(note, "type", LENGTHS[value])
            if dot:
                element(note, "dot")
            if pitch and accidental:
                element(note, "accidental", accidental)
            if pitch and value != "1":
                if staff == 1:
                    stem = "up" if (n in (56, 57) and voice == 1) or (n, pos) in {
                        (45, 4), (55, 4), (63, 4)} else "down"
                else:
                    heights = [7 * int(o) + "CDEFGAB".index(s) for s, _, o, _ in chord]
                    stem = "up" if min(heights) + max(heights) < 44 else "down"
                element(note, "stem", stem)
            element(note, "staff", staff)
            if j == 0 and beamable[i]:
                before = i > 0 and beamable[i - 1] and pos % 4 != 0
                after = i + 1 < len(tokens) and beamable[i + 1] and (pos + 1) % 4 != 0
                if before or after:
                    beam = "continue" if before and after else "end" if before else "begin"
                    element(note, "beam", beam, number="1")
            notations(note, ties, flags.replace("~", "") if j == 0 else "")
        pos += dur
    check(pos == SHORT.get(n, 8), f"m. {n}, voice {voice} totals {pos} eighths")
    return pos


def build_score():
    root, part = score_header()
    pending = {}
    count = 0
    for row in READING.strip().splitlines():
        if not row or row.startswith("#"):
            continue
        fields = [f.strip() for f in row.split("|")]
        n = int(fields[0])
        count += 1
        check(n == count and len(fields) in (3, 4), f"Unexpected bar: {row}")
        if n in KEYS:
            key = KEYS[n]
        m = start_bar(part, n)
        lines = [(1, 1, fields[1])]
        if len(fields) == 4:
            lines.append((1, 2, fields[3]))
        lines.append((2, 5, fields[2]))
        for staff, voice, line in lines:
            if voice != 1:
                element(element(m, "backup"), "duration", length)
            length = write_voice(m, n, staff, voice, line, key, pending)
        finish_bar(m, n)
    check(count == 91 and not pending, "Incomplete score or open tie")
    ET.indent(root, space="  ")
    return ET.tostring(root, encoding="utf-8", xml_declaration=True) + b"\n"


def playback_order():
    """Unfold each matched repeat twice. The open sign at 72 has no jump."""
    cursor = 1
    for start, first, second, end in REPEATS:
        yield from range(cursor, second)
        yield from range(start, first)
        cursor = second
    yield from range(cursor, 92)


def vlq(number):
    check(0 <= number < 2**28, f"Bad MIDI delta {number}")
    data = [number & 127]
    while number > 127:
        number >>= 7
        data.append(128 | (number & 127))
    return bytes(reversed(data))


def meta(kind, payload):
    return bytes([255, kind]) + vlq(len(payload)) + payload


def track(events, end):
    data = bytearray()
    last = 0
    for when, priority, msg in sorted(events):
        data += vlq(when - last) + msg
        last = when
    data += vlq(end - last) + meta(47, b"")
    return b"MTrk" + struct.pack(">I", len(data)) + data


def read_bar(m):
    """Read the serialized staff/voice timing back, with chord onsets."""
    n = int(m.get("number"))
    limit = SHORT.get(n, 8)
    pos = 0
    onset = None
    events = []
    for node in m:
        if node.tag == "backup":
            check(pos == limit == int(node.findtext("duration")), f"Bad backup, m. {n}")
            pos = 0
            onset = None
        if node.tag != "note":
            continue
        dur = int(node.findtext("duration"))
        if node.find("chord") is None:
            onset = pos
            pos += dur
            art = node.find("notations/articulations")
            ornament = node.find("notations/ornaments/inverted-mordent") is not None
        pitch = node.find("pitch")
        if pitch is None:
            continue
        midi = (12 * (1 + int(pitch.findtext("octave"))) +
                SEMITONE[pitch.findtext("step")] + int(pitch.findtext("alter", "0")))
        check(21 <= midi <= 108, f"Pitch outside piano range in m. {n}")
        ties = {t.get("type") for t in node.findall("tie")}
        events.append((onset, dur, int(node.findtext("staff")), midi, ties,
                       {a.tag for a in art} if art is not None else set(), ornament))
    check(pos == limit, f"Bad bar length in m. {n}")
    return events


def performance(xml):
    """Schedule the explicit route from the same notes as the exchange file."""
    bars = {int(m.get("number")): read_bar(m) for m in ET.fromstring(xml).findall("part/measure")}
    conductor = [(0, 0, meta(3, TITLE.encode())),
                 (0, 1, meta(81, (60_000_000 // BPM).to_bytes(3, "big"))),
                 (0, 1, meta(88, bytes([4, 2, 24, 8])))]
    notes = {1: [], 2: []}
    holds = {}
    t = 0
    unit = PPQ // DIV
    active_key = None
    level = 100
    route = list(playback_order())
    for n in route:
        conductor.append((t, 3, meta(6, f"m. {n}".encode())))
        if n in KEYS and KEYS[n] != active_key:
            active_key = KEYS[n]
            conductor.append((t, 2, meta(89, struct.pack("bb", active_key, 0))))
        for off, dur, staff, pitch, ties, art, ornament in sorted(bars[n], key=lambda e: e[0]):
            start = t + off * unit
            end = start + dur * unit
            which, mark = DYNAMICS.get((n, off), (None, None))
            if mark in ("ff", "p"):
                level = {"ff": 100, "p": 56}[mark]
            velocity = level - (8 if staff == 2 else 0)
            if "accent" in art:
                velocity += 12
            if mark in ("fz", "sfz") and (n != 33 or staff == which):
                velocity += 18
            k = staff, pitch
            if "stop" in ties:
                first, earlier_end, velocity = holds.pop(k)
                check(earlier_end == start, f"Broken tie in m. {n}")
                start = first
            if "start" in ties:
                check(k not in holds, f"Overlapping tie in m. {n}")
                holds[k] = start, end, velocity
                continue
            if "staccato" in art:
                end = start + (end - start) // 2
            if ornament:
                # G-Ab-G or Ab-Bb-Ab, two short notes then the main note.
                aux = {79: 80, 80: 82}[pitch]
                step = PPQ // 8
                notes[staff].extend([(start, start + step, pitch, velocity),
                                     (start + step, start + 2*step, aux, velocity)])
                start += 2*step
            notes[staff].append((start, end, pitch, velocity))
        t += SHORT.get(n, 8) * unit
    check(not holds and len(route) == 134 and t == 528 * PPQ, "Bad playback route")
    return conductor, notes, t


def build_midi(xml):
    conductor, notes, end = performance(xml)
    chunks = [track(conductor, end)]
    for staff, label in [(1, b"Piano - treble"), (2, b"Piano - bass")]:
        channel = staff - 1
        events = [(0, 0, meta(3, label)), (0, 1, bytes([192 + channel, 0]))]
        released = {}
        for start, stop, pitch, velocity in sorted(notes[staff]):
            check(start >= released.get(pitch, 0) and stop > start,
                  f"Overlapping MIDI pitch {pitch} at {start}")
            released[pitch] = stop
            events.append((start, 3, bytes([144 + channel, pitch, velocity])))
            events.append((stop, 2, bytes([128 + channel, pitch, 0])))
        chunks.append(track(events, end))
    return b"MThd" + struct.pack(">IHHH", 6, 1, len(chunks), PPQ) + b"".join(chunks)


def main():
    from argparse import ArgumentParser
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--paired-only", action="store_true",
                        help="also export a copy without the unmatched opening sign at m. 72")
    args = parser.parse_args()
    xml = build_score()
    midi = build_midi(xml)
    files = {STEM + ".musicxml": xml, STEM + ".mid": midi}
    if args.paired_only:
        copy = ET.fromstring(xml)
        m = copy.find("./part/measure[@number='72']")
        m.remove(m.find("barline[@location='left']"))
        files[STEM + "-paired.musicxml"] = ET.tostring(
            copy, encoding="utf-8", xml_declaration=True) + b"\n"
    for name, data in files.items():
        (HERE / name).write_bytes(data)
        print(f"{name}: {len(data):,} bytes")
    print("91 printed measures, 134 visits, 528 quarter notes in playback.")


if __name__ == "__main__":
    main()

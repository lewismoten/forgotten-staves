#!/usr/bin/env python3
"""Horace R. Basler, Over the Fence Is Out. Hand transcription of scans 0003–0005."""
from dataclasses import dataclass
from pathlib import Path
import re
import struct
from xml.etree import ElementTree as ET

OUT = Path(__file__).resolve().parent
BASE = "over-the-fence-is-out-waltz"
TITLE = "Over the Fence Is Out — Waltz"
KEYS = {1: -2, 28: -1, 44: -2, 60: -3, 80: -2}
SYSTEMS = ((1, 8, 16, 23, 29), (36, 42, 48, 54, 60), (66, 72, 78, 84, 90))
PPQ = 480
BPM = 144  # playback only
# Each group separated by a space is one onset. Commas stack notes.
# Literal scientific pitches, r = rest. Durations in eighths after / (default 2).
# /0 is a slashed grace. Prefix > for an accent or . for a staccato.
# n requests an explicit natural. No key signature is applied to these pitches.
B = "F3,Bb3,D4"
C = "G3,C4"
F = "A3,C4,Eb4"
V = "G3,Bb3,C4,E4"
I = "A3,C4,F4"
E = "G3,Bb3,Eb4"
D = "Ab3,Bb3,D4"
CAD = "Bb2,F3,Bb3 r r"
LOW = "Bb1,Bb2 r r"
TURN = "D5/0 C5/1 Bn4/1"
LAST = "Bb4,D5,Bb5"

def w(bass, chord):
    return f"{bass} {chord} {chord}"

# Scanned page 0003, systems 1 and 2. The last two bass octaves in m.6
# descend from C-sharp, mirroring the ascent in 5.
intro = [
    ("Bb3 C4 D4", "Bb2 C3 D3"),                               # 1
    ("C4/4 D4", "C3/4 D3"),
    ("Bb3/4 r", "Bb2/4 r"),
    (">Bb4/4 r", "Bb3/4 r"),
    ("G4,Bb4,C#5,G5/6", "En2,En3 G2,G3 Bb2,Bb3"),             # 5
    ("G4,Bb4,C#5,G5/6", "C#3,C#4 Bb2,Bb3 G2,G3"),
    ("F4,Bb4,D5 r r", "F2,F3 r r"),
    ("Eb4,F4,A4,C5/6", "F2,F3/6"),
    ("D4,F4,Bb4 r r", w("Bb1,Bb2", B)),
    ("r r F4", w("Bb2", B)),                                 # 10
]

# The three written B-flat statements have separate measure numbers. The
# different endings, accent placements and the bass variant are given below.
theme = [
    ("F4 D5/3 C5/1", w("Bb2", B)),                            # 11,44,80
    ("Bb4/4 Bn4", w("D3", B)),
    ("C5/3 Eb5,G5/1 Eb5,G5", w("Eb3", C)),
    ("Eb5,G5 Eb5,G5 Eb5,G5", w("Eb3", C)),
    ("F5,A5 r F5,A5", w("F2,F3", F)),
    ("Eb5,G5 r Eb5,G5", w("F3", F)),                         # 16,49,85
    ("D5,F5 r C#5,En5", w("Bb2", B)),
    ("D5,F5/4 F4", w("Bb2", B)),
    ("F4 D5/3 C5/1", w("Bb2", B)),
    ("Bb4/4 Bn4", w("D3", B)),
    ("C5/3 Eb5,G5/1 Eb5,G5", w("Eb3", C)),                   # 21,54,90
    ("Eb5,G5 Eb5,G5 Eb5,A5", w("Eb3", C)),
    ("D5,Bb5 Bb4,F5 F4,D5", w("F2,F3", B)),
    ("Eb4,C5 F4,D5 Eb4,C5", w("F2,F3", "F3,A3,C4")),
    ("D4,Bb4 r r", CAD),
]
endings = [
    (LAST + " r F4", LOW),                                    # 26
    (LAST + " r " + TURN, LOW),                               # 27
]
# F major. The first bar is still on system 4 of the first page.
middle = [
    ("C5 D5,Bb5 D5,Bb5", "C2,C3 G3,Bb3,C4,En4 " + V),         # 28
    ("D5,Bb5 D5,Bb5 D5,Bb5", w("E3", V)),
    ("D5,Bb5 C5,A5/3 Bn4,G#5/1", w("F3", I)),
    ("C5,A5/4 " + TURN, w("F3", I)),
    ("C5 Bb4,G5 Bb4,G5", w("E3", V)),
    ("Bb4,G5 C5,A5 Bb4,G5", w("C3", V)),
    ("A4,G5 A4,F5/3 A4,D5/1", w("F3", I)),
    ("A4,C5/4 " + TURN, w("F3", I)),
    ("C5 D5,Bb5 D5,Bb5", w("C3", V)),                         # 36, page 0004
    ("D5,Bb5 D5,Bb5 D5,Bb5", w("E3", V)),
    ("D5,Bb5 C5,A5/3 Bn4,G#5/1", w("F3", I)),
    ("C5,A5/4 C5,C6", w("F3", I)),
    ("E5,E6 D5,D6 C5,C6", w("C3", V)),
    ("Bb4,Bb5 A4,A5 G4,G5", w("E3", V)),
    ("F4,F5 r r", "F3,A3,C4 r r"),                            # 42
    (">F4,A4,C5,Eb5/4 F4", ">F3,A3,C4,Eb4/4 r"),
]
# E-flat section, beginning on the last system of page 0004.
trio = [
    (">Eb4 >F4 >G4", w("Eb3", E)),                            # 60
    (">F4/4 .G4", w("F3", D)),
    (">Eb4 r r", w("G3", "Bb3,Eb4")),
    (">Eb5 r r", w("G3", "Bb3,Eb4,G4")),
    ("Eb5,C6,Eb6 D5,Bb5,D6/4", w("F3", D)),
    ("D5,Bb5,D6 C5,Ab5,C6/4", w("Bb2", D)),
    (".C5,Ab5,C6 >Bb4,G5,Bb5/4", w("Eb2,Eb3", E)),            # 66, page 0005
    ("G4,Bb4,G5/6", w("Eb3", E)),
    (".Eb4,Eb5 .F4,F5 .G4,G5", w("Eb3", E)),
    (">F4,F5/4 .G4,G5", w("F3", D)),
    (".Eb4,Eb5 r r", w("G3", "Bb3,Eb4")),
    (">Eb5,Eb6 r r", w("G3", "Bb3,Eb4,G4")),
    ("D5,D6 F4,F5/4", w("F2,F3", B)),                         # 72, first ending
    ("F4,D5/4 Eb4,C5", "F2,F3 F3,An3,C4 F3,A3,C4"),
    ("D4,Bb4 D5 C5", CAD),
    ("Bb4 Ab4 F4", "F3,Ab3,Bb3,D4/6"),
    ("D5,D6 Ab5 C5,C6", w("Bb2", D)),                         # 76, second ending
    ("Bb4,Bb5/4 D5", w("Bb2", D)),
    ("G4,Bb4,Eb5/3 G4,Bb4,Eb5/1 G4,Bb4,Eb5", w("Eb3", E)),
    ("G4,Bb4,Eb5 r F4", "Eb2,Eb3 r r"),
]
bars = [None] + intro + theme + endings + middle + theme + [
    (">" + LAST + " r r", ">" + LOW),                         # 59
] + trio + theme + [(">" + LAST + " r r", LOW)]               # 95
bars[83] = (bars[83][0], w("F3", C))  # on the line, unlike mm.14 and 47
SLURS = {12, 20, 45, 53, 81, 89}
GRACES = {27, 31, 35}
# (repeat start, start of first ending, start of second, last bar of second)
REPEATS = [(11, 26, 27, 27), (60, 72, 76, 79)]
ORDER = [*range(1, 27), *range(11, 26), *range(27, 76),
         *range(60, 72), *range(76, 96)]
TYPES = {0: "eighth", 1: "eighth", 2: "quarter", 3: "quarter", 4: "half", 6: "half"}

@dataclass(frozen=True)
class Event:
    pitches: tuple[str, ...]
    length: int
    mark: str

def parse(line):
    events = []
    for token in line.split():
        group, _, length = token.partition("/")
        mark = {"." : "staccato", ">": "accent"}.get(group[0], "")
        if mark:
            group = group[1:]
        pitches = () if group == "r" else tuple(group.split(","))
        events.append(Event(pitches, int(length or 2), mark))
    if sum(e.length for e in events) != 6 or not any(e.pitches for e in events):
        raise ValueError(f"Empty or unbalanced staff: {line}")
    return events

def pitch_info(p):
    step, sign, octave = re.fullmatch(r"([A-G])([bn#]?)([1-6])", p).groups()
    return step, {"b": -1, "#": 1}.get(sign, 0), int(octave)

def midi_pitch(p):
    step, alter, octave = pitch_info(p)
    return (octave + 1) * 12 + dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)[step] + alter

def add(parent, tag, value=None, **attrs):
    child = ET.SubElement(parent, tag, attrs)
    if value is not None:
        child.text = str(value)
    return child

def barline(measure, m, side):
    style, ending, repeat = None, None, None
    for start, first, second, last in REPEATS:
        if side == "left":
            if m == start:
                if m == 60:
                    measure.append(ET.Comment(" Editorial return point at printed double bar "))
                style, repeat = "heavy-light", "forward"
            if m in (first, second):
                ending = ("1" if m == first else "2", "start")
        elif m == second - 1:
            style, repeat, ending = "light-heavy", "backward", ("1", "stop")
        elif m == last:
            style, ending = "light-light", ("2", "stop")
    if side == "right":
        if m in (43, 59):
            style = "light-light"
        elif m == 95:
            style = "light-heavy"
    if style or ending:
        line = add(measure, "barline", location=side)
        if style:
            add(line, "bar-style", style)
        if ending:
            add(line, "ending", number=ending[0], type=ending[1])
        if repeat:
            add(line, "repeat", direction=repeat)

def attributes(measure, m):
    a = add(measure, "attributes")
    if m == 1:
        add(a, "divisions", 2)
    key = add(a, "key")
    if m in (28, 80):
        add(key, "cancel", KEYS[m] - 1, location="right")
    add(key, "fifths", KEYS[m])
    add(key, "mode", "major")
    if m == 1:
        ts = add(a, "time")
        add(ts, "beats", 3)
        add(ts, "beat-type", 4)
        add(a, "staves", 2)
        for staff, sign, lineno in [("1", "G", 2), ("2", "F", 4)]:
            clef = add(a, "clef", number=staff)
            add(clef, "sign", sign)
            add(clef, "line", lineno)

def direction(measure, m, stop=False):
    d = add(measure, "direction", placement="below")
    dt = add(d, "direction-type")
    if m in (1, 9):
        add(add(dt, "dynamics"), "f" if m == 1 else "p")
    else:
        add(dt, "wedge", type="stop" if stop else "crescendo", number="1")
    add(d, "staff", 1)

def notations(note, m, i, ev, tie, lead):
    slurs = []
    if lead and m in SLURS and note.findtext("staff") == "1":
        slurs.append(("1", "start" if i == 0 else "stop", "above"))
    if lead and m in GRACES and note.findtext("staff") == "1":
        # Grace to C below, then C to B-natural above.
        if ev.length == 0:
            slurs.append(("2", "start", "below"))
        elif ev.pitches == ("C5",):
            slurs.extend([("2", "stop", None), ("1", "start", "above")])
        elif ev.length == 1:
            slurs.append(("1", "stop", None))
    if tie or slurs or (lead and ev.mark):
        n = add(note, "notations")
        if tie:
            add(n, "tied", type=tie)
        for number, kind, position in slurs:
            s = add(n, "slur", number=number, type=kind)
            if kind == "start":
                s.set("placement", position)
        if lead and ev.mark:
            art = add(add(n, "articulations"), ev.mark)
            if m == 59:
                art.set("placement", "below" if note.findtext("staff") == "1" else "above")

def stem(m, staff, ev):
    """Keep the original choice of stem on wide intervals and mid-staff notes."""
    if not ev.length:
        return "up"
    if staff == 1:
        up = (m in {1, 2, 3, 8, 9, 10, 24, 25, 57, 58, 60, 61, 62,
                    70, 73, 75, 93, 94}
              or ev.pitches in {("F4",), ("F4", "D5"), ("D4", "Bb4"), ("Eb4", "Eb5")})
    else:
        up = (m in {1, 2, 3, 7, 8}
              or ev.pitches[0] in {"Bb1", "C2", "En2", "Eb2", "F2"}
              or ev.pitches in {("Bb2",), ("C3",), ("D3",)}
              or (m == 5 and ev.pitches[0] == "G2"))
    return "up" if up else "down"

def staff_notes(measure, m, staff, events):
    fifths = KEYS[max(k for k in KEYS if k <= m)]
    previous = {}
    for i, ev in enumerate(events):
        tie = {5: "start", 6: "stop"}.get(m) if staff == 1 else None
        for j, pitch in enumerate(ev.pitches or [None]):
            n = add(measure, "note")
            if ev.length == 0:
                add(n, "grace", slash="yes")
            if j:
                add(n, "chord")
            if pitch:
                step, alter, octave = pitch_info(pitch)
                p = add(n, "pitch")
                add(p, "step", step)
                if alter:
                    add(p, "alter", alter)
                add(p, "octave", octave)
            else:
                add(n, "rest")
            if ev.length:
                add(n, "duration", ev.length)
            if tie:
                add(n, "tie", type=tie)
            add(n, "voice", staff)
            add(n, "type", TYPES[ev.length])
            if ev.length in (3, 6):
                add(n, "dot")
            if pitch:
                baseline = -1 if step in "BEA"[:abs(fifths)] else 0
                if alter != previous.get((step, octave), baseline) or "n" in pitch:
                    add(n, "accidental", {-1: "flat", 0: "natural", 1: "sharp"}[alter])
                previous[step, octave] = alter
                add(n, "stem", stem(m, staff, ev))
            add(n, "staff", staff)
            if m in GRACES and staff == 1 and ev.length == 1 and not j:
                add(n, "beam", "begin" if ev.pitches == ("C5",) else "end", number="1")
            notations(n, m, i, ev, tie, j == 0)

def musicxml(score):
    root = ET.Element("score-partwise", version="4.0")
    add(add(root, "work"), "work-title", TITLE)
    ident = add(root, "identification")
    add(ident, "creator", "Horace R. Basler", type="composer")
    add(ident, "rights", "Copyright, 1896, by H. R. BASLER.")
    add(ident, "source", "1896 piano score, scans 0003.jpg, 0004.jpg, 0005.jpg")
    sp = add(add(root, "part-list"), "score-part", id="P1")
    add(sp, "part-name", "Piano", **{"print-object": "no"})
    add(add(sp, "score-instrument", id="P1-I1"), "instrument-name", "Piano")
    inst = add(sp, "midi-instrument", id="P1-I1")
    add(inst, "midi-channel", 1)
    add(inst, "midi-program", 1)
    part = add(root, "part", id="P1")
    for m, hands in score.items():
        measure = add(part, "measure", number=str(m))
        for page in SYSTEMS:
            if m in page and m != 1:
                add(measure, "print", **{"new-page" if m == page[0] else "new-system": "yes"})
        barline(measure, m, "left")
        if m in KEYS:
            attributes(measure, m)
        if m in (1, 5, 9):
            direction(measure, m)
        staff_notes(measure, m, 1, hands[0])
        if m == 5:
            direction(measure, m, stop=True)
        add(add(measure, "backup"), "duration", 6)
        staff_notes(measure, m, 2, hands[1])
        barline(measure, m, "right")
    ET.indent(root)
    return (b'<?xml version="1.0" encoding="UTF-8"?>\n'
            b'<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 4.0 Partwise//EN" '
            b'"http://www.musicxml.org/dtds/partwise.dtd">\n'
            + ET.tostring(root, encoding="utf-8") + b"\n")

def variable(n):
    """Nonnegative Standard MIDI File variable-length quantity."""
    if n < 0:
        raise ValueError("Out-of-order MIDI event")
    data = [n & 127]
    while n >= 128:
        n >>= 7
        data.append(128 | (n & 127))
    return bytes(reversed(data))

def track(name, events):
    encoded = name.encode("ascii")
    data = bytearray(b"\x00\xff\x03" + variable(len(encoded)) + encoded)
    prev = 0
    for tick, message in sorted(events):  # note-offs (0x8_) before note-ons (0x9_)
        data += variable(tick - prev) + message
        prev = tick
    data += variable(len(ORDER) * 3 * PPQ - prev) + b"\xff\x2f\x00"
    return b"MTrk" + struct.pack(">I", len(data)) + data

def midi(score):
    conductor = [(0, b"\xff\x51\x03" + round(60_000_000 / BPM).to_bytes(3, "big")),
                 (0, b"\xff\x58\x04\x03\x02\x18\x08")]
    hands = [[(0, bytes([0xC0 + h, 0]))] for h in range(2)]
    key = None
    for bar, m in enumerate(ORDER):
        start = bar * PPQ * 3
        fifths = KEYS[max(k for k in KEYS if k <= m)]
        if key != fifths:
            conductor.append((start, b"\xff\x59\x02" + struct.pack("bB", fifths, 0)))
            key = fifths
        for h, events in enumerate(score[m]):
            tick = start
            delayed = 0
            for index, event in enumerate(events):
                length = event.length * PPQ // 2
                if event.length == 0:
                    delayed = PPQ // 8
                    onset, duration = tick, delayed
                else:
                    onset, duration = tick + delayed, length - delayed
                    delayed = 0
                    tick += length
                if event.mark == "staccato":
                    duration //= 2
                # Tie the entire upper chord for six beats.
                if h == 0 and m == 6:
                    continue
                if h == 0 and m == 5:
                    duration += 3 * PPQ
                velocity = (86 if m < 9 else 58) - h * 8
                if m == 5 and h == 1:
                    velocity += 6 * index
                if m == 6 and h == 1:
                    velocity += 12
                if event.mark == "accent":
                    velocity += 12
                for p in event.pitches:
                    number = midi_pitch(p)
                    hands[h].append((onset, bytes([0x90 + h, number, velocity])))
                    hands[h].append((onset + duration, bytes([0x80 + h, number, 0])))
            if tick != start + 3 * PPQ or delayed:
                raise ValueError(f"MIDI timing error in {m}, staff {h+1}")
    return (b"MThd" + struct.pack(">IHHH", 6, 1, 3, PPQ)
            + track("Over the Fence Is Out - Waltz / Horace R. Basler", conductor)
            + track("Piano - treble", hands[0]) + track("Piano - bass", hands[1]))

def verify(xml):
    root = ET.fromstring(xml)
    measures = root.findall("part/measure")
    if len(measures) != 95 or len(ORDER) != 122:
        raise ValueError("Unexpected score length")
    for m, measure in enumerate(measures, 1):
        for staff in ("1", "2"):
            notes = [n for n in measure.findall("note") if n.findtext("staff") == staff]
            total = sum(int(n.findtext("duration", "0")) for n in notes
                        if n.find("chord") is None)
            if total != 6 or not any(n.find("pitch") is not None for n in notes):
                raise ValueError(f"XML error in {m}, staff {staff}")
    open_slurs = set()
    for n in measures:
        for note in n.findall("note"):
            for s in note.findall("notations/slur"):
                key = (note.findtext("staff"), s.get("number"))
                if key[0] != "1" or (key in open_slurs) != (s.get("type") == "stop"):
                    raise ValueError(f"Misplaced slur in {n.get('number')}")
                open_slurs.symmetric_difference_update([key])
    if open_slurs:
        raise ValueError("Unclosed slurs")
    order, cursor = [], 1
    for start, first, second, last in REPEATS:
        order.extend(range(cursor, second))
        order.extend(range(start, first))
        order.extend(range(second, last + 1))
        cursor = last + 1
    order.extend(range(cursor, len(measures) + 1))
    if order != ORDER:
        raise ValueError("Repeat map and MIDI order disagree")

def main():
    score = {m: (parse(right), parse(left)) for m, (right, left) in enumerate(bars[1:], 1)}
    xml = musicxml(score)
    verify(xml)
    mid = midi(score)
    (OUT / (BASE + "-combined.musicxml")).write_bytes(xml)
    (OUT / (BASE + ".mid")).write_bytes(mid)
    print("95 written bars, 190 balanced nonempty staff measures, 122 played bars.")
    print(f"MusicXML and MIDI written in {OUT}")

if __name__ == "__main__":
    main()

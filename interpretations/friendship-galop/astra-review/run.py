"""Friendship Galop, R. L. Apgar (1877), plate 0356. Rebuild beside this file."""
from dataclasses import dataclass
from pathlib import Path
import re
import struct
import xml.etree.ElementTree as ET

OUT = Path(__file__).resolve().parent
TITLE = "Friendship Galop"
COMPOSER = "R. L. Apgar"
SYSTEMS = (1, 7, 13, 19, 25, 31, 40, 48, 56, 64, 73, 81, 89, 97, 105)
KEYS = {1: -3, 31: -4, 48: -3, 64: -4, 81: -3, 97: -4}
DYNAMICS = {1: "f", 3: "p", 5: "f", 7: "p", 9: "f"}
FIRST = (29, 46, 112)
SECOND = (30, 47, 113)
STARTS = (13, 31, 97)
SHORT = {12: 6, 13: 2, 29: 6, 63: 6, 64: 2, 113: 6}  # sixteenths
OTTAVAS = {67: 68, 75: 78}
BPM = 132

# Each token is one attack. Juxtaposed pitches form a chord. Staff pitches
# take their key signature unless marked n (natural), b (flat) or #.
# Default eighth, s sixteenth, j dotted eighth, q quarter, d dotted quarter,
# t double-dotted quarter. ^ marcato, ~ arpeggiate, r rest, | break beam.
bars = {}


def bar(number, rh, lh):
    assert number == len(bars) + 1, number
    bars[number] = rh, lh


def repeat_bar(number, source, rh=None, lh=None):
    """Same notation seen again in print, with local variants supplied."""
    r, l = bars[source]
    bar(number, rh or r, lh or l)


def octaves(notes):
    # Lower note of each octave, optionally preceded by ^ and followed by duration.
    def expand(match):
        name, n = match.groups()
        return f"{name}{n}{name}{int(n)+1}"
    return re.sub(r"([A-G])(\d)", expand, notes)


# 002, printed page 3. Introduction.
bar(1, "B3B4q B3B4q", "B1B2q B1B2q")
bar(2, "B3B4d r", "B1B2d r")
bar(3, "B4B5q B4B5q", "B3F4A4q B3E4G4q")
bar(4, "B4B5d r", "B3D4F4d r")
repeat_bar(5, 1)
repeat_bar(6, 2)

bar(7, "B4B5 r B4B5 r", "B3G4 r A3F4 r")
bar(8, "B4B5d E4G4B4", "G3E4d G2G3")
bar(9, "E4A4C5d E4A4C5", "A2A3d A2A3")
bar(10, "F4A4B4D5d F4A4B4D5", "B2B3d B2B3")
bar(11, "~E4G4B4E5q ~E4G4B4E5q", "E3 B2 G2 B2")
bar(12, "~E4G4B4E5q r", "E2E3q r")

# Galop, sign over the separate eighth-note upbeat.
dominant = "B1B2 F3A3B3D4 F3A3B3D4 "
tonic = "E2E3 E3G3B3 E3G3B3 "
bar(13, "B4", "r")
bar(14, "F4A4 D5 | F4A4 D5", dominant + "F3A3B3D4")
bar(15, "F4A4d A4C5s A4C5s", dominant + "r")
bar(16, "A4C5 G4B4 G4B4j G4E5s", tonic + "E3G3B3")
bar(17, "G4G5q r B4", tonic + "r")
repeat_bar(18, 14)

repeat_bar(19, 15, rh="F4A4q r A4C5s A4C5s")
repeat_bar(20, 16, rh="A4C5 G4B4 F#4An4 G4B4")
repeat_bar(21, 17, rh="E4G4d B4")
repeat_bar(22, 14, lh="B2 D3 F3 B3")
repeat_bar(23, 15, lh="B2 D3 F3 r")
repeat_bar(24, 20, lh="E3 G3 An3 B3")

bar(25, octaves("G4t G4s"), "E3 G3B3E4 G3B3E4 G3B3E4")
bar(26, octaves("G4q A4j G4s"), "G2 B2E3 | G2 B2E3")
bar(27, octaves("G4 F4 B4q"), "A2 C3F3 | A2 C3F3")
bar(28, octaves("B4 A4 G4 F4"), "B2 F3A3 | B2 F3A3")
bar(29, octaves("E4d"), "E3 B2 E2")
bar(30, octaves("E4q r E4"), "E3 B2 E2 r")

# 003, printed page 4. Four flats. Carets are on the upper staff only.
ab = "A2A3 E3A3C4 "
eb = "E3 G3B3D4 "
cadence = "A2A3 E2E3 A1A2 r"
bar(31, octaves("^C5 r ^C5 r"), ab + "E3 E3A3C4")
repeat_bar(32, 31, rh=octaves("^C5d C5"))
bar(33, octaves("C5 ^F5q C5"), ab + "E3A3C4 r")
bar(34, octaves("^E5 ^D5 r D5"), "E2E3 E3G3B3D4 E3G3B3D4 r")
bar(35, octaves("^D5 r ^D5 r"), eb * 2)
repeat_bar(36, 35, rh=octaves("^D5d D5"))
bar(37, octaves("D5 ^G5q D5"), eb + "G3B3D4 r")
repeat_bar(38, 33, rh=octaves("^F5 E5 r E5"))
repeat_bar(39, 31)

repeat_bar(40, 32, lh=bars[33][1])
repeat_bar(41, 33)
repeat_bar(42, 34, rh=octaves("^E5 ^D5q D5"))
bar(43, octaves("^G5q ^G5j F5s"), eb * 2)
repeat_bar(44, 37, rh=octaves("F5 E5 D5j C5s"))
bar(45, octaves("C5 B4 | F4 G4"), "E3 E3G3B3D4 E3 G3B3D4")
bar(46, octaves("A4d A4"), cadence)
bar(47, "A4A5q r B4", cadence)

# Return to three flats. These 16 bars are printed out in full.
for n in range(48, 57):
    repeat_bar(n, n - 34)
repeat_bar(57, 19, lh="B2 D3 F3 r")
repeat_bar(58, 24)
repeat_bar(59, 25, rh=octaves("G4d G4"), lh="E3 G3B3E4 G3B3E4 r")
for n in range(60, 63):
    repeat_bar(n, n - 34)
bar(63, "E4E5q r", "E3 B2 E2")

# Four flats again. The octave lines cover treble only. Data here and
# below are at the printed staff positions, before applying the shift.
bar(64, "C5E5", "r")
bar(65, "C5A5C6 r C5A5C6 r", ab + "| " + ab)
bar(66, "C5A5C6d C5E5", ab + "E3A3C4 r")
bar(67, "A4C5 B4D5 Bn4Dn5 C5E5", ab + "E3A3C4 E3A3C4")
bar(68, "E5G5 r D5F5 r", eb * 2)
bar(69, "G5B5 r G5B5 r", eb * 2)
bar(70, "G5B5d A5C6", eb + "G3B3D4 G3B3D4")
bar(71, "G5B5 F5A5 E5G5 D5F5", eb * 2)
bar(72, "D5F5 r C5E5 r", ab + "| " + ab)

# 004, printed page 5.
repeat_bar(73, 65, lh=bars[67][1])
repeat_bar(74, 66)
repeat_bar(75, 67)
repeat_bar(76, 68)
bar(77, octaves("E4 r A4 r"), eb + "E3 A3C4E4")
bar(78, octaves("C4 F4 E4 r"), ab + "E3A3C4 E3A3C4")
bar(79, octaves("E4 G4 | D5 G4"), eb * 2)
repeat_bar(80, 47)

for n in range(81, 89):
    repeat_bar(n, n - 67)

repeat_bar(89, 14)
repeat_bar(90, 19, lh="B2 D3 F3 r")
repeat_bar(91, 24)
repeat_bar(92, 59, lh="E3 G3B3E4 E3 G3B3E4")
repeat_bar(93, 26)
repeat_bar(94, 27, rh=octaves("G4 F4 B4 r"))
repeat_bar(95, 28, lh="B2 F3A3 B2 F3A3")
repeat_bar(96, 30, rh="E4E5q r C5E5")

# Dolce. '2nd Time 8va' is conditional, with no dashed extension.
bar(97, "C5E5 C5E5 Bn4Dn5 C5E5", ab + "E3A3C4 E3A3C4")
bar(98, "Db5F5 C5E5 r C5E5", ab + "E3A3C4 r")
bar(99, "C5E5 B4D5 An4C5 B4D5", eb + "G3B3D4 G3B3D4")
bar(100, "E4q r C5E5", eb + "G3B3D4 r")
repeat_bar(101, 99)
repeat_bar(102, 100)
repeat_bar(103, 97, rh="D5F5 C5E5 Bn4Dn5 C5E5")
repeat_bar(104, 98, rh="A4C5q r C5E5")

for n in range(105, 110):
    repeat_bar(n, n - 8)
repeat_bar(110, 100, rh="E4q r E4E5")
bar(111, octaves("G4 E4 D4 B3"), "E2E3q E2E3q")
bar(112, "A3A4d C5E5", "A1A2d r")
bar(113, "A3A4q r", "A1A2q r")


# Shared, validated event representation. One voice per staff.
RHYTHM = {
    "s": (1, "16th", 0), "": (2, "eighth", 0), "j": (3, "eighth", 1),
    "q": (4, "quarter", 0), "d": (6, "quarter", 1), "t": (7, "quarter", 2),
}
ACCIDENTALS = {"n": (0, "natural"), "#": (1, "sharp"), "b": (-1, "flat")}
SEMITONES = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)


@dataclass(frozen=True)
class Pitch:
    step: str
    octave: int
    alter: int
    sign: str

    def midi(self):
        return (self.octave + 1) * 12 + SEMITONES[self.step] + self.alter


@dataclass
class Event:
    pitches: list
    duration: int
    kind: str
    dots: int
    mark: str
    beams: tuple = ()


def set_beams(group):
    if len(group) < 2:
        return
    for i, event in enumerate(group):
        edge = "begin" if not i else "end" if i == len(group) - 1 else "continue"
        event.beams = (edge,)
        if event.duration == 1:
            left = i > 0 and group[i - 1].duration == 1
            right = i + 1 < len(group) and group[i + 1].duration == 1
            second = ("continue" if left and right else "end" if left else
                      "begin" if right else "backward hook")
            event.beams += (second,)


def parse(n, staff, line):
    fifths = KEYS[max(k for k in KEYS if k <= n)]
    shift = int(staff == 1 and any(a <= n <= b for a, b in OTTAVAS.items()))
    result, group = [], []
    state = {}
    for token in line.split() + ["|"]:
        if token == "|":
            set_beams(group)
            group = []
            continue
        match = re.fullmatch(r"([~^]?)(r|(?:[A-G][nb#]?\d)+)([sjqdt]?)", token)
        if not match:
            raise ValueError((n, token))
        mark, chord, rhythm = match.groups()
        pitches = []
        for step, sign, octnum in re.findall(r"([A-G])([nb#]?)(\d)", chord):
            octave = int(octnum) + shift
            default = -int(step in "BEAD"[:-fifths])
            if sign:
                state[step, octave] = ACCIDENTALS[sign][0]
            alter = state.get((step, octave), default)
            pitches.append(Pitch(step, octave, alter, sign))
        keys = [p.midi() for p in pitches]
        assert sorted(set(keys)) == keys and all(21 <= k <= 108 for k in keys)
        event = Event(pitches, *RHYTHM[rhythm], mark)
        result.append(event)
        if pitches and event.duration <= 3:
            group.append(event)
        else:
            set_beams(group)
            group = []
    length = sum(e.duration for e in result)
    if length != SHORT.get(n, 8):
        raise ValueError(f"m.{n} staff {staff}, {length} sixteenths in {line}")
    return result


def el(parent, tag, value=None, **attrs):
    child = ET.SubElement(parent, tag, {k.replace("_", "-"): str(v) for k, v in attrs.items()})
    if value is not None:
        child.text = str(value)
    return child


def barlines(m, n, side):
    number = "1" if n in FIRST else "2" if n in SECOND else None
    if side == "left":
        if n in STARTS:
            bl = el(m, "barline", location=side)
            el(bl, "bar-style", "heavy-light")
            el(bl, "repeat", direction="forward")
        elif number:
            el(el(m, "barline", location=side), "ending", number=number, type="start")
    elif number or n in (12, 63, 80, 96):
        bl = el(m, "barline", location=side)
        heavy = n in FIRST or n in (12, 113)
        el(bl, "bar-style", "light-heavy" if heavy else "light-light")
        if n == 29:
            el(bl, "fermata", type="upright")
        if number:
            el(bl, "ending", number=number, type="stop")
        if n in FIRST:
            el(bl, "repeat", direction="backward", times=2)


def attributes(m, n):
    if n not in KEYS and n != 13:
        return
    a = el(m, "attributes")
    if n == 1:
        el(a, "divisions", 4)
    if n in KEYS:
        key = el(a, "key")
        el(key, "fifths", KEYS[n])
        el(key, "mode", "major")
    if n in (1, 13):
        time = el(a, "time")
        el(time, "beats", 2)
        el(time, "beat-type", 4)
    if n == 1:
        el(a, "staves", 2)
        el(a, "part-symbol", "brace")
        for staff, sign, line in [(1, "G", 2), (2, "F", 4)]:
            clef = el(a, "clef", number=staff)
            el(clef, "sign", sign)
            el(clef, "line", line)


def direction(m, kind, text=None, placement="above", staff=1, **attrs):
    d = el(m, "direction", placement=placement)
    item = el(el(d, "direction-type"), kind, text, **attrs)
    el(d, "staff", staff)
    return d, item


def directions(m, n):
    if n in (1, 13):
        direction(m, "words", "INTRODUCTION." if n == 1 else "GALOP.",
                  font_weight="bold", font_size=13)
    if n == 1:
        d, _ = direction(m, "words", "Allegro.", font_weight="bold")
        el(d, "sound", tempo=BPM)
    if n == 13:
        d, _ = direction(m, "segno")
        el(d, "sound", segno="galop")
    if n in DYNAMICS:
        _, dynamic = direction(m, "dynamics", placement="below")
        el(dynamic, DYNAMICS[n])
    if n in OTTAVAS:
        direction(m, "octave-shift", type="down", size=8, number=1)
    if n == 97:
        direction(m, "words", "2nd Time 8va", font_weight="bold")
        direction(m, "words", "dolce.", placement="below", font_style="italic")
    if n == 113:
        # A reference to the earlier sign, not another target or an automatic jump.
        direction(m, "words", "D.C. 𝄋", staff=2, font_weight="bold")


def write_event(m, event, staff):
    for i, pitch in enumerate(event.pitches or [None]):
        note = el(m, "note")
        if i:
            el(note, "chord")
        if pitch is None:
            el(note, "rest")
        else:
            p = el(note, "pitch")
            el(p, "step", pitch.step)
            if pitch.alter or pitch.sign:
                el(p, "alter", pitch.alter)
            el(p, "octave", pitch.octave)
        el(note, "duration", event.duration)
        el(note, "voice", staff)
        el(note, "type", event.kind)
        for _ in range(event.dots):
            el(note, "dot")
        if pitch and pitch.sign:
            el(note, "accidental", ACCIDENTALS[pitch.sign][1])
        el(note, "staff", staff)
        if not i:
            for level, beam in enumerate(event.beams, 1):
                el(note, "beam", beam, number=level)
        if event.mark == "^" and not i:
            el(el(el(note, "notations"), "articulations"), "strong-accent",
               type="up", placement="above")
        if event.mark == "~":
            el(el(note, "notations"), "arpeggiate", number=1)


def musicxml(score):
    root = ET.Element("score-partwise", version="4.0")
    el(el(root, "work"), "work-title", TITLE)
    el(root, "movement-title", TITLE)
    ident = el(root, "identification")
    el(ident, "creator", COMPOSER, type="composer")
    el(ident, "rights", "Copyright 1877 by R. L. Apgar")
    el(ident, "source", "Plate 0356, printed pp. 3–5")
    part = el(el(root, "part-list"), "score-part", id="P1")
    el(part, "part-name", "Piano")
    el(el(part, "score-instrument", id="P1-I1"), "instrument-name", "Piano")
    instrument = el(part, "midi-instrument", id="P1-I1")
    el(instrument, "midi-channel", 1)
    el(instrument, "midi-program", 1)
    piano = el(root, "part", id="P1")
    for n, (rh, lh) in score.items():
        m = el(piano, "measure", number=n)
        if n in SHORT:
            m.set("implicit", "yes")
        if n in (31, 73):
            el(m, "print", new_page="yes")
        elif n in SYSTEMS and n != 1:
            el(m, "print", new_system="yes")
        barlines(m, n, "left")
        attributes(m, n)
        directions(m, n)
        for event in rh:
            write_event(m, event, 1)
        if n in OTTAVAS.values():
            direction(m, "octave-shift", type="stop", size=8, number=1)
        el(el(m, "backup"), "duration", SHORT.get(n, 8))
        for event in lh:
            write_event(m, event, 2)
        barlines(m, n, "right")
    ET.indent(root, space="  ")
    header = ('<?xml version="1.0" encoding="UTF-8"?>\n'
              '<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 4.0 Partwise//EN" '
              '"http://www.musicxml.org/dtds/partwise.dtd">\n')
    return (header + ET.tostring(root, encoding="unicode") + "\n").encode()


# Standard MIDI File type 1. Track 0 carries the map, tracks 1 and 2 the hands.
PPQ = 480
UNIT = PPQ // 4


def vlq(value):
    assert value >= 0
    data = [value & 127]
    while value > 127:
        value >>= 7
        data.insert(0, 128 | (value & 127))
    return bytes(data)


def meta(kind, data):
    return bytes([255, kind]) + vlq(len(data)) + data


def track(events, end):
    payload = bytearray()
    last = 0
    for tick, priority, message in sorted(events):
        payload.extend(vlq(tick - last))
        payload.extend(message)
        last = tick
    payload.extend(vlq(end - last) + meta(47, b""))
    return b"MTrk" + struct.pack(">I", len(payload)) + payload


def route():
    """(source measure, second pass). Do not act on the final D.C."""
    current = 1
    for start, first, second in zip(STARTS, FIRST, SECOND):
        for n in range(current, first + 1):
            yield n, False
        for n in range(start, first):
            yield n, True
        yield second, True
        current = second + 1


def midi(score):
    tempo = round(60_000_000 / BPM)
    conductor = [(0, 0, meta(3, TITLE.encode())), (0, 1, meta(81, tempo.to_bytes(3, "big"))),
                 (0, 1, meta(88, bytes([2, 2, 24, 8])))]
    hands = [[(0, 0, meta(3, name)), (0, 1, bytes([192 + ch, 0]))]
             for ch, name in enumerate((b"Piano RH", b"Piano LH"))]
    tick = 0
    for n, again in route():
        if n in KEYS:
            conductor.append((tick, 1, meta(89, struct.pack("bb", KEYS[n], 0))))
        label = {1: "Introduction", 13: "Galop (segno)", 97: "Dolce",
                 113: "D.C. (end of MIDI)"}.get(n, "")
        marker = f"m.{n}" + (" pass 2" if again else "") + (" " + label if label else "")
        conductor.append((tick, 2, meta(6, marker.encode())))
        if n in DYNAMICS:
            velocity = {"p": 53, "f": 88}[DYNAMICS[n]]
        if n in (13, 97):
            velocity = 76 if n == 13 else 62
        length = SHORT.get(n, 8) * UNIT
        for ch, events in enumerate(score[n]):
            start = tick
            shift = 12 if ch == 0 and again and n >= 97 else 0
            for event in events:
                duration = event.duration * UNIT
                loud = velocity - 13 * ch + (11 if event.mark == "^" else 0)
                gate = 94 if n <= 12 or n >= 97 else 86
                for i, p in enumerate(event.pitches):
                    key = p.midi() + shift
                    assert 21 <= key <= 108
                    roll = 22 * i if event.mark == "~" else 0
                    on = bytes([144 + ch, key, loud])
                    off = bytes([128 + ch, key, 0])
                    hands[ch].append((start + roll, 3, on))
                    hands[ch].append((start + duration * gate // 100, 2, off))
                start += duration
            assert start == tick + length
        tick += length
    assert tick == 623 * PPQ // 2
    return (b"MThd" + struct.pack(">IHHH", 6, 1, 3, PPQ)
            + b"".join(track(t, tick) for t in [conductor, *hands]))


def check_xml(data):
    """Read back both XML voices, including chord followers and rests."""
    measures = ET.fromstring(data).findall("part/measure")
    assert len(measures) == 113
    for n, m in enumerate(measures, 1):
        assert int(m.get("number")) == n
        expected = SHORT.get(n, 8)
        assert int(m.findtext("backup/duration")) == expected
        for staff in ("1", "2"):
            total = sum(int(note.findtext("duration")) for note in m.findall("note")
                        if note.findtext("staff") == staff and note.find("chord") is None)
            assert total == expected, (n, staff, total)
    assert len(ET.fromstring(data).findall(".//repeat")) == 6


def main():
    score = {n: [parse(n, staff, line) for staff, line in enumerate(pair, 1)]
             for n, pair in bars.items()}
    xml = musicxml(score)
    check_xml(xml)
    performance = midi(score)
    for suffix, data in [("musicxml", xml), ("mid", performance)]:
        path = OUT / ("friendship-galop." + suffix)
        path.write_bytes(data)
        print(f"{path.name}  {len(data):,} bytes")
    print("113 measures, 2 staves. MIDI includes all local repeats, stops at D.C.")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""John H. Hewitt, El Dorado Polka, plate 2465. Hand entry from 002–004.jpg."""
from dataclasses import dataclass
from pathlib import Path
from struct import pack
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
TITLE = "El Dorado Polka"
COMPOSER = "John H. Hewitt"
BPM = 108
PPQ = 480
BAR = PPQ * 2
KEYS = {1: -2, 33: -3, 49: -2}
PAGES = {1, 17, 43}
SYSTEMS = (1, 5, 9, 13, 17, 22, 27, 33, 38, 43, 48, 53, 58, 63)
DOUBLE = {16, 32, 48, 68}
OTTAVA = range(57, 62)  # RH only. Input below is at the printed staff positions.
CRESC = {24: 24, 36: 36, 44: 44, 60: 62}
DYNAMICS = {(1, 0): "f", (9, 0): "f", (17, 0): "p",
            (37, 0): "p", (45, 0): "p", (63, 7 * PPQ // 4): "ff"}
WORDS = {1: "Moderato.", 33: "Dolce Legato.", 58: "Ben marcato.", 62: "loco."}

# A space separates successive events. '+' joins chord tones and 'r' is a rest.
# Each rhythm group is a beam group. A single letter stands alone.
# h q e s t = half through 32nd, E S = dotted eighth and dotted 16th.
# g = slashed grace, > = accent, ^ = strong accent. Pitches include all flats.
VALUES = {"h": (16, "half", 0), "q": (8, "quarter", 0),
          "e": (4, "eighth", 1), "E": (6, "eighth", 1),
          "s": (2, "16th", 2), "S": (3, "16th", 2),
          "t": (1, "32nd", 3), "g": (0, "eighth", 0)}


@dataclass(frozen=True)
class Event:
    pitches: tuple[str, ...]
    value: str
    beams: tuple[str, ...]
    mark: str = ""

    @property
    def ticks(self):
        return VALUES[self.value][0] * (PPQ // 8)


def beam_group(group, i):
    if len(group) == 1:
        return ()
    levels = [VALUES[v][2] for v in group]
    if not min(levels):
        raise ValueError(f"Invalid beam group {group}")
    result = []
    for n in range(1, levels[i] + 1):
        left = i > 0 and levels[i-1] >= n
        right = i+1 < len(group) and levels[i+1] >= n
        if left or right:
            result.append("continue" if left and right else "end" if left else "begin")
        else:
            result.append("backward hook" if i else "forward hook")
    return tuple(result)


def line(pitches, rhythm="eeee"):
    groups = [(v, beam_group(g, i)) for g in rhythm.split() for i, v in enumerate(g)]
    events = []
    for word, (v, beams) in zip(pitches.split(), groups, strict=True):
        mark = word[0] if word[0] in ">^" else ""
        notes = () if word == "r" else tuple(word[len(mark):].split("+"))
        if not notes and (beams or v == "g"):
            raise ValueError("Rest in beam or grace group")
        events.append(Event(notes, v, beams, mark))
    if sum(e.ticks for e in events) != BAR:
        raise ValueError(f"Incorrect 2/4 duration in {pitches}")
    return tuple(events)


def transcription():
    # Recurrent figures are shared only where pitches and rhythm agree.
    # The measure list is explicit, including all written-out returns.
    a = line("F4 F4 F4 G4 A4", "sse ee")
    b = line("C5 Bb4 A4 Bb4 C5 D5 r", "g ssss e e")
    c = line("G5 G4 >C5 Bb4", "eeEs")
    d = line("A4 Bb4 G4 A4 F4", "ssss q")
    e = line("G5 Eb5 A5 F5", "eeEs")
    f = line("Bb5 D4+F4+Bb4 D4+F4+Bb4 r", "eee e")
    tonic = line("Bb2+Bb3 F3+Bb3+D4 F3+Bb3+D4 r", "eee e")
    dominant = line("Eb3 G3+C4 E3 G3+Bb3+C4")
    answer = line("F3+A3+C4 C3+E3+G3+C4 F3 Eb4 D4 C4", "ee ssss")
    cadence = line("Eb3 G3+C4 F3 A3+C4+Eb4")
    close = line("Bb3 Bb2 Bb2 r", "eee e")
    strain = [(a, tonic), (b, tonic), (c, dominant), (d, answer),
              (a, tonic), (b, tonic), (e, cadence), (f, close)]
    score = strain * 2  # 002, mm. 1–16

    # 003, systems 1–3. Upper-neighbour grace notes on the second beat
    # precede the two beamed sixteenths. Naturals are explicit pitches.
    turn = line("B4 C5 A5 G5 F5 E5 F5", "g ee g sse")
    c_major = line("C3 E3+G3+Bb3 C3 E3+G3+Bb3")
    score += [
        (turn, line("F2+F3 F3+A3+C4 F3 F3+A3+C4")),                   # 17
        (line("Bb5 D5 >G5 r", "eee e"), line("Bb2 D3+G3 Bb2 D3+G3")),
        (line("B4 C5 G5 F5 E5 D#5 E5", "g ee g sse"), c_major),
        (line("F5 A4 C5 r", "eee e"), line("F2+F3 F3+A3 F2+F3 r", "eee e")),
        (turn, line("A2 C3+F3 A2 C3+F3")),
        (line("Bb5 D5 >G5 F5", "eeEs"), line("Bb2 D3+G3 B2 D3+G3")),  # 22
        (line("E5 Bb5 G5 E5 C5 D5 E5", "ssss ess"), c_major),
        (line("F5 r", "q q"), line("F3 C4+Eb4 Bb3+D4 A3+C4")),
    ]
    score += strain  # 25–32. See README for the redundant sign in m. 28.
    score[30] = (line("G5 Eb5 >A5 F5", "eeEs"), cadence)  # accent in m. 31 only

    # Dolce Legato, mm. 33–48. Dotted 16th + 32nd is one eighth.
    lead = line("^Bb5 Eb5 F5 G5 F5 Eb5", "eSt Ste")
    high_turn = line("C6 Bb5 A5 Bb5 C6 Bb5 G5 Eb5", "g StSt Ste")
    descent = line("Ab5 Bb5 Ab5 G5 F5 Eb5 D5 C5", "StSt StSt")
    low_turn = line("Bb4 C5 Ab4 Bb4 G4 Ab4 F4 Bb4", "StSt StSt")
    rise = line("C5 D5 Eb5 F5 Bb4 Bb4 G5 F5", "StSt StSt")
    settle = line("F5 Eb5 D5 Eb5 F5 Eb5", "g StSt q")
    eb = line("Eb2+Eb3 G3 Bb3+Eb4 G3")
    dolce = [
        (lead, eb), (high_turn, eb),
        (descent, line("Bb2+Bb3 F3 Ab3+D4 F3")),
        (low_turn, line("Bb2+Bb3 Ab2+Ab3 G2+G3 F2+F3")),
        (lead, eb), (high_turn, eb),
        (rise, line("Ab2 C3+F3 Bb2 D3+F3+Bb3")),
        (settle, line("Eb3 Eb4 Eb3", "ee q")),
    ]
    score += dolce * 2
    score[44] = (line("Bb5 Eb5 F5 G5 F5 Eb5", "eSt Ste"), eb)  # m. 45, no caret

    # 004, two flats again at m. 49. The repeated octaves cross a system.
    score += strain[:7]
    alternating = line("Bb2+Bb3 F3+Bb3+D4 Bb2+Bb3 F3+Bb3+D4")
    octaves = line("Bb4+Bb5 " * 8, "ssss ssss")
    broken = line("F2 Bb2 D3 F3 " * 2, "ssss ssss")
    score += [
        (line("Bb5 D5 F5 Bb5 D6 F5 Bb5 D6", "ssss ssss"), alternating),  # 56
        (line("F5 Bb4 D5 F5 " + "Bb4+Bb5 " * 4, "ssss ssss"), alternating),
        (octaves, line("Bb2+Bb3 A2+A3 Ab2+Ab3", "q ee")),
        (octaves, line(">G2+G3 >Gb2+Gb3", "q q")),
        (line("Bb4+Bb5 " * 4 + "D5+D6 Bb4+Bb5", "ssss ee"), broken),
        (line("F5 Bb5 F5 D5 Bb4 F5 D5 Bb4", "ssss ssss"), broken),
        (line("F5 D6 Bb5 F5 D5 Bb5 F5 D5", "ssss ssss"), broken),  # 62 loco
    ]
    # Final system. The chord at m. 67 lasts through beat one of m. 68.
    short = "e s s e s s"
    score += [
        (line("Bb4 r r F5+Bb5+D6+F6", "q e s s"),
         line("Bb2 r r Bb2+Bb3", "q e s s")),
        (line("F5+Bb5+D6+F6 r F5+Bb5+D6 F5+Bb5+D6 r D5+F5+Bb5", short),
         line("Bb2+Bb3 r Bb2+Bb3 Bb2+Bb3 r Bb2+Bb3", short)),
        (line("D5+F5+Bb5 r Bb4+D5+F5 Bb4+D5+F5 r F4+Bb4+D5", short),
         line("Bb2+Bb3 r Bb1+Bb2 Bb1+Bb2 r Bb1+Bb2", short)),
        (line("F4+Bb4+D5 r D4+F4+Bb4 D4+F4+Bb4 D4+F4+Bb4", "e s s ee"),
         line("Bb1+Bb2 r Bb1+Bb2 Bb1+Bb2 Bb1+Bb2", "e s s ee")),
        (line("D4+F4+Bb4", "h"), line("Bb1+Bb2", "h")),
        (line("D4+F4+Bb4 r", "q q"), line("Bb1+Bb2 r", "q q")),
    ]
    if len(score) != 68 or any(x[0].pitches != y[0].pitches
                               for x, y in zip(score[-2], score[-1])):
        raise ValueError("Check bar count and closing ties")
    return score


def pitch_data(name, shift=0):
    step, alter, octave = name[0], {"b": -1, "": 0, "#": 1}[name[1:-1]], int(name[-1]) + shift
    midi = (octave + 1) * 12 + "C D EF G A B".index(step) + alter
    if not 21 <= midi <= 108:
        raise ValueError(f"Pitch out of piano range: {name}, shift {shift}")
    return step, alter, octave, midi


def stem(m, staff, i, ev):
    if ev.value == "g":
        return "up"
    if staff == 2:
        up = (m == 63 and i == 0) or (m == 65 and i >= 2) or m >= 66
    else:
        up = (m in {1, 4, 5, 9, 12, 13, 25, 28, 29, 36, 44, 49, 52, 53}
              or m >= 66)
    return "up" if up else "down"


def arcs(m):
    # Zero-based positions including grace notes. Lower grace arcs and upper
    # melody arcs can share the same anchor, so use separate slur numbers.
    if m in (2, 6, 10, 14, 26, 30, 34, 38, 42, 46, 50, 54):
        return ([(1, 4, "above")] + ([] if m in (10, 50) else [(0, 1, "below")]))
    if m in (4, 12, 28, 52):
        return [(0, 3, "below")]
    if m in (17, 19, 21):
        return [(0, 1, "below"), (3, 4, "below"), (4, 5, "above")]
    if m in (40, 48):
        return [(0, 1, "below")] + ([(1, 4, "above")] if m == 48 else [])
    return []


def node(parent, tag, content=None, **attrs):
    child = ET.SubElement(parent, tag, {k.replace("_", "-"): str(v) for k, v in attrs.items()})
    if content is not None:
        child.text = str(content)
    return child


def heading():
    root = ET.Element("score-partwise", version="4.0")
    node(node(root, "work"), "work-title", TITLE)
    node(root, "movement-title", TITLE)
    ident = node(root, "identification")
    node(ident, "creator", COMPOSER, type="composer")
    coding = node(ident, "encoding")
    node(coding, "software", "Forgotten Staves / run.py")
    for attr in ("new-system", "new-page"):
        node(coding, "supports", element="print", attribute=attr, type="yes", value="yes")
    node(ident, "source", "G. Willig, 1852, plate 2465. Scans 002.jpg, 003.jpg, 004.jpg.")
    defaults = node(root, "defaults")
    scaling = node(defaults, "scaling")
    node(scaling, "millimeters", 6.5)
    node(scaling, "tenths", 40)
    layout = node(defaults, "page-layout")
    node(layout, "page-height", 1800)
    node(layout, "page-width", 1320)
    margins = node(layout, "page-margins", type="both")
    for side in ("left", "right", "top", "bottom"):
        node(margins, side + "-margin", 70)
    node(node(defaults, "staff-layout", number=2), "staff-distance", 82)
    part = node(node(root, "part-list"), "score-part", id="P1")
    node(part, "part-name", "Piano")
    node(node(part, "part-name-display"), "display-text", "POLKA.")
    instr = node(part, "score-instrument", id="P1-I1")
    node(instr, "instrument-name", "Piano")
    node(instr, "instrument-sound", "keyboard.piano.grand")
    midi = node(part, "midi-instrument", id="P1-I1")
    node(midi, "midi-channel", 1)
    node(midi, "midi-program", 1)
    return root, node(root, "part", id="P1")


def attributes(measure, m):
    if m in SYSTEMS and m != 1:
        node(measure, "print", **{"new_page" if m in PAGES else "new_system": "yes"})
    if m not in KEYS:
        return
    attrs = node(measure, "attributes")
    if m == 1:
        node(attrs, "divisions", PPQ)
    key = node(attrs, "key")
    if m == 49:
        node(key, "cancel", -3, location="right")
    node(key, "fifths", KEYS[m])
    node(key, "mode", "major")
    if m == 1:
        time = node(attrs, "time")
        node(time, "beats", 2)
        node(time, "beat-type", 4)
        node(attrs, "staves", 2)
        node(attrs, "part-symbol", "brace")
        for staff, sign, line_no in ((1, "G", 2), (2, "F", 4)):
            clef = node(attrs, "clef", number=staff)
            node(clef, "sign", sign)
            node(clef, "line", line_no)


def direction(measure, placement, tag, value=None, **attrs):
    d = node(measure, "direction", placement=placement)
    symbol = node(node(d, "direction-type"), tag, value, **attrs)
    node(d, "staff", 1)
    return d, symbol


def directions(measure, m, t):
    if t == 0:
        if m in WORDS:
            d, _ = direction(measure, "above" if m in (1, 62) else "below",
                             "words", WORDS[m], font_weight="bold")
            if m == 1:
                node(d, "sound", tempo=BPM)
        if m == OTTAVA.start:
            direction(measure, "above", "octave-shift", type="down", size=8, number=1)
        if m in CRESC:
            direction(measure, "below", "wedge", type="crescendo", number=1)
    if (m, t) in DYNAMICS:
        _, dyn = direction(measure, "below", "dynamics")
        node(dyn, DYNAMICS[m, t])
    if t == BAR:
        if m in CRESC.values():
            direction(measure, "below", "wedge", type="stop", number=1, spread=15)
        if m == OTTAVA.stop - 1:
            direction(measure, "above", "octave-shift", type="stop", size=8, number=1)


def write_event(measure, m, staff, i, ev, flats, state):
    shift = int(staff == 1 and m in OTTAVA)
    tie = {67: "start", 68: "stop"}.get(m) if ev.pitches else None
    for j, name in enumerate(ev.pitches or (None,)):
        note = node(measure, "note")
        if ev.value == "g":
            node(note, "grace", slash="yes")
        if j:
            node(note, "chord")
        accidental = None
        if name:
            step, alt, octave, _ = pitch_data(name, shift)
            pitch = node(note, "pitch")
            node(pitch, "step", step)
            if alt:
                node(pitch, "alter", alt)
            node(pitch, "octave", octave)
            old = state.get((step, octave), -1 if step in flats else 0)
            # Explicit flat above middle C after the lower E natural.
            if alt != old or (name == "Eb4" and staff == 2 and m in (4, 12, 24, 28, 52)):
                accidental = {-1: "flat", 0: "natural", 1: "sharp"}[alt]
            state[step, octave] = alt
        else:
            node(note, "rest")
        if ev.ticks:
            node(note, "duration", ev.ticks)
        if tie:
            node(note, "tie", type=tie)
        node(note, "voice", staff)
        node(note, "type", VALUES[ev.value][1])
        if ev.value.isupper():
            node(note, "dot")
        if accidental:
            node(note, "accidental", accidental)
        if name:
            node(note, "stem", stem(m, staff, i, ev))
        node(note, "staff", staff)
        if not j:
            for n, status in enumerate(ev.beams, 1):
                node(note, "beam", status, number=n)
        slurs = []
        if not j and staff == 1:
            for n, (start, stop, side) in enumerate(arcs(m), 1):
                if i == stop:
                    slurs.append(dict(type="stop", number=n))
                elif i == start:
                    slurs.append(dict(type="start", number=n, placement=side))
        if tie or slurs or (ev.mark and not j):
            marks = node(note, "notations")
            if tie:
                node(marks, "tied", type=tie)
            for attrs in sorted(slurs, key=lambda a: a["type"] == "start"):
                node(marks, "slur", **attrs)
            if ev.mark and not j:
                art = node(marks, "articulations")
                if ev.mark == "^":
                    node(art, "strong-accent", type="up", placement="above")
                else:
                    node(art, "accent", placement="above")


def musicxml(score):
    root, part = heading()
    for m, hands in enumerate(score, 1):
        measure = node(part, "measure", number=m)
        attributes(measure, m)
        if m in KEYS:
            flats = "BEA"[:abs(KEYS[m])]
        for staff, events in enumerate(hands, 1):
            if staff == 2:
                node(node(measure, "backup"), "duration", BAR)
            state = {}
            t = 0
            for i, ev in enumerate(events):
                # A grace and its main note share one direction position.
                if staff == 1 and (not i or events[i-1].ticks):
                    directions(measure, m, t)
                write_event(measure, m, staff, i, ev, flats, state)
                t += ev.ticks
            if t != BAR:
                raise ValueError(f"Duration mismatch in m. {m}, staff {staff}")
            if staff == 1:
                directions(measure, m, BAR)
        if m in DOUBLE:
            node(node(measure, "barline", location="right"), "bar-style", "heavy-heavy")
    ET.indent(root, space="  ")
    return (b'<?xml version="1.0" encoding="UTF-8"?>\n'
            b'<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 4.0 Partwise//EN" '
            b'"http://www.musicxml.org/dtds/partwise.dtd">\n' +
            ET.tostring(root, encoding="utf-8") + b"\n")


def velocity(m, tick, staff, ev):
    # Editorial MIDI realization. All attacks are on the grid except for
    # the on-beat grace/principal pairs. No sustain pedal or rubato.
    time = (m - 1) * BAR + tick
    value = 0
    for (bar, offset), marking in DYNAMICS.items():
        if (bar - 1) * BAR + offset <= time:
            value = {"p": 56, "f": 88, "ff": 108}[marking]
    if 25 <= m <= 32:
        value = 84
    elif 33 <= m <= 36:
        value = 64
    elif 49 <= m <= 57:
        value = 80
    elif 58 <= m <= 63 and value != 108:
        value = 86 if m < 63 else 104
    for start, end in CRESC.items():
        if start <= m <= end:
            gain = {24: 28, 36: 16, 44: 16, 60: 18}[start]
            value += round(gain * (m - start + tick / BAR) / (end - start + 1))
    return (value - 8 * (staff == 2) - 12 * (ev.value == "g")
            + {"": 0, ">": 10, "^": 14}[ev.mark])


def performance(score, staff):
    """Yield (on, off, MIDI pitch, velocity) for one hand in absolute ticks."""
    for m, hands in enumerate(score, 1):
        t = 0
        delayed = 0
        for ev in hands[staff-1]:
            start = (m - 1) * BAR + t
            if ev.value == "g":
                delayed = PPQ // 16
                end = start + delayed
            else:
                end = start + ev.ticks
                start += delayed
                delayed = 0
            if m == 67:
                end += PPQ
            if m != 68:  # continuation and rest only
                for name in ev.pitches:
                    pitch = pitch_data(name, int(staff == 1 and m in OTTAVA))[3]
                    yield start, end, pitch, velocity(m, t, staff, ev)
            t += ev.ticks


def vlq(value):
    if not 0 <= value < 2**28:
        raise ValueError(f"Invalid delta {value}")
    result = [value & 127]
    while value >= 128:
        value >>= 7
        result.append(128 | (value & 127))
    return bytes(reversed(result))


def meta(kind, payload):
    if isinstance(payload, str):
        payload = payload.encode("ascii")
    return bytes([255, kind]) + vlq(len(payload)) + payload


def track(events, length):
    data = bytearray()
    previous = 0
    for t, priority, message in sorted(events, key=lambda x: (x[0], x[1])):
        data.extend(vlq(t - previous) + message)
        previous = t
    data.extend(vlq(length - previous) + meta(47, b""))
    return b"MTrk" + pack(">I", len(data)) + data


def midi(score):
    length = len(score) * BAR
    conductor = [(0, 0, meta(3, TITLE + " - " + COMPOSER)),
                 (0, 0, meta(81, round(60_000_000 / BPM).to_bytes(3, "big"))),
                 (0, 0, meta(88, bytes([2, 2, 24, 8])))]
    for m, key in KEYS.items():
        conductor.append(((m-1)*BAR, 0, meta(89, pack(">bB", key, 0))))
    for m, word in WORDS.items():
        conductor.append(((m-1)*BAR, 1, meta(6, word)))
    data = b"MThd" + pack(">IHHH", 6, 1, 3, PPQ) + track(conductor, length)
    for staff, label in enumerate(("Piano RH", "Piano LH"), 1):
        channel = staff - 1
        events = [(0, 0, meta(3, label)), (0, 0, bytes([192 + channel, 0]))]
        last_release = {}
        for start, end, pitch, vel in performance(score, staff):
            if not (last_release.get(pitch, 0) <= start < end <= length and 0 < vel <= 127):
                raise ValueError(f"Invalid note on staff {staff} at tick {start}")
            last_release[pitch] = end
            events.append((start, 2, bytes([144 + channel, pitch, vel])))
            events.append((end, 1, bytes([128 + channel, pitch, 0])))
        data += track(events, length)
    return data


def check_xml(data):
    """Recount the serialized events, excluding extra chord tones and graces."""
    root = ET.fromstring(data)
    bars = root.findall("part/measure")
    if len(bars) != 68 or len(root.findall("part")) != 1:
        raise ValueError("Wrong part or measure count")
    for m, bar in enumerate(bars, 1):
        durations = {1: 0, 2: 0}
        for note in bar.findall("note"):
            if note.find("chord") is None and note.find("grace") is None:
                durations[int(note.findtext("staff"))] += int(note.findtext("duration"))
        if durations != {1: BAR, 2: BAR} or bar.findtext("backup/duration") != str(BAR):
            raise ValueError(f"Invalid staff totals in m. {m}: {durations}")
    print(f"{len(bars)} bars, two complete staves in 2/4, {len(SYSTEMS)} systems")


def main():
    score = transcription()
    xml_data = musicxml(score)
    check_xml(xml_data)
    midi_data = midi(score)
    for suffix, data in (("musicxml", xml_data), ("mid", midi_data)):
        path = HERE / ("el-dorado-polka." + suffix)
        path.write_bytes(data)
        print(f"Wrote {path.name} ({len(data)} bytes)")


if __name__ == "__main__":
    main()

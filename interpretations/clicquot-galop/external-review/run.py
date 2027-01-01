"""Rebuild the four-staff score and its single-pass audition, with no input but notes.txt."""
from pathlib import Path
import re
from struct import pack
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parent
XML = ROOT / "clicquot-galop-combined.musicxml"
MID = ROOT / "transcription.mid"
PARTS = ["Secondo RH", "Secondo LH", "Primo RH", "Primo LH"]
Q = 12  # MusicXML divisions per quarter
PPQ = 480
BPM = 176
LENGTH = dict(h=24, q=12, j=21, d=9, e=6, s=3, t=2)
TYPE = dict(h="half", q="quarter", j="quarter", d="eighth", e="eighth",
            s="16th", t="16th")
PITCH = re.compile(r"([A-G])([#b]?)([1-7])")
ALTER = {"": 0, "b": -1, "#": 1}
SEMITONE = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)
# Positions are (measure, offset in divisions). Stops are exclusive.
OTTAVAS = [((4, 18), (96, 0)), ((96, 0), (97, 6)), ((100, 0), (102, 6))]
KEYS = {(0, 0): 0, (21, 0): 1, (38, 0): 0, (53, 12): -1, (96, 0): 0}
SR_CLEFS = {(31, 6): "G", (35, 18): "F", (72, 6): "G", (74, 0): "F",
            (91, 0): "G", (96, 0): "F", (96, 6): "G", (98, 6): "F"}
# Inert directions preserve the landmarks without invoking a repeat engine.
WORDS = {(0, 0): "Introduzione. Presto", (21, 0): "Repeat from here",
         (36, 0): "1.  Repeat to m. 21", (37, 0): "2.",
         (58, 0): "Repeat from here", (69, 0): "1.  mm. 69–73",
         (73, 0): "Repeat to m. 58", (74, 0): "2.  mm. 74–78",
         (79, 0): "Repeat from here", (94, 0): "1.  Repeat to m. 79",
         (95, 0): "2.  Da Capo e poi al Coda.", (96, 0): "CODA"}
DYNAMICS = [
    {(1, 6): "f", (5, 0): "p", (19, 0): "f", (21, 0): "f", (35, 6): "ff",
     (37, 0): "f", (38, 0): "p", (52, 0): "f", (53, 12): "p",
     (56, 0): "f", (58, 0): "p", (69, 0): "f", (72, 6): "f", (74, 0): "f",
     (79, 0): "f", (93, 0): "ff", (96, 0): "f", (96, 6): "p",
     (98, 6): "f", (100, 0): "f", (102, 12): "ff"},
    {(0, 0): "sf", (3, 0): "f", (4, 18): "p", (19, 0): "f", (20, 12): "f",
     (34, 12): "ff", (37, 0): "f", (37, 18): "p", (52, 0): "f", (53, 12): "p",
     (56, 0): "f", (57, 12): "p", (69, 0): "f", (72, 0): "f", (73, 12): "p",
     (74, 0): "f", (79, 0): "f", (93, 0): "ff", (95, 0): "f",
     (96, 0): "f", (96, 6): "p", (98, 6): "f", (100, 0): "f", (102, 12): "ff"}
]
CRESC = [{(48, 0): "poco a poco cres.", (91, 0): "un poco cres."},
         {(16, 0): "cres.", (46, 12): "poco a poco cres.", (90, 12): "sempre più f"}]
HAIRPINS = [[((16, 6), (18, 0)), ((54, 12), (55, 6)), ((68, 0), (69, 0)),
             ((97, 0), (98, 0))],
            [((2, 0), (2, 18)), ((44, 0), (45, 0)), ((54, 12), (55, 12)),
             ((68, 0), (69, 0)), ((97, 0), (98, 0))]]


def read_notes():
    rows = []
    for line in (ROOT / "notes.txt").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith(";"):
            continue
        number, *columns = [s.strip() for s in line.split("|")]
        assert int(number) == len(rows) and len(columns) == 4, line
        row = []
        for part, column in enumerate(columns):
            if column.startswith("="):
                row.append(rows[int(column[1:])][part])
                continue
            voices = []
            for voice in column.split("/"):
                events = []
                offset = 0
                for token in voice.split():
                    code = token.strip("()!~^")
                    kind = code[0] if code[0] in LENGTH else "e"
                    spelling = code[1:] if code[0] in LENGTH else code
                    pitches = PITCH.findall(spelling)
                    assert spelling == ("".join("".join(p) for p in pitches) or "r"), token
                    events.append((offset, kind, pitches, token))
                    offset += LENGTH[kind]
                assert offset == (6 if number == "0" else 24), (number, part, voice, offset)
                voices.append(events)
            row.append(voices)
        rows.append(row)
    assert len(rows) == 107
    return rows


def put(parent, tag, value=None, **attrs):
    child = ET.SubElement(parent, tag, attrs)
    if value is not None:
        child.text = str(value)
    return child


def direction(bar, tag, value=None, below=False, **attrs):
    node = put(bar, "direction", placement="below" if below else "above")
    return put(put(node, "direction-type"), tag, value, **attrs)


def attributes(bar, part, pos):
    start = pos == (0, 0)
    clef = ("F" if part < 2 else "G") if start else SR_CLEFS.get(pos) if part == 0 else None
    if pos not in KEYS and not clef:
        return
    a = put(bar, "attributes")
    if start:
        put(a, "divisions", Q)
    if pos in KEYS:
        key = put(a, "key")
        if pos in [(38, 0), (96, 0)]:
            put(key, "cancel", 1 if pos[0] == 38 else -1)
        put(key, "fifths", KEYS[pos])
        put(key, "mode", "major")
    if start or pos == (96, 0):
        time = put(a, "time")
        put(time, "beats", 2)
        put(time, "beat-type", 4)
    if clef:
        c = put(a, "clef")
        put(c, "sign", clef)
        put(c, "line", 4 if clef == "F" else 2)


def directions(bar, part, pos):
    if part % 2:
        return
    if pos in WORDS:
        direction(bar, "words", WORDS[pos], **{"font-weight": "bold"})
    if pos == (0, 0) and part == 0:
        put(bar, "sound", tempo=str(BPM))
    player = part // 2
    if pos in DYNAMICS[player]:
        put(direction(bar, "dynamics", below=True), DYNAMICS[player][pos])
    if pos in CRESC[player]:
        direction(bar, "words", CRESC[player][pos], below=True, **{"font-style": "italic"})
    for begin, end in HAIRPINS[player]:
        if pos in (begin, end):
            direction(bar, "wedge", below=True, type="crescendo" if pos == begin else "stop")
    if part == 2:
        for begin, end in OTTAVAS:
            if pos == begin:
                direction(bar, "octave-shift", type="down", size="8", number="1")


def beams(events, i):
    # Keep the rapid groups together and separate each beat of sixteenths.
    offset, kind, pitches, _ = events[i]
    if not pitches or kind not in "edst":
        return []
    def linked(j):
        if j < 0 or j >= len(events) or not events[j][2]:
            return False
        other, k, _, _ = events[j]
        return ((kind == k == "e") or (kind == k == "t") or
                (kind in "ds" and k in "ds" and offset // Q == other // Q))
    left, right = linked(i-1), linked(i+1)
    if not (left or right):
        return []
    beam = "continue" if left and right else "end" if left else "begin"
    if kind == "s" and left and events[i-1][1] == "d":
        return [beam, "backward hook"]
    return [beam] * (2 if kind in "st" else 1)


def write_part(score, rows, part):
    staff = put(score, "part", id=f"P{part+1}")
    tie = None
    slurs = 0
    for m, row in enumerate(rows):
        bar = put(staff, "measure", number=str(m), **({"implicit": "yes"} if not m else {}))
        if m in (38, 74, 96):
            put(bar, "print", **{"new-page": "yes"})
        elif m in (7, 15, 23, 31, 46, 54, 61, 68, 81, 89, 100):
            put(bar, "print", **{"new-system": "yes"})
        accidentals = {}
        for v, events in enumerate(row[part], 1):
            if v > 1:
                put(put(bar, "backup"), "duration", 24)
            for i, (off, kind, pitches, token) in enumerate(events):
                pos = m, off
                if v == 1:
                    if pos == (53, 12):
                        put(put(bar, "barline", location="middle"), "bar-style", "light-light")
                        accidentals.clear()
                    attributes(bar, part, pos)
                    directions(bar, part, pos)
                raised = part == 2 and any(a <= pos < b for a, b in OTTAVAS)
                key = KEYS[max(k for k in KEYS if k <= pos)]
                if tie:
                    assert pitches == tie
                ties = (["stop"] if tie else []) + (["start"] if "~" in token else [])
                tie = pitches if "~" in token else None
                for j, p in enumerate(pitches or [None]):
                    note = put(bar, "note")
                    if j:
                        put(note, "chord")
                    accidental = None
                    if p:
                        step, modifier, octave = p
                        pitch = put(note, "pitch")
                        put(pitch, "step", step)
                        alt = ALTER[modifier]
                        if alt:
                            put(pitch, "alter", alt)
                        put(pitch, "octave", int(octave) + raised)
                        normal = int(key == 1 and step == "F") - int(key == -1 and step == "B")
                        if alt != accidentals.get((step, octave), normal):
                            accidental = {0: "natural", 1: "sharp", -1: "flat"}[alt]
                        if ((part == 2 and pos == (101, 0)) or
                            (part == 1 and pos in [(14, 0), (26, 0), (47, 0)]) or
                            (part == 0 and pos == (97, 6) and step == "F")):
                            accidental = "natural"
                        accidentals[step, octave] = alt
                    else:
                        put(note, "rest", **({"measure": "yes"} if kind == "h" else {}))
                    put(note, "duration", LENGTH[kind])
                    for t in ties:
                        put(note, "tie", type=t)
                    put(note, "voice", v)
                    if pitches or kind != "h":
                        put(note, "type", TYPE[kind])
                    for _ in range({"j": 2, "d": 1}.get(kind, 0)):
                        put(note, "dot")
                    if accidental:
                        put(note, "accidental", accidental)
                    if kind == "t":
                        mod = put(note, "time-modification")
                        put(mod, "actual-notes", 3)
                        put(mod, "normal-notes", 2)
                    if len(row[part]) > 1 and p:
                        put(note, "stem", "up" if v == 1 else "down")
                    if not j:
                        for level, b in enumerate(beams(events, i), 1):
                            put(note, "beam", b, number=str(level))
                    marks = ET.Element("notations")
                    for t in ties:
                        put(marks, "tied", type=t)
                    if not j:
                        for symbol, typ in ((")", "stop"), ("(", "start")):
                            if symbol in token:
                                slurs += (1 if typ == "start" else -1)
                                assert 0 <= slurs <= 1, (m, part, token)
                                put(marks, "slur", type=typ, number="1")
                        if kind == "t" and off % 6 in (0, 4):
                            put(marks, "tuplet", type="start" if off % 6 == 0 else "stop",
                                number="1", bracket="no")
                        if "!" in token:
                            put(put(marks, "articulations"), "staccato")
                        if "^" in token:
                            put(marks, "fermata", type="upright")
                    if len(marks):
                        note.append(marks)
                if part == 2 and v == 1:
                    after = (m+1, 0) if off+LENGTH[kind] == 24 else (m, off+LENGTH[kind])
                    if any(after == end for _, end in OTTAVAS):
                        direction(bar, "octave-shift", type="stop", size="8", number="1")
        if m in (4, 20, 36, 37, 57, 73, 78, 94, 95, 106):
            put(put(bar, "barline", location="right"), "bar-style",
                "light-heavy" if m == 106 else "light-light")
    assert not slurs and not tie


def write_xml():
    rows = read_notes()
    score = ET.Element("score-partwise", version="4.0")
    put(put(score, "work"), "work-title", "Clicquot Galop")
    put(score, "movement-title", "Clicquot Galop — Piano, four hands")
    ident = put(score, "identification")
    put(ident, "creator", "H. Herman", type="composer")
    put(ident, "creator", "H. Maylath", type="arranger")
    put(ident, "source", "S. T. Gordon & Son, New York, 1874. Plate 5903, pp. 2–7.")
    listing = put(score, "part-list")
    for i, name in enumerate(PARTS):
        group = str(1+i//2)
        if i % 2 == 0:
            g = put(listing, "part-group", type="start", number=group)
            put(g, "group-symbol", "brace")
            put(g, "group-barline", "yes")
        p = put(listing, "score-part", id=f"P{i+1}")
        put(p, "part-name", name)
        put(p, "part-abbreviation", name[0]+"."+name[-2:])
        inst = f"P{i+1}-I1"
        put(put(p, "score-instrument", id=inst), "instrument-name", "Piano")
        midi = put(p, "midi-instrument", id=inst)
        put(midi, "midi-channel", i+1)
        put(midi, "midi-program", 1)
        if i % 2:
            put(listing, "part-group", type="stop", number=group)
    for part in range(4):
        write_part(score, rows, part)
    ET.indent(score)
    XML.write_bytes(b'<?xml version="1.0" encoding="UTF-8"?>\n'
                    b'<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 4.0 Partwise//EN" '
                    b'"http://www.musicxml.org/dtds/partwise.dtd">\n'
                    + ET.tostring(score, encoding="utf-8") + b"\n")


def vlq(value):
    assert 0 <= value < 2**28
    data = [value & 127]
    while value >= 128:
        value >>= 7
        data.append((value & 127) | 128)
    return bytes(reversed(data))


def meta(kind, data):
    return bytes([255, kind]) + vlq(len(data)) + data


def track(events, end):
    raw = bytearray()
    last = 0
    for tick, priority, msg in sorted(events):
        raw.extend(vlq(tick - last) + msg)
        last = tick
    raw.extend(vlq(end - last) + meta(47, b""))
    return b"MTrk" + pack(">I", len(raw)) + raw


def write_midi():
    # Re-open the deliverable. The XML pitches are already sounding pitches.
    root = ET.parse(XML).getroot()
    tempo = int(root.find("part/measure/sound").get("tempo"))
    unit = PPQ // Q
    # All events below feed ONE merged SMF Format 0 track, not one MTrk
    # chunk per part. Root cause found on the sibling Evening Star March
    # piece (same author/pattern) applies here too: this piece is one of
    # only two in the catalog (the other being evening-star-march) with
    # MORE than the standard 2-track upper/lower-piano structure (here,
    # 4 real parts -- Secondo RH/LH, Primo RH/LH -- plus a conductor
    # track, 5 MTrk chunks total). A real standalone MIDI player that only
    # renders the LAST track in a Format 1 file would play only "Primo LH"
    # throughout -- audible the whole time, so plausibly never reported as
    # broken (sounds like a thin one-handed reading, not obvious silence),
    # but the same real defect class. Format 0 (one track, all channel
    # events merged chronologically) removes the dependency on any player
    # correctly layering multiple simultaneous MTrk chunks.
    conductor = [(0, 0, meta(3, b"Clicquot Galop")),
                 (0, 1, meta(81, round(60000000/tempo).to_bytes(3, "big"))),
                 (0, 2, meta(88, bytes([2, 2, 24, 8])))]
    all_events = list(conductor)
    velocities = {"sf": 97, "p": 60, "f": 88, "ff": 103}
    for ch, part in enumerate(root.findall("part")):
        events = [(0, 1, bytes([192+ch, 0]))]
        start = 0
        held = {}
        attacks = 0
        assert len(part.findall("measure")) == 107
        for m, bar in enumerate(part.findall("measure")):
            assert int(bar.get("number")) == m
            cursor = 0
            totals = {}
            last = None
            stacc = False
            for item in bar:
                if item.tag == "backup":
                    cursor -= int(item.findtext("duration"))
                    assert cursor == 0
                if ch == 0 and item.find("key") is not None:
                    fifths = int(item.findtext("key/fifths"))
                    conductor.append(((start+cursor)*unit, 3, meta(89, pack("bB", fifths, 0))))
                if item.tag != "note":
                    continue
                dur = int(item.findtext("duration"))
                voice = int(item.findtext("voice"))
                if item.find("chord") is None:
                    last = cursor
                    if ch == 0 and (m, last) in WORDS:
                        conductor.append(((start+last)*unit, 4, meta(6, WORDS[m, last].encode())))
                    totals[voice] = totals.get(voice, 0) + dur
                    cursor += dur
                    stacc = item.find("notations/articulations/staccato") is not None
                else:
                    assert last + dur == cursor
                pitch = item.find("pitch")
                if pitch is None:
                    continue
                key = 12*(1+int(pitch.findtext("octave"))) + SEMITONE[pitch.findtext("step")]
                key += int(pitch.findtext("alter", "0"))
                assert 21 <= key <= 108, (ch, m, key)
                begin = (start + last)*unit
                stop = (start + cursor)*unit
                flags = {t.get("type") for t in item.findall("tie")}
                if "stop" in flags:
                    assert held.pop(key) == begin
                else:
                    assert key not in held
                    dyn = DYNAMICS[ch//2]
                    # An indication in the other hand may fall between this hand's attacks.
                    changes = [p for p in dyn if p <= (m, last)]
                    dynamic = velocities[dyn[max(changes)]] if changes else 88
                    velocity = dynamic - (6 if ch % 2 else 0)
                    events.append((begin, 3, bytes([144+ch, key, velocity])))
                    attacks += 1
                if "start" in flags:
                    held[key] = stop
                else:
                    if stacc:
                        stop -= (stop-begin)//2
                    events.append((stop, 2, bytes([128+ch, key, 0])))
            expected = Q//2 if m == 0 else 2*Q
            assert cursor == expected and set(totals.values()) == {expected}, (ch, m, totals)
            start += expected
        assert not held and start == 2550
        all_events.extend(events)
        print(f"{PARTS[ch]}: {attacks} attacks, {start*unit} ticks")
    assert len(root.findall("part")) == 4
    MID.write_bytes(b"MThd" + pack(">IHHH", 6, 0, 1, PPQ) + track(all_events, start*unit))


if __name__ == "__main__":
    write_xml()
    write_midi()

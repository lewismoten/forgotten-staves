"""Rebuild the linear piano reading of Winner's The Night Spirit Polka.

The two columns below are the transcription. No scans, recognition data, external
programs or network access are needed to build the score and check the exports.
"""
from dataclasses import dataclass
from pathlib import Path
from struct import pack
import xml.etree.ElementTree as ET

from music21 import converter, midi, pitch

HERE = Path(__file__).resolve().parent
TITLE = "The Night Spirit Polka"
COMPOSER = "Mast. Jos. E. Winner"
BPM = 120
DIV = 480  # MusicXML divisions per quarter and MIDI ticks per quarter
BAR = 2 * DIV
KEYS = {1: 1, 9: 2, 25: 1, 33: 0}
DYNAMICS = {1: "p", 9: "f", 17: "ff", 25: "p", 29: "f", 33: "pp"}
VELOCITY = {"pp": 42, "p": 56, "f": 88, "ff": 104}
BREAKS = {6, 11, 17, 23, 29, 35}
DC = {16, 40}
# Original repeat dots, retained as comments at the linear double bars.
BOUNDARIES = {8: "backward and forward", 16: "backward", 24: "backward",
              32: "forward", 40: "backward"}

# Pitches include key accidentals. Comma = chord, r = rest, | = beam break.
# Default eighth. Suffixes s = sixteenth, . = dotted eighth, q = quarter,
# g = slashed grace eighth. The grace is outside the surrounding beam group.
# Each pair gives the upper and lower staves of ONE printed measure.
BARS = [
    # 001, first system
    ("B5 F#5 | G5. E5s",              "G3 B3,D4 | G3 C4,E4"),     # 1
    ("D5 G4 | C5g B4s A#4s B4",       "G3 B3,D4 B3,D4 B3,D4"),   # 2
    ("C5 F#4 | A4. E5s",              "D3 A3,C4 D3 A3,C4"),       # 3
    ("D5 G4 | C5g B4s A#4s B4",       "G3 B3,D4 B3,D4 B3,D4"),   # 4
    ("B5 F#5 | G5. E5s",              "G3 B3,D4 | G3 C4,E4"),     # 5
    # 001, second system
    ("D5 G4 | C5g B4s A#4s B4",       "G3 B3,D4 B3,D4 B3,D4"),   # 6
    ("C5 F#4 | A4. D5s",              "D3 A3,C4 D3 F#3,C4"),      # 7
    ("G4 G5 G5 r",                    "G3,B3 B3,D4 B3,D4 r"),     # 8
    ("F#5 F#5 | F#5 F#5s F#5s",       "F#3,A3 D3 | F#3,A3 D3"),   # 9
    ("F#5s G5s G#5s A5s | A5g B5 A5", "F#3,A3 D3 | F#3,A3 D3"),   # 10
    # 002, first system
    ("B5 C#5 | C#5s B4s C#5",         "G3,A3 E3 | G3,A3 E3"),     # 11
    ("B5s A5s G#5s A5s | F#5 D5",     "F#3,A3 D3 | F#3,A3 D3"),   # 12
    ("F#5 F#5 | F#5 F#5s F#5s",       "F#3,A3 D3 | F#3,A3 D3"),   # 13
    ("F#5s G5s G#5s A5s | B5 A5",     "F#3,A3 D3 | F#3,A3 D3"),   # 14
    ("B5 C#5 | C#5s B4s C#5s A4s",    "A2 G3,A3 A2 G3,A3"),       # 15
    ("D5 F#5 D5 r",                   "D3 F#3,A3 F#3,A3 r"),      # 16
    # 002, second system
    ("F#4 A4q G#4s A4s",              "D3,D4 A3,D4,F#4 A3,D4,F#4 A3,D4,F#4"),  # 17
    ("F#4s A4s D5s F#5s | A5s G#5s A5","D3,D4 A3,D4,F#4 A3,D4,F#4 A3,D4,F#4"), # 18
    ("B5 C#5 | C#5s B4s C#5",         "A2,A3 C#4,E4,G4 C#4,E4,G4 C#4,E4,G4"), # 19
    ("A5 D5 | F#5s E#5s F#5",         "D3,D4 A3,D4,F#4 A3,D4,F#4 A3,D4,F#4"), # 20
    ("F#4 A4q G#4s A4s",              "D3,D4 A3,D4,F#4 A3,D4,F#4 A3,D4,F#4"), # 21
    ("F#4s A4s D5s F#5s | A5s G#5s A5","D3,D4 A3,D4,F#4 A3,D4,F#4 A3,D4,F#4"), # 22
    # 002, third system
    ("B5 E5 | G5. C#5s",              "A2,A3 C#4,E4,G4 C#4,E4,G4 C#4,E4,G4"), # 23
    ("D5 F#5 D5 r",                   "D3,D4 F#3,A3,D4 F#3,A3,D4 r"),         # 24
    ("B5 F#5 | G5. E5s",              "G3 B3,D4 | G3 C4,E4"),     # 25
    ("D5 G4 | C5g B4s A#4s B4",       "G3 B3,D4 B3,D4 B3,D4"),   # 26
    ("C5 F#4 | A4. E5s",              "D3 A3,C4 D3 A3,C4"),       # 27
    ("D5 G4 | C5g B4s A#4s B4",       "G3 B3,D4 B3,D4 B3,D4"),   # 28
    # 002, fourth system
    ("B5 F#5 | G5. E5s",              "G3 B3,D4 | G3 C4,E4"),     # 29
    ("D5 G4 | C5g B4s A#4s B4",       "G3 B3,D4 B3,D4 B3,D4"),   # 30
    ("C5 F#4 | A4. D5s",              "D3 A3,C4 D3 A3,C4"),       # 31
    ("G4 G5 G5 r",                    "G3 B3,D4 B3,D4 r"),        # 32
    ("E5 E5q E5",                     "C4,E4 G3 | C4,E4 G3"),     # 33
    ("E5s G5s C5 E5q",                "C4,E4 G3 | C4,E4 G3"),     # 34
    # 002, fifth system
    ("E5s F5s G4 D5q",                "B3,F4 G3 | B3,F4 G3"),     # 35
    ("D#5s E5s G4 | C5 G4",           "C4,E4 G3 | C4,E4 G3"),     # 36
    ("E5 E5q E5",                     "C4,E4 G3 | C4,E4 G3"),     # 37
    ("E5s G5s C5 E5q",                "C4,E4 G3 | C4,E4 G3"),     # 38
    ("E5s F5s D5 | F5 B4",            "B3,F4 G3 | B3,F4 G3"),     # 39
    ("C5 D5g C5s B4s | C5 r",         "C4,E4 G3 C4,E4 r"),        # 40
]

# One-based note/chord positions, including grace notes. Adjacent slurs can
# share an endpoint. The first arc in each ornament connects the grace.
UPPER_SLURS = {
    **{n: [(3, 4, "below"), (4, 5, "below" if n < 9 else "above")]
       for n in (2, 4, 6, 26, 28, 30)},
    10: [(1, 4, "above"), (5, 6, "below")],
    11: [(3, 4, "above")], 12: [(2, 3, "above")],
    14: [(2, 3, "above")], 15: [(4, 6, "above")],
    17: [(3, 4, "below")], 18: [(1, 4, "above"), (5, 6, "above")],
    19: [(3, 4, "above")], 20: [(3, 4, "above")],
    21: [(3, 4, "below")], 22: [(1, 4, "above"), (5, 6, "above")],
    **{n: [(1, 2, "above")] for n in (34, 35, 36, 38, 39)},
    40: [(2, 3, "below"), (3, 4, "above")],
}
LOWER_SLURS = {n: [(1, 2, "above"), (3, 4, "above")]
               for n in (*range(9, 15), *range(33, 40))}
LOWER_SLURS[40] = [(1, 2, "above")]
ACCENTS = {17: 2, 21: 2, 33: 2, 34: 4, 35: 4, 37: 2, 38: 4}
LENGTHS = {"e": DIV // 2, "s": DIV // 4, ".": 3 * DIV // 4, "q": DIV, "g": 0}
TYPES = {"e": "eighth", "s": "16th", ".": "eighth", "q": "quarter", "g": "eighth"}


@dataclass(frozen=True)
class Event:
    pitches: tuple[str, ...]
    value: str
    onset: int
    group: int

    @property
    def ticks(self):
        return LENGTHS[self.value]

    @property
    def depth(self):
        return 2 if self.value == "s" else int(self.value in ("e", "."))


def parse(line):
    items, onset, group = [], 0, 0
    for word in line.split():
        if word == "|":
            group += 1
            continue
        value = word[-1] if word[-1] in "sg.q" else "e"
        name = word if value == "e" else word[:-1]
        notes = () if name == "r" else tuple(name.split(","))
        item = Event(notes, value, onset, group)
        items.append(item)
        onset += item.ticks
    if onset != BAR:
        raise ValueError(f"Expected {BAR} ticks, found {onset} in {line}")
    return items


def beams(items, i):
    """Join only within a group, skipping the intervening grace in m. 40."""
    item = items[i]
    if not item.pitches or not item.depth:
        return
    def neighbor(step):
        j = i + step
        while 0 <= j < len(items) and items[j].value == "g":
            j += step
        if 0 <= j < len(items) and items[j].group == item.group and items[j].pitches:
            return items[j].depth
        return 0
    left, right = neighbor(-1), neighbor(1)
    if not (left or right):
        return
    for level in range(1, item.depth + 1):
        if left >= level and right >= level:
            yield level, "continue"
        elif left >= level:
            yield level, "end"
        elif right >= level:
            yield level, "begin"
        else:
            yield level, "backward hook" if left else "forward hook"


def articulation(n, staff, pos):
    if staff == 1:
        if n in (9, 13):
            return "staccatissimo"
        if ACCENTS.get(n) == pos:
            return "accent"
    return None


def tag(parent, element, text=None, **attrs):
    child = ET.SubElement(parent, element, attrs)
    if text is not None:
        child.text = str(text)
    return child


def direction(measure, words, placement="above", **style):
    d = tag(measure, "direction", placement=placement)
    tag(tag(d, "direction-type"), "words", words, **style)
    tag(d, "staff", 1)
    return d


def attributes(measure, n):
    a = tag(measure, "attributes")
    if n == 1:
        tag(a, "divisions", DIV)
    key = tag(a, "key")
    if n in (25, 33):
        tag(key, "cancel", 2 if n == 25 else 1)
    tag(key, "fifths", KEYS[n])
    tag(key, "mode", "major")
    if n == 1:
        ts = tag(a, "time")
        tag(ts, "beats", 2)
        tag(ts, "beat-type", 4)
        tag(a, "staves", 2)
        tag(a, "part-symbol", "brace", **{"top-staff": "1", "bottom-staff": "2"})
        for staff, sign, line in (("1", "G", 2), ("2", "F", 4)):
            clef = tag(a, "clef", number=staff)
            tag(clef, "sign", sign)
            tag(clef, "line", line)


def write_staff(measure, n, staff, items, fifths):
    arcs = (UPPER_SLURS if staff == 1 else LOWER_SLURS).get(n, [])
    accidental_state = {}
    for pos, event in enumerate(items, 1):
        if staff == 1 and n in DC and pos == len(items):
            direction(measure, "D.C.", "below", **{"font-weight": "bold"})
        grace = event.value == "g"
        up = grace or (staff == 1 and (n in (17, 21) or
                                       (n in (2, 4, 6) and pos >= 4)))
        for member, name in enumerate(event.pitches or (None,)):
            note = tag(measure, "note")
            if grace:
                tag(note, "grace", slash="yes")
            if member:
                tag(note, "chord")
            accidental = None
            if name is None:
                tag(note, "rest")
            else:
                step, octave, sharp = name[0], name[-1], "#" in name
                p = tag(note, "pitch")
                tag(p, "step", step)
                if sharp:
                    tag(p, "alter", 1)
                tag(p, "octave", octave)
                default = step in "FC"[:fifths]
                if sharp != accidental_state.get((step, octave), default):
                    accidental = "sharp" if sharp else "natural"
                accidental_state[step, octave] = sharp
            if not grace:
                tag(note, "duration", event.ticks)
            tag(note, "voice", staff)
            tag(note, "type", TYPES[event.value])
            if event.value == ".":
                tag(note, "dot")
            if accidental:
                tag(note, "accidental", accidental)
            if name is not None:
                tag(note, "stem", "up" if up else "down")
            tag(note, "staff", staff)
            if member:
                continue
            for level, state in beams(items, pos - 1):
                tag(note, "beam", state, number=str(level))
            marks = ET.Element("notations")
            for number, (first, last, side) in enumerate(arcs, 1):
                if pos == last:
                    tag(marks, "slur", type="stop", number=str(number))
                if pos == first:
                    tag(marks, "slur", type="start", number=str(number), placement=side)
            art = articulation(n, staff, pos)
            if art:
                tag(tag(marks, "articulations"), art, placement="above")
            if len(marks):
                note.append(marks)


def xml_score(score):
    root = ET.Element("score-partwise", version="4.0")
    tag(tag(root, "work"), "work-title", TITLE)
    ident = tag(root, "identification")
    tag(ident, "creator", COMPOSER, type="composer")
    tag(ident, "source", "Philadelphia, S. Winner, 1852. Scans 001 and 002.")
    tag(tag(ident, "miscellaneous"), "miscellaneous-field",
        "Respectfully dedicated to Miss Fanny A. Perry.", name="dedicatedTo")
    info = tag(tag(root, "part-list"), "score-part", id="P1")
    tag(info, "part-name", "Piano")
    inst = tag(info, "score-instrument", id="P1-I1")
    tag(inst, "instrument-name", "Piano")
    player = tag(info, "midi-instrument", id="P1-I1")
    tag(player, "midi-channel", 1)
    tag(player, "midi-program", 1)
    part = tag(root, "part", id="P1")
    for n, (upper, lower) in enumerate(score, 1):
        m = tag(part, "measure", number=str(n))
        if n in BREAKS:
            tag(m, "print", **{"new-page" if n == 11 else "new-system": "yes"})
        if n in KEYS:
            fifths = KEYS[n]
            attributes(m, n)
        if n == 1:
            d = direction(m, "Animato.", **{"font-weight": "bold"})
            tag(d, "sound", tempo=str(BPM))
        if n == 33:
            direction(m, "Trio.", **{"font-weight": "bold"})
        if n in DYNAMICS:
            d = tag(m, "direction", placement="below")
            tag(tag(tag(d, "direction-type"), "dynamics"), DYNAMICS[n])
            tag(d, "staff", 1)
            tag(d, "sound", dynamics=str(round(100 * VELOCITY[DYNAMICS[n]] / 90)))
        write_staff(m, n, 1, upper, fifths)
        tag(tag(m, "backup"), "duration", BAR)
        write_staff(m, n, 2, lower, fifths)
        if n in BOUNDARIES:
            m.append(ET.Comment(" Source repeat dots: " + BOUNDARIES[n] + " "))
            tag(tag(m, "barline", location="right"), "bar-style",
                "light-heavy" if n == 40 else "light-light")
    ET.indent(root, space="  ")
    return (b'<?xml version="1.0" encoding="utf-8"?>\n'
            b'<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 4.0 Partwise//EN" '
            b'"http://www.musicxml.org/dtds/partwise.dtd">\n' +
            ET.tostring(root, encoding="utf-8") + b"\n")


def vlq(value):
    """MIDI variable-length integer, most significant group first."""
    result = [value & 127]
    while value > 127:
        value >>= 7
        result.append(128 | (value & 127))
    return bytes(reversed(result))


def meta(kind, data):
    if isinstance(data, str):
        data = data.encode("ascii")
    return bytes([255, kind]) + vlq(len(data)) + data


def track(events, end):
    # Sort equal-time note-offs (0x8n) before note-ons (0x9n).
    data = bytearray()
    previous = 0
    for when, message in sorted(events, key=lambda ev: (ev[0], ev[1][0] == 0x90)):
        if not previous <= when <= end:
            raise ValueError("Event outside track")
        data.extend(vlq(when - previous) + message)
        previous = when
    data.extend(vlq(end - previous) + meta(47, b""))
    return b"MTrk" + pack(">I", len(data)) + data


def performance(score, staff):
    """Yield timed notes, keeping both hands on the same 2/4 grid."""
    grace_ticks = DIV // 8
    for n, pair in enumerate(score, 1):
        if n in DYNAMICS:
            level = VELOCITY[DYNAMICS[n]]
        bar = pair[staff - 1]
        for pos, item in enumerate(bar, 1):
            if not item.pitches:
                continue
            onset = (n - 1) * BAR + item.onset
            length = item.ticks
            velocity = level
            if item.value == "g":
                onset -= grace_ticks
                length = grace_ticks
                velocity -= 8
            elif pos < len(bar) and bar[pos].value == "g":
                length -= grace_ticks
            art = articulation(n, staff, pos)
            if art == "accent":
                velocity += 12
            elif art == "staccatissimo":
                length //= 2
            for name in item.pitches:
                yield onset, onset + length, pitch.Pitch(name).midi, velocity


def midi_score(score):
    end = BAR * len(score)
    conductor = [
        (0, meta(3, TITLE)), (0, meta(1, COMPOSER)),
        (0, meta(0x51, round(60_000_000 / BPM).to_bytes(3, "big"))),
        (0, meta(0x58, bytes([2, 2, 24, 8]))),
    ]
    for n, count in KEYS.items():
        conductor.append(((n - 1) * BAR, meta(0x59, bytes([count, 0]))))
    for n, word in [(1, "Animato."), (33, "Trio.")]:
        conductor.append(((n - 1) * BAR, meta(6, word)))
    for n in sorted(DC):
        conductor.append((n * BAR - DIV // 2, meta(6, "D.C.")))
    tracks = [track(conductor, end)]
    for staff, title in enumerate(("Piano - upper", "Piano - lower"), 1):
        events = [(0, meta(3, title)), (0, bytes([0xc0, 0]))]
        for start, stop, key, velocity in performance(score, staff):
            events.append((start, bytes([0x90, key, velocity])))
            events.append((stop, bytes([0x80, key, 0])))
        tracks.append(track(events, end))
    return b"MThd" + pack(">IHHH", 6, 1, len(tracks), DIV) + b"".join(tracks)


def verify(score, xml, smf):
    """Read both serializations back with music21 before writing the files."""
    parsed = converter.parseData(xml.decode("utf-8"), format="musicxml")
    if len(parsed.parts) != 2 or parsed.highestTime != 80:
        raise ValueError("Unexpected piano layout or score length")
    mf = midi.MidiFile()
    mf.readstr(smf)
    if len(mf.tracks) != 3 or mf.ticksPerQuarterNote != DIV:
        raise ValueError("Unexpected MIDI layout")
    total = 0
    for staff, part in enumerate(parsed.parts, 1):
        for n, pair in enumerate(score, 1):
            measure = part.measure(n)
            want = [(e.onset, e.ticks, e.pitches, e.value == "g") for e in pair[staff - 1]]
            got = [(ev.offset * DIV, ev.quarterLength * DIV,
                    tuple(p.nameWithOctave for p in ev.pitches), ev.duration.isGrace)
                   for ev in measure.notesAndRests]
            if got != want or measure.highestTime != 2 or measure.offset != 2 * (n - 1):
                raise ValueError(f"MusicXML m. {n}, staff {staff}: {got} != {want}")
        moment, active, sounded = 0, {}, []
        for event in mf.tracks[staff].events:
            if event.isDeltaTime():
                moment += event.time
            elif event.isNoteOn():
                if event.pitch in active:
                    raise ValueError("Overlapping MIDI note")
                active[event.pitch] = moment, event.velocity
            elif event.isNoteOff():
                start, velocity = active.pop(event.pitch)
                sounded.append((start, moment, event.pitch, velocity))
        if active or moment != BAR * len(score) or sorted(sounded) != sorted(performance(score, staff)):
            raise ValueError(f"MIDI mismatch on staff {staff}")
        total += len(sounded)
    return total


def main():
    score = [tuple(map(parse, pair)) for pair in BARS]
    xml, smf = xml_score(score), midi_score(score)
    attacks = verify(score, xml, smf)
    for filename, data in [("night-spirit-polka-combined.musicxml", xml),
                           ("transcription.mid", smf)]:
        (HERE / filename).write_bytes(data)
        print(f"Wrote {filename} ({len(data):,} bytes)")
    print(f"Verified {len(score)} measures on each staff, {attacks} MIDI note-ons, "
          f"{len(score) * 120 / BPM:g} seconds, linear playback.")


if __name__ == "__main__":
    main()

"""The Winchester Storm March Galop, plate 28718. Hand-entered piano score."""
from pathlib import Path
from dataclasses import dataclass
import re
import struct
import xml.etree.ElementTree as ET

OUT = Path(__file__).resolve().parent
TITLE = "The Winchester Storm March Galop"
COMPOSER = "Chas. D. Pape"
# Measure 0 = the pickup. Letter + octave at the printed position. Chord tones
# touch, spaces separate events, / breaks a beam, : introduces a duration in
# 32nds (default 4 = eighth). n, b, # are local accidentals, r is a rest.
bars = {}


def bar(m, upper, lower):
    if m in bars:
        raise ValueError(m)
    bars[m] = (upper, lower)


def copy_bars(dest, first, last):
    for m in range(first, last + 1):
        bar(dest + m - first, *bars[m])


# Printed p. 3, system 1. Introduction, then first strain.
bar(0, 'B3', 'r')
bar(1, 'E4:2 E4:2 E4:2 E4:2 / E4 B3', 'r:16')
bar(2, 'G4:2 G4:2 G4:2 G4:2 / G4 E4', 'r:16')
bar(3, 'B4:2 B4:2 B4:2 B4:2 / B4 B3', 'r:16')
bar(4, 'E4:8 r', 'r:8 r')
eb = 'E3 B3E4G4 B3E4G4 B3E4G4'
g = 'G3 B3E4G4 B3E4G4 B3E4G4'
bb = 'B2 B3D4A4 / F3 B3D4A4'
ab = 'A2 A3C4F4 / F3 A3C4F4'
turn = 'B4 B4:2 C5:2 / B4 An4'
bar(5, turn, eb)
bar(6, 'B4 G5 / E5 r', eb)
# System 2
bar(7, turn, eb)
bar(8, 'B4 C6 / B5 r', g)
bar(9, 'A5:6 En5:1 G5:1 / F5:8', 'F3 B3D4A4 / B2 B3D4A4')
bar(10, 'G5:6 D5:1 F5:1 / E5:8', 'E3 B3E4G4 / C3 C4E4G4')
bar(11, 'F5:6 En5:2 / G5 F5', 'F2 An3E4F4 / F3 A3E4F4')
bar(12, 'E5 D5 C5 Cb5', bb)
# System 3
copy_bars(13, 5, 7)
bar(16, 'B4 E6 / B5 r', g)
bar(17, 'C6:6 G5:1 B5:1 / A5:6 En5:1 G5:1', ab)
bar(18, 'F5:6 Bn4:1 D5:1 / C5 E5', ab)
# System 4
bar(19, 'D5:2 E5:2 F5:2 G5:2 / A5:2 B5:2 C6:2 D6:2', bb)
bar(20, 'G5E6 B5G6 G5E6 / r', 'E2E3 G3B3E4G4 G3B3E4G4 / r')
f7 = 'A3E4F4'
tri = 'B3D4F4'
bar(21, 'F6:2 F5:2 A5:2 F6:2 / F5 E6', f'F2 {f7} / F3 {f7}')
bar(22, 'D6 E5 C6 F5', f'C3 {f7} / F2 {f7}')
bar(23, 'F6:2 F5:2 B5:2 F6:2 / F5 D6', f'B2 {tri} / F3 {tri}')
bar(24, 'C6 D5 B5 F5', f'D3 {tri} / B2 {tri}')
# System 5
bar(25, 'F5:2 G5:2 F5:2 En5:2 / F5:2 F#5:2 G5:2 G#5:2',
    f'F2 {f7} / C3 {f7}')
bar(26, 'A5:2 B5:2 Bn5:2 C6:2 / C#6:2 D6:2 E6:2 En6:2',
    f'A2 {f7} / F2 {f7}')
bar(27, 'G6:2 F6:2 D6:2 B5:2 / G5:2 F5:2 D5:2 B4:2', bars[23][1])
bar(28, 'G4:8 F4:8', bars[24][1])
copy_bars(29, 21, 24)  # through system 6
bar(33, 'G5:2 F#5:2 G5:2 A5:2 / B5:2 Bn5:2 C6:2 C#6:2',
    'En2En3 B3Db4G4 / E3 B3D4G4')
bar(34, 'D5:2 D6:2 E5:2 E6:2 / En5:2 En6:2 F5:2 F6:2',
    f'F2F3 {tri} / F3 {tri}')
bar(35, 'F#4:2 F#5:2 G4:2 G5:2 / G#4:2 G#5:2 A4:2 A5:2',
    f'F2F3 {f7} / F3 {f7}')
bar(36, 'B4B5 r D4F4B4 r', 'B3D4 r B1B2 r')

# Printed p. 4, systems 1-2 and first bar of 3.
copy_bars(37, 5, 20)
a_chord = 'C4E4A4'
d_chord = 'D4E4G4'
a_pattern = f'A3 {a_chord} / E3 {a_chord}'
d_pattern = f'B3 {d_chord} / E3 {d_chord}'
g_pattern = f'G3 {d_chord} / E3 {d_chord}'
bar(53, 'C6:2 C5:2 E5:2 C6:2 / F5 F6', 'A2' + a_pattern)
bar(54, 'E5 A5E6 / A4 C5A5', f'A3 {a_chord} / E3 C4E4')
bar(55, 'G5:2 G4:2 D5:2 G5:2 / F5 B5F6', d_pattern)
bar(56, 'E5B5E6:8 r:8', g_pattern)
bar(57, 'E6:2 E5:2 B5:2 E6:2 / C5 E5C6', d_pattern)
bar(58, 'B4 D5B5 / D4 G4D5', g_pattern)
bar(59, 'C5:2 C4:2 E4:2 C5:2 / B4 E5B5', a_pattern)
# System 4
bar(60, 'A4E5A5:8 r:8', a_pattern)
bar(61, bars[53][0], bars[53][1])
bar(62, bars[54][0], a_pattern)
bar(63, bars[55][0], d_pattern)
bar(64, bars[56][0], f'G3 {d_chord} / E3 B3{d_chord}')
# The return at 97-98 prints two additional accidentals. Mark supplied signs.
bar(65, 'E6:2 E5:2 B5:2 E6:2 / En6:2 En5:2 B5:2 E6:2', 'E2E3 D4E4G4 / B3 D4E4G4')
bar(66, 'F6:2 F5:2 B5:2 F6:2 / F#5:2 F#6:2 G5:2 G6:2', g_pattern)
# System 5
bar(67, 'A5:2 A4:2 C5:2 E5:2 / A5:2 C6:2 E6:2 A6:2',
    f'A2A3 {a_chord} / A3 {a_chord}')
bar(68, 'A5:8 r:8', 'A2C3E3A3:8 r:8')
bar(69, 'B4:2 C5:2 B4:2 An4:2 / B4:2 Bn4:2 C5:2 C#5:2', bb)
bar(70, 'D5:2 E5:2 En5:2 F5:2 / F#5:2 G5:2 A5:2 An5:2',
    'D3 B3D4A4 / B2 B3D4A4')
bar(71, 'C6:2 B5:2 G5:2 E5:2 / C6:2 B5:2 G5:2 E5:2',
    'E3 E4G4 / B3 E4G4')
bar(72, 'C5:8 B4:8', 'G3 B3E4G4 / E3 B3E4G4')
# System 6
bar(73, 'C6:2 B5:2 A5:2 D5:2 / C6:2 B5:2 A5:2 D5:2', bb)
bar(74, bars[72][0], bars[70][1])
bar(75, 'G6:2 E6:2 B5:2 G5:2 / E6:2 B5:2 G5:2 C6:2', bars[71][1])
bar(76, 'C6:8 B5:8', bars[72][1])
copy_bars(77, 69, 70)

# Printed p. 5, system 1
bar(79, *bars[71])
bar(80, *bars[72])
bar(81, 'C6:2 C5:2 E5:2 C6:2 / D5:2 D6:2 E5:2 E6:2',
    'An1An2 A3E4Gb4 A3E4G4 / r')
bar(82, 'G5:2 G4:2 B4:2 G5:2 / A4:2 A5:2 An4:2 An5:2',
    'B1B2 B3E4G4 B3E4G4 / r')
bar(83, 'B4:2 B5:2 Bn4:2 Bn5:2 / C5:2 C6:2 D5:2 D6:2',
    'B1B2 B3D4A4 B3D4A4 / r')
bar(84, 'E5E6 r G3B3E4 r', 'E4G4 r E2B2E3 r')
# Systems 2, 3, start of 4
copy_bars(85, 53, 68)
# Systems 4-6
copy_bars(101, 5, 19)
bar(116, 'E6:2 B5:2 G6:2 E6:2 / B5:2 G5:2 E6:2 B5:2',
    'E3G3B3E4:8 B2B3:8')
bar(117, 'G5:2 E5:2 B5:2 G5:2 / E5:2 B4:2 G5:2 E5:2',
    'G2G3:8 E2E3:8')
bar(118, 'B4:2 G4:2 E5:2 B4:2 / G4:2 E4:2 B4:2 G4:2',
    'B1B2:8 G1G2:8')
bar(119, 'E4:8 r:8', 'E1E2:8 r:8')
bar(120, 'G4B4E5G5:16', 'E4G4B4E5:16')
bar(121, 'G3B3E4:0 / G3B3E4:16', 'E1E2:16')  # restored bass clef

KEYS = {0: -3, 21: -2, 37: -3, 53: -4, 69: -3, 85: -4, 101: -3}
SYSTEMS = (0, 7, 13, 19, 25, 31, 37, 45, 52, 60, 67, 73, 79, 85, 92, 99, 107, 114)
PAGES = (0, 37, 79)
REPEATS = {0: 4, 5: 20, 21: 36, 53: 68}
DYNAMICS = {0: 'f', 5: 'f', 21: 'p', 37: 'f', 53: 'p', 61: 'f', 65: 'ff',
            69: 'f', 85: 'p', 93: 'f', 97: 'ff', 101: 'f', 116: 'ff', 120: 'fff'}
# Inclusive spans in (measure, 0-based event) coordinates for the top staff.
OCTAVES = [((35, 0), (36, 0)), ((57, 4), (60, 0)), ((67, 0), (68, 0)),
           ((69, 0), (71, 3)), ((73, 0), (73, 3)), ((75, 0), (75, 3)),
           ((77, 0), (79, 3)), ((82, 0), (84, 0)), ((89, 4), (92, 0)),
           ((99, 0), (100, 0)), ((120, 0), (120, 0))]
SLURS = [(m, 0, 3) for m in (12, 44, 108)] + [
    (m, 0, 7) for m in (19, 25, 26, 27, 33, 51, 69, 70, 77, 78, 115)
] + [(28, 0, 1)] + [(m, i, i + 3) for m in (71, 73, 75, 79) for i in (0, 4)
] + [(m, 0, 1) for m in (72, 74, 76, 80)]
FINGERS = {(19, 0): '+', (19, 2): '+', (19, 6): '+', (25, 0): '+',
           (27, 0): '4', (27, 4): '+', (27, 5): '3', (69, 0): '2',
           (69, 5): '+', (70, 0): '+', (70, 3): '+', (70, 7): '+',
           (71, 0): '4', (71, 4): '+', (71, 5): '3', (73, 0): '3',
           (73, 4): '3', (75, 4): '3'}
ACCENTS = (56, 60, 64, 88, 92, 96)
ORNAMENTS = (12, 44, 108)
SUPPLIED = {(65, 5), (66, 5)}

DURATIONS = {0: 'eighth', 1: '32nd', 2: '16th', 4: 'eighth',
             6: 'eighth', 8: 'quarter', 16: 'half'}
ALTER = {'n': 0, 'b': -1, '#': 1}
NAMES = {'n': 'natural', 'b': 'flat', '#': 'sharp'}
SEMITONES = dict(zip('CDEFGAB', (0, 2, 4, 5, 7, 9, 11)))
TIME = {m: {0: 4, 4: 12}.get(m, 16) for m in bars}


@dataclass(frozen=True)
class Tone:
    step: str
    alter: int
    octave: int
    sign: str

    @property
    def midi(self):
        return 12 * (self.octave + 1) + SEMITONES[self.step] + self.alter


@dataclass(frozen=True)
class Event:
    at: int
    length: int
    tones: tuple
    beams: tuple


def check(test, *where):
    if not test:
        raise ValueError(where)


def active(changes, m):
    return changes[max(k for k in changes if k <= m)]


def raised(m, i):
    return any(a <= (m, i) <= b for a, b in OCTAVES)


def parse(m, staff, source):
    events, local = [], {}
    clock = 0
    flats = 'BEAD'[:-active(KEYS, m)]
    for group in source.split('/'):
        beat = []
        for token in group.split():
            name, _, size = token.partition(':')
            d = int(size or '4')
            tones = []
            i = len(events) + len(beat)
            if name != 'r':
                parts = re.findall(r'([A-G])([#nb]?)([1-7])', name)
                check(parts and ''.join(map(''.join, parts)) == name, m, token)
                for step, sign, octv in parts:
                    octv = int(octv)
                    if sign:
                        local[step, octv] = ALTER[sign]
                    alteration = local.get((step, octv), -int(step in flats))
                    pitch = Tone(step, alteration, octv + int(staff == 1 and raised(m, i)), sign)
                    check(21 <= pitch.midi <= 108, m, token, pitch)
                    check(not tones or pitch.midi > tones[-1].midi, m, token)
                    tones.append(pitch)
            check(d in DURATIONS and (d or (m, staff, i) == (121, 1, 0)), m, token)
            beat.append((clock, d, tuple(tones)))
            clock += d
        levels = [0] + [({1: 3, 2: 2, 4: 1, 6: 1}.get(d, 0) if notes else 0)
                        for _, d, notes in beat] + [0]
        for j, item in enumerate(beat, 1):
            beams = []
            for level in range(1, levels[j] + 1):
                left, right = levels[j-1] >= level, levels[j+1] >= level
                if left or right:
                    beams.append('continue' if left and right else 'end' if left else 'begin')
                elif level > 1 and beams:
                    beams.append('backward hook' if levels[j-1] else 'forward hook')
            events.append(Event(*item, tuple(beams)))
    check(clock == TIME[m], 'beat sum', m, staff, clock)
    return events


SCORE = {(m, s): parse(m, s, bars[m][s-1]) for m in bars for s in (1, 2)}
WRITTEN = list(range(122))
PLAYED = []
for m in WRITTEN:
    PLAYED.append(m)
    for a, b in REPEATS.items():
        if b == m:
            PLAYED.extend(range(a, b + 1))


def put(parent, tag, value=None, **attrs):
    child = ET.SubElement(parent, tag, {k.replace('_', '-'): str(v) for k, v in attrs.items()})
    if value is not None:
        child.text = str(value)
    return child


def direction(measure, placement, staff, kind, words=None, **attrs):
    dr = put(measure, 'direction', placement=placement)
    value = put(put(dr, 'direction-type'), kind, words, **attrs)
    put(dr, 'staff', staff)
    return value


def signature(measure, m):
    if m not in KEYS and m not in (5, 120, 121):
        return
    attr = put(measure, 'attributes')
    if m == 0:
        put(attr, 'divisions', 8)
    if m in KEYS:
        key = put(attr, 'key')
        put(key, 'fifths', KEYS[m])
        put(key, 'mode', 'major')
    if m in (0, 5):
        tm = put(attr, 'time')
        put(tm, 'beats', 2)
        put(tm, 'beat-type', 4)
    if not m:
        put(attr, 'staves', 2)
    for s in ([1, 2] if m == 0 else [2] if m >= 120 else []):
        treble = s == 1 or m == 120
        clef = put(attr, 'clef', number=s)
        put(clef, 'sign', 'G' if treble else 'F')
        put(clef, 'line', 2 if treble else 4)


def directions(measure, m):
    if m == 0:
        direction(measure, 'above', 1, 'words', 'Introduction.', font_weight='bold')
    if m == 5:
        direction(measure, 'above', 1, 'words', 'GALOP.  Con spirito.', font_weight='bold')
    if m in DYNAMICS:
        put(direction(measure, 'below', 1, 'dynamics'), DYNAMICS[m])
    if m == 69:
        direction(measure, 'below', 1, 'words', 'bril.', font_style='italic', relative_x=20)


def notation(note, m, s, i):
    marks = ET.Element('notations')
    if (m, s, i) in ((4, 1, 0), (121, 1, 1), (121, 2, 0)):
        put(marks, 'fermata', type='upright')
    if s == 1:
        for bar_no, start, stop in SLURS:
            if m == bar_no and i in (start, stop):
                put(marks, 'slur', type='start' if i == start else 'stop', number=1,
                    placement='below' if m == 28 else 'above')
        if m in ORNAMENTS and i == 0:
            put(put(marks, 'ornaments'), 'inverted-mordent')
        if (m, i) in FINGERS:
            put(put(marks, 'technical'), 'fingering', FINGERS[m, i], placement='above')
        if m in ACCENTS and i == 0:
            put(put(marks, 'articulations'), 'strong-accent', type='up')
    if len(marks):
        note.append(marks)


def write_event(measure, m, s, i, event):
    if s == 1 and any((m, i) == a for a, b in OCTAVES):
        direction(measure, 'above', 1, 'octave-shift', type='down', size=8)
    for j, tone in enumerate(event.tones or (None,)):
        note = put(measure, 'note')
        if not event.length:
            put(note, 'grace', slash='yes')
        if j:
            put(note, 'chord')
        whole_rest = tone is None and event.length == 16
        if tone is None:
            put(note, 'rest', **({'measure': 'yes'} if whole_rest else {}))
        else:
            p = put(note, 'pitch')
            put(p, 'step', tone.step)
            if tone.alter:
                put(p, 'alter', tone.alter)
            put(p, 'octave', tone.octave)
        if event.length:
            put(note, 'duration', event.length)
        if (m, s, i, j) == (121, 2, 0, 0):
            put(note, 'footnote', 'Bass clef restored editorially. The print leaves the treble clef in force.')
        put(note, 'voice', s)
        if not whole_rest:
            put(note, 'type', DURATIONS[event.length])
        if event.length == 6:
            put(note, 'dot')
        if tone and tone.sign:
            extra = {'editorial': 'yes', 'bracket': 'yes'} if (m, i) in SUPPLIED and s == 1 else {}
            put(note, 'accidental', NAMES[tone.sign], **extra)
        put(note, 'staff', s)
        if not j:
            for level, value in enumerate(event.beams, 1):
                put(note, 'beam', value, number=level)
            notation(note, m, s, i)
    if s == 1 and any((m, i) == b for a, b in OCTAVES):
        direction(measure, 'above', 1, 'octave-shift', type='stop', size=8)


def musicxml():
    doc = ET.Element('score-partwise', version='4.0')
    put(put(doc, 'work'), 'work-title', TITLE)
    ident = put(doc, 'identification')
    put(ident, 'creator', COMPOSER, type='composer')
    put(put(ident, 'encoding'), 'software', 'Winchester manual edition / run.py')
    put(ident, 'source', 'Boston, Oliver Ditson & Co., 1875. Plate 28718, pp. 3–5.')
    defaults = put(doc, 'defaults')
    scale = put(defaults, 'scaling')
    put(scale, 'millimeters', 7)
    put(scale, 'tenths', 40)
    layout = put(defaults, 'page-layout')
    put(layout, 'page-height', 1760)
    put(layout, 'page-width', 1360)
    margins = put(layout, 'page-margins', type='both')
    for side in ('left', 'right', 'top', 'bottom'):
        put(margins, side + '-margin', 65)
    for role, words, x, y, size in [
            ('dedication', 'To the Ladies of Winchester, Va.', 680, 1695, 11),
            ('title', TITLE, 680, 1660, 20), ('composer', COMPOSER, 1295, 1610, 12)]:
        credit = put(doc, 'credit', page=1)
        put(credit, 'credit-type', role)
        put(credit, 'credit-words', words, default_x=x, default_y=y, valign='top',
            justify='right' if role == 'composer' else 'center', font_size=size,
            font_style='italic' if role == 'dedication' else 'normal')
    part = put(put(doc, 'part-list'), 'score-part', id='P1')
    put(part, 'part-name', 'Piano')
    put(put(part, 'score-instrument', id='P1-I1'), 'instrument-name', 'Piano')
    inst = put(part, 'midi-instrument', id='P1-I1')
    put(inst, 'midi-channel', 1)
    put(inst, 'midi-program', 1)
    p = put(doc, 'part', id='P1')
    for m in WRITTEN:
        measure = put(p, 'measure', number=m, **({'implicit': 'yes'} if m in (0, 4) else {}))
        if not m:
            put(put(put(measure, 'print'), 'system-layout'), 'top-system-distance', 155)
        elif m in SYSTEMS:
            put(measure, 'print', **({'new_page': 'yes'} if m in PAGES else {'new_system': 'yes'}))
        if m and m in REPEATS:
            left = put(measure, 'barline', location='left')
            put(left, 'bar-style', 'heavy-light')
            put(left, 'repeat', direction='forward')
        signature(measure, m)
        directions(measure, m)
        for s in (1, 2):
            if s == 2:
                put(put(measure, 'backup'), 'duration', TIME[m])
                if m == 0:
                    direction(measure, 'above', 2, 'words', 'Bugle.', font_weight='bold')
            for i, event in enumerate(SCORE[m, s]):
                write_event(measure, m, s, i, event)
        if m in REPEATS.values() or m in (84, 100, 121):
            end = put(measure, 'barline', location='right')
            put(end, 'bar-style', 'light-light' if m in (84, 100) else 'light-heavy')
            if m in REPEATS.values():
                put(end, 'repeat', direction='backward', times=2)
    ET.indent(doc, space='  ')
    return (b'<?xml version="1.0" encoding="UTF-8"?>\n'
            b'<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 4.0 Partwise//EN" '
            b'"http://www.musicxml.org/dtds/partwise.dtd">\n' + ET.tostring(doc, encoding='utf-8') + b'\n')


def verify_xml(data):
    """Re-read the actual serialized notes, including backups and chord tags."""
    measures = ET.fromstring(data).findall('part/measure')
    check([int(x.get('number')) for x in measures] == WRITTEN, 'measure sequence')
    check(TIME[0] + TIME[4] == 16, 'pickup')
    for m, measure in enumerate(measures):
        if m in KEYS:
            check(int(measure.findtext('attributes/key/fifths')) == KEYS[m], m, 'key')
        clock, totals, events = 0, {1: 0, 2: 0}, {1: [], 2: []}
        for el in measure:
            if el.tag == 'backup':
                check(clock == int(el.findtext('duration')) == TIME[m], m, 'backup')
                clock = 0
            if el.tag != 'note':
                continue
            s = int(el.findtext('staff'))
            check(s == int(el.findtext('voice')), m, s, 'voice')
            d = int(el.findtext('duration', '0'))
            check((d == 0) == (el.find('grace') is not None), m, 'grace')
            if el.find('rest') is None or el.find('rest').get('measure') != 'yes':
                check(el.findtext('type') == DURATIONS[d] and (el.find('dot') is not None) == (d == 6),
                      m, s, 'type')
            if el.find('chord') is None:
                check(clock == totals[s], m, s, 'onset')
                events[s].append((clock, d, []))
                totals[s] += d
                clock += d
            else:
                check(events[s][-1][1] == d and events[s][-1][2], m, s, 'chord')
            pitch = el.find('pitch')
            if pitch is not None:
                events[s][-1][2].append((pitch.findtext('step'), int(pitch.findtext('alter', '0')),
                                          int(pitch.findtext('octave'))))
            else:
                check(el.find('rest') is not None, m, s, 'missing rest')
        for s in (1, 2):
            check(totals[s] == clock == TIME[m], m, s, 'XML beat sum', totals)
            expected = [(e.at, e.length, [(t.step, t.alter, t.octave) for t in e.tones])
                        for e in SCORE[m, s]]
            check(events[s] == expected, m, s, 'XML differs from input')
    path, start = [], 0
    for m, measure in enumerate(measures):
        if measure.find("barline/repeat[@direction='forward']") is not None:
            start = m
        path.append(m)
        if measure.find("barline/repeat[@direction='backward']") is not None:
            path.extend(range(start, m + 1))
    check(path == PLAYED, 'XML repeat expansion')


# Standard MIDI File format 1. All timing is integral, including the ornament.
PPQ = 480
UNIT = PPQ // 8


def vlq(n):
    check(0 <= n < 2**28, 'MIDI delta', n)
    b = [n & 127]
    while n >= 128:
        n >>= 7
        b.insert(0, (n & 127) | 128)
    return bytes(b)


def meta(kind, data):
    return bytes([255, kind]) + vlq(len(data)) + data


def track(events, stop):
    out, prev, held = bytearray(), 0, set()
    for at, priority, msg in sorted(events):
        out += vlq(at - prev) + msg
        prev = at
        if msg[0] >> 4 == 9:
            check(msg[1] not in held, 'overlap', at, msg)
            held.add(msg[1])
        if msg[0] >> 4 == 8:
            check(msg[1] in held, 'missing attack', at, msg)
            held.remove(msg[1])
    check(not held, 'unreleased notes')
    out += vlq(stop - prev) + meta(47, b'')
    return b'MTrk' + struct.pack('>I', len(out)) + out


def tempo(us):
    return meta(81, int(us).to_bytes(3, 'big'))


def midi(order, label):
    control = [(0, 0, meta(3, (TITLE + ' - ' + label).encode('ascii'))),
               (0, 1, meta(88, bytes([2, 2, 24, 8])))]
    hands = [[(0, 0, meta(3, label)), (0, 1, bytes([192 + chan, 0]))]
             for chan, label in enumerate((b'Piano upper', b'Piano lower'))]
    pos, count, key, speed = 0, 0, None, None
    for m in order:
        if key != active(KEYS, m):
            key = active(KEYS, m)
            control.append((pos, 2, meta(89, struct.pack('bb', key, 0))))
        us = 600000 if m < 5 else 428571
        if us != speed:
            control.append((pos, 3, tempo(us)))
            speed = us
        if m == 4:
            control.append((pos, 4, tempo(1050000)))
            control.append((pos + PPQ, 3, tempo(us)))
        if m == 121:
            control.append((pos, 4, tempo(2 * us)))
        if m in (0, 5, 21, 37, 53, 69, 85, 101, 116):
            control.append((pos, 5, meta(6, (f'm. {m} ' + {0: 'Introduction', 5: 'GALOP. Con spirito.'}.get(m, '')).strip().encode())))
        base = {'p': 57, 'f': 88, 'ff': 101, 'fff': 113}[active(DYNAMICS, m)]
        for s in (1, 2):
            channel = s - 1
            for i, e in enumerate(SCORE[m, s]):
                if not e.tones:
                    continue
                time = pos + e.at * UNIT
                dur = UNIT * e.length
                vel = base + (4 if e.at == 0 else 1 if e.at == 8 else -2)
                if s == 2:
                    vel -= 10 if e.at % 8 == 0 else 17
                if s == 1 and m in ACCENTS and i == 0:
                    vel += 9
                legato = s == 1 and any(m == n and a <= i < b for n, a, b in SLURS)
                gate = 98 if legato else 90 if s == 1 else 76 if e.at % 8 == 0 else 63
                length = dur * gate // 100
                if m in (4, 120, 121):
                    length = dur - 2
                if m == 120 and s == 1:
                    length -= 60
                if not dur:
                    time, length, vel = time - 60, 52, vel - 20
                for j, tone in enumerate(e.tones):
                    attacks = [(time, length, tone.midi, vel - (4 if j < len(e.tones)-1 else 0))]
                    if m in ORNAMENTS and s == 1 and i == 0:
                        attacks = [(time, 54, tone.midi, vel), (time+60, 54, tone.midi+2, vel-6),
                                   (time+120, 116, tone.midi, vel-3)]
                    for tick, span, pitch, velocity in attacks:
                        check(0 < velocity < 128 and span > 0, m, s, 'MIDI note')
                        hands[channel].append((tick, 3, bytes([144+channel, pitch, velocity])))
                        hands[channel].append((tick+span, 2, bytes([128+channel, pitch, 0])))
                        count += 1
        pos += TIME[m] * UNIT
    check(pos == (242 if order == WRITTEN else 346) * PPQ, 'MIDI duration', pos)
    header = b'MThd' + struct.pack('>IHHH', 6, 1, 3, PPQ)
    return header + b''.join(track(t, pos) for t in (control, *hands)), count


def main():
    check(list(bars) == WRITTEN, 'bar list')
    xml = musicxml()
    verify_xml(xml)
    print('Verified both voices in 122 measures, including the complementary pickup and m. 4.')
    files = {'transcription.musicxml': xml}
    for name, order, label in [('transcription.mid', PLAYED, 'performed'),
                               ('transcription-written.mid', WRITTEN, 'written')]:
        files[name], notes = midi(order, label)
        print(f'{name}  {len(order)} bar entries, {sum(TIME[m] for m in order)//8} quarters, {notes} attacks')
    for name, data in files.items():
        (OUT / name).write_bytes(data)


if __name__ == '__main__':
    main()

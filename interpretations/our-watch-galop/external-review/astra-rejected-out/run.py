#!/usr/bin/env python3
"""Our Watch, Whittemore, Swan & Stephens (1871). Hand entry from scans 002–005."""
from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from hashlib import sha256
import json
from pathlib import Path
import re
import struct
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
TITLE = '“Our Watch” Galop'
COMPOSER = 'Roe Stephens'
SYSTEMS = {2: (4, 5, 6, 5), 3: (5, 6, 5, 6, 5),
           4: (5, 6, 5, 5, 6), 5: (7, 7, 6, 5, 5)}
KEYS = {1: 0, 37: -4, 73: 0}
REPRISE = 89
BPM = 132
DIV = 12  # quarter note
PPQ = 480
LENGTH = {'q': 12, 'd': 9, 'e': 6, 's': 3, 't': 2, 'g': 0, 'w': 24}
TYPES = {'q': 'quarter', 'd': 'eighth', 'e': 'eighth', 's': '16th',
         't': '16th', 'g': 'eighth'}
# Each item is an attack. Juxtaposed pitches share a stem. Durations default
# to eighths. Spaces join beamable notes, / breaks a beam. All flats explicit.
bars: list[tuple[str, str]] = []


def bar(upper, lower):
    bars.append((upper, lower))


def figure(single, chord):
    return f'{single} {chord} {chord} {chord}'


# 002, system 1. The R.H. label is on the lower staff.
for chord in ('B3D4G4', 'C4E4G4', 'D4F4G4'):
    bar(chord + ' r rq', 'r Ab3s G3s / G2 / r')
bar('rw', '>G3 r rq')

# 002, systems 2–3 and the corresponding written return on 003, systems 1–2.
def first_ten():
    for _ in range(2):
        bar('E4G4E5 r D#4F#4D#5 r', 'C3 E3G3 / C3 F#3A3')
        bar('E4G4E5d C5s / E4G4 r', figure('C3', 'E3G3C4'))
    bar('r F4 G4 A4', figure('D3', 'F3G3B3'))
    bar('D5q C5 r', figure('G2', 'F3G3B3'))
    bar('B4 B4t C5t B4t / A4 G4', figure('G2', 'F3G3B3'))
    bar('A4q G4 r', figure('C3', 'E3G3C4'))
    bar('E4G4E5 r D#4F#4D#5 r', 'C3 E3G3 / C3 F#3A3')
    bar('E4G4E5d C5s / E4G4 r', figure('C3', 'E3G3C4'))


first_ten()
bar('B4D5B5 r A#4C#5A#5 r', 'D3 G3B3 / D3 G3Bb3')
# 002, system 4
bar('B4D5B5d G5s / B4D5 r', 'D3 G3Bn3 G3B3 G3B3')
bar('r B4D5 C5E5 B4D5', figure('D3', 'G3B3'))
bar('A4C5 D4 C#4E4 C4F#4', figure('D3', 'F#3A3'))
bar('B3G4 G4s G4s / G4 G4', 'G2G3q rq')
bar('G4 G4 G4 G4', 'rw')

# 003, systems 1–3
first_ten()
bar('A4D5A5 r G#4D5G#5 r', 'F3 A3D4 / F3 B3D4')
bar('A4D5A5d F5s / A4D5 r', figure('F3', 'A3D4'))
bar('r F#4s G4s / E5 G4', figure('G3', 'C4E4'))
bar('r Fn4s G4s / D5 F4', figure('G3', 'B3D4'))
bar('r B4 A4 B4', figure('G3', 'B3D4'))
bar('C5 C5s C5s / C5 C5', 'C4E4 r rq')

# 003, systems 4–5, and 004, systems 1–4. The second 16 bars are
# entirely written out in the engraving, including the inner small heads.
tonic = 'Ab2 Eb3 Ab3C4 Eb3'
dominant = 'Eb2 Eb3 G3Bb3 Eb3'
for _ in range(2):
    for phrase in range(3):
        bar('C5q C5d C5s', tonic)
        bar('Db5q G4q', dominant)
        if phrase == 1:
            bar('r >G4~Db5G5 >F4~Db5F5 >G4~Db5G5', dominant)
            bar('>F4~Db5F5q >Eb4~C5Eb5q', tonic)
        else:
            bar('>G4Db5F5 r >G4Db5F5 r', dominant)
            bar('>G4Db5F5q >Ab4C5Eb5q', tonic)
    bar('r ~C5Eb5 ~Bb4Db5 ~Ab4C5', tonic)
    bar('~G4Bb4 F4 Ab4F5q', 'Db2 Db3F3Ab3 D3F3B3q')
    bar('Eb5 Ab4 / G4 F4s G4s', 'Eb3 Ab3C4 / Eb3 G3Bb3Db4')
    bar('Ab4 r Ab4 r', 'Ab2 Eb3 Ab3C4 r')

# 004, system 5. The four naturals after the double bar belong to m.73.
bar('C4Eb4Gb4d C4Eb4Gb4s / C4Eb4G4d C4Eb4G4s', 'Ab3d Ab3s / G3d G3s')
bar('C4Eb4Ab4d C4Eb4Ab4s / C4Eb4A4d C4Eb4A4s', 'Gb3d Gb3s / F3d F3s')
bar('>C4E4A4 E4s E4s / E4 E4', '>E3q rq')
bar('>D4E4G#4 E4s E4s / E4 E4', '>E2E3q rq')
am = figure('A2', 'E3A3C4')
bar('E4q A4d B4s', am)
bar('C5q B4 A4', am)

# 005, systems 1–2
e7 = figure('E3', 'G#3B3D4')
bar('!G#4 r !G#4 r', e7)
bar('E5g >E4q rq', e7)
bar('B4q B4d C5s', e7)
bar('D5q C5 B4', e7)
bar('!A4 r !A4 r', am)
bar('E5g >E4q rq', am)
bar('A4q A4d B4s', am)
bar('C5q B4 A4', am)
bar('!G#4 r !G#4 r', e7)
bar('E5g >E4q rq', e7)
bar('E5 E4 / E5 E4', '>E3G#3B3q >E3A3C4q')
bar('E5 E4 / E5 E4', '>E3B3D4q >E3A3C4q')
bar('E5 E4s E4s / E4 E4', '>E3G#3B3q rq')
bar('E4 E4 E4 E4', 'rw')

# 005, system 3. Repeat signs enclose the last 16 measures only.
c = figure('C3', 'G3C4E4')
dm = figure('F2', 'F3A3D4')
bar('E5q D5q', c)
bar('E5g D5 C5 / E4 F4s G4s', 'C3 G3C4E4 G3C4 G3C4')
bar('B4 A4 / A4d G#4s', dm)
bar('A4q rq', dm)
bar('B4q F5q', figure('G2', 'G3B3D4'))
bar('F5 A4 / B4d A4s', figure('G2', 'G3D4F4'))
# 005, system 4
bar('A4 G4 / G4d F#4s', c)
bar('G4q rq', c)
bar('E5q D5q', figure('Bb2', 'Bb3C4E4'))
bar('E5g D5 C#5 / B4 C#5', figure('A2', 'G3A3C#4'))
bar('>D5d A4s / >E5d A4s', 'F3 A3D4 / E3 G3A3C#4')
# 005, system 5
bar('F5q r F5', figure('D3', 'F3A3D4'))
bar('E5 D5 C5 A4', dm)
bar('A4 G4 / >F5d E5s', 'G2 G3C4E4 >G3C4E4q')
bar('D5d C#5s / D5d E5s', figure('G2', 'G3B3F4'))
bar('C5 r C6 r', 'C3 r G3C4E4 r')


@dataclass(frozen=True)
class Pitch:
    step: str
    alter: int
    octave: int
    small: bool
    caution: bool

    @property
    def midi(self):
        return (self.octave + 1) * 12 + 'C D EF G A B'.index(self.step) + self.alter


@dataclass(frozen=True)
class Event:
    pitches: tuple[Pitch, ...]
    kind: str
    mark: str
    group: int
    onset: int

    @property
    def duration(self):
        return LENGTH[self.kind]


def check(condition, detail):
    if not condition:
        raise ValueError(detail)


def read_staff(line):
    events, group, onset = [], 0, 0
    for token in line.split():
        if token == '/':
            group += 1
            continue
        match = re.fullmatch(r'([>!]?)(r|(?:~?[A-G][bn#]?[2-6])+)([qdestgw]?)', token)
        check(match, token)
        mark, heads, length = match.groups()
        notes = tuple(Pitch(name, {'': 0, 'b': -1, '#': 1, 'n': 0}[acc],
                            int(octave), bool(small), acc == 'n')
                      for small, name, acc, octave in
                      re.findall(r'(~?)([A-G])([bn#]?)([2-6])', heads))
        check(all(a.midi < b.midi for a, b in zip(notes, notes[1:])), token)
        event = Event(notes, length or 'e', mark, group, onset)
        events.append(event)
        onset += event.duration
    check(onset == 2 * DIV, f'{line} has {onset} divisions')
    return events


SCORE = {i: (read_staff(r), read_staff(l)) for i, (r, l) in enumerate(bars, 1)}
DYNAMICS = {n: 'mf' for n in (37, 41, 45, 51, 53, 57, 61, 67, 89)}
DYNAMICS.update({n: 'f' for n in (39, 43, 47, 55, 59, 63)})
# (bar, offset in divisions) -> wedge, relative change at end (for MIDI).
SWELLS = [
    ((17, 6), (18, 18), 14), ((19, 0), (20, 18), -22),
    ((69, 0), (71, 0), 18), ((72, 0), (73, 0), -16),
    ((85, 0), (86, 0), 18), ((86, 0), (87, 0), -18),
    ((97, 0), (100, 0), 18), ((101, 0), (101, 18), -16),
]
WORDS = {1: 'INTRODUCTION.', 5: 'GALOP.', 37: 'Legato.',
         89: '“PAR EXCELLENCE” very apropos to “OUR WATCH”'}
STARTS = {}
n = 1
for page, sizes in SYSTEMS.items():
    for system, size in enumerate(sizes, 1):
        STARTS[n] = page, system
        n += size
check(n == len(SCORE) + 1 == 105, 'unexpected bar count')


def sub(parent, tag, text=None, **attrs):
    el = ET.SubElement(parent, tag, attrs)
    if text is not None:
        el.text = str(text)
    return el


def directions(m, number):
    def direction(tag, content=None, offset=0, placement='below', staff=1, **attrs):
        d = sub(m, 'direction', placement=placement)
        el = sub(sub(d, 'direction-type'), tag, content, **attrs)
        if offset:
            sub(d, 'offset', offset)
        sub(d, 'staff', staff)
        return el

    if number in WORDS:
        direction('words', WORDS[number], placement='above',
                  **{'font-weight': 'bold', 'font-style': 'italic' if number == 37 else 'normal'})
    if number in (1, 5):
        direction('words', 'Ben Marcato.' if number == 1 else 'Con Spirito.',
                  **{'font-style': 'italic'})
    if number == 4:
        direction('words', 'R.H.', placement='above', staff=2)
    if number in DYNAMICS:
        sub(direction('dynamics'), DYNAMICS[number])
    if number in (50, 66):
        sub(direction('dynamics', offset=12), 'sfz')
    for start, end, delta in SWELLS:
        if start[0] == 97:
            if number == 97:
                direction('words', 'cresc.', **{'font-style': 'italic'})
                direction('dashes', type='start', number='1')
            elif number == 100:
                direction('dashes', type='stop', number='1')
            continue
        if start[0] == number:
            direction('wedge', offset=start[1], type='crescendo' if delta > 0 else 'diminuendo')
        if end[0] == number:
            # End a wedge at the previous barline before a new system.
            direction('wedge', offset=end[1], type='stop')


def beams(line, index):
    event = line[index]

    def count(i):
        if 0 <= i < len(line):
            other = line[i]
            if other.group == event.group and other.pitches:
                return {'e': 1, 'd': 1, 's': 2, 't': 2}.get(other.kind, 0)
        return 0

    left, right = count(index - 1), count(index + 1)
    if left or right:
        for level in range(1, count(index) + 1):
            if left >= level:
                value = 'continue' if right >= level else 'end'
            elif right >= level:
                value = 'begin'
            else:
                value = 'backward hook' if left else 'forward hook'
            yield str(level), value


def write_staff(m, staff, line, fifths):
    state = {}
    for index, event in enumerate(line):
        kind = event.kind
        for j, pitch in enumerate(event.pitches or (None,)):
            note = sub(m, 'note')
            if kind == 'g':
                sub(note, 'grace', slash='yes')
            if j:
                sub(note, 'chord')
            if pitch:
                p = sub(note, 'pitch')
                sub(p, 'step', pitch.step)
                if pitch.alter:
                    sub(p, 'alter', pitch.alter)
                sub(p, 'octave', pitch.octave)
            else:
                sub(note, 'rest', **({'measure': 'yes'} if kind == 'w' else {}))
            if kind != 'g':
                sub(note, 'duration', event.duration)
            sub(note, 'voice', staff)
            if kind != 'w':
                sub(note, 'type', TYPES[kind], **({'size': 'cue'} if pitch and pitch.small else {}))
            if kind == 'd':
                sub(note, 'dot')
            if pitch:
                key = pitch.step, pitch.octave
                default = -1 if fifths == -4 and pitch.step in 'BEAD' else 0
                if state.get(key, default) != pitch.alter or pitch.caution:
                    sub(note, 'accidental', {-1: 'flat', 0: 'natural', 1: 'sharp'}[pitch.alter])
                state[key] = pitch.alter
            if kind == 't':
                tm = sub(note, 'time-modification')
                sub(tm, 'actual-notes', 3)
                sub(tm, 'normal-notes', 2)
                sub(tm, 'normal-type', '16th')
            sub(note, 'staff', staff)
            if j == 0:
                for level, beam in beams(line, index):
                    sub(note, 'beam', beam, number=level)
                if event.mark:
                    sub(sub(sub(note, 'notations'), 'articulations'),
                        'accent' if event.mark == '>' else 'staccatissimo')
                if kind == 't':
                    if line[index - 1].kind != 't':
                        sub(sub(note, 'notations'), 'tuplet', type='start', bracket='no')
                    elif line[index + 1].kind != 't':
                        sub(sub(note, 'notations'), 'tuplet', type='stop')


def musicxml():
    root = ET.Element('score-partwise', version='4.0')
    sub(sub(root, 'work'), 'work-title', TITLE)
    sub(root, 'movement-title', TITLE)
    ids = sub(root, 'identification')
    sub(ids, 'creator', COMPOSER, type='composer')
    sub(ids, 'source', 'Whittemore, Swan & Stephens, Detroit, 1871. LOC 2023814941, scans 002–005.')
    player = sub(sub(root, 'part-list'), 'score-part', id='P1')
    sub(player, 'part-name', 'Piano')
    sub(sub(player, 'score-instrument', id='P1-I1'), 'instrument-name', 'Piano')
    inst = sub(player, 'midi-instrument', id='P1-I1')
    sub(inst, 'midi-channel', 1)
    sub(inst, 'midi-program', 1)
    part = sub(root, 'part', id='P1')
    for number, (upper, lower) in SCORE.items():
        m = sub(part, 'measure', number=str(number))
        if number in STARTS and number > 1:
            new = 'new-page' if STARTS[number][1] == 1 else 'new-system'
            sub(m, 'print', **{new: 'yes'})
        if number == REPRISE:
            b = sub(m, 'barline', location='left')
            sub(b, 'bar-style', 'heavy-light')
            sub(b, 'repeat', direction='forward')
        if number in KEYS or number == 5:
            attrs = sub(m, 'attributes')
            if number == 1:
                sub(attrs, 'divisions', DIV)
            if number in KEYS:
                fifths = KEYS[number]
                key = sub(attrs, 'key')
                if number == 73:
                    sub(key, 'cancel', -4)
                sub(key, 'fifths', fifths)
                sub(key, 'mode', 'major')
            if number in (1, 5):
                meter = sub(attrs, 'time')
                sub(meter, 'beats', 2)
                sub(meter, 'beat-type', 4)
            if number == 1:
                sub(attrs, 'staves', 2)
                sub(attrs, 'part-symbol', 'brace')
                for staff, sign, line in [('1', 'G', 2), ('2', 'F', 4)]:
                    clef = sub(attrs, 'clef', number=staff)
                    sub(clef, 'sign', sign)
                    sub(clef, 'line', line)
        directions(m, number)
        write_staff(m, 1, upper, fifths)
        sub(sub(m, 'backup'), 'duration', 2 * DIV)
        write_staff(m, 2, lower, fifths)
        if number in (20, 36, 68, 72, 88, 104):
            end = sub(m, 'barline', location='right')
            sub(end, 'bar-style', 'light-heavy' if number in (20, 88, 104) else 'light-light')
            if number == 104:
                sub(end, 'repeat', direction='backward', times='2')
    ET.indent(root, '  ')
    return (b'<?xml version="1.0" encoding="UTF-8"?>\n'
            b'<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 4.0 Partwise//EN" '
            b'"http://www.musicxml.org/dtds/partwise.dtd">\n'
            + ET.tostring(root, encoding='utf-8') + b'\n')


# Standard MIDI file, format 1. Ticks are exact even for sixteenth triplets.
ORDER = list(SCORE) + list(range(REPRISE, 105))
BAR = 2 * PPQ
UNIT = PPQ // DIV
GRACE = PPQ // 8


def velocity(n, at, staff):
    last = max(k for k in [1, 5, *DYNAMICS] if k <= n)
    base = 89 if DYNAMICS.get(last) == 'f' else 73
    pos = n * 24 + at
    for (a, x), (b, y), amount in SWELLS:
        start, stop = a * 24 + x, b * 24 + y
        if last <= a and pos >= start:
            base += amount * (min(pos, stop) - start) // (stop - start)
    if n in (50, 66) and at == 12:
        base += 17
    return base - 8 * staff


def vlq(n):
    check(n >= 0, 'negative MIDI delta')
    buf = [n & 127]
    while n > 127:
        n >>= 7
        buf.append(128 | (n & 127))
    return bytes(reversed(buf))


def meta(kind, payload):
    return bytes([255, kind]) + vlq(len(payload)) + payload


def track(events):
    now = 0
    data = bytearray()
    for tick, message in sorted(events):
        data.extend(vlq(tick - now) + message)
        now = tick
    data.extend(vlq(len(ORDER) * BAR - now) + meta(47, b''))
    return b'MTrk' + struct.pack('>I', len(data)) + data


def midi():
    conductor = [(0, meta(3, b'Our Watch Galop - Roe Stephens (1871)')),
                 (0, meta(88, bytes([2, 2, 24, 8]))),
                 (0, meta(81, (60000000 // BPM).to_bytes(3, 'big')))]
    tracks = [[(0, meta(3, b'Piano - ' + name)), (0, bytes([192 + i, 0]))]
              for i, name in enumerate((b'upper', b'lower'))]
    for index, n in enumerate(ORDER):
        start = index * BAR
        if n in KEYS:
            conductor.append((start, meta(89, struct.pack('bb', KEYS[n], 0))))
        if n in WORDS:
            label = {1: 'Introduction', 5: 'Galop', 37: 'Legato', 89: 'Par Excellence'}[n]
            conductor.append((start, meta(6, label.encode('ascii'))))
        for ch, line in enumerate(SCORE[n]):
            delay = 0
            for event in line:
                tick = start + UNIT * event.onset
                vel = velocity(n, event.onset, ch) + (12 if event.mark == '>' else 0)
                if event.kind == 'g':
                    off, delay = tick + GRACE, GRACE
                    vel -= 12
                else:
                    off = tick + UNIT * event.duration
                    tick += delay
                    delay = 0
                    if event.mark == '!':
                        off = tick + (off - tick) // 2
                for p in event.pitches:
                    tracks[ch].append((tick, bytes([144 + ch, p.midi, vel])))
                    tracks[ch].append((off, bytes([128 + ch, p.midi, 0])))
    return (struct.pack('>4sIHHH', b'MThd', 6, 1, 3, PPQ)
            + track(conductor) + track(tracks[0]) + track(tracks[1]))


def verify_xml(data):
    """Read the actual XML with a cursor, accounting for chords and backup."""
    root = ET.fromstring(data)
    measures = root.findall('part/measure')
    check(len(measures) == 104, 'measure count')
    keys, repeats, actual = {}, {}, {}
    for n, m in enumerate(measures, 1):
        check(int(m.get('number')) == n, n)
        if m.find('attributes/key') is not None:
            keys[n] = int(m.findtext('attributes/key/fifths'))
        for rep in m.findall('barline/repeat'):
            repeats[n] = rep.get('direction')
        cursor, anchor = 0, None
        ends = {1: 0, 2: 0}
        found = Counter()
        for item in m:
            if item.tag == 'backup':
                cursor -= int(item.findtext('duration'))
                check(cursor == 0, (n, 'backup'))
                anchor = None
            elif item.tag == 'note':
                staff = int(item.findtext('staff'))
                grace = item.find('grace') is not None
                dur = 0 if grace else int(item.findtext('duration'))
                if item.find('chord') is None:
                    check(cursor == ends[staff], (n, staff, cursor))
                    anchor = staff, cursor, dur
                    cursor += dur
                    ends[staff] = cursor
                check(anchor and (anchor[0], anchor[2]) == (staff, dur), (n, anchor))
                pitch = item.find('pitch')
                if pitch is None:
                    check(item.find('rest') is not None, n)
                    value = None
                else:
                    value = (pitch.findtext('step'), int(pitch.findtext('alter', '0')),
                             int(pitch.findtext('octave')))
                found[staff, anchor[1], dur, value] += 1
            else:
                check(item.tag != 'forward', n)
        check(ends == {1: 24, 2: 24}, (n, ends))
        expected = Counter((s, ev.onset, ev.duration,
                            (p.step, p.alter, p.octave) if p else None)
                           for s, line in enumerate(SCORE[n], 1)
                           for ev in line for p in ev.pitches or (None,))
        check(expected == found, (n, 'XML events'))
        actual[n] = found
    check(keys == KEYS and repeats == {89: 'forward', 104: 'backward'}, 'form or key')
    return actual


def verify_midi(data, xml_events):
    """Decode our explicit-status tracks and compare attacks with expanded XML."""
    check(struct.unpack('>4sIHHH', data[:14]) == (b'MThd', 6, 1, 3, 480), 'MIDI header')
    pos = 14
    found, expected = Counter(), Counter()
    for index, n in enumerate(ORDER):
        graces = {s for s, at, dur, p in xml_events[n] if dur == 0}
        for (staff, at, dur, pitch), count in xml_events[n].items():
            if pitch is None:
                continue
            step, alt, octave = pitch
            key = 12 * (octave + 1) + dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)[step] + alt
            time = 960 * index + 40 * at
            if staff in graces and at == 0 and dur:
                time += 60
            expected[staff, time, key] += count

    def read_vlq():
        nonlocal pos
        v = 0
        while True:
            byte = data[pos]
            pos += 1
            v = v * 128 + (byte & 127)
            if byte < 128:
                return v

    for tr in range(3):
        check(data[pos:pos + 4] == b'MTrk', tr)
        end = pos + 8 + int.from_bytes(data[pos + 4:pos + 8], 'big')
        pos += 8
        tick, active, done = 0, {}, False
        while pos < end:
            tick += read_vlq()
            code = data[pos]
            pos += 1
            if code == 255:
                kind = data[pos]
                pos += 1
                size = read_vlq()
                pos += size
                if kind == 47:
                    check(pos == end and tick == 115200, (tr, tick))
                    done = True
            elif code >> 4 == 12:
                pos += 1
            else:
                key, vel = data[pos:pos + 2]
                pos += 2
                check((code & 15) == tr - 1 and key < 128 and vel < 128, tr)
                if code >> 4 == 9 and vel:
                    check(key not in active, (tr, tick, key))
                    active[key] = tick
                    found[tr, tick, key] += 1
                else:
                    check(code >> 4 == 8 and active.pop(key) < tick, (tr, tick, key))
        check(done and not active, tr)
    check(pos == len(data) and found == expected, 'MIDI vs XML attacks')
    return sum(found.values())


def digest(data):
    return sha256(data).hexdigest()


def provenance(outputs, attacks):
    record = {
        'title': TITLE, 'composer': COMPOSER, 'publication_year': 1871,
        'publisher': 'Whittemore, Swan & Stephens, Detroit',
        'instrumentation': 'piano solo',
        'source': {
            'archive_org_identifier': 'loc-american-sheet-mus-2023814941-our-watch-galop',
            'pages_used': ['002.jpg', '003.jpg', '004.jpg', '005.jpg'],
            'sha256': {
                '002.jpg': '779a249e9e840efd9f2c02325bda29b4393cc34e57a921e81a9f6efcb76df507',
                '003.jpg': 'e84a805aaf7168dcfb5885a83a4d26629791ea587b1595d48ab59a2fc48822be',
                '004.jpg': '7664d5f00aeed92afca24c1ef3ba09a004fc0320979d0517e1910fdf777f2fd8',
                '005.jpg': 'd9d89b9204195bd04416541afb589a6c626138eb8c189c42dbd16068117019a6',
            },
        },
        'method': 'Visual reading of all systems. Old export bar numbers, widths and breaks used for cross-reference only.',
        'measures_per_system': {f'{p:03}': counts for p, counts in SYSTEMS.items()},
        'meter': '2/4', 'key_fifths_by_measure': KEYS,
        'form': '1–4 Introduction, 5–36 Galop, 37–68 Legato, 69–72 transition, 73–88 no sharps or flats, 89–104 Par Excellence twice.',
        'midi': {'quarter_bpm_editorial': BPM, 'ppq': PPQ, 'played_bars': len(ORDER),
                 'note_ons': attacks, 'repeat': [89, 104]},
        'validation': {'written_bars': len(SCORE), 'staff_bars_balanced': 2 * len(SCORE),
                       'xml_events_match_entry': True, 'midi_attacks_match_expanded_xml': True},
        'known_uncertain_spots': {
            '16': 'Weak or absent flag on beat two. Eighth as at 32, followed by the visible eighth rest.',
            '43–44, 49–50, 59–60, 65–66': 'Small inner or lower heads played. Their optional status is unclear.',
            '69–72': 'Crowded accidentals, especially the D natural, E natural and G sharp at 72. See README.',
            '75, 79, 83, 97–99': 'Wedge articulation and crowded ledger-line chords. The sharp at the end of 99 is incomplete.',
        },
        'confidence': {
            'structure_and_form': 'High. Counted printed bars and repeat dots on every system.',
            'key_signature_and_modulation': 'High for four flats at 37 and cancellation at 73. A minor colors the return before C major.',
            'pitches_simple_passages': 'High. Direct reading with comparison of repeated material.',
            'pitches_dense_passages_and_rhythm': 'High for the meter and flagged rhythms, medium for some inner pitches and accidentals.',
            'overall': 'Medium-high. Full visual transcription by one reader. Timing and serialization checks cannot establish every pitch or articulation.',
        },
        'output_sha256': {name: digest(data) for name, data in outputs.items()},
    }
    return (json.dumps(record, ensure_ascii=False, indent=2) + '\n').encode('utf-8')


def main():
    xml = musicxml()
    mid = midi()
    attacks = verify_midi(mid, verify_xml(xml))
    outputs = {'our-watch-galop.musicxml': xml, 'transcription.mid': mid}
    outputs['provenance.json'] = provenance(outputs, attacks)
    for name, data in outputs.items():
        (HERE / name).write_bytes(data)
    print(f'{len(SCORE)} written bars, 208 full staff measures, '
          f'{len(ORDER)} playback bars, {attacks} MIDI attacks verified.')
    for name in [*outputs, 'run.py', 'requirements.txt', 'README.md', 'SHA256SUMS']:
        path = HERE / name
        if path.is_file():
            print(f'{digest(path.read_bytes())}  {name}')


if __name__ == '__main__':
    main()

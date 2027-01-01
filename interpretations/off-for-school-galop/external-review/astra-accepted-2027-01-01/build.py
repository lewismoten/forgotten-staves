#!/usr/bin/env python3
"""Engrave score.txt, read the XML back, and make a linear piano MIDI and audit."""
import re
import struct
from itertools import groupby
from pathlib import Path
from xml.etree import ElementTree as ET

from audit import compare, read_xml, verify

HERE = Path(__file__).resolve().parent
XML = HERE / 'off-for-school-galop-combined.musicxml'
OLD = HERE.parent / XML.name
TITLE = 'Off for School — Galop'
BPM = 120
DIV = 12
SYSTEMS = {1, 6, 10, 15, 20, 25, 30, 35, 41, 46, 51, 57, 63, 69, 75}
DYNAMICS = {1: 'mf', 9: 'mf', 25: 'ff', 41: 'p', 57: 'ff', 65: 'p'}
LEVEL = {'mf': 78, 'p': 57, 'ff': 104}
DUR = {'m': 24, 'q.': 18, 'q': 12, 'e': 6, 's': 3, 't': 2, 'g': 0}
TYPE = {'q': 'quarter', 'q.': 'quarter', 'e': 'eighth', 's': '16th',
        't': '16th', 'g': 'eighth'}
PITCH = re.compile(r'([A-G])([b#]?)([2-6])')


def add(parent, tag, value=None, **attrs):
    node = ET.SubElement(parent, tag, attrs)
    if value is not None:
        node.text = str(value)
    return node


def read_source():
    score = {}
    for line in (HERE / 'score.txt').read_text(encoding='utf-8').splitlines():
        if not line.strip() or line.startswith('#'):
            continue
        number, rh, lh = line.split('|')
        assert int(number) == len(score) + 1
        score[int(number)] = rh.strip(), lh.strip()
    assert len(score) == 80
    return score


def parse_group(group):
    result = []
    for token in group.split():
        pitch, length = re.fullmatch(r'(R|(?:[A-G][b#]?[2-6])+)(q\.|[mqestg])', token).groups()
        result.append((PITCH.findall(pitch), length))
    return result


def beam_values(group):
    """One beam on eighths, two on sixteenths. Split at flags, rests and quarters."""
    beams = [[] for _ in group]
    for level, lengths in [(1, 'est'), (2, 'st')]:
        def eligible(i):
            pitches, d = group[i]
            return bool(pitches) and d in lengths
        for ok, run in groupby(range(len(group)), eligible):
            ids = list(run)
            if ok and len(ids) > 1:
                for i in ids:
                    state = 'begin' if i == ids[0] else 'end' if i == ids[-1] else 'continue'
                    beams[i].append((str(level), state))
    return beams


def write_staff(bar, number, staff, source):
    default = 'BE' if number >= 41 else 'B'
    altered = {}
    elapsed = 0
    for group in map(parse_group, source.split('/')):
        beams = beam_values(group)
        for index, (pitches, d) in enumerate(group):
            grace = d == 'g'
            for j, tone in enumerate(pitches or [None]):
                n = add(bar, 'note')
                if grace:
                    add(n, 'grace', slash='yes')
                if j:
                    add(n, 'chord')
                accidental = None
                if tone:
                    letter, sign, octave = tone
                    alt = {'b': -1, '': 0, '#': 1}[sign]
                    p = add(n, 'pitch')
                    add(p, 'step', letter)
                    if alt:
                        add(p, 'alter', alt)
                    add(p, 'octave', octave)
                    prior = altered.get((letter, octave), -int(letter in default))
                    if prior != alt or (number == 64 and tone == ('E', 'b', '4')):
                        accidental = {-1: 'flat', 0: 'natural', 1: 'sharp'}[alt]
                    altered[letter, octave] = alt
                else:
                    add(n, 'rest', **({'measure': 'yes'} if d == 'm' else {}))
                if not grace:
                    add(n, 'duration', DUR[d])
                add(n, 'voice', staff)
                if d != 'm':
                    add(n, 'type', TYPE[d])
                if d == 'q.':
                    add(n, 'dot')
                if accidental:
                    add(n, 'accidental', accidental)
                if d == 't':
                    tm = add(n, 'time-modification')
                    add(tm, 'actual-notes', 3)
                    add(tm, 'normal-notes', 2)
                    add(tm, 'normal-type', '16th')
                if tone:
                    up = (grace or (staff == 2 and number == 61) or
                          (staff == 1 and (number in (2, 3, 4, 44, 52, 68, 76)
                                           or (not beams[index] and pitches == [('A', '', '4')])
                                           or (number == 60 and d == 'q'))))
                    add(n, 'stem', 'up' if up else 'down')
                add(n, 'staff', staff)
                if j == 0:
                    for level, state in beams[index]:
                        add(n, 'beam', state, number=level)
                    if d == 't' and index in (1, 3):
                        attrs = dict(bracket='yes', placement='above', **{'line-shape': 'curved'})
                        add(add(n, 'notations'), 'tuplet', type='start' if index == 1 else 'stop',
                            **(attrs if index == 1 else {}))
                    if staff == 1 and number == 9 and elapsed == 0:
                        add(add(n, 'notations'), 'slur', type='start' if grace else 'stop',
                            **({'placement': 'below'} if grace else {}))
            elapsed += DUR[d]
    assert elapsed == DIV * 2, (number, staff, elapsed)


def direction(bar, location, kind, text=None, **attrs):
    node = add(bar, 'direction', placement=location)
    item = add(add(node, 'direction-type'), kind, text, **attrs)
    add(node, 'staff', 1)
    return node, item


def engrave(score):
    root = ET.Element('score-partwise', version='4.0')
    add(add(root, 'work'), 'work-title', TITLE)
    add(root, 'movement-title', TITLE)
    ident = add(root, 'identification')
    add(ident, 'creator', 'Thos. P. Westendorf', type='composer')
    add(ident, 'rights', 'Copyright, 1882 by W. F. Shaw. Public domain.')
    encoding = add(ident, 'encoding')
    add(encoding, 'software', 'Off for School / manual transcription')
    for feature in ['new-system', 'new-page']:
        add(encoding, 'supports', type='yes', element='print', attribute=feature, value='yes')
    instrument = add(add(root, 'part-list'), 'score-part', id='P1')
    add(instrument, 'part-name', 'Piano')
    add(add(instrument, 'score-instrument', id='P1-I1'), 'instrument-name', 'Piano')
    midi = add(instrument, 'midi-instrument', id='P1-I1')
    add(midi, 'midi-channel', 1)
    add(midi, 'midi-program', 1)
    part = add(root, 'part', id='P1')
    for number, (rh, lh) in score.items():
        bar = add(part, 'measure', number=str(number))
        if number in SYSTEMS and number != 1:
            add(bar, 'print', **{'new-page' if number in (25, 51) else 'new-system': 'yes'})
        if number in (9, 25):
            line = add(bar, 'barline', location='left')
            add(line, 'bar-style', 'heavy-light')
            add(line, 'repeat', direction='forward')
        if number in (1, 41):
            a = add(bar, 'attributes')
            if number == 1:
                add(a, 'divisions', DIV)
            key = add(a, 'key')
            add(key, 'fifths', -1 if number == 1 else -2)
            add(key, 'mode', 'major')
            if number == 1:
                meter = add(a, 'time')
                add(meter, 'beats', 2)
                add(meter, 'beat-type', 4)
                add(a, 'staves', 2)
                for staff, sign, line in [('1', 'G', 2), ('2', 'F', 4)]:
                    clef = add(a, 'clef', number=staff)
                    add(clef, 'sign', sign)
                    add(clef, 'line', line)
        if number == 1:
            tempo, _ = direction(bar, 'above', 'words', 'Allegro.', **{'font-weight': 'bold'})
            add(tempo, 'sound', tempo=str(BPM))
        if number == 9:
            direction(bar, 'above', 'segno')
        if number in DYNAMICS:
            level = DYNAMICS[number]
            dyn, symbols = direction(bar, 'below', 'dynamics')
            add(symbols, level)
            add(dyn, 'sound', dynamics=str(round(LEVEL[level] * 100 / 90)))
        write_staff(bar, number, 1, rh)
        add(add(bar, 'backup'), 'duration', 2 * DIV)
        write_staff(bar, number, 2, lh)
        if number == 80:
            direction(bar, 'above', 'segno')
            add(add(bar, 'barline', location='right'), 'bar-style', 'heavy-heavy')
        elif number in (24, 40):
            line = add(bar, 'barline', location='right')
            add(line, 'bar-style', 'light-heavy')
            add(line, 'repeat', direction='backward')
    ET.indent(root, space='  ')
    XML.write_bytes(b'<?xml version="1.0" encoding="utf-8"?>\n'
                    b'<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 4.0 Partwise//EN" '
                    b'"http://www.musicxml.org/dtds/partwise.dtd">\n' +
                    ET.tostring(root, encoding='utf-8') + b'\n')


def vlq(value):
    assert value >= 0
    result = bytes([value & 127])
    while value >= 128:
        value >>= 7
        result = bytes([128 | (value & 127)]) + result
    return result


def track(events, end):
    data = bytearray()
    previous = 0
    for at, _, message in sorted(events):
        data.extend(vlq(at - previous) + message)
        previous = at
    data.extend(vlq(end - previous) + b'\xff\x2f\x00')
    return b'MTrk' + struct.pack('>I', len(data)) + data


def midi_pitch(name):
    step, sign, octave = PITCH.fullmatch(name).groups()
    return 12 * (int(octave) + 1) + 'C D EF G A B'.index(step) + {'b': -1, '': 0, '#': 1}[sign]


def write_midi(score):
    ppq = 480
    end = 80 * 2 * ppq
    tracks = [[(0, 0, b'\xff\x51\x03' + round(60000000 / BPM).to_bytes(3, 'big')),
               (0, 0, b'\xff\x58\x04\x02\x02\x18\x08'),
               (0, 0, b'\xff\x59\x02\xff\x00'),
               (80 * ppq, 0, b'\xff\x59\x02\xfe\x00')]]
    for channel, name in enumerate([b'Piano RH', b'Piano LH']):
        events = [(0, 0, b'\xff\x03' + vlq(len(name)) + name), (0, 1, bytes([192 + channel, 0]))]
        for number in range(1, 81):
            if number in DYNAMICS:
                velocity = LEVEL[DYNAMICS[number]] - 8 * channel
            delay = 0
            for event in score[number, channel + 1].events:
                at = (2 * (number - 1) + event.at) * ppq
                assert int(at) == at
                start = int(at) + delay
                delay = ppq // 8 if event.grace else 0
                stop = at + (delay if event.grace else event.duration * ppq)
                assert stop > start and int(stop) == stop
                for pitch in event.pitches:
                    key = midi_pitch(pitch)
                    events.append((start, 3, bytes([144 + channel, key, velocity])))
                    events.append((int(stop), 2, bytes([128 + channel, key, 0])))
        tracks.append(events)
    header = b'MThd' + struct.pack('>IHHH', 6, 1, len(tracks), ppq)
    (HERE / 'transcription.mid').write_bytes(header + b''.join(track(t, end) for t in tracks))


if __name__ == '__main__':
    source = read_source()
    engrave(source)
    result = read_xml(XML)
    verify(result)
    write_midi(result)
    if OLD.is_file():
        compare(read_xml(OLD), result, HERE)
    else:
        print(f'Comparison skipped. Place the baseline at {OLD} to rebuild the CSV files.')

#!/usr/bin/env python3
"""Rebuild the Key West March piano reading, performance and raw-export diff."""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import xml.etree.ElementTree as ET
from zipfile import ZipFile

import mido

HERE = Path(__file__).resolve().parent
DIV = 4                   # Sixteenth-note units
PPQ = 480
TYPES = {1: '16th', 2: 'eighth', 3: 'eighth', 4: 'quarter', 8: 'half', 12: 'half'}
PARTIAL = {1: 4, 9: 12, 10: 4, 18: 12, 19: 4, 35: 12}
BREAKS = (7, 13, 19, 25, 30)

# The sole source of notes. Each line is one bar space in the print.
# A token is a pitch or + chord or r. Default quarter. /n counts sixteenths.
# n after a letter prints a natural. b prints a flat only if marked with !.
# Slurs and articulations are indexed separately below, by onset in the bar.
MARCH = [
    # System 1
    ('r', 'r'),
    ('r C4+E4+G4/3 C4+E4+G4/1 C4+E4+G4 r', 'C3/12 r'),
    ('r B3/3 D4/1 B3+D4+G4 r',              'G3/8 G2 r'),
    ('r B3+F4+G4/3 B3+F4+G4/1 B3+F4+G4 r', 'G3/12 r'),
    ('r C4/3 E4/1 C4+E4+G4 r',              'C3 C3 C3 r'),
    ('r C4+E4+G4 r C4+G4',                  'C3 r E3 r'),
    # System 2
    ('r A3/3 D4/1 A3+D4+F4 r',                'F3/8 F3 r'),
    ('r G3+D4+F4 r G3+D4+F4',                 'G3 r G2 r'),
    ('r G3+C4+E4 G3+C4+E4',                   'C3 r C3'),
    ('r', 'r'),
    ('B3+D4+G4 B3+D4+G4/3 B3+D4+G4/1 B3+D4+G4 r', 'G2 G3 G3 r'),
    ('C4+E4+G4 C4+E4+G4/3 C4+E4+G4/1 C4+E4+G4 r', 'C3 C3 C3 r'),
    # System 3
    ('r B3+D4+G4 r C4+D4+F#4',                  'D3 r D3 r'),
    ('B3+D4+G4 B3/3 D4/1 G4/2 Fn4/2 E4/2 D4/2', 'G3 r G2/8'),
    ('r G3+C4+E4 r G3+C4+E4',                  'C3 r C3 r'),
    ('r G3+B3+F4 r G3+B3+F4',                  'G2 r G2 r'),
    ('r G3+C4+E4 r G3+B3+F4',                  'G3 r G2 r'),
    ('r G3+C4+E4/3 G3+C4+E4/1 G3+C4+E4',       'C3 r C3'),
]

# Trio patterns, including the eighth rest before each group of three.
TONIC = 'r/2 C4/2 A3+F4/2 C4/2'
DOM = 'r/2 C4/2 Bb3+E4/2 C4/2'
T = (f'{TONIC} {TONIC}', 'F3 r F3 r')
D = (f'{DOM} {DOM}', 'G3 r C3 r')
TRIO = [
    # System 4
    ('r', 'r'), T, T, D, T, T,
    # System 5
    T,  # 25, missing final LH rest supplied
    ('r/2 G3/2 C4/2 E4/2 r/2 G3/2 Bn3/2 F4/2', 'G3/2 r/2 r G2/8'),
    ('r G4+Bb4! F4+A4 C4+G4', 'C3/8 r/8'),
    T, T,
    # System 6
    D, T, T, T, (D[0], 'C3 r C3 r'),
    (f'{TONIC} A3+C4+F4', 'F3/8 F2'),
]
SLURS = {(3, 2): [(0, 8)], (11, 2): [(0, 4)]}
for bar in range(20, 36):
    if bar != 27:
        SLURS[bar, 1] = [(2, 6)] if bar == 35 else [(2, 6), (10, 14)]
ART = {(11, 2, 4): 'staccato', (11, 2, 8): 'staccato',
       (14, 2, 8): 'strong-accent'}


def require(test, msg):
    if not test:
        raise ValueError(msg)


def add(parent, tag, value=None, **attrs):
    node = ET.SubElement(parent, tag, {k.replace('_', '-'): str(v) for k, v in attrs.items()})
    if value is not None:
        node.text = str(value)
    return node


def header():
    root = ET.Element('score-partwise', version='4.0')
    add(add(root, 'work'), 'work-title', 'Key West March')
    ident = add(root, 'identification')
    add(ident, 'creator', 'Sep. Winner', type='composer')
    add(add(ident, 'encoding'), 'software', 'Key West March manual transcription')
    add(ident, 'source', '002.jpg, p. 2, 1883. Library of Congress, Music for the Nation.')
    defaults = add(root, 'defaults')
    scaling = add(defaults, 'scaling')
    add(scaling, 'millimeters', '6.5')
    add(scaling, 'tenths', 40)
    page = add(defaults, 'page-layout')
    add(page, 'page-height', 1828)
    add(page, 'page-width', 1292)
    margins = add(page, 'page-margins', type='both')
    for side in ('left', 'right', 'top', 'bottom'):
        add(margins, side + '-margin', 65)
    layout = add(defaults, 'system-layout')
    add(layout, 'system-distance', 112)
    add(layout, 'top-system-distance', 164)
    add(add(defaults, 'staff-layout', number=2), 'staff-distance', 74)
    for role, text, x, y, size, align in [
        ('title', 'KEY WEST MARCH.', 646, 1740, 21, 'center'),
        ('subtitle', 'Accomp: for Violin, Flute, and Small Orchestra.', 65, 1678, 11, 'left'),
        ('composer', 'SEP. WINNER.', 1227, 1678, 11, 'right')]:
        credit = add(root, 'credit', page=1)
        add(credit, 'credit-type', role)
        add(credit, 'credit-words', text, default_x=x, default_y=y, font_size=size,
            justify=align, valign='top', font_weight='bold')
    p = add(add(root, 'part-list'), 'score-part', id='P1')
    add(p, 'part-name', 'Piano')
    add(add(p, 'score-instrument', id='P1-I1'), 'instrument-name', 'Acoustic Grand Piano')
    inst = add(p, 'midi-instrument', id='P1-I1')
    add(inst, 'midi-channel', 1)
    add(inst, 'midi-program', 1)
    return root


def direction(m, text, **sound):
    dyn = text in ('f', 'p')
    d = add(m, 'direction', placement='below' if dyn else 'above')
    dt = add(d, 'direction-type')
    if dyn:
        add(add(dt, 'dynamics'), text)
    else:
        add(dt, 'words', text, font_weight='bold', font_size=14 if text == 'TRIO.' else 12,
            font_style='italic' if text == 'Marziale.' else 'normal',
            justify='center' if text in ('Fine.', 'D.C.') else 'left')
    if text in ('Fine.', 'D.C.'):
        # Place the legend over the cadence, act on it at the right barline.
        add(d, 'offset', -DIV, sound='no')
    add(d, 'staff', 1)
    if sound:
        add(d, 'sound', **sound)


def write_hand(m, bar, staff, sequence):
    cursor = 0
    for token in sequence.split():
        notes, _, length = token.partition('/')
        length = int(length or '4')
        for j, raw in enumerate(notes.split('+')):
            note = add(m, 'note')
            if j:
                add(note, 'chord')
            accidental = None
            if raw == 'r':
                add(note, 'rest')
            else:
                name = raw.rstrip('!')
                pitch = add(note, 'pitch')
                add(pitch, 'step', name[0])
                sign = name[1:-1]
                if sign:
                    add(pitch, 'alter', {'b': -1, '#': 1, 'n': 0}[sign])
                    if sign != 'b' or raw.endswith('!'):
                        accidental = {'#': 'sharp', 'n': 'natural', 'b': 'flat'}[sign]
                add(pitch, 'octave', name[-1])
            add(note, 'duration', length)
            add(note, 'voice', staff)
            add(note, 'type', TYPES[length])
            if length in (3, 12):
                add(note, 'dot')
            if accidental:
                add(note, 'accidental', accidental)
            if raw != 'r':
                down = staff == 2 and name in ('D3', 'E3', 'F3', 'G3')
                add(note, 'stem', 'down' if down else 'up')
            add(note, 'staff', staff)
            if j == 0 and staff == 1 and length < 4:
                if length in (3, 1):
                    add(note, 'beam', 'begin' if length == 3 else 'end', number=1)
                    if length == 1:
                        add(note, 'beam', 'backward hook', number=2)
                else:
                    start = 8 if bar == 14 else cursor // 8 * 8 + 2
                    state = 'begin' if cursor == start else 'end' if cursor % 8 == 6 else 'continue'
                    add(note, 'beam', state, number=1)
            if j == 0:
                art = ART.get((bar, staff, cursor))
                slurs = [pair for pair in SLURS.get((bar, staff), []) if cursor in pair]
                if art or slurs:
                    notation = add(note, 'notations')
                    for a, b in slurs:
                        if cursor == a:
                            add(notation, 'slur', type='start', number=1,
                                placement='below' if staff == 1 else 'above')
                        else:
                            add(notation, 'slur', type='stop', number=1)
                    if art:
                        arts = add(notation, 'articulations')
                        if art == 'strong-accent':
                            add(arts, art, type='down', placement='below')
                        else:
                            add(arts, art, placement='above')
        cursor += length
    require(cursor == PARTIAL.get(bar, 16), f'Input duration, bar {bar} staff {staff}')
    return cursor


def write_score():
    root = header()
    part = add(root, 'part', id='P1')
    for bar, (rh, lh) in enumerate(MARCH + TRIO, 1):
        m = add(part, 'measure', number=bar)
        if bar in PARTIAL:
            m.set('implicit', 'yes')
        if bar in BREAKS:
            add(m, 'print', new_system='yes')
        if bar in (1, 19):
            attrs = add(m, 'attributes')
            if bar == 1:
                add(attrs, 'divisions', DIV)
            key = add(attrs, 'key')
            add(key, 'fifths', 0 if bar == 1 else -1)
            add(key, 'mode', 'major')
            time = add(attrs, 'time', symbol='common')
            add(time, 'beats', 4)
            add(time, 'beat-type', 4)
            if bar == 1:
                add(attrs, 'staves', 2)
                for number, sign, line in [(1, 'G', 2), (2, 'F', 4)]:
                    clef = add(attrs, 'clef', number=number)
                    add(clef, 'sign', sign)
                    add(clef, 'line', line)
        if bar == 1:
            direction(m, 'Marziale.', tempo=112, forward_repeat='yes')
        if bar == 10:
            left = add(m, 'barline', location='left')
            add(left, 'bar-style', 'heavy-light')
            add(left, 'repeat', direction='forward')
            direction(m, 'f', dynamics=100)
        if bar == 19:
            direction(m, 'TRIO.')
        if bar in (2, 20):
            direction(m, 'p', dynamics=60)
        length = write_hand(m, bar, 1, rh)
        add(add(m, 'backup'), 'duration', length)
        write_hand(m, bar, 2, lh)
        if bar == 18:
            direction(m, 'Fine.', fine='yes')
        if bar == 35:
            direction(m, 'D.C.', dacapo='yes')
        if bar in (9, 18, 35):
            right = add(m, 'barline', location='right')
            add(right, 'bar-style', 'light-heavy')
            if bar != 35:
                add(right, 'repeat', direction='backward', times=2, after_jump='no')
    ET.indent(root, space='  ')
    return (b'<?xml version="1.0" encoding="UTF-8"?>\n'
            b'<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 4.0 Partwise//EN" '
            b'"http://www.musicxml.org/dtds/partwise.dtd">\n' + ET.tostring(root, 'utf-8') + b'\n')


# All further processing uses serialized MusicXML. Positions below are in
# quarter notes. In particular a backup moves the part cursor, not one voice.
def events(measure, div, strict=False):
    t = F(0)
    last = None
    ends = {1: F(0), 2: F(0)}
    number = int(measure.get('number'))
    for e in measure:
        if e.tag not in ('note', 'backup', 'forward'):
            continue
        length = F(e.findtext('duration')) / div
        if e.tag != 'note':
            t += length if e.tag == 'forward' else -length
            last = None
            if strict:
                require(t == 0 and e.tag == 'backup', f'Unexpected move in {number}')
            continue
        staff = int(e.findtext('staff', '1'))
        if e.find('chord') is None:
            start = t
            if strict:
                require(ends[staff] == start, f'Gap or overlap in {number} staff {staff}')
            t += length
            ends[staff] = t
            last = (start, length, staff)
        else:
            start = last[0]
            require(last == (start, length, staff), f'Bad chord at {number}')
        if strict:
            base = {'quarter': 1, 'half': 2, 'eighth': F(1, 2), '16th': F(1, 4)}
            written = base[e.findtext('type')] * (F(3, 2) if e.find('dot') is not None else 1)
            require(length == written and int(e.findtext('voice')) == staff,
                    f'Wrong type, dot or voice in {number}')
        yield staff, start, length, e
    if strict:
        target = F(PARTIAL.get(number, 16), 4)
        require(t == ends[1] == ends[2] == target, f'Unequal staves in {number}')
        require((measure.get('implicit') == 'yes') == (target != 4), f'Partial {number}')


def pitch(note):
    p = note.find('pitch')
    step, alt, octave = p.findtext('step'), int(p.findtext('alter', '0')), int(p.findtext('octave'))
    name = step + {-1: 'b', 0: '', 1: '#'}[alt] + str(octave)
    key = 12 * (octave + 1) + 'C D EF G A B'.index(step) + alt
    return name, key


def inspect_score(root):
    measures = root.findall('part/measure')
    require(len(root.findall('part')) == 1 and len(measures) == 35, 'Expected one continuous part')
    require(measures[0].findtext('attributes/staves') == '2', 'Missing staff')
    require([(c.findtext('sign'), c.findtext('line')) for c in root.iter('clef')] ==
            [('G', '2'), ('F', '4')], 'Clefs')
    spans = {}
    open_slurs = set()
    for i, m in enumerate(measures, 1):
        require(int(m.get('number')) == i, f'Misnumbered {i}')
        if i in (1, 19):
            require(m.findtext('attributes/key/fifths') == ('0' if i == 1 else '-1'), 'Signature')
            require(m.findtext('attributes/time/beats') == m.findtext('attributes/time/beat-type')
                    == '4' and m.find('attributes/time').get('symbol') == 'common', 'Meter')
        require((m.find("print[@new-system='yes']") is not None) == (i in BREAKS), 'System break')
        div = int(m.findtext('attributes/divisions', '4'))
        spans[i] = list(events(m, div, strict=True))
        for staff, _, _, note in spans[i]:
            for s in note.findall('notations/slur'):
                link = staff, s.get('number')
                if s.get('type') == 'start':
                    require(link not in open_slurs, f'Duplicate slur {i}')
                    open_slurs.add(link)
                else:
                    open_slurs.remove(link)
        require(not open_slurs, f'Unclosed slur {i}')
    require(len(root.findall('.//slur')) == 62, 'Check phrase marks')
    return spans


def navigation(measures):
    """Walk the two simple repeat regions and D.C. al Fine in this edition."""
    i = start = 0
    returned = False
    encounters = Counter()
    route = []
    while 0 <= i < len(measures):
        require(len(route) < 150, 'Navigation loop')
        m = measures[i]
        route.append(i + 1)
        if m.find(".//sound[@forward-repeat='yes']") is not None or \
                m.find("barline/repeat[@direction='forward']") is not None:
            start = i
        if returned and m.find(".//sound[@fine='yes']") is not None:
            break
        if not returned and m.find(".//sound[@dacapo='yes']") is not None:
            returned, i = True, 0
            continue
        repeat = m.find("barline/repeat[@direction='backward']")
        if repeat is not None and (not returned or repeat.get('after-jump') == 'yes'):
            encounters[i, returned] += 1
            if encounters[i, returned] < int(repeat.get('times', '2')):
                i = start
                continue
        i += 1
    a, b, trio = list(range(1, 10)), list(range(10, 19)), list(range(19, 36))
    require(route == a * 2 + b * 2 + trio + a + b, 'Incorrect route')
    return route


def performance(root, spans):
    measures = root.findall('part/measure')
    route = navigation(measures)
    instrument = root.find('part-list/score-part/midi-instrument')
    channel = int(instrument.findtext('midi-channel')) - 1
    program = int(instrument.findtext('midi-program')) - 1
    midi = mido.MidiFile(type=1, ticks_per_beat=PPQ)
    tracks = [[], [], []]
    for track, title in enumerate([root.findtext('work/work-title'), 'Piano RH', 'Piano LH']):
        tracks[track].append((0, 0, mido.MetaMessage('track_name', name=title)))
    tracks[1].append((0, 1, mido.Message('program_change', channel=channel, program=program)))
    tick = 0
    velocity = None
    previous_key = None
    played = []
    for i in route:
        m = measures[i-1]
        if i in (1, 10, 19):
            section = {1: 'Marziale A', 10: 'Marziale B', 19: 'Trio'}[i]
            tracks[0].append((tick, 2, mido.MetaMessage('marker', text=section)))
        key = m.findtext('attributes/key/fifths')
        if key is not None and key != previous_key:
            name = {'0': 'C', '-1': 'F'}[key]
            tracks[0].append((tick, 1, mido.MetaMessage('key_signature', key=name)))
            previous_key = key
        if tick == 0:
            time = m.find('attributes/time')
            tracks[0].append((0, 1, mido.MetaMessage('time_signature',
                numerator=int(time.findtext('beats')), denominator=int(time.findtext('beat-type')))))
            bpm = int(m.find(".//sound[@tempo]").get('tempo'))
            tracks[0].append((0, 1, mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(bpm))))
        dynamic = m.find(".//sound[@dynamics]")
        if dynamic is not None:
            velocity = round(F(dynamic.get('dynamics')) * 90 / 100)
        end = 0
        for staff, onset, length, note in spans[i]:
            start = tick + int(onset * PPQ)
            gate = int(length * PPQ)
            end = max(end, start + gate)
            if note.find('rest') is not None:
                continue
            _, key = pitch(note)
            vel = velocity
            if note.find('.//staccato') is not None:
                gate //= 2
            if note.find('.//strong-accent') is not None:
                vel = min(127, vel + 10)
            for at, kind, v in [(start, 'note_on', vel), (start + gate, 'note_off', 0)]:
                msg = mido.Message(kind, channel=channel, note=key, velocity=v)
                tracks[staff].append((at, 3 if v else 2, msg))
            played.append((staff, start, start + gate, key, vel))
        tick = end
    tracks[0].append((tick, 2, mido.MetaMessage('marker', text='Fine')))
    for data in tracks:
        track = mido.MidiTrack()
        midi.tracks.append(track)
        prev = 0
        for at, _, msg in sorted(data, key=lambda ev: ev[:2]):
            track.append(msg.copy(time=at - prev))
            prev = at
        track.append(mido.MetaMessage('end_of_track', time=tick - prev))
    buf = io.BytesIO()
    midi.save(file=buf)
    encoded = buf.getvalue()
    check_midi(encoded, played)
    return encoded


def check_midi(data, played):
    decoded = mido.MidiFile(file=io.BytesIO(data))
    require(decoded.ticks_per_beat == PPQ and len(decoded.tracks) == 3, 'MIDI header')
    got, markers, keys = [], [], []
    for staff, messages in enumerate(decoded.tracks):
        t, active = 0, {}
        for msg in messages:
            t += msg.time
            if msg.type == 'marker':
                markers.append((t, msg.text))
            elif msg.type == 'key_signature':
                keys.append((t, msg.key))
            elif msg.type == 'note_on' and msg.velocity:
                require(msg.note not in active, 'Overlapping MIDI key')
                active[msg.note] = (t, msg.velocity)
            elif msg.type in ('note_off', 'note_on'):
                start, vel = active.pop(msg.note)
                got.append((staff, start, t, msg.note, vel))
        require(not active and t == 256 * PPQ, 'Hanging note or wrong MIDI length')
    require(sorted(got) == sorted(played), 'MIDI event round trip')
    require(min(e[1] for e in got) == PPQ, 'Opening rest')
    require(keys == [(0, 'C'), (128 * PPQ, 'F'), (192 * PPQ, 'C')], 'MIDI keys')
    require([t for t, _ in markers] == [q * PPQ for q in (0, 32, 64, 96, 128, 192, 224, 256)],
            'Section timing')
    print(f'MIDI verified: {len(got)} attacks, 256 quarters, {decoded.length:.3f} s')


# The raw exports enter only here. Keep broken offsets exactly as encoded.
def pitch_bags(score):
    result = {}
    div = None
    for m in score.findall('part/measure'):
        if m.find('attributes/divisions') is not None:
            div = int(m.findtext('attributes/divisions'))
        bag = {1: Counter(), 2: Counter()}
        for staff, start, duration, note in events(m, div):
            if note.find('pitch') is not None:
                links = tuple(sorted(t.get('type') for t in note.findall('tie')))
                bag[staff][start, pitch(note)[0], duration, links] += 1
        result[int(m.get('number'))] = bag
    return result


def raw(movement):
    with ZipFile(HERE / f'002.mvt{movement}.mxl') as z:
        manifest = ET.fromstring(z.read('META-INF/container.xml'))
        path = manifest.find('.//{*}rootfile').get('full-path')
        return pitch_bags(ET.fromstring(z.read(path)))


def review(root):
    first, second = raw(1), raw(2)
    current = pitch_bags(root)
    require(len(first) == 17 and len(second) == 16, 'Different raw exports')
    rows = io.StringIO(newline='')
    writer = csv.writer(rows, lineterminator='\n')
    writer.writerow(['bar', 'old_bar', 'hand', 'old_only', 'new_only', 'reviewed'])
    for bar, hands in current.items():
        # Mvt 1 measure 13 spans bars 13-14 but all attacks fit the latter.
        # Mvt 2 measure 1 has no event for the leading bar of rests.
        if bar in (13, 19):
            old_label, old = '', {1: Counter(), 2: Counter()}
        elif bar <= 18:
            index = bar if bar < 13 else bar - 1
            old_label, old = f'mvt1.{index}', first[index]
        else:
            old_label, old = f'mvt2.{bar-19}', second[bar-19]
        for hand, notes in hands.items():
            def fmt(bag):
                return ' '.join(f'{hand}@{s}={p}[{d}]' + ('~' + ','.join(ties) if ties else '')
                                for s, p, d, ties in sorted(bag.elements()))
            writer.writerow([bar, old_label, hand, fmt(old[hand] - notes),
                             fmt(notes - old[hand]), fmt(notes)])
    return rows.getvalue().encode('utf-8')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='compare in memory without writing')
    parser.add_argument('--out', type=Path, default=HERE, help='output directory')
    parser.add_argument('--schema', type=Path, help='also validate using a local MusicXML 4.0 XSD')
    args = parser.parse_args()
    xml = write_score()
    if args.schema:
        from lxml import etree
        schema = etree.XMLSchema(etree.parse(str(args.schema)))
        schema.assertValid(etree.fromstring(xml))
        print('MusicXML schema validation passed')
    root = ET.fromstring(xml)
    spans = inspect_score(root)
    written = sum(max(t + d for _, t, d, _ in seq) for seq in spans.values())
    require(written == 128, 'Written length')
    print(f'Score verified: {len(spans)} segments, {written} written quarters,',
          len(root.findall('.//pitch')), 'pitched notes')
    outputs = {'transcription.musicxml': xml, 'transcription.mid': performance(root, spans),
               'changes.csv': review(root)}
    if not args.check:
        args.out.mkdir(parents=True, exist_ok=True)
    for name, data in outputs.items():
        path = args.out / name
        if args.check:
            require(path.read_bytes() == data, f'{path} differs from rebuilt version')
        else:
            path.write_bytes(data)
        print(hashlib.sha256(data).hexdigest(), name)


if __name__ == '__main__':
    main()

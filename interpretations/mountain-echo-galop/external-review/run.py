#!/usr/bin/env python3
"""Engrave the hand reading of Felker's Mountain Echo Galop and render its repeats."""
from collections import Counter, defaultdict
from copy import deepcopy
import csv
import io
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from xml.etree import ElementTree as ET


import music21 as m21
import mido

HERE = Path(__file__).resolve().parent
XML = HERE / 'mountain-echo-galop-combined.musicxml'
MID = HERE / 'transcription.mid'
TITLE = 'Mountain Echo Galop'
COMPOSER = 'Harry C. Felker'
SYSTEMS = (1, 5, 13, 22, 31, 40, 48, 56, 65, 74, 82, 90, 98, 107, 116)
KEYS = {1: 1, 22: 0, 40: 1, 56: 0, 90: 1, 107: 0}
# start, first ending / backward repeat, second ending (all inclusive)
REPEATS = [(5, 20, 21), (22, 38, 39), (56, 72, 73),
           (90, 105, 106), (107, 123, 124)]
PICKUPS = (22, 56, 107)
SHORT = (21, 38, 55, 72, 106, 123)
TEMPI = {1: 112, 5: 132}
# A token is one attack. Concatenate pitches for a chord, r for rest.
# Default eighth, /n for n sixteenths. * = staccato, > = accent.
# All sharps explicit, pitches here at engraved staff height before 8va.
bars = {}
slurs = defaultdict(list)
ties = {}
dynamics = {1: 'ff', 5: 'mf', 9: 'mf', 20: 'f', 22: 'p', 40: 'mf',
            74: 'ff', 90: 'mf', 94: 'mf', 105: 'f', 107: 'p'}
echo = {(7, 3), (12, 0), (15, 3), (29, 1), (42, 3), (47, 0),
        (50, 3), (92, 3), (97, 0), (100, 3), (114, 1)}
cresc = (17, 52, 102, 120)
# Tuples locate events by measure and zero-based event index, including rests.
ottavas = [((35, 0), (37, 0)), ((76, 2), (77, 3)),
           ((80, 2), (81, 3)), ((120, 0), (122, 0))]


def put(n, rh, lh):
    assert n not in bars
    bars[n] = (rh.split(), lh.split())


def arc(a, b, placement='above', number=1):
    slurs[a].append(('start', placement, number))
    slurs[b].append(('stop', placement, number))


def pulse(bass, chord, other=None):
    return f'{bass} {chord} {other or bass} {chord}'


def octaves(line):
    return ' '.join(re.sub(r'([A-G]#?)(\d)',
                           lambda m: m[0]+m[1]+str(int(m[2])+1), t)
                    for t in line.split())


# 002, first system.
for i, line in enumerate(('D4/6 E4*', 'F#4* G4* A4* B4*',
                          'C5* r A4* r', 'F#4* r D4* r'), 1):
    put(i, line, octaves(line.replace('4', '2').replace('5', '3')))


def opening(n, short_return=False):
    """The two G-major systems, including their different cadences."""
    g = pulse('G2', 'D3G3B3')
    am = pulse('C3', 'E3A3C4')
    d7 = pulse('D3', 'F#3A3C4')
    high_g = pulse('G3', 'B3D4')
    for k in (n, n + 8):
        put(k, 'D4 r E4 r', g)
        put(k+1, 'F#4/4 G4 r/1 G#4/1', g)
        put(k+2, 'A4 E4 r/3 G#5/1', am)
        put(k+3, 'A5 E5 r/4', am)
        for j in (0, 1):
            arc((k+1, 3), (k+2, j), 'below', j+1)
            arc((k+2, 3), (k+3, j), 'above', j+1)
        put(k+4, 'D4* E4* F#4* G4*', d7)
        put(k+5, 'G#4* A4* B4* C5*', d7)
    for j in (6, 7):
        notes = 'C5E5/4 B4D5 r' if j == 6 else 'C6E6/4 B5D6 r'
        if n == 5:
            notes = '>' + notes
        put(n+j, notes, high_g)
        for a, side in enumerate(('above', 'below'), 1):
            arc((n+j, 0), (n+j, 1), side, a)
    put(n+14, 'C#5* D5* E5* F#5*', d7)
    if not short_return:
        arc((n+12, 3), (n+13, 0), 'below')
        arc((n+13, 3), (n+14, 0))
        put(n+15, 'G5/4 r/4', 'G3B3/4 r/4')
    put(n + (15 if short_return else 16), 'G5/4 r/3', 'G3B3/4 r/3')


# Materials shared by the passages in the natural signature.
first = ['G4 r B4 r', 'A4 r G4 r/1 F#5/1', 'G5 r E5E6 r', 'D5D6 r C5C6 r/1 F#4/1']
answer = ['G4/7 F#5/1', 'G5 r/1 F#5/1 G5 r/1 F#4/1']
v7 = pulse('G3', 'B3D4F4')
tonic = pulse('G3', 'C4E4')


def four(n, melody, basses, lead=True):
    for i in range(4):
        put(n+i, melody[i], basses[i//2])
    if lead:
        arc((n-1, len(bars[n-1][0])-1), (n, 0), 'below')
    if melody[0] == first[0]:
        arc((n+1, 0), (n+1, 2), 'below')
        arc((n+1, 4), (n+2, 0))
    else:
        for j in (n, n+2):
            arc((j, 1), (j+1, 0))
            arc((j+1, 2), (j+1, 3))
        arc((n+1, 5), (n+2, 0), 'below')


def close(n):
    put(n, 'E4C5 r r/3', 'C3G3 r r/3')
    put(n+1, 'E4C5 r r/4', 'C3G3 r r/4')


def high_passage(n):
    put(n, 'F#4/1', 'r/1')
    four(n+1, first, [v7, tonic])
    four(n+5, answer*2, [v7, tonic])
    four(n+9, first[:3]+['D5D6 r C5C6 r'], [v7, tonic])
    put(n+13, octaves('D5* C5* B4* A4*'), v7)
    put(n+14, octaves('G4* F4* E4* D4*'), v7)
    put(n+15, 'C4C5' + ('*' if n == 22 else '') + ' r E4C5/3 E4C5/1',
        'C4E4 r C3G3/3 C3G3/1')
    close(n+16)


opening(5)
high_passage(22)
# 003. Written-out return has no volta, no accents on the paired thirds.
opening(40, short_return=True)
put(56, 'F#4/1', 'r/1')
f_bass = pulse('F3', 'G3B3D4')
e_bass = pulse('E3', 'G3C4')
d_bass = pulse('D3', 'F3G3B3')
c_bass = pulse('C3', 'E3G3C4')
four(57, answer*2, [f_bass, e_bass])
four(61, first, [d_bass, c_bass])
four(65, answer + [answer[0], 'G5 r/1 F#5/1 G5 C6'], [f_bass, e_bass])
put(69, 'B5* A5* G5* F5*', d_bass)
put(70, 'E5 r D5 r', d_bass)
put(71, 'C5* r E4C5/3 E4C5/1', 'C3 r C3G3/3 C3G3/1')
close(72)
# 003 last system, 004 first system. The bass changes note on beat two.
walking = pulse('G2', 'F3G3B3', 'D3')
for n in (74, 78, 82):
    put(n, 'G4G5/8', walking)
    put(n+1, 'G4G5/4 A4A5 B4B5' if n == 74 else 'A4A5/4 B4B5/4', walking)
for n in (76, 80):
    put(n, 'C5C6/4 r B4B5', c_bass)
    put(n+1, octaves('C5 B4 A4 G4'), c_bass)
for n in (74, 84):
    ties[n, 0] = 'start'
    ties[n+1, 0] = 'stop'
put(84, 'C5C6/8', c_bass)
put(85, 'C5C6/4 D5D6 C5C6', 'C3/4 D3D4 C3C4')
for n, line in enumerate(('B4/6 A4', 'G4/6 F4', 'E4/4 D4/4', 'C4/4 r/4'), 86):
    put(n, octaves(line), octaves(re.sub(r'([A-G])4', lambda m: m[1]+'2', line)))
opening(90)
high_passage(107)
assert sorted(bars) == list(range(1, 125))


def units(n):
    return 1 if n in PICKUPS else 7 if n in SHORT else 8


def event(token, loc, staff):
    text, _, duration = token.strip('>*').partition('/')
    shift = int(staff == 1 and any(a <= loc <= b for a, b in ottavas))
    names = re.findall(r'[A-G]#?[0-9]', text)
    assert text == 'r' or ''.join(names) == text, (token, loc)
    return [p[:-1] + str(int(p[-1])+shift) for p in names], int(duration or 2)


def add(parent, tag, value=None, **attrs):
    el = ET.SubElement(parent, tag, {k.replace('_', '-'): str(v) for k, v in attrs.items()})
    if value is not None:
        el.text = str(value)
    return el


def direction(m, side, kind, value=None, **kwargs):
    d = add(m, 'direction', placement=side)
    item = add(add(d, 'direction-type'), kind, value, **kwargs)
    add(d, 'staff', 1)
    return item


def directions(m, n, j):
    loc = (n, j)
    if not j and n in (1, 5):
        direction(m, 'above', 'words', 'INTRODUCTION.' if n == 1 else 'GALOP.',
                  font_weight='bold', font_style='italic', font_size=14)
        add(m, 'sound', tempo=TEMPI[n])
    if not j and n in dynamics:
        add(direction(m, 'below', 'dynamics'), dynamics[n])
    if loc == (71, 2):
        add(direction(m, 'below', 'dynamics'), 'f')
    if loc in echo:
        direction(m, 'above', 'words', 'ECHO.', font_weight='bold', font_size=11)
    if not j and n in cresc:
        direction(m, 'below', 'words', 'cresc.', font_style='italic')
        if n in (17, 102):
            direction(m, 'below', 'dashes', type='start', number=1)
    if not j and n in (20, 105):
        direction(m, 'below', 'dashes', type='stop', number=1)
    if any(loc == a for a, _ in ottavas):
        direction(m, 'above', 'octave-shift', type='down', size=8, number=1)
    if loc in [(37, 2), (78, 0), (82, 0), (122, 2)]:
        direction(m, 'above', 'words', 'loco.', font_style='italic')
    if loc == (124, 0):
        direction(m, 'below', 'words', 'Fine.', font_weight='bold', font_size=13)


def beam_groups(events):
    # The print beams across the intervening sixteenth rest in the pickup figures.
    if all(d == 2 and names for names, d in events):
        return [(0, 1, 2, 3)]
    result = []
    for half in (0, 4):
        t, group = 0, []
        for j, (names, d) in enumerate(events):
            if half <= t < half+4 and names and d <= 3:
                group.append(j)
            t += d
        if len(group) > 1:
            result.append(group)
    return result


def staff_notes(m, n, staff, key):
    tokens = bars[n][staff-1]
    events = [event(t, (n, j), staff) for j, t in enumerate(tokens)]
    assert sum(d for _, d in events) == units(n), (n, staff, events)
    # The last return flags both notes individually here, unlike m.24.
    groups = [] if staff == 1 and n == 109 else beam_groups(events)
    state = {}
    for j, ((names, d), tok) in enumerate(zip(events, tokens)):
        loc = (n, j)
        if staff == 1:
            directions(m, n, j)
        tie = ties.get(loc) if staff == 1 else None
        for i, name in enumerate(names or [None]):
            note = add(m, 'note')
            if i:
                add(note, 'chord')
            acc = None
            if name:
                pitch = add(note, 'pitch')
                add(pitch, 'step', name[0])
                sharp = '#' in name
                pos = name[0]+name[-1]
                if sharp != state.get(pos, (key == 1 and name[0] == 'F')):
                    acc = 'sharp' if sharp else 'natural'
                state[pos] = sharp
                if sharp:
                    add(pitch, 'alter', 1)
                add(pitch, 'octave', name[-1])
            else:
                add(note, 'rest')
            add(note, 'duration', d)
            if tie:
                add(note, 'tie', type=tie)
            add(note, 'voice', staff)
            add(note, 'type', {1: '16th', 2: 'eighth', 3: 'eighth', 4: 'quarter',
                               6: 'quarter', 7: 'quarter', 8: 'half'}[d])
            for _ in range({3: 1, 6: 1, 7: 2}.get(d, 0)):
                add(note, 'dot')
            if acc:
                add(note, 'accidental', acc)
            add(note, 'staff', staff)
            if i == 0:
                for group in groups:
                    if j in group:
                        beam = 'begin' if j == group[0] else 'end' if j == group[-1] else 'continue'
                        add(note, 'beam', beam, number=1)
                        if d == 1:
                            add(note, 'beam', 'backward hook', number=2)
            arcs = slurs.get(loc, []) if not i and staff == 1 else []
            staccato = '*' in tok and not i
            accent = '>' in tok and not i
            if tie or arcs or staccato or accent:
                marks = add(note, 'notations')
                if tie:
                    add(marks, 'tied', type=tie)
                for typ, side, num in arcs:
                    add(marks, 'slur', type=typ, number=num, **({'placement': side} if typ == 'start' else {}))
                if staccato or accent:
                    add(add(marks, 'articulations'), 'staccato' if staccato else 'accent')
        if staff == 1 and any(loc == end for _, end in ottavas):
            direction(m, 'above', 'octave-shift', type='stop', size=8, number=1)


def engrave():
    root = ET.Element('score-partwise', version='4.0')
    add(add(root, 'work'), 'work-title', TITLE)
    info = add(root, 'identification')
    add(info, 'creator', COMPOSER, type='composer')
    add(info, 'rights', '1872, J. E. Winner')
    add(info, 'source', 'J.E.W.187.4., pp. 3–5')
    defaults = add(root, 'defaults')
    scale = add(defaults, 'scaling')
    add(scale, 'millimeters', '6.5')
    add(scale, 'tenths', 40)
    page = add(defaults, 'page-layout')
    add(page, 'page-height', 1720)
    add(page, 'page-width', 1320)
    margins = add(page, 'page-margins', type='both')
    for side in ('left', 'right', 'top', 'bottom'):
        add(margins, side+'-margin', 65)
    add(add(defaults, 'staff-layout', number=2), 'staff-distance', 80)
    spec = add(add(root, 'part-list'), 'score-part', id='P1')
    add(spec, 'part-name', 'Piano')
    add(add(spec, 'score-instrument', id='P1-I1'), 'instrument-name', 'Piano')
    inst = add(spec, 'midi-instrument', id='P1-I1')
    add(inst, 'midi-channel', 1)
    add(inst, 'midi-program', 1)
    part = add(root, 'part', id='P1')
    for n in sorted(bars):
        m = add(part, 'measure', number=n, **({'implicit': 'yes'} if units(n) < 8 else {}))
        if n in SYSTEMS[1:]:
            add(m, 'print', **({'new_page': 'yes'} if n in (40, 82) else {'new_system': 'yes'}))
        if n in KEYS or n == 5:
            attr = add(m, 'attributes')
            if n == 1:
                add(attr, 'divisions', 4)
            if n in KEYS:
                key = KEYS[n]
                sig = add(attr, 'key')
                if not key:
                    add(sig, 'cancel', 1)
                add(sig, 'fifths', key)
                add(sig, 'mode', 'major')
            if n in (1, 5):
                meter = add(attr, 'time')
                add(meter, 'beats', 2)
                add(meter, 'beat-type', 4)
            if n == 1:
                add(attr, 'staves', 2)
                for num, (sign, line) in enumerate([('G', 2), ('F', 4)], 1):
                    clef = add(attr, 'clef', number=num)
                    add(clef, 'sign', sign)
                    add(clef, 'line', line)
        ending = next((n-a+1 for _, a, b in REPEATS if a <= n <= b), None)
        if any(n == start for start, _, _ in REPEATS):
            bar = add(m, 'barline', location='left')
            add(bar, 'bar-style', 'heavy-light')
            add(bar, 'repeat', direction='forward')
        if ending:
            bar = add(m, 'barline', location='left')
            add(bar, 'ending', f'{ending}.', number=ending, type='start')
        staff_notes(m, n, 1, key)
        add(add(m, 'backup'), 'duration', units(n))
        staff_notes(m, n, 2, key)
        if ending or n in (4, 55, 89):
            bar = add(m, 'barline', location='right')
            if ending == 1 or n in (4, 124):
                add(bar, 'bar-style', 'light-heavy')
            elif n in (39, 55, 73, 89):
                add(bar, 'bar-style', 'light-light')
            if ending:
                add(bar, 'ending', number=ending, type='stop')
            if ending == 1:
                add(bar, 'repeat', direction='backward', times=2)
    ET.indent(root, space='  ')
    XML.write_text('<?xml version="1.0" encoding="utf-8"?>\n'
                   '<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 4.0 Partwise//EN" '
                   '"http://www.musicxml.org/dtds/partwise.dtd">\n'
                   + ET.tostring(root, encoding='unicode') + '\n', encoding='utf-8')


def expected_order():
    # Independent itinerary, including the written-out reprise and untitled octaves.
    runs = [(1, 20), (5, 19), (21, 38), (22, 37), (39, 72),
            (56, 71), (73, 105), (90, 104), (106, 123), (107, 122), (124, 124)]
    return [i for a, b in runs for i in range(a, b+1)]


def measures(p):
    return list(p.getElementsByClass(m21.stream.Measure))


def check_score(score, expanded=False):
    order = expected_order() if expanded else list(range(1, 125))
    assert len(score.parts) == 2
    for staff, p in enumerate(score.parts, 1):
        ms = measures(p)
        assert [m.number for m in ms] == order
        total = 0
        pitches = []
        for m in ms:
            n = m.number
            assert m.offset == total, (staff, n, m.offset, total)
            if n in KEYS:
                assert m.keySignature.sharps == KEYS[n] and m.keySignature.mode == 'major'
            if n in (1, 5):
                assert m.timeSignature.ratioString == '2/4'
            if m.timeSignature:
                assert m.timeSignature.barDuration.quarterLength == 2
            if expanded and n in PICKUPS:
                assert total % 2 == 1.75
            elif expanded:
                assert total % 2 == 0
            elapsed = 0
            for j, (tok, obj) in enumerate(zip(bars[n][staff-1], m.notesAndRests, strict=True)):
                names, d = event(tok, (n, j), staff)
                assert obj.offset == elapsed and obj.quarterLength == d/4
                assert names == [x.nameWithOctave for x in obj.pitches], (n, staff, names, obj)
                midis = [x.midi for x in obj.pitches]
                if midis:
                    assert midis == sorted(set(midis)) and max(midis)-min(midis) <= 12
                    pitches.extend(midis)
                elapsed += obj.quarterLength
            assert elapsed == units(n)/4 == m.duration.quarterLength
            total += elapsed
        assert total == (392 if expanded else 241.25)
        assert (min(pitches), max(pitches)) == ((60, 98) if staff == 1 else (36, 65))
        print('Expanded' if expanded else 'Written', 'staff', staff, len(ms), 'segments,',
              total, 'quarters, MIDI range', min(pitches), max(pitches))
    if not expanded:
        rh = score.parts[0]
        assert len(rh.recurse().getElementsByClass('RepeatBracket')) == 10
        assert len(rh.recurse().getElementsByClass('Ottava')) == 4
        assert sum(t.content == 'ECHO.' for t in rh.recurse().getElementsByClass('TextExpression')) == 11


# Playback dynamics. Echo windows use sixteenth offsets [start, end).
quiet = {}
for n, j in echo:
    if j == 0:
        quiet[n] = (0, 8)
    else:
        quiet[n] = (7, 8)
        quiet[n+1] = (0, 4 if j == 3 else 7)


def velocity(n, t, staff):
    if n <= 4:
        v = 104
    elif n in (20, 21, 55, 105, 106):
        v = 93
    elif n in range(22, 40) or n >= 107:
        v = 60
    elif 56 <= n <= 73:
        v = 90 if n > 71 or n == 71 and t >= 4 else 76
    elif 74 <= n <= 89:
        v = 104
    else:
        v = 80
    for a in cresc:
        if a <= n < a+3:
            v += round((27 if a == 120 else 14) * (n-a+t/8)/3)
    if n >= 123:
        v = 87
    if n in quiet and quiet[n][0] <= t < quiet[n][1]:
        v -= 25 if staff == 1 else 16
    if staff == 2:
        v -= 10 if n <= 4 or 85 <= n <= 89 else 15
    return v + (3 if t == 0 else 0)


def midi(score):
    """Use the parsed, repeat-expanded note streams. Retain the exact final rests."""
    ppq = 480
    end = 392*ppq
    file = mido.MidiFile(type=1, ticks_per_beat=ppq)
    meta, msg = mido.MetaMessage, mido.Message
    tracks = [[], [], []]
    tracks[0].extend([(0, meta('track_name', name=TITLE)),
                      (0, meta('time_signature', numerator=2, denominator=4))])
    last_key = last_tempo = None
    for m in measures(score.parts[0]):
        tick = int(m.offset*ppq)
        n = m.number
        if n in KEYS and last_key != KEYS[n]:
            last_key = KEYS[n]
            tracks[0].append((tick, meta('key_signature', key='G' if last_key else 'C')))
        if n in TEMPI and TEMPI[n] != last_tempo:
            last_tempo = TEMPI[n]
            tracks[0].append((tick, meta('set_tempo', tempo=mido.bpm2tempo(last_tempo))))
        if n in (1, 5, 124):
            tracks[0].append((tick, meta('marker', text={1: 'Introduction', 5: 'Galop', 124: 'Fine.'}[n])))
        if any(k == n for k, _ in echo):
            tracks[0].append((tick + quiet[n][0]*ppq//4, meta('marker', text='ECHO.')))
    for staff, p in enumerate(score.parts, 1):
        track = tracks[staff]
        channel = staff-1
        track.append((0, meta('track_name', name='Piano '+('RH' if staff == 1 else 'LH'))))
        track.append((0, msg('program_change', program=0, channel=channel)))
        held = {}
        for m in measures(p):
            for note in m.notes:
                onset = int((m.offset+note.offset)*ppq)
                dur = int(note.quarterLength*ppq)
                vol = velocity(m.number, int(4*note.offset), staff)
                gate = 1
                for art in note.articulations:
                    if isinstance(art, m21.articulations.Staccato):
                        gate = 0.5
                    if isinstance(art, m21.articulations.Accent):
                        vol += 9
                for pitch in note.pitches:
                    k = pitch.midi
                    if note.tie and note.tie.type == 'stop':
                        assert held.pop(k) == onset
                    else:
                        track.append((onset, msg('note_on', channel=channel, note=k, velocity=vol)))
                    if note.tie and note.tie.type == 'start':
                        held[k] = onset+dur
                    else:
                        track.append((onset+int(dur*gate), msg('note_off', channel=channel, note=k, velocity=0)))
        assert not held
    for events in tracks:
        tr = file.add_track()
        previous = 0
        for tick, obj in sorted(events, key=lambda pair: pair[0]):
            tr.append(obj.copy(time=tick-previous))
            previous = tick
        tr.append(meta('end_of_track', time=end-previous))
    file.save(MID)

    # Verify serialized timing and every attack, including the absence of tied reattacks.
    read = mido.MidiFile(MID)
    for tr in read.tracks:
        assert sum(item.time for item in tr) == end
    for p, tr in zip(score.parts, read.tracks[1:], strict=True):
        expected = Counter((int((m.offset+obj.offset)*ppq), pitch.midi)
                           for m in measures(p) for obj in m.notes
                           if not obj.tie or obj.tie.type != 'stop' for pitch in obj.pitches)
        now, active, actual = 0, set(), Counter()
        for x in tr:
            now += x.time
            if x.type == 'note_on':
                assert x.note not in active and x.velocity > 0
                active.add(x.note)
                actual[now, x.note] += 1
            if x.type == 'note_off':
                active.remove(x.note)
        assert not active and actual == expected
        print(tr.name, actual.total(), 'MIDI attacks verified')
    print(f'MIDI {read.length:.3f} s, {end} ticks')


def reading(m):
    """Lossless attack comparison in quarters, retaining any overlapping OMR voices."""
    return ' '.join(f"{item.getOffsetInHierarchy(m)}:{'+'.join(p.nameWithOctave for p in item.pitches) or 'rest'}({item.quarterLength})"
                    for item in m.recurse().notesAndRests)


def comparison(score):
    path = HERE.parent / 'omr' / '002.mxl'
    if not path.exists():
        print('No 002.mxl alongside kit. Retaining the supplied changes.csv.')
        return
    draft = m21.converter.parse(path, forceSource=True)
    with (HERE / 'changes.csv').open('w', newline='', encoding='utf-8') as fh:
        out = csv.writer(fh)
        out.writerow(['source', 'source_measure', 'measure', 'staff', 'old', 'new', 'reason'])
        for staff, (old, new) in enumerate(zip(draft.parts, score.parts, strict=True), 1):
            assert len(measures(old)) == 39
            for n, (a, b) in enumerate(zip(measures(old), measures(new)[:39], strict=True), 1):
                if reading(a) == reading(b):
                    continue
                if n in (3, 4):
                    why = 'Both hands have staccato eighths on the beats and printed eighth rests between them.'
                elif staff == 2 and 13 <= n <= 19:
                    why = 'Bass clef continues. Same low voicings as system 2 and four even eighths until the endings.'
                elif staff == 2 and n in (20, 21):
                    why = 'G3+B3 in bass clef. Quarter rest in ending 1 and dotted eighth rest in ending 2.'
                elif staff == 2 and 31 <= n <= 39:
                    why = 'Bass clef throughout system 5. Only the upper staff has an octave line. See parallel 116–124.'
                elif staff == 2:
                    why = 'Restore four beamed alternating bass and chord eighths under the melody.'
                elif n in (5, 13, 23, 31):
                    why = 'Separate flagged eighths on beats one and two, each followed by an eighth rest.'
                elif n in (25, 33, 34):
                    why = 'Detached flagged eighths separated by eighth rests. Preserve both heads of each printed octave.'
                elif n in (6, 14, 24, 32):
                    why = 'Read the small rest before the sharp as a sixteenth rest followed by a sixteenth approach.'
                elif n in (7, 15):
                    why = 'A4 and E4 are beamed eighths. Dotted eighth rest and high G-sharp sixteenth begin the echo.'
                elif n in (8, 16, 20):
                    why = 'Printed quarter rest on beat two.'
                elif n in (11, 12):
                    why = 'Quarter and eighth dyads followed by an eighth rest.'
                elif n == 21:
                    why = 'Second ending leaves a sixteenth for the next pickup.'
                elif n == 22:
                    why = 'Printed F-sharp pickup after cancellation of the G signature.'
                elif n in (27, 29):
                    why = 'Double-dotted quarter followed by F-sharp sixteenth.'
                elif n in (26, 28, 30):
                    why = 'Read beamed groups with intervening sixteenth rests and low F-sharp approach. Compare 111–115.'
                elif n in (35, 36):
                    why = 'Four staccato eighth octaves under 8va. New column gives sounding register.'
                elif n == 37:
                    why = '8va through first C octave only. Loco dotted eighth and sixteenth after eighth rest.'
                else:
                    why = 'Eighth chord and eighth rest. Last rest is dotted eighth in first ending and quarter in second.'
                out.writerow([path.name, a.measureNumberWithSuffix(), n, staff, reading(a), reading(b), why])


def project_checks():
    directory = HERE.parents[2] / 'ocr'
    if not (directory / 'check_measure_durations.py').exists():
        print('Outside the project checkout. Skipping the two repository-only checks.')
        return
    with tempfile.TemporaryDirectory() as tmp:
        flags = Path(tmp) / 'flags.json'
        result = subprocess.run([sys.executable, str(directory / 'check_measure_durations.py'),
                                 str(XML), '--json-out', str(flags)], capture_output=True, text=True)
        assert result.returncode == 1 and flags.exists(), result.stderr + result.stdout
        flagged = json.loads(flags.read_text())['measures']
        assert flagged == sorted(SHORT + PICKUPS), result.stdout
        print('check_measure_durations.py:', len(flagged), 'expected split segments:', flagged)
    report = subprocess.check_output([sys.executable, str(directory / 'timing_check.py'), str(XML)], text=True)
    rows = list(csv.DictReader(io.StringIO(report)))
    assert len(rows) == 124
    for n, row in enumerate(rows, 1):
        assert int(row['measure']) == n and row['meter_quarters'] == '2'
        assert row['status'] == ('full' if units(n) == 8 else 'implicit short')
        assert row['last_end'] == {1: '1/4', 7: '7/4', 8: '2'}[units(n)]
    print('timing_check.py:', dict(Counter(row['status'] for row in rows)))


def main():
    engrave()
    written = m21.converter.parse(XML, forceSource=True)
    check_score(written)
    played = deepcopy(written).expandRepeats()
    check_score(played, expanded=True)
    midi(played)
    comparison(written)
    project_checks()


if __name__ == '__main__':
    main()

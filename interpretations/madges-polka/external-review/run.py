#!/usr/bin/env python3
"""Rebuild a manual reading of 004.jpg. Only the comparison opens 004.mxl."""
import argparse
import csv
import hashlib
import io
import re
from collections import defaultdict
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

from mido import Message, MetaMessage, MidiFile, MidiTrack

HERE = Path(__file__).resolve().parent
INPUTS = {
    '004.jpg': 'ed7e5a809dcbaf1e21200229528998771e94904743ef93eef693e68941b2bbdf',
    '004.mxl': '815dc3e5fec234857eba87034359fd236f82447125ef1c7570e7d7316e30c4d2',
}
EXPECTED = {
    'transcription.musicxml': 'e4f699221ef6ba5f2abe0804c04a88e1d21cce1fa26521816594a2c1cb404cbe',
    'transcription.mid': '7689d8953567a88c300ec2127a3aa70092a768987703220b40a4f8029c516ada',
    'changes.csv': 'fcd188160bd54430b0584b3666ba92eb0d41ed4b9acb3f832db78e532d3feb0f',
}
SYSTEMS = (1, 8, 15, 22, 28, 34)
DIV, BAR, PPQ = 4, 8, 480

# Copy text, one line per printed measure. Bare tokens are eighths, q is a
# quarter and q. a dotted quarter. Plus joins simultaneous noteheads.
# These aliases are just recurring vertical shapes, never whole measures.
SHAPES = {'g': 'B3+D4+G4', 'd': 'C4+D4+F#4', 'G': 'G2+G3',
          'c': 'C4+E4', 'C': 'C2+C3', 'v': 'B3+F4', 'D': 'D2+D3'}
READING = """
r g r g              | G r G r
r d d r              | D3:q r:q
r d r d              | D3 r D3 r
r g g r              | G:q r:q
r g r g              | G3 r G2 r
r C4+E4+A4 C4+E4+A4 r | C3:q r:q
r d r d              | D3 r D3 r

r g g r              | G:q G r
d d d:q              | D3 D3 D3:q
g g g:q              | G3 G3 G3:q
r d d d              | D3:q r:q
r g g g              | G3:q r:q
F#4 G4 A4:q          | D3 F#3+C4 F#3+C4:q
G4 A4 B4:q           | D3 G3+B3 G3+B3:q

r d d d              | D3:q r:q
r g g r              | G r G r
r g r g              | G2 r G3 r
r d d r              | D3:q r:q
r d r d              | D3 r D3 r
r g g r              | G:q r:q
r g r g              | G3 r G2 r

r C4+E4+G4 C4+E4+G4 r | C3:q r:q
r d r d              | D3 r D3 r
r g g:q              | G r G:q
r c r c              | C r G2 r
r c c r              | C:q. r
r v r v              | D r G2 r

r c c r              | C:q. r
r c r c              | C r G2 r
r c c r              | C:q. r
r g r d              | D3 r D3 r
g F4 E4 D4           | G r r:q
r c r c              | C r G2 r

r c c r              | C:q. r
r v r v              | D r G2 r
r c c r              | C:q. r
r c r Bb3+C4+E4      | C3 r C3 r
r A3+C4+F4 A3+C4+F4 r | F3:q. r
r G3+B3+F4 r G3+B3+F4 | G3 r G2 r
G3+C4+E4:q G3+C4+E4 r | C3:q C3 r
"""
ACCIDENTALS = {(31, 6, 'F#4'): 'sharp', (32, 2, 'F4'): 'natural',
               (37, 6, 'Bb3'): 'flat', (39, 2, 'B3'): 'natural'}
PITCH = re.compile(r'([A-G])([b#]?)([2-4])')
ALTER = {'#': 1, 'b': -1, '': 0}


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def unpack(line):
    events = []
    for token in line.split():
        symbol, _, length = token.partition(':')
        tones = [] if symbol == 'r' else SHAPES.get(symbol, symbol).split('+')
        events.append((tones, {'': 2, 'q': 4, 'q.': 6}[length]))
    return events


BARS = [tuple(unpack(hand) for hand in line.split('|'))
        for line in READING.splitlines() if line.strip()]


def add(parent, tag, value=None, **attrs):
    child = ET.SubElement(parent, tag, {k.replace('_', '-'): str(v) for k, v in attrs.items()})
    if value is not None:
        child.text = str(value)
    return child


def direction(m, words, *, below=False, bold=False, italic=True, **sound):
    d = add(m, 'direction', placement='below' if below else 'above')
    kind = add(d, 'direction-type')
    if words in ('p', 'f'):
        add(add(kind, 'dynamics'), words)
    else:
        add(kind, 'words', words, font_weight='bold' if bold else 'normal',
            font_style='italic' if italic else 'normal')
    add(d, 'staff', 1)
    if sound:
        add(d, 'sound', **sound)


def barline(m, style, repeat=None):
    bar = add(m, 'barline', location='left' if repeat == 'forward' else 'right')
    add(bar, 'bar-style', style)
    if repeat == 'backward':
        add(bar, 'repeat', direction=repeat, times=2, after_jump='no')
    elif repeat:
        add(bar, 'repeat', direction=repeat)


def stem_direction(num, hand, onset):
    if hand == 1:
        return 'up'
    if num in (6, 20, 22, 40) or (25 <= num <= 30) or (33 <= num <= 37):
        return 'up'
    if (num in (5, 21, 39) and onset == 4) or (num == 17 and onset == 0):
        return 'up'
    return 'down'


def write_hand(m, num, hand, events):
    t = 0
    # Each run of adjacent eighths is singly beamed, except the flagged
    # downbeat in m.32. The first note of each chord carries group markings.
    beamable = [bool(p) and dur == 2 and not (num == 32 and hand == 1 and i == 0)
                for i, (p, dur) in enumerate(events)]
    for i, (tones, dur) in enumerate(events):
        if (num, hand, t) == (31, 1, 2):
            direction(m, 'cresc.', below=True)
        tied = ('start' if t == 0 else 'stop') if num == 8 and hand == 2 else None
        marked = num in (9, 10) or (num in (13, 14) and hand == 1)
        run = num == 32 and hand == 1 and t >= 2
        for j, tone in enumerate(tones or [None]):
            n = add(m, 'note')
            if j:
                add(n, 'chord')
            if tone:
                step, alt, octave = PITCH.fullmatch(tone).groups()
                p = add(n, 'pitch')
                add(p, 'step', step)
                if alt:
                    add(p, 'alter', ALTER[alt])
                add(p, 'octave', octave)
            else:
                add(n, 'rest')
            add(n, 'duration', dur)
            if tone and tied:
                add(n, 'tie', type=tied)
            add(n, 'voice', 1 if hand == 1 else 5)
            add(n, 'type', 'eighth' if dur == 2 else 'quarter')
            if dur == 6:
                add(n, 'dot')
            accidental = ACCIDENTALS.get((num, t, tone))
            if accidental:
                add(n, 'accidental', accidental)
            if tone:
                add(n, 'stem', stem_direction(num, hand, t))
            add(n, 'staff', hand)
            if j == 0 and beamable[i]:
                left = i > 0 and beamable[i-1]
                right = i+1 < len(events) and beamable[i+1]
                if left or right:
                    add(n, 'beam', 'continue' if left and right else 'end' if left else 'begin', number=1)
            if tone and tied:
                add(add(n, 'notations'), 'tied', type=tied, orientation='under' if j == 0 else 'over')
            if j == 0 and (marked or run):
                nt = add(n, 'notations')
                if run and t in (2, 6):
                    add(nt, 'slur', number=1, type='start' if t == 2 else 'stop', placement='below')
                art = add(nt, 'articulations')
                side = 'below' if hand == 1 else 'above'
                if dur == 4:
                    add(art, 'strong-accent', type='down' if hand == 1 else 'up', placement=side)
                else:
                    add(art, 'staccato', placement=side)
        t += dur
    require(t == BAR, f'Bad manual total in m.{num}, staff {hand}')


def build_score():
    score = ET.Element('score-partwise', version='4.0')
    add(add(score, 'work'), 'work-title', "Madge’s Polka")
    ident = add(score, 'identification')
    add(ident, 'creator', 'Sep. Winner', type='arranger')
    add(add(ident, 'encoding'), 'software', 'Manual transcription of 004.jpg')
    add(ident, 'source', 'Library of Congress, Music for the Nation, 1883, printed p. 3 (004.jpg)')
    add(add(ident, 'miscellaneous'), 'miscellaneous-field',
        'Accomp: for Violin Flute, and Small Orchestra.', name='printed-heading')
    sp = add(add(score, 'part-list'), 'score-part', id='P1')
    add(sp, 'part-name', 'Piano')
    add(add(sp, 'score-instrument', id='P1-I1'), 'instrument-name', 'Acoustic Grand Piano')
    midi = add(sp, 'midi-instrument', id='P1-I1')
    add(midi, 'midi-channel', 1)
    add(midi, 'midi-program', 1)
    part = add(score, 'part', id='P1')
    for num, (rh, lh) in enumerate(BARS, 1):
        m = add(part, 'measure', number=num)
        if num in SYSTEMS[1:]:
            add(m, 'print', new_system='yes')
        if num == 1:
            a = add(m, 'attributes')
            add(a, 'divisions', DIV)
            k = add(a, 'key')
            add(k, 'fifths', 1)
            add(k, 'mode', 'major')
            time = add(a, 'time')
            add(time, 'beats', 2)
            add(time, 'beat-type', 4)
            add(a, 'staves', 2)
            for i, sign, line in [(1, 'G', 2), (2, 'F', 4)]:
                clef = add(a, 'clef', number=i)
                add(clef, 'sign', sign)
                add(clef, 'line', line)
            direction(m, 'Moderato.', bold=True, tempo=108)
            direction(m, 'p', below=True, dynamics=60)
        if num == 9:
            barline(m, 'heavy-light', 'forward')
            direction(m, 'f', below=True, dynamics=100)
        if num == 25:
            k = add(add(m, 'attributes'), 'key')
            add(k, 'cancel', 1)
            add(k, 'fifths', 0)
            add(k, 'mode', 'major')
            direction(m, 'TRIO.', bold=True, italic=False)
            direction(m, 'p', below=True, dynamics=60)
        write_hand(m, num, 1, rh)
        if num == 24:
            direction(m, 'Fine.', below=True, bold=True, fine='yes')
        if num == 40:
            direction(m, '[D.C. al Fine]', below=True, dacapo='yes')
        add(add(m, 'backup'), 'duration', BAR)
        write_hand(m, num, 2, lh)
        if num in (8, 16):
            barline(m, 'light-heavy' if num == 8 else 'light-light', 'backward')
        if num in (24, 40):
            barline(m, 'light-heavy')
    ET.indent(score, space='  ')
    return (b'<?xml version="1.0" encoding="UTF-8"?>\n'
            b'<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 4.0 Partwise//EN" '
            b'"http://www.musicxml.org/dtds/partwise.dtd">\n' + ET.tostring(score, encoding='utf-8') + b'\n')


def read_measure(m):
    """Read both good and broken partwise measures, preserving actual cursors."""
    hands = ([], [])
    t = 0
    for el in m:
        d = int(el.findtext('duration', '0'))
        if el.tag in ('backup', 'forward'):
            t += d if el.tag == 'forward' else -d
        if el.tag != 'note':
            continue
        staff = int(el.findtext('staff'))
        voice = el.findtext('voice')
        events = hands[staff-1]
        if el.find('chord') is None:
            events.append((t, voice, d, [], el))
            t += d
        start, v, duration, tones, first = events[-1]
        require(v == voice and duration == d, 'Mixed chord in m.' + m.get('number'))
        p = el.find('pitch')
        if p is not None:
            alt = {0: '', 1: '#', -1: 'b'}[int(p.findtext('alter', '0'))]
            tones.append(p.findtext('step') + alt + p.findtext('octave'))
    return hands


def validate(score):
    measures = score.findall('part/measure')
    require(len(score.findall('part')) == 1 and len(measures) == 40, 'Expected 40 bars')
    require(score.findtext('part/measure/attributes/divisions') == str(DIV), 'Divisions')
    require(score.findtext('part/measure/attributes/staves') == '2', 'Staff count')
    require([e.text for e in score.findall('.//time/*')] == ['2', '4'], 'Meter')
    keys = {int(m.get('number')): m.findtext('attributes/key/fifths')
            for m in measures if m.find('attributes/key') is not None}
    require(keys == {1: '1', 25: '0'}, 'Key changes')
    ties = set()
    for num, m in enumerate(measures, 1):
        require(m.get('number') == str(num), 'Numbering')
        require([e.text for e in m.findall('backup/duration')] == [str(BAR)]
                and m.find('forward') is None, f'Cursor in m.{num}')
        hands = read_measure(m)
        for h, events in enumerate(hands):
            t = 0
            require([(p, d) for _, _, d, p, _ in events] == BARS[num-1][h],
                    f'Event mismatch in m.{num}, staff {h+1}')
            for start, voice, dur, tones, n in events:
                require(start == t and voice == ('1', '5')[h], f'Gap/overlap in m.{num}')
                t += dur
            require(t == BAR, f'Wrong total in m.{num}, staff {h+1}')
        for n in m.findall('note'):
            length = {'eighth': 2, 'quarter': 4}[n.findtext('type')]
            if n.find('dot') is not None:
                length += length // 2
            require(length == int(n.findtext('duration')), f'Type in m.{num}')
            if n.find('tie') is not None:
                kind = n.find('tie').get('type')
                require(n.find('notations/tied').get('type') == kind, 'Notation tie mismatch')
                ties.add((num, n.findtext('staff'), n.findtext('pitch/octave'), kind))
    require(ties == {(8, '2', octv, kind) for octv in ('2','3') for kind in ('start','stop')},
            'Bass octave ties')
    require(len(score.findall('.//staccato')) == 15 and len(score.findall('.//strong-accent')) == 6,
            'Articulation count')
    require([x.text for x in score.findall('.//accidental')] ==
            ['sharp', 'natural', 'flat', 'natural'], 'Accidental sequence')
    return measures


def performance(measures):
    """Interpret this edition's repeats, then the da capo through Fine."""
    i = repeat_from = 0
    visits = defaultdict(int)
    jumped = False
    order = []
    while i < len(measures):
        require(len(order) < 100, 'Navigation loop')
        m = measures[i]
        order.append(i+1)
        if jumped and m.find(".//sound[@fine='yes']") is not None:
            break
        if not jumped and m.find(".//sound[@dacapo='yes']") is not None:
            i = repeat_from = 0
            jumped = True
            visits.clear()
            continue
        if m.find("barline/repeat[@direction='forward']") is not None:
            repeat_from = i
        rep = m.find("barline/repeat[@direction='backward']")
        if rep is not None and (not jumped or rep.get('after-jump') == 'yes'):
            visits[i] += 1
            if visits[i] < int(rep.get('times', '2')):
                i = repeat_from
                continue
        i += 1
    expected = list(range(1,9))*2 + list(range(9,17))*2 + list(range(17,41)) + list(range(1,25))
    require(order == expected, 'Unexpected performance route')
    return order


def midi_pitch(tone):
    letter, alt, octave = PITCH.fullmatch(tone).groups()
    return 12*(int(octave)+1) + dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)[letter] + ALTER[alt]


def render(score, measures):
    """Generate a type-1 file from the parsed score, including its directions."""
    order = performance(measures)
    song = MidiFile(type=1, ticks_per_beat=PPQ)
    unit = PPQ // int(measures[0].findtext('attributes/divisions'))
    end = len(order)*BAR*unit
    conductor, right, left = tracks = [[], [], []]
    conductor.append((0, MetaMessage('track_name', name="Madge's Polka")))
    ts = measures[0].find('attributes/time')
    conductor.append((0, MetaMessage('time_signature', numerator=int(ts.findtext('beats')),
                                     denominator=int(ts.findtext('beat-type')))))
    program = int(score.findtext('part-list/score-part/midi-instrument/midi-program')) - 1
    for channel, (track, name) in enumerate([(right, 'Piano RH'), (left, 'Piano LH')]):
        track.append((0, MetaMessage('track_name', name=name)))
        track.append((0, Message('program_change', channel=channel, program=program)))
    pending = {}
    current_key = tempo = base = ramp = None
    for bar_index, num in enumerate(order):
        m = measures[num-1]
        tick = bar_index*BAR*unit
        conductor.append((tick, MetaMessage('marker', text=f'm.{num}')))
        fifths = m.findtext('attributes/key/fifths')
        if fifths is not None and fifths != current_key:
            current_key = fifths
            conductor.append((tick, MetaMessage('key_signature', key={'0':'C', '1':'G'}[fifths])))
        for sound in m.findall('direction/sound'):
            if sound.get('tempo') and sound.get('tempo') != tempo:
                tempo = sound.get('tempo')
                conductor.append((tick, MetaMessage('set_tempo', tempo=round(60000000/int(tempo)))))
            if sound.get('dynamics'):
                base = int(sound.get('dynamics')) * 9 // 10
                ramp = None
        # Locate the text within the RH stream, in the same units as the notes.
        offset = 0
        for element in m:
            if element.tag == 'backup':
                break
            if element.tag == 'note' and element.find('chord') is None:
                offset += int(element.findtext('duration'))
            if element.findtext('direction-type/words') == 'cresc.':
                ramp = tick + offset*unit
        for h, events in enumerate(read_measure(m)):
            track = tracks[h+1]
            for start, voice, dur, tones, n in events:
                onset = tick + start*unit
                velocity = base
                if ramp is not None:
                    velocity += max(0, min(22, (onset-ramp)*22//(6*unit)))
                gate = 90
                if n.find('.//staccato') is not None:
                    gate = 48
                if n.find('.//strong-accent') is not None:
                    velocity += 12
                    gate = 78
                for tone in tones:
                    pitch = midi_pitch(tone)
                    key = h, pitch
                    if n.find("tie[@type='stop']") is not None:
                        require(pending.pop(key) == onset, 'Discontinuous tie')
                    else:
                        track.append((onset, Message('note_on', channel=h, note=pitch, velocity=velocity)))
                    if n.find("tie[@type='start']") is not None:
                        pending[key] = onset + dur*unit
                    else:
                        off = onset + dur*unit*gate//100
                        track.append((off, Message('note_off', channel=h, note=pitch, velocity=0)))
    require(not pending, 'Unclosed tie')
    for events in tracks:
        track = MidiTrack()
        song.tracks.append(track)
        last = 0
        for t, msg in sorted(events, key=lambda e: e[0]):
            track.append(msg.copy(time=t-last))
            last = t
        track.append(MetaMessage('end_of_track', time=end-last))
    buf = io.BytesIO()
    song.save(file=buf)
    data = buf.getvalue()
    parsed = MidiFile(file=io.BytesIO(data))
    counts = []
    for track in parsed.tracks:
        active = set()
        count = t = 0
        for ev in track:
            t += ev.time
            if ev.type == 'note_on':
                require(ev.note not in active and ev.velocity > 0, 'Overlapping MIDI note')
                active.add(ev.note)
                count += 1
            if ev.type == 'note_off':
                active.remove(ev.note)
        require(not active and t == end, 'MIDI track length or hanging note')
        counts.append(count)
    require([x.text for x in parsed.tracks[0] if x.type == 'marker'] ==
            [f'm.{n}' for n in order], 'MIDI markers')
    print(f'{len(order)} played measures, {parsed.length:.3f} s, RH/LH attacks {counts[1:]}')
    return data


# One observation per printed bar, in addition to the event-level comparison.
REVIEWS = [
    'Both hands match. Restore Moderato. Keep the opening p between staves.',
    'Restore C4 and D4 under each F#4 and the LH quarter rest. Omit the isolated speck under D3.',
    'Replace the initial RH forward with an eighth rest. No breath mark is visible.',
    'Complete the LH with a quarter rest after the G octave. RH agrees.',
    'Last RH chord loses B3 and is a sixteenth in OMR. Both offbeats are full eighth triads.',
    'Keep C4 E4 A4. Remove the extra p and staccato. Add the LH quarter rest.',
    'Restore the first RH and last LH eighth rests. The forward is silent spacing in OMR.',
    'Restore B3 in the second RH chord. Keep both LH ties and backward repeat. No separate staccato.',
    'Complete the final RH triad with C4 D4. Restore both quarter accents. Keep f and start repeat.',
    'Notes agree. Restore RH quarter accent and replace the LH quarter dot with a matching accent.',
    'Restore C4 D4 at both beat-two attacks and remove stray staccato. Add LH quarter rest.',
    'RH agrees. Add the missing quarter rest after G3.',
    'Add C4 over the second LH eighth F#3 and repeat the dyad as a quarter. RH agrees.',
    'Both hands and RH articulations agree. Retain G3 B3 in the last two LH attacks.',
    'Keep treble clef. Read three complete RH chords after the rest. Restore the entire D3 and rest bass bar.',
    'Undo false bass clef on RH and merge stray voices into two full triads. Restore both G octaves and rests. Keep end repeat with two thin lines.',
    'Correct RH register. Replace the LH quarter and whole note plus overlapping rests with alternating low and high G eighths and rests.',
    'Correct RH register and chord spelling. Add the missing LH quarter rest.',
    'Restore both full RH offbeat chords in treble and the missing initial LH D3.',
    'Read both RH chords in treble. Restore LH quarter rest after the octave.',
    'Correct RH register and put the second chord on the last eighth. Separate G3 and G2 with explicit eighth rests in one LH voice.',
    'Treble continues. Add C4 to the first chord. Restore entirely missing LH C3 and quarter rest.',
    'RH missing. Replace spurious LH half-note dyad with two D3 eighths alternating with rests. Read damaged RH as in m.7.',
    'Align B3 D4 with G4 as eighths on the first offbeat. Remove extra p and dot. Restore Fine at the barline.',
    'Restore TRIO and cancel the sharp here. Retain p and the pitches. No clear RH staccato.',
    'Restore final RH rest. Dot both LH octave notes and place the eighth rest at the end.',
    'Read F natural in both RH dyads because the cancellation is at m.25. LH agrees.',
    'Key already changed. Restore second C4. Replace overlapping LH half dyad and rest with a dotted C octave then rest.',
    'Only initial RH rest survives. Restore both hands and maintain the bass clef on staff 2.',
    'Restore C4 under both E4s and move the overlapping rest to the end. Read a dotted bass C octave then rest, no staccato.',
    'Restore initial rest and place the F# chord on the last eighth. Replace the supposed mordent with cresc. Restore two alternating D3s and rests.',
    'Shorten opening RH chord to an eighth, remove extra rest and retain F natural E D under a slur with dots. Restore G bass octave and both rests.',
    'Add C4 under both E4s. Read the bass staff in bass clef throughout.',
    'Bass clef continues. Read two C4 E4 dyads, then the missing RH rest. LH rhythm agrees.',
    'Separate the hands. Put both RH dyads on offbeats and rests on beats. Shorten LH D octave to an eighth and restore G2 and rests.',
    'Separate the hands. Put RH chords on eighths two and three with outer rests. Complete dotted LH octave with rest.',
    'Restore RH rests and shorten last chord to an eighth with Bb3. Move overlapping LH rest to the final eighth.',
    'Separate the hands. Read both RH chords as A3 C4 F4 with outer rests. Add LH rest after dotted F3.',
    'Restore the RH rest on beat two and move F4 to the last eighth with G3 B3 beneath it. Retain explicit B natural on first chord. Put LH rests on offbeats.',
    'Restore E4 in first RH chord and final LH rest. Omit spurious dot. Keep final barline and supply bracketed return per brief.',
]


def describe(events):
    # Explicit offsets expose forwards, overlaps, and notes beyond the bar.
    totals = defaultdict(int)
    parts = []
    for start, voice, dur, tones, note in events:
        totals[voice] += dur
        pitches = '+'.join(tones) or 'r'
        parts.append(f'{start/DIV:g}@v{voice} {pitches}/{dur/DIV:g}')
    return max(totals.values(), default=0)/DIV, ' | '.join(parts) or '(empty)'


def compare(measures):
    with ZipFile(HERE/'004.mxl') as source:
        raw = ET.fromstring(source.read('004.xml'))
    old = raw.findall('part/measure')
    require(len(old) == len(REVIEWS) == len(measures), 'Measure alignment')
    require([int(d.text) for d in raw.findall('.//divisions')] == [DIV], 'Raw divisions')
    stream = io.StringIO(newline='')
    writer = csv.writer(stream, lineterminator='\n')
    writer.writerow(['measure', 'system', 'omr_rh_ql', 'omr_lh_ql', 'unbalanced_staff',
                     'omr_rh', 'scan_rh', 'omr_lh', 'scan_lh', 'review'])
    counts = [0, 0, 0]
    for num, (before, after, comment) in enumerate(zip(old, measures, REVIEWS), 1):
        require(before.get('number') == after.get('number'), 'Raw numbering')
        (a, rh), (b, lh) = map(describe, read_measure(before))
        (_, new_rh), (_, new_lh) = map(describe, read_measure(after))
        flags = [h for h, total in [('RH', a), ('LH', b)] if total != 2]
        counts[0] += a != 2
        counts[1] += b != 2
        counts[2] += bool(flags)
        writer.writerow([num, sum(num >= x for x in SYSTEMS), f'{a:g}', f'{b:g}',
                         '+'.join(flags) or 'none', rh, new_rh, lh, new_lh, comment])
    require(counts == [18, 26, 30], 'Unexpected OMR baseline')
    print(f'Unbalanced OMR measures (RH, LH, union): {counts}. New score: 0 of 80 staff bars.')
    return stream.getvalue().encode('utf-8')


def digest(data):
    return hashlib.sha256(data).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='rebuild in memory and compare to files on disk')
    args = parser.parse_args()
    for name, checksum in INPUTS.items():
        require(digest((HERE/name).read_bytes()) == checksum, f'Input differs: {name}')
    xml = build_score()
    score = ET.fromstring(xml)
    measures = validate(score)
    files = {'transcription.musicxml': xml, 'transcription.mid': render(score, measures),
             'changes.csv': compare(measures)}
    for name, data in files.items():
        checksum = digest(data)
        print(checksum, name)
        require(checksum == EXPECTED[name], f'Unexpected build hash: {name}')
        if args.check:
            require((HERE/name).read_bytes() == data, f'On-disk mismatch: {name}')
    if not args.check:
        for name, data in files.items():
            (HERE/name).write_bytes(data)
    print('Verified.' if args.check else 'Rebuilt.')


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Daisy Chain Galop. Manual score ledger -> MusicXML -> performed MIDI."""
from pathlib import Path
import re
from struct import pack
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
XML = HERE / 'transcription.musicxml'
MID = HERE / 'daisy-chain-galop.mid'
TITLE = 'Daisy Chain Galop'
COMPOSER = 'J. M. Lander'
# Each numbered row: upper rhythm and notes | lower rhythm and notes.
# Durations in 16ths (0 = grace). Concatenation stacks chord tones.
# Key signatures apply; n, #, b are printed accidentals and last for the bar.
# + starts a tie, - receives one, > is an accent. Each sign covers the chord.
SCORE = """
  1 211211 A4 r A4 G#4 r G4      | 2222 F3 A3C4 F3 Bn3D4
  2 2114 A4 r D5 C5>             | 2222 F3 A3C4F4 A3C4F4 A3C4F4
  3 211211 A4 r A4 G#4 r G4      | 2222 F3 A3C4 F3 Bn3D4
  4 2114 A4 r D5 C5>             | 2222 F3 A3C4F4 F3 A3C4F4
  5 211211 B4 r B4 A4 r A4       | 2222 C3 G3B3C4 C3 F#3A3C4

  6 2114 B4 r F5 E5              | 2222 C3 G3B3C4 G3B3C4 G3B3C4
  7 211211 G4 r G4 F#4 r F4      | 2222 C3 G3B3C4 C3 A3C4
  8 2222 G4 D5 C5 B4             | 2222 C3 G3B3C4 C3 G3B3C4
  9 211211 A4 r A4 G#4 r G4      | 2222 F3 A3C4 F3 Bn3D4
 10 2114 A4 r D5 C5>             | 2222 F3 A3C4 F3 A3C4
 11 211211 A4 r A4 G#4 r G4      | 2222 F3 A3C4 F3 Bn3D4

 12 2114 A4 r D5 C5>             | 2222 F3 A3C4 F3 A3C4
 13 2114 G4 r F5 E5              | 2222 G3 C4E4 C4E4 C4E4
 14 2114 G4 r D5 C5              | 2222 G3 C4E4 C4E4 C4E4
 15 2222 G4 G#4 A4 Bn4           | 2222 G3 Bn3D4F4 G3 B3D4F4
 16 404 C5 C6 C5                 | 44 C4E4 C3C4
 17 211211 A4 r A4 G#4 r G4      | 2222 F3 A3C4 F3 Bn3D4
 18 2114 A4 r D5 C5>             | 2222 F3 A3C4F4 A3C4F4 A3C4F4

 19 211211 A4 r A4 G#4 r G4      | 2222 F3 A3C4 F3 Bn3D4
 20 2114 A4 r D5 C5>             | 2222 F3 A3C4F4 F3 A3C4F4
 21 211211 B4 r B4 A4 r A4       | 2222 C3 G3B3C4 C3 F#3A3C4
 22 2114 B4 r F5 E5              | 2222 C3 G3B3C4 G3B3C4 G3B3C4
 23 211211 G4 r G4 F#4 r F4      | 2222 C3 G3B3C4 C3 A3C4
 24 2222 G4 D5 C5 B4             | 2222 C3 G3B3C4 C3 G3B3C4
 25 211211 A4 r A4 G#4 r G4      | 2222 F3 A3C4 F3 Bn3D4

 26 2114 A4 r D5 C5>             | 2222 F3 A3C4 F3 A3C4
 27 211211 A4 r A4 G#4 r G4      | 2222 F3 A3C4 F3 Bn3D4
 28 2114 A4 r D5 C5>             | 2222 F3 A3C4 F3 A3C4
 29 2114 G4 r F5 E5              | 2222 G3 C4E4 C4E4 C4E4
 30 2114 G4 r D5 C5              | 2222 G3 C4E4 C4E4 C4E4
 31 2222 G4 G#4 A4 Bn4           | 2222 G3 Bn3D4F4 G3 B3D4F4
 32 431 C5 D5 D5                 | 44 C4E4 r

 33 431 C5 D5 D5                 | 2222 C4 E4G4 B3 C4E4G4
 34 431 C5 F5 F5                 | 2222 A3 C4F4 A3 C4F4
 35 431 E5 B5 B5                 | 2222 G3 B3C4E4 C#3 E3G3C#4
 36 8 A5                         | 2222 D3 F3A3D4 F3A3D4 F3A3D4
 37 431 G5 F5 D5                 | 2222 B2 D3G3 Bn2 D3G3
 38 431 C5 D5 A4                 | 2222 C3 F3A3C4 C3 F3A3C4

 39 431 B4 C5 G#4                | 2222 C3 G3B3C4 C3 G3B3C4
 40 431 A4 D5 D5                 | 2222 F3 A3C4 A3 C4F4
 41 431 C5 D5 D5                 | 2222 C4 E4G4 B3 C4E4G4
 42 431 C5 F5 F5                 | 2222 A3 C4F4 A3 C4F4
 43 431 E5 B5 B5                 | 2222 G3 B3C4E4 C#3 G3C#4
 44 8 A5                         | 2222 D3 F3A3D4 F3A3D4 F3A3D4

 45 2222 G5 F5 E5 D5             | 2222 B2 D3G3 B2 D3G3
 46 4211 C5 F5 r F5              | 2222 C3 F3A3C4 C3 F3A3C4
 47 4211 E5 C6 r C6              | 2222 C3 G3B3C4 C3 G3B3C4
 48 431 F5 D5 D5                 | 44 F3A3C4 r
 49 431 C5 D5 D5                 | 2222 C4 E4G4 B3 C4E4G4
 50 431 C5 F5 F5                 | 2222 A3 C4F4 A3 C4F4
 51 431 E5 B5 B5                 | 2222 G3 B3C4E4 C#3 E3G3C#4

 52 8 A5                         | 2222 D3 F3A3D4 F3A3D4 F3A3D4
 53 431 G5 F5 D5                 | 2222 B2 D3G3 Bn2 D3G3
 54 431 C5 D5 A4                 | 2222 C3 F3A3C4 C3 F3A3C4
 55 431 B4 C5 G#4                | 2222 C3 G3B3C4 C3 G3B3C4
 56 431 A4 D5 D5                 | 2222 F3 A3C4 A3 C4F4
 57 431 C5 D5 D5                 | 2222 C4 E4G4 B3 C4E4G4

 58 431 C5 F5 F5                 | 2222 A3 C4F4 A3 C4F4
 59 431 E5 B5 B5                 | 2222 G3 B3C4E4 C#3 G3C#4
 60 8 A5                         | 2222 D3 F3A3D4 F3A3D4 F3A3D4
 61 2222 G5 F5 E5 D5             | 2222 B2 D3G3 B2 D3G3
 62 4211 C5 F5 r F5              | 2222 C3 F3A3C4 C3 F3A3C4
 63 4211 E5 C6 r C6              | 2222 C3 G3B3C4 C3 G3B3C4
 64 4 F5                         | 4 F3A3C4

 65 31 F4 F4                     | 4 r
 66 44 G4 F4                     | 2222 B2B3 F3B3D4 F3B3D4 F3B3D4
 67 62 B4 C5                     | 2222 B2B3 F3B3D4 B2B3 F3B3D4
 68 44 B4 A4+                    | 2222 C3 F3A3E4 F3A3E4 F3A3E4
 69 431 A4- A4 B4                | 2222 C3 F3A3E4 C3 F3A3E4

 70 431 A4 G4 A4                 | 2222 F2F3 E3F3A3 E3F3A3 E3F3A3
 71 431 G4 G4 A4                 | 2222 F2F3 E3F3A3 F2F3 E3F3A3
 72 44 G4 F4+                    | 2222 B2B3 F3B3D4 F3B3D4 F3B3D4
 73 431 F4- F4 F4                | 2222 B2B3 F3B3D4 B2B3 F3B3D4
 74 44 G4 F4                     | 2222 B2B3 F3B3D4 F3B3D4 F3B3D4

 75 44 B4 D5                     | 2222 B2B3 F3B3D4 Bn2 D3F3G3
 76 44 D5 C5+                    | 2222 C3 E3G3C4 E3G3C4 E3G3C4
 77 44 C5- B4                    | 2222 E3 G3C4 E3 G3C4
 78 44 B4 A4                     | 2222 F3 C4E4 F3 C4E4
 79 62 D5 C5                     | 2222 F3 C4E4 F3 C4E4

 80 8 B4+                        | 2222 B2B3 F3B3D4 F3B3D4 F3B3D4
 81 44 B4- F4                    | 44 B3D4 B2B3
 82 431 B4- C4 C4                | 44 B3D4 r
 83 44 D4 C4                     | 2222 C3 En3G3B3 E3G3B3 E3G3B3
 84 44 En4 G4                    | 2222 C3 G3B3 C3 G3B3

 85 44 G4 F4+                    | 2222 F2F3 C3F3A3 C3F3A3 C3F3A3
 86 431 F4- D4 D4                | 2222 F2F3 C3F3A3 F2F3 C3F3A3
 87 44 Eb4 D4                    | 2222 D3 F#3C4 F3C4 F3C4
 88 44 F#4 A4                    | 2222 D3 F#3C4 D3 F3C4
 89 44 A4 G4+                    | 2222 G2G3 D3G3B3 D3G3B3 D3G3B3

 90 431 G4- F4 F4                | 2222 G2G3 D3G3B3 G2G3 D3G3B3
 91 44 En4 G4                    | 2222 C3 G3B3C4 C3 G3B3C4
 92 44 B4 D5                     | 2222 En3 G3B3C4 C3 G3B3C4
 93 44 D5 C5+                    | 2222 F3 A3C4 F3 A3C4
 94 44 C5- A4                    | 2222 F3 A3C4 C3 A3C4

 95 211211 A4 r G4 F#4 r G4      | 2222 En3 G3B3C4 C3 G3B3C4
 96 62 B4 A4                     | 2222 En3 G3B3C4 C3 G3B3C4
 97 8 F4+                        | 44 F3A3 C4Eb4
 98 4112 F4- D5F5 D5F5 r         | 44 B3D4 F3C4
 99 112112 D5G5 D5G5 r D5F5 D5F5 r | 2222 B2B3 F3B3D4 F3B3D4 F3B3D4

100 112112 D5B5 D5B5 r D5C6 D5C6 r | 2222 B2B3 F3B3D4 F3B3D4 F3B3D4
101 1124 E5B5 E5B5 r E5A5+       | 2222 F2F3 E3F3A3 E3F3A3 E3F3A3
102 431 E5A5- E5A5 B5            | 2222 F2F3 E3F3A3 F2F3 E3F3A3
103 112112 E5A5 E5A5 r E5G5 E5G5 r | 2222 F2F3 E3F3A3 E3F3A3 E3F3A3
104 112112 E5G5 E5G5 r E5A5 E5A5 r | 2222 F2F3 E3F3A3 E3F3A3 E3F3A3

105 1124 D5G5 D5G5 r D5F5+       | 2222 B2B3 F3B3D4 F3B3D4 F3B3D4
106 4112 D5F5- D5F5 D5F5 r       | 2222 B2B3 F3B3D4 B2B3 F3B3D4
107 112112 D5G5 D5G5 r D5F5 D5F5 r | 2222 B2B3 F3B3D4 F3B3D4 F3B3D4
108 112112 D5B5 D5B5 r F5D6 F5D6 r | 2222 B2B3 F3B3D4 Bn2 D3F3G3
109 1124 F5D6 F5D6 r E5C6+       | 2222 C3 E3G3C4 E3G3C4 E3G3C4

110 4112 E5C6- D5B5 D5B5 r       | 2222 E3 G3C4 E3 G3C4
111 112112 D5B5 D5B5 r C5A5 C5A5 r | 2222 F2F3 F3C4E4 F3 C4E4
112 112112 F5D6 F5D6 r E5C6 E5C6 r | 2222 F3 C4E4 F3 C4E4
113 44 D5B5 D5F5B5               | 44 B3D4 B2B3
114 44 D5F5B5 r                  | 44 B2B3 r
"""

PAGES = (1, 33, 65, 90)
SYSTEMS = (1, 6, 12, 19, 26, 33, 39, 45, 52, 58,
           65, 70, 75, 80, 85, 90, 95, 100, 105, 110)
DYNAMICS = {1:'p', 33:'f', 37:'p', 41:'f', 45:'p', 49:'f',
            53:'p', 57:'f', 61:'p', 83:'p', 98:'mf', 113:'f'}
# (start bar, offset in sixteenths, end bar, offset, type)
WEDGES = [(35,0,36,0,'crescendo'), (42,0,43,7,'crescendo'),
          (46,2,47,7,'crescendo'), (51,0,52,0,'crescendo'),
          (58,1,59,7,'crescendo'), (62,1,63,7,'crescendo'),
          (84,0,85,6,'crescendo'), (87,3,88,5,'crescendo'),
          (91,0,92,4,'crescendo'), (94,3,95,3,'crescendo'),
          (97,0,98,0,'diminuendo'), (108,4,109,4,'crescendo'),
          (110,0,110,8,'diminuendo')]
SLURS = {(16,1,1):'start', (16,1,2):'stop', (25,2,1):'start', (25,2,3):'stop'}
# Indices of principal notes sharing each beam. The sixteenth rests
# under the long primary beams are deliberately left without stems.
BEAMS = {'211211':[(0,2,3,5)], '2114':[(0,2)], '4211':[(1,3)],
         '2222':[(0,1,2,3)], '431':[(1,2)], '31':[(0,1)],
         '112112':[(0,1),(3,4)], '1124':[(0,1)], '4112':[(1,2)]}
TYPES = {0:'eighth', 1:'16th', 2:'eighth', 3:'eighth',
         4:'quarter', 6:'quarter', 8:'half'}
ACC = {'#':(1,'sharp'), 'b':(-1,'flat'), 'n':(0,'natural')}
PITCH = re.compile(r'([A-G])([#nb]?)([2-6])')


def check(condition, message):
    if not condition:
        raise ValueError(message)


def add(parent, tag, value=None, **attrs):
    el = ET.SubElement(parent, tag, attrs)
    if value is not None:
        el.text = str(value)
    return el


def direction(m, kind, value, offset=0, **attrs):
    d = add(m, 'direction', placement='below' if kind != 'words' else 'above')
    dt = add(d, 'direction-type')
    if kind == 'dynamics':
        add(add(dt, kind), value)
    elif kind == 'wedge':
        add(dt, kind, type=value, number='1')
    else:
        add(dt, kind, value, **attrs)
    if offset:
        add(d, 'offset', offset)
    add(d, 'staff', 1)
    return d


def marks(m, bar):
    if bar == 1:
        direction(m, 'words', 'Galop.', **{'font-weight':'bold','font-size':'15'})
    if bar == 65:
        direction(m, 'words', 'Trio.', **{'font-weight':'bold','font-size':'15'})
        direction(m, 'words', '“I’D CHOOSE TO BE A DAISY.”', **{'font-size':'10'})
        direction(m, 'words', '8va ad lib.', **{'font-style':'italic'})
    if bar == 114:
        d = direction(m, 'words', 'Galop D.C.', **{'font-style':'italic',
                                                   'font-weight':'bold'})
        d.set('placement', 'below')
    if bar in DYNAMICS:
        direction(m, 'dynamics', DYNAMICS[bar], 6 if bar == 98 else 0)
    for start, a, end, b, shape in WEDGES:
        if bar == start:
            direction(m, 'wedge', shape, a)
        if bar == end:
            direction(m, 'wedge', 'stop', b)


def barline(m, side, style, ending=None, repeat=None):
    line = add(m, 'barline', location=side)
    add(line, 'bar-style', style)
    if ending:
        number, kind = ending
        add(line, 'ending', number=str(number), type=kind)
    if repeat:
        add(line, 'repeat', direction=repeat)


def staff(m, bar, hand, source):
    rhythm, *groups = source.split()
    check(len(rhythm) == len(groups), (bar, hand, source))
    beats = sum(map(int, rhythm))
    check(beats == (4 if bar in (64,65) else 8), (bar, hand, beats))
    changes = {}
    flats = 'B' if bar < 65 else 'BE'
    for i, (width, group) in enumerate(zip(rhythm, groups)):
        width = int(width)
        name = group.rstrip('+->')
        tones = PITCH.findall(name) if name != 'r' else [None]
        check(name == 'r' or ''.join(''.join(x) for x in tones) == name, source)
        tie = 'start' if '+' in group else 'stop' if '-' in group else None
        for j, tone in enumerate(tones):
            n = add(m, 'note')
            if not width:
                add(n, 'grace', slash='yes')
            if j:
                add(n, 'chord')
            if tone:
                step, sign, octv = tone
                if sign:
                    changes[step,octv] = ACC[sign][0]
                alt = changes.get((step,octv), -int(step in flats))
                pitch = add(n, 'pitch')
                add(pitch, 'step', step)
                if alt:
                    add(pitch, 'alter', alt)
                add(pitch, 'octave', octv)
            else:
                add(n, 'rest')
            if width:
                add(n, 'duration', width)
            if tie:
                add(n, 'tie', type=tie)
            add(n, 'voice', hand)
            add(n, 'type', TYPES[width])
            if width in (3,6):
                add(n, 'dot')
            if tone and sign:
                add(n, 'accidental', ACC[sign][1])
            if tone:
                # Both hands predominantly stem down. Preserve up-stem
                # low treble groups even where the beam crosses the middle.
                up = hand == 1 and (rhythm == '211211' or bar in (15,31,65)
                                   or width == 0
                                   or (name == 'B4' and bar in (68,69,78,80,81,82,96))
                                   or (name in ('A4','G4','F4',
                                   'En4','Eb4','D4','C4','F#4') and
                                   rhythm != '2222' and not (width < 4 and bar < 65)))
                add(n, 'stem', 'up' if up else 'down')
            add(n, 'staff', hand)
            if not j:
                for indices in BEAMS.get(rhythm, []):
                    if i in indices:
                        pos = ('begin' if i == indices[0] else
                               'end' if i == indices[-1] else 'continue')
                        add(n, 'beam', pos, number='1')
                        if width == 1:
                            second = pos if all(rhythm[k]=='1' for k in indices) else 'backward hook'
                            add(n, 'beam', second, number='2')
            slur = SLURS.get((bar,hand,i)) if not j else None
            if tie or slur or '>' in group:
                nt = add(n, 'notations')
                if tie:
                    add(nt, 'tied', type=tie)
                if slur:
                    add(nt, 'slur', type=slur, number='1')
                if '>' in group:
                    add(add(nt, 'articulations'), 'accent', placement='above')
    return beats


def write_xml():
    root = ET.Element('score-partwise', version='4.0')
    add(add(root, 'work'), 'work-title', TITLE)
    add(root, 'movement-title', TITLE)
    ident = add(root, 'identification')
    add(ident, 'creator', COMPOSER, type='composer')
    add(ident, 'source', 'Wm. A. Pond & Co., New York, 1870. Plate 7976, pp. 3–6.')
    defaults = add(root, 'defaults')
    scale = add(defaults, 'scaling')
    add(scale, 'millimeters', 7)
    add(scale, 'tenths', 40)
    sp = add(add(root, 'part-list'), 'score-part', id='P1')
    add(sp, 'part-name', 'Piano')
    add(add(sp, 'score-instrument', id='P1-I1'), 'instrument-name', 'Piano')
    midi = add(sp, 'midi-instrument', id='P1-I1')
    add(midi, 'midi-channel', 1)
    add(midi, 'midi-program', 1)
    part = add(root, 'part', id='P1')
    for row in SCORE.splitlines():
        if not row.strip():
            continue
        num, music = row.split(maxsplit=1)
        bar = int(num)
        upper, lower = music.split('|')
        m = add(part, 'measure', number=num)
        if bar in (64,65):
            m.set('implicit','yes')
        if bar in SYSTEMS and bar != 1:
            add(m, 'print', **{'new-page' if bar in PAGES else 'new-system':'yes'})
        if bar == 66:
            barline(m,'left','heavy-light',repeat='forward')
        if bar in (81,82):
            barline(m,'left','regular' if bar == 81 else 'none',(bar-80,'start'))
        if bar in (1,65):
            a = add(m, 'attributes')
            add(a, 'divisions', 4)
            add(add(a,'key'), 'fifths', -1 if bar==1 else -2)
            t = add(a,'time')
            add(t,'beats',2)
            add(t,'beat-type',4)
            if bar == 1:
                add(a,'staves',2)
                for k, (sign,line) in enumerate([('G',2),('F',4)],1):
                    clef = add(a,'clef',number=str(k))
                    add(clef,'sign',sign)
                    add(clef,'line',line)
        marks(m,bar)
        length = staff(m,bar,1,upper)
        add(add(m,'backup'),'duration',length)
        staff(m,bar,2,lower)
        if bar == 64:
            barline(m,'right','light-light')
        if bar == 81:
            barline(m,'right','light-heavy',(1,'stop'),'backward')
        if bar == 82:
            barline(m,'right','regular',(2,'discontinue'))
        if bar == 114:
            barline(m,'right','light-heavy')
    ET.indent(root)
    header = ('<?xml version="1.0" encoding="UTF-8"?>\n'
              '<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 4.0 Partwise//EN" '
              '"http://www.musicxml.org/dtds/partwise.dtd">\n')
    XML.write_bytes(header.encode() + ET.tostring(root,encoding='utf-8') + b'\n')

# MIDI is made from the saved partwise file. This reader covers the notation
# used above (one voice on each staff, one slashed grace and simple repeats).
PPQ = 480
BPM = 144
STEP = PPQ // 4


def read_bar(m):
    number = int(m.get('number'))
    cursor = 0
    ends = {1:0, 2:0}
    notes = []
    controls = []
    expected = 4 if number in (64,65) else 8
    for el in m:
        if el.tag == 'direction':
            at = cursor + int(el.findtext('offset','0'))
            d = el.find('direction-type')
            if d.find('dynamics') is not None:
                controls.append((at, d.find('dynamics')[0].tag))
            if d.find('wedge') is not None:
                controls.append((at, d.find('wedge').get('type')))
        elif el.tag == 'backup':
            check(cursor == int(el.findtext('duration')) == expected, ('backup',number))
            cursor = 0
        elif el.tag == 'note':
            s = int(el.findtext('staff'))
            dur = int(el.findtext('duration','0'))
            check(TYPES[dur] == el.findtext('type') and
                  (el.find('dot') is not None) == (dur in (3,6)) and
                  (el.find('grace') is not None) == (dur == 0), ('value',number,s))
            if el.find('chord') is None:
                check(cursor == ends[s], ('position',number,s))
                onset = cursor
                cursor += dur
                ends[s] = cursor
            else:
                check(cursor == onset + dur == ends[s], ('chord',number,s))
            p = el.find('pitch')
            if p is None:
                check(el.find('rest') is not None, ('missing rest',number))
                continue
            key = (int(p.findtext('octave')) + 1) * 12 + \
                  'C D EF G A B'.index(p.findtext('step')) + int(p.findtext('alter','0'))
            tie = el.find('tie')
            notes.append((s,onset,dur,key,tie.get('type') if tie is not None else None,
                          el.find('notations/articulations/accent') is not None))
    check(ends[1] == ends[2] == cursor == expected, ('bar length',number,ends))
    return cursor, notes, controls


def read_score():
    doc = ET.parse(XML)
    measures = doc.findall('part/measure')
    check([m.get('number') for m in measures] == list(map(str,range(1,115))), 'bar sequence')
    bars = {}
    endings = {}
    repeats = {}
    for i,m in enumerate(measures,1):
        if m.find('attributes') is not None:
            meter = (m.findtext('attributes/time/beats'),m.findtext('attributes/time/beat-type'))
            fifths = int(m.findtext('attributes/key/fifths'))
            check(m.findtext('attributes/divisions') == '4', 'divisions')
        check(meter == ('2','4') and fifths == (-1 if i<65 else -2), ('signature',i))
        for e in m.findall('barline/ending'):
            endings.setdefault(int(e.get('number')),[]).append((i,e.get('type')))
        for rep in m.findall('barline/repeat'):
            repeats[rep.get('direction')] = i
        bars[i] = read_bar(m)
    check(endings == {1:[(81,'start'),(81,'stop')],2:[(82,'start'),(82,'discontinue')]},
          'voltas')
    check(repeats == {'forward':66, 'backward':81}, 'repeat signs')
    check(measures[-1].findtext('direction/direction-type/words') == 'Galop D.C.', 'D.C.')
    check(sum(b[0] for b in bars.values()) == 226*4, 'written length')
    # On the return, stop at the double bar preceding the Trio pickup.
    order = [*range(1,repeats['backward']+1),
             *range(repeats['forward'],endings[1][0][0]),
             *range(endings[2][0][0],115), *range(1,65)]
    return bars, order


def vlq(n):
    check(0 <= n < 2**28,'MIDI delta')
    data = [n & 127]
    while n > 127:
        n >>= 7
        data.append(128 | n & 127)
    return bytes(reversed(data))


def meta(kind, data):
    if isinstance(data,str):
        data = data.encode('ascii')
    return bytes([255,kind])+vlq(len(data))+data


def track(events, end):
    buf = bytearray()
    last = 0
    for t, priority, event in sorted(events):
        buf.extend(vlq(t-last)+event)
        last = t
    buf.extend(vlq(end-last)+meta(47,b''))
    return b'MTrk'+pack('>I',len(buf))+buf


def write_midi():
    bars, order = read_score()
    conductor = [(0,0,meta(3,TITLE+' - '+COMPOSER)),
                 (0,1,meta(81,round(60000000/BPM).to_bytes(3,'big'))),
                 (0,2,meta(88,bytes([2,2,24,8])))]
    now = 0
    timeline = []
    changes = []
    levels = {'p':58, 'mf':78, 'f':94}
    ramp = None
    for i,bar in enumerate(order):
        size, notes, controls = bars[bar]
        if bar in (1,65):
            conductor.append((now,3,meta(89,pack('bb',-1 if bar==1 else -2,0))))
        if bar in (1,65,66,81,82,83):
            label = {1:'Galop D.C.' if i else 'Galop',65:'Trio pickup',
                     66:'Trio, pass 1' if i==65 else 'Trio, pass 2',
                     81:'First ending',82:'Second ending',83:'Continuation'}[bar]
            conductor.append((now,4,meta(6,label)))
        for at,kind in controls:
            t = now + STEP*at
            if kind in levels:
                changes.append((t,levels[kind],False))
            elif kind == 'stop':
                check(ramp is not None and ramp[0]<t,('hairpin',bar))
                target = changes[-1][1]+(14 if ramp[1]=='crescendo' else -14)
                changes.append((t,min(112,max(46,target)),True))
                ramp = None
            else:
                check(ramp is None, ('overlapping hairpins',bar))
                ramp = (t,kind)
                changes.append((t,changes[-1][1],False))
        timeline.append((now,bar,notes))
        now += size*STEP
    check(ramp is None and now == 383*PPQ and len(order)==193, 'performed form')

    def velocity(t):
        for i,(at,val,linear) in enumerate(changes):
            if t < at:
                prev,old,_ = changes[i-1]
                return round(old+(val-old)*(t-prev)/(at-prev)) if linear else old
        return changes[-1][1]

    spans = {1:[],2:[]}
    pending = {}
    for base,bar,notes in timeline:
        for s,start,dur,p,tie,accent in notes:
            t = base + start*STEP
            end = t + dur*STEP
            if not dur:  # take a 32nd from the preceding quarter
                check(spans[s][-1][1]==t and bar==16, 'grace placement')
                t -= STEP//2
                spans[s][-1][1] = t
            k = (s,p)
            if tie == 'stop':
                prior = pending.pop(k)
                check(prior[1]==t,('noncontiguous tie',bar,k))
                prior[1] = end
            else:
                check(k not in pending, ('unresolved tie',bar,k))
                v = velocity(t) + (9 if accent else 0) - (10 if s==2 else 0)
                span = [t,end,p,v]
                spans[s].append(span)
                if tie == 'start':
                    pending[k] = span
    check(not pending,'open tie')
    tracks = [track(conductor,now)]
    for hand,part in spans.items():
        channel = hand-1
        events = [(0,0,meta(3,'Piano '+('RH' if hand==1 else 'LH'))),
                  (0,1,bytes([192+channel,0]))]
        previous = {}
        for t,off,p,v in part:
            check(previous.get(p,0)<=t<off<=now and 0<v<128, ('MIDI note',t,off,p,v))
            previous[p] = off
            events.append((t,3,bytes([144+channel,p,v])))
            events.append((off,2,bytes([128+channel,p,0])))
        tracks.append(track(events,now))
    MID.write_bytes(b'MThd'+pack('>IHHH',6,1,len(tracks),PPQ)+b''.join(tracks))
    print('114 measures on each staff, 226 written quarters, 193 performed measures,')
    print('383 performed quarters, MIDI attacks:',*[len(p) for p in spans.values()])


if __name__ == '__main__':
    write_xml()
    write_midi()

#!/usr/bin/env python3
"""Hand edition of Braham's Picadilly Galop. Run from any directory."""
from collections import Counter
from copy import deepcopy
import csv
import json
from fractions import Fraction
from pathlib import Path
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

import mido
import music21 as m21

HERE = Path(__file__).resolve().parent
XML = HERE / 'picadilly-galop-combined.musicxml'
MID = HERE / 'transcription.mid'
DIV = 12
BPM = 132
# Measure, treble (as on the staff), rhythm | bass, rhythm.
# Pitches in a chord touch. Key signature applies to unmarked letters.
# Local alterations are explicit on EVERY occurrence, even within the bar.
# 1/2/3/4/6/8 count sixteenths, t = triplet eighth, g = grace 16th,
# u = small eighth, s = slashed eighth. R = rest. One line per bar.
DATA = """
# 002, system 1
1 E4E5 F4F5 G4G5 A4A5 A#4A#5 31ttt | E2E3 F2F3 G2G3 A2A3 A#2A#3 31ttt
2 B4B5 B#4B#5 C5C6 D5D6 C5C6 ttt31 | B2B3 B#2B#3 C3C4 D3D4 C3C4 ttt31
3 D5D6 C5C6 D5D6 C5C6 3131 | E3G3B3 Fn3G3B3 44
4 D5D6 R E5E6 E5 2222 | E3G3B3 R E3E4 R 2222
# 002, system 2 (pickup above)
5 D#5 E5 F5 G5 2222 | B3 D4E4G4 B3 D4E4G4 2222
6 A5 G5 A5 B5 2222 | A3 C4E4A4 C4E4A4 C4E4A4 2222
7 B#5 C6 D6 C6 3131 | G3 B3C4E#4 G3 B3C4E#4 2222
8 C6 C6 62 | F3 A3C4F4 A3C4F4 A3C4F4 2222
9 C6 B5 B5 C6 2222 | D3 F3B3D4 D3 F3B3D4 2222
# 002, system 3
10 B5 A5 A5 G5 2222 | E3 A3C4 A3C4 A3C4 2222
11 G5 F5 G5 A5 2222 | F3 A3B3D#4 A3B3D#4 A3B3D#4 2222
12 A#5 B5 C6 B5 An5 G5 F5 E5 11111111 | E3G3B3E4 D4E4G4 44
13 D#5 E5 F5 G5 2222 | B3 D4E4G4 B3 D4E4G4 2222
14 A5 G5 A5 B5 2222 | A3 C4E4A4 C4E4A4 C4E4A4 2222
15 C6 G5 B5 A5 3131 | G3 B3C4E#4 D#3 B3C4 2222
# 002, system 4
16 F5 F4F5 62 | F3 A3C4 A3C4 A3C4 2222
17 F4F5 F4F5 G4G5 A4A5 2222 | D#3 F3A3Cn4 D#3 F3A3Cn4 2222
18 A4A5 E4E5 E4E5 242 | E3 A3C#4 A3C#4 A3C#4 2222
19 D#4D#5 E4E5 F4F5 G4G5 2222 | E3 B3Dn4 B3Dn4 B3Dn4 2222
20 A4A5 R C5A5 R 2222 | A3C4 R A3C4E4 R 2222
# 003, system 1
21 G5 Fx5 G5 C6 B5 4gg31 | E3 G3B3E4 E3 G3B3E4 2222
22 G5 B4 E5 314 | E3 G3B3E4 G3B3E4 G3B3E4 2222
23 F5 E#5 F5 B5 A5 4gg22 | A3 C4F4 A3 C4F4 2222
24 F5 A4 C5 314 | A3 C4F4 C4F4 C4F4 2222
25 D5B5 E5B5 E#5B5 F5B5 2222 | F3 A3B3D#4 A3B3D#4 A3B3D#4 2222
26 G5B5 R F5B5 R 2222 | F3 A3B3D#4 F3 A3B3D#4 2222
# 003, system 2
27 E5G5 E5A5 E5A#5 E5B5 2222 | E3 G3B3E4 G3B3E4 G3B3E4 2222
28 E5C6 R E5B5 R 2222 | E3 Gn3Bb3E4 E3 G#3Bn3E4 2222
29 G5 Fx5 G5 C6 B5 4gg31 | E3 G3B3E4 E3 G3B3E4 2222
30 G5 B4 E5 314 | E3 G3B3E4 G3B3E4 G3B3E4 2222
31 F5 E#5 F5 D6 C6 4gg31 | A3 C4F4 A3 C4F4 2222
# 003, system 3
32 A5 C5 F5 E5 3131 | A3 C4F4 C4F4 C4F4 2222
33 D#5B5 E5B5 F5B5 Fx5B5 2222 | F3A3B3D#4 F3A3B3D#4 F3A3B3D#4 F3A3B3D#4 2222
34 E5G5 E5A5 E5A#5 E5B5 2222 | E3G3B3E4 E3G3B3E4 E3G3B3E4 E3G3B3E4 2222
35 A5B#5 A5C6 A5D6 A5D#6 2222 | F3A3B3D4 F3A3B3D4 F3A3B3D4 F3A3B3D4 2222
36 G5E6 R G5E6 R 2222 | E3G3B3E4 R E3G3B3E4 R 2222
37 G5E6 E5 E5 E5 E5 21122 | E3G3B3E4 E4 E4 E4 R 21122
# 003, system 4 (pickup above)
38 D#5 E5 F5 G5 2222 | B3 D4E4G4 B3 D4E4G4 2222
39 A5 G5 A5 B5 2222 | A3 C4E4A4 C4E4A4 C4E4A4 2222
40 B#5 C6 D6 C6 3131 | G3 B3C4E#4 G3 B3C4E#4 2222
41 C6 C6 62 | F3 A3C4F4 A3C4F4 A3C4F4 2222
42 C6 B5 B5 C6 2222 | D3 F3B3D4 D3 F3B3D4 2222
# 003, system 5
43 B5 A5 A5 G5 2222 | E3 A3C4 E3 A3C4 2222
44 G5 F5 G5 A5 3131 | F3 A3B3D#4 F3 A3B3D#4 2222
45 A#5 B5 C6 B5 An5 G5 F5 E5 11111111 | E3G3B3E4 D4E4G4 44
46 D#5 E5 F5 G5 2222 | B3 D4E4G4 B3 D4E4G4 2222
47 A5 G5 A5 B5 3131 | A3 C4E4A4 C4E4A4 C4E4A4 2222
# 003, system 6
48 C6 G5 B5 A5 3131 | G3 B3C4E#4 D#3 B3C4 2222
49 F5 F4F5 62 | F3 A3C4 A3C4 A3C4 2222
50 F4F5 F4F5 G4G5 A4A5 2222 | D#3 F3A3Cn4 D#3 F3A3Cn4 2222
51 A4A5 E4E5 E4E5 242 | E3 A3C#4 A3C#4 A3C#4 2222
52 D#4D#5 E4E5 F4F5 G4G5 2222 | E3 B3Dn4 E3 B3Dn4 2222
53 A4A5 4 | A3C4 4
# 004, system 1
54 A4A5 B4B5 22 | A3A4 B3B4 22
55 A4A5 A4A5 A4B5 422 | A3A4 A2A3 B2B3 422
56 A4A5 A3A4 B3B4 422 | A2A3 A1A2 B1B2 422
57 A3A4 R A4C5E5A5 R 2222 | A1A2 R A3C4E4 R 2222
58 R F5 A5 G5 42u2 | R R 44
59 F5 R E5 224 | A2A3 G3A3C4 G3A3C4 G3A3C4 2222
# 004, system 2
60 E5 E5 G5 F5 42u2 | E3 G3A3C4 E3 G3A3C4 2222
61 E5 R D5 224 | D3 F3A3D4 F3A3D4 F3A3D4 2222
62 D5 F5 A5 G5 42u2 | D3 F3A3D4 D3 F3A3D4 2222
63 F5 C5C6 B4B#5 431 | A#3 C4E4F4 C4E4F4 C4E4F4 2222
64 C5C6 F5 A5 G5 42u2 | A#3 C4E4F4 C4E4F4 C4E4F4 2222
65 F5 B4B5 C5C6 422 | B3 D4F4 D4F4 D4F4 2222
# 004, system 3
66 D5D6 F5 A5 G5 42u2 | B3 D4F4 F3 B3D4 2222
67 E5 R B4 224 | G3 B3E4 B3E4 B3E4 2222
68 B4 E5 G5 F5 42s2 | G3 B3E4 G3 B3E4 2222
69 D5 R A4 224 | A3 D4F4 D4F4 D4F4 2222
70 A4 D5 E5 422 | A3 D4F4 A3 D4F4 2222
71 D5 C5 B4 422 | A2 G3A3C4 G3A3C4 G3A3C4 2222
# 004, system 4
72 C5 A4 E5 422 | E3 G3A3C4 G3A3C4 G3A3C4 2222
73 D5 8 | D3F3A3D4 A2A3 F2F3 422
74 F5D6 R 44 | D2D3 R 44
75 F4F5 G#4G#5 A#4A#5 B4B5 3131 | A#3 C4E4F4 F3 C4E4F4 2222
76 C5C6 D5D6 E5E6 C5C6 3131 | A#3 C4E4F4 F3 C4E4F4 2222
# 004, system 5
77 B4B5 C5C6 D5D6 E5E6 3131 | B3 D4F4 F3 D4F4 2222
78 E#5E#6 F5F6 G5G6 F5F6 3131 | B3 D4F4 D4F4 D4F4 2222
79 C6 F6 F5 224 | C3 E3F3A#3 E3F3A#3 E3F3A#3 2222
80 A#5 F6 C6 F6 2222 | C3 E3F3A#3 C3 E3F3A#3 2222
81 D6 F6 B5 224 | B2 D3F3B3 D3F3B3 D3F3B3 2222
# 005, system 1
82 R 8 | D3D4 F3F4 B2B3 224
83 F4F5 G#4G#5 A#4A#5 B4B5 3131 | A#3 C4E4F4 F3 C4E4F4 2222
84 C5C6 D5D6 E5E6 C5C6 3131 | A#3 C4E4F4 F3 C4E4F4 2222
85 B3B4 C4C5 D4D5 E4E5 3131 | B3 D4F4 F3D4F4 D4F4 2222
86 E#4E#5 F4F5 G4G5 F4F5 3131 | B3 D4F4 D4F4 D4F4 2222
# 005, system 2
87 E#4E#5 F4F5 G#4G#5 A4A5 3131 | G#3 B3C4E#4 G#3 B3C4E#4 2222
88 B4B5 C5C6 D5D6 B4B5 3131 | G#3 B3C4E#4 G#3 B3C4E#4 2222
89 A4A5 C5C6 F4F5 224 | F3 A3C4F4 A3C4F4 A3C4F4 2222
90 R 8 | A2A3 C3C4 F2F3 224
91 A4C5E5G5 4 | A3C4E4 4
92 A4C5E5G5 F5F6 G5G6 422 | A3C4E4 R 44
# 005, system 3
93 F5F6 R E5E6 F5 G5 A5 221111 | A2A3 G3A3C4E4 G3A3C4E4 G3A3C4E4 2222
94 B5 R E5E6 F5F6 2222 | A2 G3A3C4E4 A2 G3A3C4E4 2222
95 E5E6 R D5D6 E5 F5 G5 221111 | D3 F3A3D4F4 A3D4F4 A3D4F4 2222
96 A5 R F5F6 G5G6 2222 | D3 A3D4F4 D3 A3D4F4 2222
97 F5F6 G#5 A#5 B5 C6 B#5 111122 | A#2A#3 A#3C4F4 A#3C4F4 A#3C4F4 2222
# 005, system 4
98 C5C6 D5 E5 E#5 F5F6 G5G6 111122 | A#2 A3C4F4 A#2 A3C4F4 2222
99 F5F6 G5 A5 A#5 B4B5 C5C6 111122 | B2B3 B3D4F4 B3D4F4 B3D4F4 2222
100 D5D6 F5 B5 D6 F5F6 G5G6 111122 | B2 B3D4F4 B2 B3D4F4 2222
101 E5E6 E5B5 F5 G5 A5 41111 | G3 B3E4 B3E4 B3E4 2222
102 B5 E5E6 F5F6 422 | G3 B3E4 G3 B3E4 2222
# 005, system 5
103 D5D6 D5A5 E5 F5 G5 41111 | A2A3 A3D4F4 A3D4F4 A3D4F4 2222
104 A5 D5D6 E5E6 422 | A2 A3D4F4 A2 A3D4F4 2222
105 D5D6 C5C6 B4B5 422 | A2A3 E3G3A3C4 E3G3A3C4 E3G3A3C4 2222
106 C5C6 A4A5 E5E6 422 | A2 E3G3A3C4 A2 E3G3A3C4 2222
107 F5D6 D5 F5D6 D5 F5D6 D5 F5D6 D5 11111111 | D3F3A3D4 A2A3 F2F3 422
108 D5F5D6 R 44 | D2D3 R 44
"""

KEYS = {1: 3, 21: 4, 38: 3, 54: 2}
SHORT = {53, 54, 91}
PAGES = {21, 54, 82}
SYSTEMS = {5, 10, 16, 27, 32, 38, 43, 48, 60, 66, 72, 77, 87, 93, 98, 103}
# Event coordinates are (measure, zero-based index including graces).
OCTAVES = [((16, 1), (20, 2)), ((49, 1), (53, 0)), ((54, 0), (55, 0)),
           ((85, 0), (89, 2))]
SLURS = [((m, 0), (m, 7)) for m in (12, 45)]
SLURS += [((m, 0), (m, 3)) for m in (21, 23, 29, 31)]
SLURS += [((68, 2), (68, 3)), ((93, 2), (94, 0)), ((95, 2), (96, 0)),
          ((97, 0), (97, 4)), ((98, 0), (98, 4)), ((100, 0), (100, 4)),
          ((101, 1), (102, 0)), ((103, 1), (104, 0))]
DYNAMICS = {(1, 0): 'f', (4, 3): 'p', (21, 0): 'f', (54, 0): 'f',
            (59, 0): 'p', (93, 0): 'ff'}
TRILLS = {21, 23, 29, 31}
DUR = dict(zip('123468tgus', [3, 6, 9, 12, 18, 24, 4, 0, 0, 0]))
NAMES = dict(zip('123468tgus', ['16th', 'eighth', 'eighth', 'quarter',
                               'quarter', 'half', 'eighth', '16th', 'eighth', 'eighth']))
ALTER = {'#': 1, 'b': -1, 'x': 2, 'n': 0}
ACC = {1: 'sharp', -1: 'flat', 2: 'double-sharp', 0: 'natural'}


def read_bars():
    bars = {}
    for line in DATA.strip().splitlines():
        if line.startswith('#'):
            continue
        number, line = line.split(maxsplit=1)
        m = int(number)
        assert m == len(bars) + 1
        bars[m] = []
        for side in line.split('|'):
            *notes, rhythm = side.split()
            events = list(zip(notes, rhythm, strict=True))
            assert sum(DUR[d] for d in rhythm) == DIV * (1 if m in SHORT else 2), m
            bars[m].append(events)
        assert len(bars[m]) == 2
    assert len(bars) == 108
    return bars


def add(parent, tag, value=None, **attrs):
    node = ET.SubElement(parent, tag, {k.replace('_', '-'): str(v) for k, v in attrs.items()})
    if value is not None:
        node.text = str(value)
    return node


def heading():
    root = ET.Element('score-partwise', version='4.0')
    add(add(root, 'work'), 'work-title', 'Picadilly Galop')
    add(root, 'movement-title', 'Picadilly Galop')
    ident = add(root, 'identification')
    add(ident, 'creator', 'John J. Braham', type='composer')
    add(ident, 'creator', 'John Braham', type='arranger')
    add(ident, 'source', 'Picadilly Galop (1872), scans 002–005, plate 139')
    defaults = add(root, 'defaults')
    scale = add(defaults, 'scaling')
    add(scale, 'millimeters', 7)
    add(scale, 'tenths', 40)
    layout = add(defaults, 'page-layout')
    add(layout, 'page-height', 1697)
    add(layout, 'page-width', 1200)
    margins = add(layout, 'page-margins', type='both')
    for side in ('left', 'right', 'top', 'bottom'):
        add(margins, side + '-margin', 65)
    credit = add(root, 'credit', page=1)
    add(credit, 'credit-type', 'title')
    add(credit, 'credit-words', 'Picadilly Galop', default_x=600, default_y=1600,
        justify='center', valign='top', font_size=24, font_weight='bold')
    credit = add(root, 'credit', page=1)
    add(credit, 'credit-type', 'arranger')
    add(credit, 'credit-words', 'Arr. by John Braham  ·  1872', default_x=1135,
        default_y=1530, justify='right', valign='top', font_size=12)
    part = add(add(root, 'part-list'), 'score-part', id='P1')
    add(part, 'part-name', 'Piano')
    add(add(part, 'score-instrument', id='P1-I1'), 'instrument-name', 'Piano')
    midi = add(part, 'midi-instrument', id='P1-I1')
    add(midi, 'midi-channel', 1)
    add(midi, 'midi-program', 1)
    return root, add(root, 'part', id='P1')


def direction(bar, tag, value=None, where='above', **attrs):
    item = add(bar, 'direction', placement=where)
    result = add(add(item, 'direction-type'), tag, value, **attrs)
    add(item, 'staff', 1)
    return result


def markings(bar, pos):
    m, i = pos
    titles = {(1, 0): 'Introduction', (4, 3): 'Galop', (54, 0): 'Trio', (92, 0): 'Coda'}
    if pos in titles:
        direction(bar, 'words', titles[pos], font_weight='bold', font_size=13)
    if pos in DYNAMICS:
        add(direction(bar, 'dynamics', where='below'), DYNAMICS[pos])
    if pos == (58, 1):
        direction(bar, 'segno')
    if pos == (91, 0):
        direction(bar, 'segno', relative_x=28)
    if pos in ((90, 0), (92, 0)):
        direction(bar, 'coda', relative_x=-16)
    if pos in ((74, 1), (108, 1)):
        direction(bar, 'words', 'D.C.' if m == 74 else 'Fine', 'below',
                  font_style='italic', font_weight='bold')
    if pos in [a for a, b in OCTAVES]:
        direction(bar, 'octave-shift', type='down', number=1, size=8)


def barline(bar, m, left):
    ending = {36: 1, 37: 2, 90: 1, 91: 2}.get(m)
    repeat = 'forward' if left and m == 21 else 'backward' if not left and m == 36 else None
    style = None
    if repeat:
        style = 'heavy-light' if left else 'light-heavy'
    elif not left:
        style = {20: 'light-heavy', 53: 'light-heavy', 74: 'light-heavy',
                 89: 'light-light', 90: 'light-heavy', 91: 'heavy', 108: 'light-heavy'}.get(m)
    if not (ending or style):
        return
    node = add(bar, 'barline', location='left' if left else 'right')
    if style:
        add(node, 'bar-style', style)
    if not left and m == 74:
        add(node, 'fermata', type='upright')
    if ending:
        kind = 'start' if left else ('stop' if ending == 1 else 'discontinue')
        add(node, 'ending', number=ending, type=kind)
    if repeat:
        add(node, 'repeat', direction=repeat)


def beams(events, m, staff):
    """Beam ordinary eighths by bar, mixed values by beat, grace pairs separately."""
    if m == 37:
        return [[], ['begin', 'begin'], ['end', 'end'], [], []]
    if staff == 1 and m in (58, 60, 62, 64, 66, 68):
        return [[], ['begin'], [], ['end']]
    pairs = staff == 2 and m in (7, 9, 15, 48, 66, 75, 76, 77, 80, 83, 84, 85,
                                  94, 98, 100, 104, 106)
    groups = []
    tick = 0
    for i, (p, d) in enumerate(events):
        bucket = tick // DIV
        if (not pairs and all(r == '2' for _, r in events)) or (staff == 1 and m in (7, 15, 44)):
            bucket = 0
        if d == 'g':
            bucket = -1
        if p == 'R' or d not in '123tg':
            bucket = None
        if not groups or bucket != groups[-1][0] or bucket is None:
            groups.append((bucket, []))
        groups[-1][1].append(i)
        tick += DUR[d]
    result = [[] for e in events]
    for group, indices in groups:
        if len(indices) < 2 or group is None:
            continue
        for j, i in enumerate(indices):
            result[i].append('begin' if j == 0 else 'end' if i == indices[-1] else 'continue')
            if events[i][1] in '1g':
                prev = j > 0 and events[i-1][1] in '1g'
                nxt = i < indices[-1] and events[i+1][1] in '1g'
                result[i].append(('continue' if nxt else 'end') if prev else
                                 'begin' if nxt else 'backward hook' if j else 'forward hook')
    return result


def pitches(token, m, i, staff):
    if token == 'R':
        return [None]
    key = KEYS[max(n for n in KEYS if n <= m)]
    shift = int(staff == 1 and any(a <= (m, i) <= b for a, b in OCTAVES))
    parts = re.findall(r'([A-G])([#nbx]?)([1-7])', token)
    assert ''.join(''.join(p) for p in parts) == token
    return [(step, ALTER.get(mark, int(step in 'FCGD'[:key])), int(octave) + shift, mark)
            for step, mark, octave in parts]


def tie_type(m, staff, i, step):
    if staff == 2 and m == 3 and step in ('G', 'B'):
        return 'start' if i == 0 else 'stop'
    if staff == 1:
        if m in (59, 61, 67, 69) and i == 2:
            return 'start'
        if m in (60, 62, 68, 70) and i == 0:
            return 'stop'
    return None


def notations(node, m, staff, i, j, d, tie):
    marks = ET.Element('notations')
    if tie:
        add(marks, 'tied', type=tie)
    if not j:
        if d == 't' and i != (3 if m == 1 else 1):
            kind = 'start' if i == (2 if m == 1 else 0) else 'stop'
            add(marks, 'tuplet', type=kind, bracket='no')
        if staff == 1:
            for a, b in SLURS:
                if (m, i) in (a, b):
                    add(marks, 'slur', number=1, type='start' if (m, i) == a else 'stop',
                        placement='above')
            if i == 0 and m in TRILLS:
                add(add(marks, 'ornaments'), 'trill-mark')
            if (m, i) == (108, 1):
                add(marks, 'fermata', type='upright')
        elif (m, i) in ((3, 1), (12, 0), (12, 1)):
            add(add(marks, 'articulations'), 'accent')
        if staff == 2 and (m, i) in ((3, 0), (3, 1)):
            add(marks, 'slur', type='start' if i == 0 else 'stop', placement='below')
    if len(marks):
        node.append(marks)


def event(bar, m, staff, i, event_data, beam, state):
    token, d = event_data
    if staff == 1:
        markings(bar, (m, i))
    for j, pitch in enumerate(pitches(token, m, i, staff)):
        node = add(bar, 'note')
        if not DUR[d]:
            add(node, 'grace', slash='yes' if d == 's' else 'no')
        if j:
            add(node, 'chord')
        tie = None
        accidental = None
        if pitch:
            step, alt, octave, sign = pitch
            p = add(node, 'pitch')
            add(p, 'step', step)
            if alt:
                add(p, 'alter', alt)
            add(p, 'octave', octave)
            tie = tie_type(m, staff, i, step)
            if (sign and (step, octave) not in state) or state.get((step, octave), alt) != alt:
                accidental = ACC[alt]
            state[step, octave] = alt
        else:
            add(node, 'rest', **({'measure': 'yes'} if d == '8' else {}))
        if DUR[d]:
            add(node, 'duration', DUR[d])
        if tie:
            add(node, 'tie', type=tie)
        add(node, 'voice', staff)
        if not (token == 'R' and d == '8'):
            add(node, 'type', NAMES[d])
        if d in '36':
            add(node, 'dot')
        if accidental:
            add(node, 'accidental', accidental)
        if d == 't':
            tm = add(node, 'time-modification')
            add(tm, 'actual-notes', 3)
            add(tm, 'normal-notes', 2)
        if not DUR[d]:
            add(node, 'stem', 'up')
        add(node, 'staff', staff)
        if j == 0:
            for level, text in enumerate(beam, 1):
                add(node, 'beam', text, number=level)
        notations(node, m, staff, i, j, d, tie)
    if staff == 1 and (m, i) in [b for a, b in OCTAVES]:
        direction(bar, 'octave-shift', type='stop', number=1, size=8)


def build(bars):
    root, part = heading()
    for m, hands in bars.items():
        bar = add(part, 'measure', number=m, **({'implicit': 'yes'} if m in SHORT else {}))
        if m in PAGES or m in SYSTEMS:
            add(bar, 'print', **({'new_page': 'yes'} if m in PAGES else {'new_system': 'yes'}))
        barline(bar, m, True)
        if m in KEYS:
            attr = add(bar, 'attributes')
            if m == 1:
                add(attr, 'divisions', DIV)
            key = add(attr, 'key')
            add(key, 'fifths', KEYS[m])
            add(key, 'mode', 'major')
            if m in (1, 54):
                time = add(attr, 'time')
                add(time, 'beats', 2)
                add(time, 'beat-type', 4)
            if m == 1:
                add(attr, 'staves', 2)
                for staff, sign, line in [(1, 'G', 2), (2, 'F', 4)]:
                    clef = add(attr, 'clef', number=staff)
                    add(clef, 'sign', sign)
                    add(clef, 'line', line)
        for staff, events in enumerate(hands, 1):
            state = {}
            if staff == 2:
                add(add(bar, 'backup'), 'duration', sum(DUR[d] for _, d in events))
            for i, (note, beam) in enumerate(zip(events, beams(events, m, staff))):
                if staff == 1 and (m, i) in [(4, 3), (37, 4), (58, 1)]:
                    mid = add(bar, 'barline', location='middle')
                    add(mid, 'bar-style', 'light-light' if m == 58 else 'light-heavy')
                event(bar, m, staff, i, note, beam, state)
            if m == 90 and staff == 1:
                # Visible repeat dots only. No second executable repeat.
                direction(bar, 'words', '∶', default_y=-27, relative_x=-12, font_size=15)
        barline(bar, m, False)
    ET.indent(root, '  ')
    header = ('<?xml version="1.0" encoding="utf-8"?>\n'
              '<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 4.0 Partwise//EN" '
              '"http://www.musicxml.org/dtds/partwise.dtd">\n')
    XML.write_text(header + ET.tostring(root, encoding='unicode') + '\n', encoding='utf-8')

def validate(bars):
    score = m21.converter.parse(XML, forceSource=True)
    assert len(score.parts) == 2
    for staff, part in enumerate(score.parts, 1):
        measures = list(part.getElementsByClass('Measure'))
        assert [x.number for x in measures] == list(bars)
        assert [(k.measureNumber, k.sharps, k.mode) for k in
                part.recurse().getElementsByClass('KeySignature')] == [
                    (m, f, 'major') for m, f in KEYS.items()]
        assert [(t.measureNumber, t.ratioString) for t in
                part.recurse().getElementsByClass('TimeSignature')] == [(1, '2/4'), (54, '2/4')]
        found = set()
        midi = []
        for measure in measures:
            m = measure.number
            measure.editorial.original = m
            tally = 0
            for i, (obj, (token, d)) in enumerate(zip(measure.notesAndRests, bars[m][staff-1],
                                                      strict=True)):
                assert obj.offset == Fraction(tally, DIV), (staff, m, i, obj)
                assert obj.quarterLength == Fraction(DUR[d], DIV), (staff, m, i, obj)
                tally += DUR[d]
                expected = [(x[0], x[1], x[2]) for x in pitches(token, m, i, staff) if x]
                assert [(p.step, int(p.alter), p.octave) for p in obj.pitches] == expected
                chord = [p.midi for p in obj.pitches]
                if chord:
                    assert len(set(chord)) == len(chord)
                    assert max(chord) - min(chord) <= 14, (m, chord)
                    midi.extend(chord)
            if tally != DIV * measure.barDuration.quarterLength:
                found.add(m)
                assert tally == DIV
        assert found == SHORT
        assert min(midi) >= 21 and max(midi) <= 108
        print(f'Staff {staff}: {len(measures)} bars, {len(midi)} heads, '
              f'MIDI {min(midi)}–{max(midi)}, short {sorted(found)}')
    return score


def unfold(score):
    copy = deepcopy(score)
    for part in copy.parts:
        # music21 recognizes even plain "D.C." words as playback instructions.
        for mark in list(part.recurse().getElementsByClass(m21.repeat.RepeatExpression)):
            part.remove(mark, recurse=True)
        for bracket in list(part.getElementsByClass(m21.spanner.RepeatBracket)):
            if bracket.getFirst().number in (90, 91):
                part.remove(bracket)
    expanded = copy.expandRepeats()
    order = [*range(1, 37), *range(21, 36), *range(37, 109)]
    for part in expanded.parts:
        bars = list(part.getElementsByClass('Measure'))
        assert [m.editorial.original for m in bars] == order
        assert part.highestTime == 243
    assert score.highestTime == 213
    print('Expanded Galop only:', len(order), 'bars per hand,', expanded.highestTime, 'quarters')
    return expanded


PPQ = 480


def render_hand(part, channel):
    """Get all pitched events from the expanded music21 staff. Times are integer ticks."""
    spans = []
    held = {}
    velocity = 84
    for bar in part.getElementsByClass('Measure'):
        m = bar.editorial.original
        start = int(bar.offset * PPQ)
        notes = list(bar.notesAndRests)
        for i, obj in enumerate(notes):
            if (m, i) in DYNAMICS:
                velocity = {'p': 60, 'f': 86, 'ff': 100}[DYNAMICS[m, i]]
            if obj.isRest:
                continue
            t = start + round(obj.offset * PPQ)
            end = t + round(obj.quarterLength * PPQ)
            strength = velocity - channel * 10
            if channel and (m, i) in ((3, 1), (12, 0), (12, 1)):
                strength += 8
            if channel == 0 and m in TRILLS and i == 0:
                # Five alternating attacks, then the two engraved closing notes.
                p = obj.pitch.midi
                upper = p + (1 if m in (21, 29) else 2)
                for j in range(5):
                    spans.append([t + j*80, t + (j+1)*80, p if j % 2 == 0 else upper, strength])
                continue
            if obj.duration.isGrace:
                if m in TRILLS:
                    t -= (3-i)*40
                    end = t + 40
                else:
                    t -= 60
                strength -= 8
            elif i+1 < len(notes) and notes[i+1].duration.isGrace:
                end -= 60
            for component in (obj.notes if obj.isChord else [obj]):
                key = component.pitch.midi
                kind = component.tie.type if component.tie else None
                if kind == 'stop':
                    sounding = held.pop(key)
                    assert sounding[1] == t
                    sounding[1] = end
                else:
                    spans.append([t, end, key, strength])
                    if kind == 'start':
                        held[key] = spans[-1]
    assert not held
    return spans


def write_track(mid, items, length):
    track = mido.MidiTrack()
    mid.tracks.append(track)
    prev = 0
    for t, _, msg in sorted(items, key=lambda event: event[:2]):
        track.append(msg.copy(time=t - prev))
        prev = t
    track.append(mido.MetaMessage('end_of_track', time=length - prev))


def write_midi(expanded):
    length = round(expanded.highestTime * PPQ)
    mid = mido.MidiFile(type=1, ticks_per_beat=PPQ)
    meta = mido.MetaMessage
    conductor = [(0, 0, meta('track_name', name='Picadilly Galop - John J. Braham (1872)')),
                 (0, 1, meta('time_signature', numerator=2, denominator=4)),
                 (0, 2, meta('set_tempo', tempo=mido.bpm2tempo(BPM)))]
    for bar in expanded.parts[0].getElementsByClass('Measure'):
        m = bar.editorial.original
        t = round(bar.offset * PPQ)
        if m in KEYS:
            conductor.append((t, 3, meta('key_signature', key={2:'D', 3:'A', 4:'E'}[KEYS[m]])))
        labels = {1:'Introduction', 4:'Galop', 21:'E major', 36:'1.', 37:'2.', 54:'Trio',
                  74:'D.C. (printed only)', 75:'After D.C.', 92:'Coda', 108:'Fine'}
        if m in labels:
            offset = {4:720, 74:480, 108:480}.get(m, 0)
            conductor.append((t + offset, 4, meta('marker', text=labels[m])))
    write_track(mid, conductor, length)
    expected = Counter()
    for channel, part in enumerate(expanded.parts):
        events = [(0, 0, meta('track_name', name=['Piano RH', 'Piano LH'][channel])),
                  (0, 1, mido.Message('program_change', channel=channel, program=0))]
        for t, end, pitch, vel in render_hand(part, channel):
            assert 0 <= t < end <= length
            for tick, order, name, v in [(t, 3, 'note_on', vel), (end, 2, 'note_off', 0)]:
                events.append((tick, order, mido.Message(name, channel=channel, note=pitch, velocity=v)))
            expected[channel, t, end, pitch, vel] += 1
        write_track(mid, events, length)
    mid.save(MID)
    # Load the actual bytes, reconstruct spans and check every attack and release.
    reread = mido.MidiFile(MID)
    actual = Counter()
    for track in reread.tracks:
        tick = 0
        down = {}
        for msg in track:
            tick += msg.time
            if msg.type == 'note_on':
                assert msg.note not in down
                down[msg.note] = (tick, msg.velocity)
            if msg.type == 'note_off':
                t, vel = down.pop(msg.note)
                actual[msg.channel, t, tick, msg.note, vel] += 1
        assert tick == length and not down
    assert actual == expected
    print(f'MIDI verified: {actual.total()} attacks, {reread.length:.3f} seconds')

# These are spot comparisons made *after* entry, never inputs to the score.
COMPARISONS = [
    ('002.mvt1.mxl', '1', 'RH', 'G3 C3+C4 G2 A2 A3',
     'E4+E5 F#4+F#5 G#4+G#5 A4+A5 A#4+A#5',
     'Treble clef, octave heads and triplet 3 visible in the first system'),
    ('002.mvt1.mxl', '3', 'LH', 'G#3+B3 F#3+G#3+B3',
     'E3+G#3+B3 Fn3+G#3+B3', 'Lower head on beat one and natural on beat two'),
    ('002.mvt2.mxl', '5', 'RH', 'D5 E5 F5 G5', 'D#5 E5 F#5 G#5',
     'Local sharp on D and three-sharp signature'),
    ('002.mvt2.mxl', '12', 'RH', 'A#5 B5 C#6 B5 G#5 G#5 F#5 E5',
     'A#5 B5 C#6 B5 A5 G#5 F#5 E5', 'Natural on the first ledger line after B'),
    ('002.mvt2.mxl', '17', 'LH', 'F#2+D#3 D#3 F#3+A3 F#3+A3+C#4',
     'D#3 F#3+A3+C4 D#3 F#3+A3+C4', 'Alternating bass and chords with C natural'),
    ('003.jpg', '21-53', 'both', 'OMR excluded without reading note data',
     'Manual entry, systems 1-6', 'No target duration throughout page 003'),
    ('004.mxl', '54', 'LH', 'A3+A4 D3', 'A3+A4 B3+B4',
     'Both eighths are octaves ascending one staff step'),
    ('004.mxl', '56', 'LH', 'A2+A3 A1 B1+B2', 'A2+A3 A1+A2 B1+B2',
     'The first low eighth has an upper head in the first space'),
    ('004.mxl', '74', 'RH', 'G5+D6', 'F#5+D6 R',
     'Lower head on top line, quarter rest before D.C.'),
    ('004.mxl', '75', 'RH', 'F#5', 'F#4+F#5 G#4+G#5 A#4+A#5 B4+B5',
     'Four dotted-pair octave attacks after the heavy bar'),
    ('005.jpg', '82-108', 'both', 'OMR excluded without reading note data',
     'Manual entry, systems 1-5', 'No target duration throughout page 005'),
]


def write_comparisons():
    with (HERE / 'changes.csv').open('w', encoding='utf-8', newline='') as handle:
        out = csv.writer(handle, lineterminator='\n')
        out.writerow(['source', 'measure', 'staff', 'old_value', 'new_value', 'reason'])
        out.writerows(COMPARISONS)


def project_checks():
    # Use the repository's unmodified scripts. The note edition is also portable.
    folder = next((p / 'ocr' for p in HERE.parents
                   if (p / 'ocr/check_measure_durations.py').is_file()
                   and (p / 'ocr/timing_check.py').is_file()), None)
    if folder is None:
        print('Repository ocr/ unavailable. Skipping the two external reports.')
        return
    result = subprocess.run([sys.executable, str(folder / 'check_measure_durations.py'),
                             XML.name, '--json-out', 'duration-check.json'],
                            cwd=HERE, text=True, stdout=subprocess.PIPE)
    print(result.stdout)
    flags = json.loads((HERE / 'duration-check.json').read_text())['measures']
    assert result.returncode == 1 and flags == sorted(SHORT)
    result = subprocess.run([sys.executable, str(folder / 'timing_check.py'), XML.name],
                            cwd=HERE, text=True, stdout=subprocess.PIPE, check=True)
    rows = list(csv.DictReader(result.stdout.splitlines()))
    assert len(rows) == 108
    for m, row in enumerate(rows, 1):
        end = 1 if m in SHORT else 2
        assert int(row['measure']) == m and row['meter_quarters'] == '2'
        assert row['status'] == ('implicit short' if m in SHORT else 'full')
        assert row['voice_endpoints'] == f'staff 1 voice 1 = {end} | staff 2 voice 2 = {end}'
    (HERE / 'timing-check.csv').write_text(result.stdout, encoding='utf-8')
    print('timing_check.py:', dict(Counter(r['status'] for r in rows)))


EDITION_NOTES = """# Picadilly Galop

John J. Braham · Boston, White & Goullaud, 1872 · plate 139 · piano solo

The cover credits John J. Braham. Page 002 names John Braham as arranger.
Both credits are in the MusicXML. This is a new manual reading of the supplied
public-domain edition. The two files to play or open are
`picadilly-galop-combined.musicxml` and `transcription.mid`.

## Reading order

The MusicXML has **108 written measures** in one piano part with two staves.
The MIDI plays **1–36, 21–35, 37–108**. That is 123 measures, 243 quarter
beats and about 1 minute 50.45 seconds. Measure numbers throughout refer to
the unexpanded XML, counting the short bars. The score stays in 2/4.

| Scan | System ranges, top to bottom | Landmarks |
| --- | --- | --- |
| 002 | 1–4, 5–9, 10–15, 16–20 | Introduction in A major, Galop upbeat at the end of 4 |
| 003 | 21–26, 27–31, 32–37, 38–42, 43–47, 48–53 | Four sharps in the repeated strain, then the written A-major reprise |
| 004 | 54–59, 60–65, 66–71, 72–76, 77–81 | D-major Trio, D.C. at 74, written continuation from 75 |
| 005 | 82–86, 87–92, 93–97, 98–102, 103–108 | Ending figures at 90–91, printed CODA at 92, Fine at 108 |

**The D.C. at m. 74 is not taken.** The next music heard is m. 75 on the
same system. The continuation through m. 91 and the passage actually headed
CODA in mm. 92–108 each sound once. A return to the beginning or a jump
between signs would require a separate interpretation of the form.

## Rebuild and verify

From this directory with Python 3.14 (the version used for verification) run

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python run.py
```

The complete note source is the numbered DATA block in `run.py`. Pitches
there are **written** pitches. The key signature supplies unmarked alterations.
A local accidental is spelled out at each affected occurrence in the data
and printed once per bar and octave as needed. The rhythm codes are defined
above the block. Chords are read bottom to top. The script writes the XML,
reads it back with music21, checks both hands, expands a copy for playback,
writes MIDI with mido and verifies the saved attacks and releases. It also
rewrites this file and `changes.csv`. Editing the score requires editing
the source data in the script.

The build uses the entered data alone. I read all 20 systems
from scans 002–005, including the two pages with blanket Audiveris duration
failures. No notes were imported from OMR. The page 002 and 004 exports served
only as a cross-check. The CSV gives selected discrepancies with those exports
as read by music21, in concert pitch where applicable, plus the exclusion
records for 003 and 005. Spaces separate events,
plus signs join chord tones, and R denotes a rest.

Inside this repository the build also invokes both original checkers and
saves `duration-check.json` and `timing-check.csv`. To reproduce separately
from this directory run

```sh
python ../../../ocr/check_measure_durations.py picadilly-galop-combined.musicxml --json-out duration-check.json
python ../../../ocr/timing_check.py picadilly-galop-combined.musicxml > timing-check.csv
```

The first command returns exit code 1 for the three documented short bars. The build
requires exactly that set. Outside the repository only the external checker
step is skipped.

## Validation results

| Test | Result |
| --- | --- |
| Project duration check | **3 distinct measures flagged out of 108** on both staves, mm. 53, 54 and 91. Each contains 1 quarter instead of 2. |
| Project timing check | 105 full, 3 implicit short (53, 54, 91), 0 other short, 0 over, 0 unknown meter. Both voice endpoints agree in every bar. |
| music21 readback | Both staves have 2/4 at 1 and 54. Major keys have 3, 4, 3 and 2 sharps at 1, 21, 38 and 54. Each staff spans 213 written quarter beats. |
| Pitches and durations | RH 566 noteheads, MIDI 57–98. LH 865 noteheads, MIDI 33–71. All spelled pitches, onset offsets and durations round-trip. No duplicate pitches within a chord, no hand span above 14 semitones, no pitches outside the 88-key keyboard. |
| MIDI readback | Both hands follow the same 123-measure sequence. 1,684 note attacks, no stuck or overlapping same-channel notes. All three tracks end at tick 116,640. |

The delivered file also passed the repository’s MusicXML 4.0 schema via
libxml2. The project tie audit reported all 12 tie endpoints paired. These
extra checks were run separately.

The duration checks cannot identify a wrong pitch or two offsetting rhythm
errors. The following readings are the main places to compare against the scans.

## Editorial record

### Boundaries, keys and navigation

- **4, 37, 58.** Keep the printed internal double bars. The first three
  eighths of 4 and the last eighth (the Galop E5 pickup with LH rest) fill
  one bar. The same split applies to the three eighths' worth of second
  ending and the new E5 pickup in 37. The quarter rest and the two melody
  eighths around the segno in 58 also form one bar. This keeps the beat
  continuous. The two system-start upbeats sit with their preceding measures
  in the XML. Some readers reposition mid-measure barlines.
- **20–21, 37–38.** The courtesy signature at the foot of 002 and the
  next three systems have four sharps, including D♯. The return to three
  sharps is printed at the E pickup after the second ending. The XML makes
  it effective at 38. E is identical in both keys. The A-major reprise is
  printed in full and is entered separately.
- **21–37.** The only executable pair of repeat signs starts at 21 and
  turns back at 36. Ending 1 is 36, ending 2 is 37. Their brackets remain
  in the score. Playback uses music21 `expandRepeats()` on a deep copy.
  An assertion checks every original measure number in both expanded staves.
- **53–54.** The Galop ends with a single quarter chord, and the Trio
  opens with two eighths after the page turn and new two-sharp signature.
  These complementary halves together make one 2/4 bar. Both are marked
  implicit, with no added silence.
- **58, 74, 89–92, 108.** The segni, D.C., coda signs, numbered endings
  and Fine are retained as reading cues. At 90 the RH numeral over a rest
  means one bar of rest against a moving bass. The printed backward dots
  are visual text at a heavy barline here. Ending 2 at 91 is a single
  quarter chord bounded by heavy lines. Its beat complements the second
  beat at the earlier segno in 58 if that return were taken. In the
  requested linear reading it stands alone as an implicit short measure.
  The chord is struck again at 92 as printed. No rest is inserted between
  the chords. The playback copy drops navigation expressions and the
  90–91 brackets before expansion. The fermatas at 74 and 108 are visual.

### Notes, rhythms and marks

- **1–3.** The small 3s group the last beat of 1 and first beat of 2
  into eighth-note triplets on both staves. The paired accidentals change
  both octave notes. At 3 the two shared LH pitches G♯3 and B3 are tied.
  The lowest curve connects E3 to F♮3, so it is a slur. The second chord
  carries the accent. Open flecks within otherwise filled heads throughout
  the scans are treated as ink loss when flags, beams and context agree.
- **7, 11–12, 15, 43–48.** Preserve the differences between the two
  appearances of the tune. The descending scale in 12 and 45 cancels A♯
  to A♮. The two accents in the bass of 12 are not repeated in 45.
  In 43–44 the bass alternates instead of repeating three chords as in
  10–11. The right hand in 44 and 47 has dotted pairs where 11 and 14
  have even eighths. The clipped second beams at 7 and 15 also read as
  dotted pairs.
- **16–20, 49–53, 54–55, 85–89.** The 8va lines affect only the
  treble, from the last eighth of 16 and 49, the start of 54 through
  the first chord of 55, and all five bars from 85. MusicXML stores
  sounding octaves with octave-shift directions. The continuation 8
  on 005 is part of the same line. The second treble chord of 20 is
  C♯5–A5 before the shift. At 52 the bass returns to E3 on beat two,
  unlike 19.
- **21–24, 29–32.** Small beamed pairs are trill terminations, F𝄪–G♯
  or E♯–F♯. The opening dot in 22 is faint or absent. Its following
  sixteenth, final quarter and clear parallel in 30 support a dotted
  eighth. Beat two in 23 is two even eighths, unlike the dotted figure
  in 31.
- **25–35.** Keep the chromatic motion against repeated notes. In 28
  the bass chord G♮–B♭–E changes to G♯–B♮–E. In 33 the lower voice
  ends on F𝄪5. In 35 the first sharp is on the upper B of the crowded
  A5–B♯5 pair. The final D♯ is explicit even though already in the key.
- **55, 63, 98.** Three conspicuous readings are left literal. At the
  end of 55 the lower head appears to stay on A4 under B5, despite
  the LH B octave. B4 would make parallel octaves. At the end of 63
  only the upper B has a sharp, giving B4 with B♯5 before C♯ octaves.
  Applying the sharp to both would regularize the passage. In 98 the
  low A♯2 is marked, the A3 in the answering chords is not. Matching
  the A♯3 of 97 is another plausible reading. No extra accidentals have
  been supplied in these three places.
- **58–70.** Small upper neighbours in 58, 60, 62, 64 and 66 are
  unslashed grace eighths. The G in 68 is slashed and slurred. Equal
  pitches across 59–60, 61–62, 67–68 and 69–70 are tied. The arcs
  over changing notes in 12, 45 and 93–104 are slurs.
- **73–89.** The lone sustained D5 in 73 is a half note. In 74 the
  lower treble head lies on the F♯ line. At 75–78 and 83–86 the
  short secondary beams indicate dotted eighth plus sixteenth. The
  third bass attack of 85 includes F♯3 under D4–F♯4. The rest at 82
  occupies the full treble bar only.
- **93–108.** Retain the extra F♯3 on the second LH attack of 95,
  the B♯5 leading to C♯6 across 97–98, and the alternating dyads and
  single notes in 107. The closing D octaves and treble chord in 108
  last one quarter, followed by the printed rest. Beams and page
  spacing are normalized for modern engraving. Stem directions, repeated
  courtesy signs and exact horizontal placement may vary by reader.

## Playback decisions

The print has no metronome value. The MIDI uses a constant editorial
quarter = 132, 480 ticks per quarter, acoustic grand piano on two channels,
and a conductor track. There is no added pedal, swing, tempo rubato or
fermata extension. Printed dynamics at 1, the pickup in 4, 21, 54, 59
and 93 set the right-hand velocities to 86 (f), 60 (p) or 100 (ff).
The left hand is ten units softer with eight added for a marked accent.
Grace notes are eight units lighter. Each trilled quarter uses five
alternating main and upper notes of 80 ticks, then the two printed graces
of 40 ticks each. Other graces take 60 ticks from the preceding note.
Ties join only their matching pitches. No extra beats accrue.
"""


def main():
    bars = read_bars()
    build(bars)
    score = validate(bars)
    write_midi(unfold(score))
    write_comparisons()
    project_checks()
    (HERE / 'README.md').write_text(EDITION_NOTES, encoding='utf-8')


if __name__ == '__main__':
    main()

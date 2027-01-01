#!/usr/bin/env python3
"""Frank V. Beggs, Bijou Waltz-Quadrille. Hand entry from the 1892 plates.
No input files or network required. Run with Python 3.10+.
"""
from pathlib import Path
from itertools import groupby
import re
import struct
import xml.etree.ElementTree as ET
from hashlib import sha256

# The two columns are upper and lower staff. Each row is one printed bar.
# Scientific pitches, with flats supplied by the active signature unless
# overridden by b, # or n, which then hold to the barline on that staff.
# Leading number = sixteenth units, inherited within the row (default 4).
# 0 = small note. Joined names form a chord. r = rest, ~ = tie forward,
# ( ) = slur, > = accent, ! = fermata. A lone = repeats the preceding attack.
SCORE = """
% 2.1
12g5                       | c3 e3g3c4 =
8a5 4b5                    | g2 f3g3b3 =
8c6 4e5                    | c3 e3g3c4 =
8g5 4f5                    | f2 f3a3c4 =
g4e5 a4f5 g4e5             | c3 e3g3c4 =
8g4e5 4f4d5                | g2 f3g3b3 =
12e4g4c5~                  | e3g3c4 g2g3 e2e3
e4g4c5 r r                 | c2c3 r r
% 2.2
2c5                        | 2r
2c5 d5 e5 f5 g5 a5         | 2f3 a3c4f4 = c3 a3c4f4 =
6c6~ 2c6 b5 a5             | 2f3 a3c4f4 = 4= 2r
2g5 f#5 g5 b5 a5 g5        | 2e3 b3c4g4 = c3 b3c4g4 =
2f5 a5 g5 f5 e5 d5         | 2f3 a3c4g4 = 6b3d4f4
% 2.3
2c5 d5 e5 f5 g5 a5         | 2f3 a3c4f4 = f3 a3c4f4 =
c6 2b5 4a5 2g5             | 2b2 b3d4f4 = f3 b3d4f4 =
f5 2e5 4a5 2g5             | 2e3 b3c4g4 = c3 b3c4 =
f5 a4c5f5 =                | f3a3c4 f1a2 c2c3
12a4c5eb5f5                | 12f2f3
% 2.4
2(d5 e5 en5 f5 g5 f5)      | b2 f3b3d4 =
d6 2r f5 4d6               | b2 f3b3d4 =
2(d5 e5 en5 f5 g5 f5)      | b2 f3b3d4 =
d6 2r f5 4d6               | b2 f3b3d4 =
(f5 e6) 2r f5d6            | f2 f3a3e4 =
f5d6 r f5c6                | f2 f3a3e4 =
r 2e5b5 r e5a5 r           | f2 f3a3e4 =
(e5g5 e5gb5 e5f5)          | 12f3a3c4
% 2.5
2(d5 e5 en5 f5 g5 f5)      | b2 f3b3d4 =
d6 2r f5 4d6               | ab2 g3b3d4 =
2(en5 f5 f#5 g5 a5 g5)     | gb2 f3b3e4 =
e6 2r g5 4e6               | g2 b3e4 =
a5 a5f6 g5e6               | f2 f3a3e4 =
8f5d6 4e5c6                | f2 f3a3e4 =
d5b5 2r d5f5b5 4=          | f3b3d4 f2f3 d2d3
d5f5b5 r 2r                | b1b2 r 2r
% 3.1
2c5                        | 2r
2c5 a5 g5 f5 e5 d5         | f2 2f3a3c4 4= 2=
c5 2a4 4d5 2c5             | f3a3c4 2= 4= 2=
b4 2e5 4d5 2e5             | c3 2e3b3c4 4= 2=
2g5 f5 d5 c5 a4 b4         | f2 2f3a3c4 4= 2=
2c5 a5 g5 f5 e5 d5         | f2 2f3a3c4 4= 2=
c5 2a4 4d5 2c5             | f3a3c4 2= 4= 2=
b4 2e5 4d5 2e5             | c3 2e3b3c4 4= 2=
% 3.2
f5 2= = = =                | 12f3a3c4
c5f5 = =                   | 12f3a3eb4
12f4f5~                    | b2 f3b3d4 =
f4f5 d4d5 e4e5             | f2 f3b3d4 =
12f4f5~                    | b2 f3b3d4 =
f4f5 b4b5 c5c6             | b2 f3b3d4 =
12d5d6~                    | d2 f3a3d4 =
d5d6 c5c6 b4b5             | d3 f3a3d4 =
12a4a5                     | b2 g3b3e4 =
% 3.3
12g4g5                     | b2 g3b3e4 =
12g4g5~                    | g2 g3c4e4 =
g4g5 a4a5 b4b5             | c3 g3c4e4 =
c5c6 b4b5 a4a5             | e3 g3c4e4 =
c5c6 b4b5 g4g5             | 12en3g3b3c#4>
f4f5 b4b5 d5d6             | f3 b3d4 =
8d5d6 4c5c6                | f2 f3a3e4 =
12b4b5~                    | f3b3d4 f2f3 d2d3
b4b5 r 2r                  | b1b2 r 2r
% 3.4
12b4                       | b2 d3f3b3 =
12d5                       | b2 d3f3b3 =
8f5 4en5                   | b2 d3f3b3 c#3en3b3
8f5 4f#5                   | b2 d3f3b3 =
a5 g5 f5                   | f2 e3f3a3 =
8e5 4b3f4c5                | f2 e3f3a3 =
12d4f4b4~                  | d3f3b3 f2f3 d2d3
d4f4b4 r 2r                | b1b2 r 2r
% 3.5
2c5 = 0(bn4 2c5) =         | 2f3 a3c4f4 f3 a3c4f4
1c5 b4 a4 b4 c5 d5 e5 f5   | 2f3 a3c4f4 = =
2f5 1e5 f5 2e5 1d5 e5      | 2c3 b3c4g4 g3 b3c4g4
2d5 1c5 d5 2c5 b4          | 2e3 b3c4g4 c3 b3c4g4
2a4 c5 0(bn4 2c5) =        | 2f3 a3c4f4 f3 a3c4f4
% 3.6
1c5 bn4 c5 d5 e5 f5 g5 f5  | 2f3 a3c4f4 = =
1e5 f5 g5 e5 d5 e5 f5 d5   | 2g3 c4e4 g3 bn3d4
2c5 r 4g4b4c5>             | 2g3c4e4 1c4 d4 c4 b3 a3 g3
2c5 = 0(bn4 2c5) =         | 2f3 a3c4f4 f3 a3c4f4
1c5 bb4 a4 b4 c5 d5 e5 f5  | 2f3 a3c4f4 = =
% 4.1
2f5 1e5 f5 2e5 1d5 e5      | 2c3 b3c4g4 g3 b3c4g4
2d5 1c5 d5 2c5 b4          | 2e3 b3c4g4 c3 b3c4g4
2a4 c5 1f5 e5 g5 f5        | 2f3 a3c4f4 f3 a3c4f4
1e5 d5 c#5 d5 2f5 1e5 d5   | 2b2 b3d4f4 4g#3bn3d4f4>
1d5 c5 bn4 c5 e5 c5 d5 e5  | a3c4f4 2r g3bb3c4e4
% 4.2
f5 2a4 b4 c5 d5            | f3 a3c4 =
eb5 d5 e5                  | 12f3a3c4
12f5~                      | b2 f3b3d4 =
f5 en5 g5                  | b2 f3b3d4 =
12f5~                      | a2 f3c4e4 =
f5 g5 a5                   | f2 f3a3e4 =
12b5~                      | b2 f3b3d4 =
b5 a5 b5                   | b2 f3b3d4 =
12a5                       | e2 g3b3e4 =
% 4.3
12g5~                      | e2 g3b3e4 =
g5 f#5 g5                  | e3 g3b3e4 =
b5 a5 g5                   | en3 g3b3c#4 =
f5 b4 d5                   | f3 b3d4 =
12f5~                      | f3 b3d4 =
f5 a5 g5                   | f3 a3e4 =
e5 d5 c5                   | f2 f3a3e4 =
b4 2a4 b4 d5 f5            | b2 f3b3d4 =
b5 r r!                    | f3b3d4 r r!
% 4.4
12g4g5                     | c3 e3g3c4 =
12a4a5                     | c3 f3a3c4 =
g4g5 a4a5 b4b5             | c3 e3g3c4 =
c5c6 e5e6 f5f6             | c3 e3g3c4 =
g5g6 d5d6 e5e6             | g2 f3g3b3 =
f5f6 a4a5 b4b5             | g2 f3g3b3 =
12c5c6~                    | c3 e3g3c4 =
c5c6 r r                   | c3e3g3c4 r r
% 4.5
2f5 = = = e5 d5            | 2f3 a3c4 = c3 a3c4 =
2c5 d5 e5 f5 a5 d6         | 2f3 a3c4 = f3 a3c4 =
c6 2g5 4c6 2g5             | c3 2g3b3c4 4= 2=
c6 2g5 4c6 2c5             | e3 2g3b3c4 4= 2=
% 4.6
2f5 = = = e5 d5            | 2f3 a3c4 = c3 a3c4 =
2c5 d5 e5 f5 a5 d6         | 2f3 a3c4 = f3 a3c4 =
2c6 g5 a5 b5 d5 e5         | 2c3 g3b3c4 = e3 g3b3c4 =
f5 2f4f5 = 4=              | 12f3a3c4
f4f5 = =                   | 12f3a3c4eb4
% 5.1
12b4f5                     | b2 f3b3d4 =
12c5e5                     | f2 f3a3e4 =
2d5 e5 4c5a5 =             | a2 f3a3e4 =
12c5a5                     | f2 f3a3e4 =
12c5a5                     | c3 f3a3e4 =
12c5g5                     | f2 f3a3e4 =
2en5 f5 4f5d6 =            | b2 f3b3d4 =
12f5d6                     | b1 f3b3d4 =
% 5.2
12f5                       | b2 f3b3d4 =
12d6                       | a2 f#3a3d4 =
d6 6e6 2bn5                | g2 g3b3d4 =
8d6 4c6                    | e2 g3c4e4 =
2f#5 g5 4d6 c6             | e2 g3b3e4 =
2en5 f5 4c6 b5             | f2 f3b3d4 =
2a5 f5 en5 f5 g5 a5        | f2 f3a3e4 =
b5 r r!                    | f3b3d4 b2 r
% 5.3
0e4g4b4c5 8e4g4b4c5!       | 0c3c4 8c3c4!
2c5                        | 2r
1f5 a5 g5 f5 e5 g5 f5 e5   | 2f3 a3c4f4 c3 b3c4e4
1f5 a5 2c6 = 1a5 f5        | 2f3 a3c4f4 = =
1e5 g5 2c6 1c6 b5 a5 g5    | 2c3 b3c4e4 = =
1f5 e5 f5 a5 2g5 c5        | 2f3 a3c4f4 c3 b3c4e4
% 5.4
1f5 a5 g5 f5 e5 g5 f5 e5   | 2f3 a3c4f4 c3 b3c4e4
1f5 a5 2c6 = 1b5 a5        | 2f3 a3c4f4 = =
1g5 f#5 g5 a5 b5 c6 d6 e6  | 2c3 b3c4e4 = =
f6 c5 b4d5                 | f3a3c4f4 f2f3 =
12a4eb5                    | 12f2c3f3
% 5.5
12f5~                      | b2 f3b3d4 =
f5 g5 a5                   | f2 f3a3e4 =
12b5~                      | b2 f3b3d4 =
12b5                       | ab2 f3b3d4 =
12b5~                      | g2 g3b3e4 =
b5 a5 b5                   | b2 g3b3e4 =
12d6                       | en2 g3b3 =
12c6                       | f2 f3a3 =
% 5.6
12g5~                      | eb3 g3b3 =
g5 a5 b5                   | d3 g3c4 =
12c6                       | c3 g3c4 =
12e6                       | g2 g3c4 =
8d6 4c6                    | f2 f3a3e4 =
8g5 4f5a5                  | f3 f3a3e4 =
12f5b5~                    | b2 b3d4 =
f5b5 r r                   | b3d4 r r
% 6.1
c4c5 d4d5                  | 2f3 a3c4 c3 a3c4
e4e5 f4f5                  | 2f3 a3c4 c3 a3c4
8a4a5~                     | 2f3 a3c4 c3 a3c4
2a4a5 e4e5 g4g5 f4f5       | 2f3 a3c4 = =
e4e5 c5c6                  | 2g3 b3c4 e3 g3b3c4
% 6.2
g4g5 g#4g#5                | 2c3 g3b3c4 e3 g3b3c4
8a4a5~                     | 2f3 a3c4 c3 a3c4
2a4a5 f4f5 e4e5 d4d5       | 2f3 a3c4 = =
c4c5 f4f5                  | 2f3 a3c4 c3 a3c4
g4g5 a4a5                  | 2f3 a3c4 c3 a3c4
6b4b5 2a4a5                | 2b2 f3b3d4 d3 f3b3d4
% 6.3
2g4g5 f4f5 e4e5 d4d5       | 2b2 f3b3d4 d3 f3b3d4
2e4e5 f4f5 g4g5 a4a5       | 2c3 g3b3c4 = =
2b4b5 c5c6 d5d6 e5e6       | 2c3 g3b3c4 = =
f5f6 f4f5 =                | f3a3c4 = =
12c5f5>                    | 12f3a3eb4
% 6.4
12b4f5                     | b2 f3b3d4 =
12c5f5                     | a2 f3c4e4 =
b4f5 g4g5 a4a5             | b2 f3b3d4 =
b4b5 c5c6 d5d6             | b2 f3b3d4 =
12e5e6                     | f2 f3a3c4 =
12d5d6                     | f2 f3a3e4 =
f5f6 e5e6 c5c6             | c3 f3a3e4 =
a4a5 g4g5 gb4gb5           | f2 f3a3e4 =
% 6.5
12b4f5                     | b2 f3b3d4 =
12c5f5                     | a2 f3c4e4 =
b4f5 g4g5 a4a5             | b2 f3b3d4 =
b4b5 c5c6 d5d6             | b2 f3b3d4 =
12e5e6                     | a2 f3a3c4 =
12d5d6                     | b2 f3b3d4 =
c5c6 e5e6 a4a5             | f2 f3c4 f3c4e4
b4b5 r 2r                  | f3b3d4 b2 2r
% 6.6
f5b5 2b4 a4 b4 c5          | b3d4 r r
2d5 e5 en5 f5 g5 a5        | 12(f3a3e4~
b5 r 2f5b5 =               | f3b3d4) r 2b2b3 =
f5b5 = =                   | b2b3 f2f3 d2d3
f5b5 r r                   | b1b2 2b1 b2 b1 b2
f5d6 r r                   | 2b1 b2 b1 b2 b1 b2
12d5f5b5~                  | 2b1 b2 b1 b2 b1 b2
d5f5b5 r r!                | b1b2 r r
"""

# fifths, meter. Include explicit restatements at new sections.
SIG = {1:(0,'3/4'), 9:(-1,'6/8'), 17:(-1,'3/4'), 19:(-2,'3/4'),
       35:(-1,'6/8'), 43:(-1,'3/4'), 45:(-2,'3/4'), 61:(-2,'3/4'),
       69:(-1,'2/4'), 84:(-1,'3/4'), 86:(-2,'3/4'), 102:(0,'3/4'),
       110:(-1,'6/8'), 117:(-1,'3/4'), 119:(-2,'3/4'),
       135:(-1,'2/4'), 136:(-1,'2/4'), 144:(-1,'3/4'), 146:(-2,'3/4'),
       162:(-1,'2/4'), 176:(-1,'3/4'), 178:(-2,'3/4'), 194:(-2,'3/4')}
PARTIAL = {9:2, 34:10, 35:2, 60:10, 68:10, 136:2, 193:10}
LABEL = {1:'1.', 61:'2.', 102:'3.', 135:'FINALE.', 194:'CODA.'}
SIGNS = {10, 69, 110, 136}
RETURNS = {60, 101, 134, 193}
CODAS = {160, 194}
DOUBLE = {8, 16, 18, 34, 42, 44, 68, 83, 85, 109, 116, 118,
          135, 143, 145, 159, 161, 175, 177}
NAMES = {0:'natural', -1:'flat', 1:'sharp'}
TYPES = {1:'16th', 2:'eighth', 4:'quarter', 6:'quarter', 8:'half', 12:'half'}
PPQ = 480
UNIT = PPQ // 4
TITLE = 'Bijou Waltz-Quadrille'
OUT = Path(__file__).resolve().parent


def parse_staff(line, fifths, m):
    pos, length, pitches = 0, 4, None
    accidentals = {}
    result = []
    for word in line.split():
        count, raw = re.fullmatch(r'(\d*)(.*)', word).groups()
        if count:
            length = int(count)
        name = raw.strip('()~!>')
        if name != '=':
            pitches = []
            if name != 'r':
                for step, sign, octv in re.findall(r'([a-g])([bn#]?)(\d)', name):
                    if sign:
                        accidentals[step, octv] = {'n':0,'b':-1,'#':1}[sign]
                    alter = accidentals.get((step,octv), -int(step in 'be'[:-fifths]))
                    pitches.append((step.upper(), int(octv), alter, bool(sign)))
                assert pitches and re.fullmatch(r'(?:[a-g][bn#]?\d)+', name), (m, word)
        else:
            pitches = [(s,o,a,False) for s,o,a,_ in pitches]
        result.append((pos, length, pitches, raw))
        pos += length
    return result, pos


def read_score():
    bars, systems = {}, {}
    for row in SCORE.strip().splitlines():
        m = len(bars)+1
        if row.startswith('%'):
            systems[m] = row.split()[1]
            continue
        if m in SIG:
            key, meter = SIG[m]
        full = 8 if meter == '2/4' else 12
        size = PARTIAL.get(m, full)
        staves = []
        for line in row.split('|'):
            seq, n = parse_staff(line, key, m)
            assert n == size, (m, line, n, size)
            staves.append(seq)
        assert len(staves) == 2
        bars[m] = key, meter, size, staves
    assert len(bars)==201 and len(systems)==29
    return bars, systems


def beams(m, staff, seq, meter):
    # Group according to the printed beams, including four-eighth spans.
    run4 = {70,74,78,138,139,142,143,165,169,174,175}
    result = [{} for _ in seq]
    grouping = 6 if meter=='6/8' else 4
    if meter == '3/4' or (staff==2 and m in run4) or (staff==1 and m in {165,169,173,174,175}):
        grouping = 12
    for level in (1,2):
        def group(i):
            p,d,ch,_ = seq[i]
            if not ch or not 0 < d <= 3-level:
                return -1
            return p//grouping
        for g, indices in groupby(range(len(seq)), key=group):
            ids = list(indices)
            if g != -1 and len(ids)>1:
                for j,i in enumerate(ids):
                    result[i][level] = ('begin' if j==0 else
                                        'end' if j==len(ids)-1 else 'continue')
    return result


def put(parent, tag, value=None, **attrs):
    e = ET.SubElement(parent, tag, attrs)
    if value is not None:
        e.text = str(value)
    return e


def direction(measure, kind, text=None, below=False):
    d = put(measure,'direction',placement='below' if below else 'above')
    attrs = {'font-style':'italic'} if below else {'font-weight':'bold'}
    put(put(d,'direction-type'),kind,text,**(attrs if text else {}))
    put(d,'staff',1)


def make_xml(bars, systems):
    root = ET.Element('score-partwise',version='4.0')
    put(put(root,'work'),'work-title',TITLE)
    ident = put(root,'identification')
    put(ident,'creator','Frank V. Beggs',type='composer')
    put(ident,'rights','1892 by F. E. Stevens')
    put(ident,'source','Library of Congress, loc-historic-sheet-mus-2023788284-bijou-waltz-quadrille, pp. 3–7')
    info = put(put(root,'part-list'),'score-part',id='P1')
    put(info,'part-name','Piano')
    put(put(info,'score-instrument',id='P1-I1'),'instrument-name','Piano')
    mi = put(info,'midi-instrument',id='P1-I1')
    put(mi,'midi-channel',1)
    put(mi,'midi-program',1)
    part = put(root,'part',id='P1')
    pending = {1:set(),2:set()}
    for m,(key,meter,size,staves) in bars.items():
        bar = put(part,'measure',number=str(m), **({'implicit':'yes'} if m in PARTIAL else {}))
        if m in systems and m>1:
            put(bar,'print',**{'new-page' if systems[m].endswith('.1') else 'new-system':'yes'})
        if m in SIG:
            a = put(bar,'attributes')
            if m==1:
                put(a,'divisions',4)
            if m==1 or key!=bars[m-1][0] or m in LABEL or m==136:
                put(put(a,'key'),'fifths',key)
            time = put(a,'time')
            beats, unit = meter.split('/')
            put(time,'beats',beats)
            put(time,'beat-type',unit)
            if m==1:
                put(a,'staves',2)
                for j,(sign,line) in enumerate([('G',2),('F',4)],1):
                    c = put(a,'clef',number=str(j))
                    put(c,'sign',sign)
                    put(c,'line',line)
        if m in LABEL:
            direction(bar,'words',LABEL[m])
        if m in SIGNS:
            direction(bar,'segno')
        if m in CODAS:
            direction(bar,'coda')
        for staff,seq in enumerate(staves,1):
            if staff==2:
                put(put(bar,'backup'),'duration',size)
            groups = beams(m,staff,seq,meter)
            for i,(pos,length,pitches,raw) in enumerate(seq):
                if staff==1 and m in RETURNS and i==1:
                    direction(bar,'words','D.S.',True)
                old, pending[staff] = pending[staff],set()
                for j,pitch in enumerate(pitches or [None]):
                    n = put(bar,'note')
                    if not length:
                        put(n,'grace',slash='no')
                    if j:
                        put(n,'chord')
                    ties = []
                    if pitch:
                        step,octv,alter,explicit = pitch
                        p = put(n,'pitch')
                        put(p,'step',step)
                        if alter or explicit:
                            put(p,'alter',alter)
                        put(p,'octave',octv)
                        if pitch[:3] in old:
                            old.remove(pitch[:3])
                            ties.append('stop')
                        if '~' in raw and (m!=195 or j==0):
                            pending[staff].add(pitch[:3])
                            ties.append('start')
                    else:
                        put(n,'rest')
                    if length:
                        put(n,'duration',length)
                    for action in ties:
                        put(n,'tie',type=action)
                    put(n,'voice',staff)
                    put(n,'type',TYPES[length] if length else '16th' if m==135 else 'eighth')
                    if length in (6,12):
                        put(n,'dot')
                    if pitch and explicit:
                        put(n,'accidental',NAMES[alter])
                    put(n,'staff',staff)
                    if not j:
                        for level,action in groups[i].items():
                            put(n,'beam',action,number=str(level))
                    if ties or (not j and set('()!>') & set(raw)):
                        marks = put(n,'notations')
                        for action in ties:
                            put(marks,'tied',type=action)
                        if not j:
                            for s,action in [('(','start'),(')','stop')]:
                                if s in raw:
                                    put(marks,'slur',type=action,number='1',placement='above')
                            if '!' in raw:
                                put(marks,'fermata',type='upright')
                            if '>' in raw:
                                put(put(marks,'articulations'),'accent')
                assert not old, (m,staff,old)
            if staff==1 and m in RETURNS:
                direction(bar,'segno')
        if m in DOUBLE or m in RETURNS or m==201:
            put(put(bar,'barline',location='right'),'bar-style',
                'light-heavy' if m in RETURNS or m in {16,83,116,159,175,201} else 'light-light')
    assert not any(pending.values())
    ET.indent(root,space='  ')
    return (b'<?xml version="1.0" encoding="UTF-8"?>\n'
            b'<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 4.0 Partwise//EN" '
            b'"http://www.musicxml.org/dtds/partwise.dtd">\n'+ET.tostring(root,encoding='utf-8')+b'\n')

def vlq(n):
    assert 0 <= n < 1<<28
    encoded = [n & 127]
    while (n := n >> 7):
        encoded.insert(0,128 | (n & 127))
    return bytes(encoded)


def meta(code, data):
    return bytes([255,code])+vlq(len(data))+data


def chunk(events, end):
    body = bytearray()
    prev = 0
    for tick,order,msg in sorted(events):
        body.extend(vlq(tick-prev)+msg)
        prev = tick
    body.extend(vlq(end-prev)+meta(47,b''))
    return b'MTrk'+struct.pack('>I',len(body))+body


def make_midi(xml):
    """Read back the actual serialized MusicXML, checking notation and timing."""
    root = ET.fromstring(xml)
    conductor = [(0,0,meta(3,TITLE.encode())), (0,1,meta(81,(500000).to_bytes(3,'big')))]
    tracks = [[(0,0,meta(3,name)),(0,1,bytes([192+i,0]))]
              for i,name in enumerate([b'Piano upper',b'Piano lower'])]
    held = {}
    clock = starts = 0
    measures = root.findall('./part/measure')
    assert len(measures)==201
    for m,bar in enumerate(measures,1):
        assert int(bar.get('number'))==m
        if bar.find('attributes/divisions') is not None:
            assert bar.findtext('attributes/divisions')=='4'
        t = bar.find('attributes/time')
        if t is not None:
            num,den = int(t.findtext('beats')),int(t.findtext('beat-type'))
            conductor.append((clock,2,meta(88,bytes([num,{4:2,8:3}[den],36 if den==8 else 24,8]))))
        k = bar.findtext('attributes/key/fifths')
        if k is not None:
            fifths = int(k)
            conductor.append((clock,3,meta(89,bytes([fifths%256,0]))))
        if m in SIG:
            assert SIG[m]==(fifths,f'{num}/{den}')
        if m in LABEL:
            conductor.append((clock,4,meta(6,LABEL[m].encode())))
        size = PARTIAL.get(m,16*num//den)
        assert (bar.get('implicit')=='yes') == (size < 16*num//den)
        assert len(bar.findall('backup'))==1 and int(bar.findtext('backup/duration'))==size
        cursor = channel = 0
        grace = 0
        for n in bar:
            if n.tag=='backup':
                assert cursor==size and not grace
                cursor -= int(n.findtext('duration'))
                channel += 1
                continue
            if n.tag!='note':
                continue
            assert int(n.findtext('staff'))==int(n.findtext('voice'))==channel+1
            length = int(n.findtext('duration','0'))
            if n.find('chord') is None:
                start = clock+cursor*UNIT
                if n.find('grace') is not None:
                    assert length==0 and not grace
                    grace = UNIT if m==135 else UNIT//2
                    finish = start+grace
                else:
                    value = {'half':8,'quarter':4,'eighth':2,'16th':1}[n.findtext('type')]
                    assert length==value*(1.5 if n.find('dot') is not None else 1)
                    cursor += length
                    start += grace
                    grace = 0
                    finish = clock+cursor*UNIT
                base_length = length
                accent = n.find('notations/articulations/accent') is not None
            assert length==base_length and start<finish
            p = n.find('pitch')
            if p is None:
                assert n.find('rest') is not None
                continue
            pitch = (int(p.findtext('octave'))+1)*12 + int(p.findtext('alter','0'))
            pitch += dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)[p.findtext('step')]
            assert 21<=pitch<=108
            ties = [a.get('type') for a in n.findall('tie')]
            assert ties==[a.get('type') for a in n.findall('notations/tied')]
            key = channel,pitch
            if 'stop' in ties:
                assert held.pop(key)==start
            else:
                assert key not in held
                velocity = (80 if not channel else 66)+(12 if accent else 0)
                tracks[channel].append((start,3,bytes([144+channel,pitch,velocity])))
                starts += 1
            if 'start' in ties:
                held[key] = finish
            else:
                tracks[channel].append((finish,2,bytes([128+channel,pitch,0])))
        assert cursor==size and channel==1 and not grace, (m,cursor,size)
        clock += size*UNIT
    assert not held and clock==267120
    print(f'201 bars, {clock/PPQ:g} quarter notes, {starts} MIDI attacks')
    return (b'MThd'+struct.pack('>IHHH',6,1,3,PPQ)
            +b''.join(chunk(track,clock) for track in [conductor]+tracks))


def main():
    xml = make_xml(*read_score())
    midi = make_midi(xml)
    for filename,data in [('bijou.musicxml',xml),('bijou.mid',midi)]:
        (OUT/filename).write_bytes(data)
        print(sha256(data).hexdigest(),filename)


if __name__=='__main__':
    main()

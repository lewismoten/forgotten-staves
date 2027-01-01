#!/usr/bin/env python3
"""Rebuild the score from the manual staff readings below, then render the saved XML."""
from pathlib import Path
import csv
import re
import struct
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
XML = HERE / 'belles-of-the-kitchen-galop-combined.musicxml'
MID = HERE / 'transcription.mid'
TITLE = 'Belles of the Kitchen Galop (Brilliant)'
PPQ = 480
DIV = 4  # divisions per quarter
BARS = {}

# Each token is one onset, with joined pitches for a chord. Prefix = length
# in sixteenths (default 2), / = slashed grace, r = rest. F follows the key.
# ! staccato, > accent, ^ fermata, () slur, [] paired slurs, ~ tie out.
# | splits beam groups. All octaves here are sounding, including 8va.
def bar(i, rh, lh):
    if i in BARS:
        raise ValueError(i)
    BARS[i] = (rh, lh)

def same(i, j, rh=None, lh=None):
    bar(i, rh or BARS[j][0], lh or BARS[j][1])

# Page 2, systems 1–3
G = 'g2 g3b3 d3 g3b3'
A = 'a2 a3c4 d3 a3c4'
bar(1, 'c5c6! b4b5! a4a5! r', 'c3c4! b2b3! a2a3! r')
bar(2, 'a4a5! g4g5! f4f5! r', 'a2a3! g2g3! f2f3! r')
bar(3, 'a4a5! f4f5! e4e5! eb4eb5!', 'a2a3! f2f3! e2e3! eb2eb3!')
bar(4, '4d4d5! d5f5a5d6> r', '4d2d3! d3f3a3d4> r')
bar(5, 'r 1b5( 1c6) | b5 1a5( 1b5)', G)
bar(6, 'a5 1g5( 1a5) | g5 1f5( 1g5)', G)
bar(7, 'f5 1e5( 1f5) | e5 b4', G)
bar(8, '6d5> 1f5( 1g5)', G)
bar(9, 'f5 1e5( 1f5) | e5 a4', A)
same(10, 8, lh=A)
same(11, 7)
bar(12, 'd5> 1c#5( 1d5) | 1e5( 1f5 1g5 1a5', 'g2 g3b3 4r')
bar(13, 'b5) 1b5( 1c6) | b5 1a5( 1b5)', G)
same(14, 6)
same(15, 7)
# Page 2, systems 4–5
bar(16, '6d5> d5', G)
bar(17, '1c#5( 1d5 1e5 1f5 | 1g5 1a5 1b5 1c6', 'e3 g3a3c#4 | a2 g3a3c#4')
bar(18, '1d6 1e6 1f6 1g6 | 1a6 1f6 1d6 1b5)', 'f3 a3d4 | g3 b3d4')
bar(19, 'a5 1g#5( 1a5) | 1c#6( 1b5 1g#5 1e5', 'a2 g3a3c#4 | a2 g3a3c#4')
bar(20, '4d5) d5f5a5cn6> r', 'd3 f3a3d4 | d3f3cn4d4> r')
grand = 'g2 d3g3b3 d3g3b3 d3g3b3'
bar(21, '4b4b5 4a4a5', grand)
bar(22, '4a4a5 4g4g5', grand)
bar(23, '4g4g5 4f4f5', 'a2 f3a3c4d4 f3a3c4d4 f3a3c4d4')
bar(24, '6c5c6> r', 'd3 f3c4d4 f3c4d4 f3c4d4')
dominant = 'd3 f3a3c4 | d3 f3a3c4'
bar(25, '/g5( f5)! e5! d5! d#5!', dominant)
bar(26, 'e5( f4) 4f4', 'd3 f3a3c4 4f3a3c4')
# Page 3, systems 1–2
same(27, 25)
bar(28, 'e5( g4) 4g4', 'g2 d3g3b3 | d3g3b3 d3')
B = 'b2 g3b3d4 g3b3d4 g3b3d4'
C = 'c3 e3a3c4 e3a3c4 e3a3c4'
bar(29, '4d5d6 4b4b5', B)
same(30, 22, lh=B)
bar(31, '6f4f5>[ e4e5]', C)
bar(32, '6d5d6>[ c5c6]', C)
bar(33, 'b4b5> 1d5( 1e5) | d5 b5>', 'r d3g3b3 d3g3b3 r')
bar(34, 'a5> 1d5( 1e5) | d5 d6>', 'r d3f3a3c4 d3f3a3c4 r')
bar(35, '4g5 4g5b5d6g6>', '4g3b3 4g2b2d3g3>')
bar(36, 'r d5 /c#5( d5) d5', '8r')
# Printed reprise, checked against page 2
for i in range(37, 51):
    same(i, i-36)
# Page 3, system 5
bar(51, 'f5! e5! d#5! e5!', C)
bar(52, '6f5f6> e5e6', C)
bar(53, '6d5d6> d#5d#6', 'd2 d3g3b3 d3g3b3 r')
bar(54, '6e5e6> f5f6', 'd2 f3a3c4d4 f3a3c4d4 r')
bar(55, 'g5g6 d5d6 f5f6 d5d6', 'd3 g3b3 | d3 f3a3c4')
bar(56, '4g5b5d6g6> g5b5d6g6> r', '4g3b3 g2b2d3g3 r')

# Page 4, Trio. The key cancellation applies to both staves.
tonic = 'c2 e3g3c4 e3g3c4 e3g3c4'
raised = 'c2 e3g3c4 e3g3c4 e3g#3c4'
supertonic = 'f2 f3a3d4 f3a3d4 f3a3d4'
seventh = 'g2 f3g3b3 f3g3b3 f3g3b3'
bar(57, '6e5e6>[ b4b5]', tonic)
bar(58, '6d5d6>[ c5c6]', raised)
bar(59, 'b4b5! a4a5! g#4g#5! a4a5!', supertonic)
bar(60, '8b4b5>~', supertonic)
bar(61, 'b4b5 a4a5! g#4g#5! b4b5!', seventh)
bar(62, '8a4a5>~', seventh)
bar(63, 'a4a5 g4g5! f#4f#5! a4a5!', tonic)
bar(64, '6g4g5 g4g5', tonic)
same(65, 57)
same(66, 58)
same(67, 59, lh='f2 f3a3d4 f3g#3d4 f3a3d4')
bar(68, '6b4g5> a4f5', supertonic)
bar(69, '7g4e5( 1f#4d#5)', 'g2 e3g3c4 e3g3c4 r')
bar(70, '6g4e5( f4d5)', seventh)
bar(71, '8e4c5~', tonic)
bar(72, 'e4c5 g4g5( c5c6 d5d6)', 'c3e3g3c4 r 4r')
for i in range(73, 89):
    same(i, i-16, lh=raised if i == 82 else None,
         rh='e4c5 e5! /d#5( e5)! /d#5( e5)!' if i == 88 else None)
chrom = 'g#2 g#3b3e4 g#3b3e4 g#3b3e4'
bar(89, '/f5( e5)! r b4! r', chrom)
bar(90, '6e5> 1r 1e5(', chrom)

# Page 5, systems 1–4
bar(91, 'b5) 1r 1g#5( e5) 1r 1d5', 'e3 g#3d4e4 | e3 g#3d4e4')
bar(92, 'c5 1r 1bn4 | a4 1r 1d5', 'a2 a3c4e4 a3c4e4 a3c4e4')
bar(93, '/c#5( d5)! r a4! r', 'f#3 a3c4d4 | f#3 a3c4d4')
bar(94, '6d5> 1r 1d5', 'f#3 a3c4d4 a3d4e4 a3d4e4')
bar(95, 'f#5 1r 1e5( a4) 1r 1bn4', 'd3 f#3a3c4 | d3 f#3a3c4')
bar(96, 'g4 g5( c6 d6)', 'g3b3 r 4r')
for i in range(97, 107):
    same(i, i-40, lh=tonic if i == 106 else None)
bar(107, '6c5c6[ b4b5]', 'e2e3 g3b3d4e4 g3b3d4e4 g#3b3d4e4')
bar(108, '6b4b5[ a4a5]', 'f2 f3a3d4 | f3 a3d4')
bar(109, 'g5 1r 1f#5( g5) 1r 1b5', 'g2 e3g3c4 | g2 e3g3c4')
bar(110, 'e6 1r 1d6( a5) 1r 1b5', 'g2 f3g3b3 | g2 f3g3b3')
bar(111, '4c6 4c5e5g5c6>', '4c3e3g3c4 4c3e3g3c4')
bar(112, 'r /d#5( e5)! /d#5( e5)! /d#5( e5)!', '8r')
same(113, 111)
bar(114, '8r', '8r')

# Page 5, last system. Realize "in 8ves" upward through the isolated G.
bar(115, 'g5g6 b4b5 c5c6 c#5c#6', 'g3b3 b2b3 c3c4 c#3c#4')
bar(116, 'd5d6 d#5d#6 e5e6 f5f6', 'd3d4 d#3d#4 e3e4 f3f4')
same(117, 115, lh='g3g4 b2b3 c3c4 c#3c#4')
same(118, 116)
bar(119, '4g5g6 4r', '4g3g4 4r')
bar(120, '4g5b5d6g6> 4r', '4g3b3d4g4> 4r')
bar(121, '8b3d4g4^', '8g2g3^')

SYSTEMS = {2: [1, 6, 11, 16, 21], 3: [27, 33, 39, 45, 51],
           4: [57, 64, 71, 78, 85], 5: [91, 96, 102, 108, 115]}
DYNAMICS = {1:'f', 5:'p', 13:'mf', 17:'f', 21:'ff', 25:'p', 29:'f',
            37:'p', 41:'p', 49:'mf', 57:'p', 69:'p', 73:'mp', 85:'p',
            89:'mf', 93:'f', 97:'p', 109:'f', 115:'ff'}
TEXT = {17:'cres.', 21:'grandioso.', 30:'cres.', 67:'cres.', 83:'cres.',
        107:'cres.', 109:'scherzando.', 115:'con fuoco.', 117:'accellerando.'}
LABELS = {1:'Allegro vivace.', 21:'Repeat begins', 35:'✳', 57:'TRIO.',
          111:'1st', 113:'2d', 115:'✳ CODA.'}
WEDGES = {12:'crescendo', 48:'crescendo', 68:'diminuendo', 84:'diminuendo',
          96:'crescendo'}
TEMPI = {1:144, 117:148, 118:154, 119:160, 120:166, 121:96}
OCTAVES = {18:8, 56:6}
TYPE = {0: 'eighth', 1: '16th', 2: 'eighth', 4: 'quarter',
        6: 'quarter', 7: 'quarter', 8: 'half'}
DOTS = {6:1, 7:2}
ACC = {-1:'flat', 0:'natural', 1:'sharp'}
PITCH = re.compile(r'([a-g])([#bn]?)([1-7])')

def source(i):
    return max((page, k) for page, starts in SYSTEMS.items()
               for k, start in enumerate(starts, 1) if i >= start)

def fifths(i):
    return int(i <= 56 or i >= 115)

def sub(parent, tag, value=None, **attrs):
    e = ET.SubElement(parent, tag, {k.replace('_','-'):str(v) for k,v in attrs.items()})
    if value is not None:
        e.text = str(value)
    return e

def parse_staff(row):
    events = []
    for group in row.split('|'):
        chunk = []
        for token in group.split():
            match = re.fullmatch(r'([/124678]?)(r|(?:[a-g][#bn]?[1-7])+)([!>^()\[\]~]*)', token)
            if not match:
                raise ValueError(token)
            prefix, notes, marks = match.groups()
            length = 0 if prefix == '/' else int(prefix or 2)
            chunk.append((length, PITCH.findall(notes), marks, []))
        # Grace notes and intervening rests do not interrupt a primary beam.
        short = [ev for ev in chunk if ev[1] and ev[0] in (1,2)]
        if len(short) > 1:
            for k, (d, _, _, beams) in enumerate(short):
                beams.append('begin' if k == 0 else 'end' if k == len(short)-1 else 'continue')
                if d == 1:
                    prev = k > 0 and short[k-1][0] == 1
                    nxt = k+1 < len(short) and short[k+1][0] == 1
                    beams.append(('continue' if prev else 'begin') if nxt else
                                 ('end' if prev else 'backward hook'))
        events += chunk
    return events

def direction(m, tag, value=None, staff=1, below=False, **attrs):
    d = sub(m, 'direction', placement='below' if below else 'above')
    item = sub(sub(d, 'direction-type'), tag, value, **attrs)
    sub(d, 'staff', staff)
    return d, item

def marks_at_start(m, i):
    if i in LABELS:
        direction(m, 'words', LABELS[i],
                  font_weight='bold', font_size=13 if i in (1,57,115) else 11)
    if i in (111,113):
        direction(m,'bracket',type='start',number=1,line_end='down',line_type='solid')
    if i == 115:
        direction(m,'words','in 8ves [written out]',font_style='italic')
    if i in DYNAMICS:
        d, dyn = direction(m, 'dynamics', below=True)
        level = DYNAMICS[i]
        sub(dyn, level)
        sub(d,'sound', dynamics={'p':54,'mp':65,'mf':78,'f':95,'ff':112}[level])
    if i in TEXT:
        direction(m,'words',TEXT[i],below=True,font_style='italic',
                  relative_x=26 if i in DYNAMICS else 0)
    if i in TEMPI:
        sub(m, 'sound', tempo=TEMPI[i])
    if i in WEDGES:
        direction(m,'wedge',type=WEDGES[i],below=True)
    if i in OCTAVES:
        direction(m,'octave-shift',type='down',size=8,number=1)

def write_staff(m, i, staff, row, tied):
    if staff == 1:
        marks_at_start(m,i)
    elif i == 35:
        direction(m,'words','✳ go to Coda.',staff=2,below=True)
    now = 0
    accidentals = {}
    for length, pitches, marks, beams in parse_staff(row):
        if staff == 1 and now == OCTAVES.get(i):
            direction(m,'octave-shift',type='stop',size=8,number=1)
        if tied and tied != pitches:
            raise ValueError(f'Broken tie into {i}/{staff}')
        for k, p in enumerate(pitches or [None]):
            n = sub(m,'note')
            if not length:
                sub(n,'grace',slash='yes')
            if k:
                sub(n,'chord')
            accidental = None
            if p:
                step, sign, octv = p
                default = int(step == 'f' and fifths(i))
                alter = {'#':1, 'b':-1, 'n':0, '':default}[sign]
                pitch = sub(n,'pitch')
                sub(pitch,'step',step.upper())
                if alter:
                    sub(pitch,'alter',alter)
                sub(pitch,'octave',octv)
                if sign == 'n' or alter != accidentals.get((step,octv),default):
                    accidental = ACC[alter]
                accidentals[step,octv] = alter
            else:
                sub(n,'rest',**({'measure':'yes'} if length == 8 else {}))
            if length:
                sub(n,'duration',length)
            ties = (['stop'] if tied else []) + (['start'] if '~' in marks else [])
            for kind in ties:
                sub(n,'tie',type=kind)
            sub(n,'voice',staff)
            sub(n,'type','whole' if length == 8 and not p else TYPE[length])
            for _ in range(DOTS.get(length,0)):
                sub(n,'dot')
            if accidental:
                sub(n,'accidental',accidental)
            sub(n,'staff',staff)
            if k == 0:
                for j, beam in enumerate(beams,1):
                    sub(n,'beam',beam,number=j)
            nt = ET.Element('notations')
            for kind in ties:
                sub(nt,'tied',type=kind)
            for char, kind in [(')','stop'),('(','start'),(']','stop'),('[','start')]:
                if char in marks and (k == len(pitches)-1 or (char in '[]' and k == 0)):
                    bottom = char in '[]' and k == 0
                    sub(nt,'slur',number=2 if bottom else 1,type=kind,
                        placement='below' if bottom else 'above')
            if k == 0 and ('!' in marks or '>' in marks):
                art = sub(nt,'articulations')
                if '>' in marks:
                    sub(art,'accent')
                if '!' in marks:
                    sub(art,'staccato')
            if k == 0 and '^' in marks:
                sub(nt,'fermata',type='upright')
            if len(nt):
                n.append(nt)
        tied = pitches if '~' in marks else []
        now += length
    if staff == 1:
        if now == OCTAVES.get(i):
            direction(m,'octave-shift',type='stop',size=8,number=1)
        if i in WEDGES:
            direction(m,'wedge',type='stop',below=True)
        if i in (36,112):
            direction(m,'words','End repeat',font_style='italic',halign='right')
        if i in (112,114):
            direction(m,'bracket',type='stop',number=1,line_end='down',line_type='solid')
    return tied

def build():
    root = ET.Element('score-partwise',version='4.0')
    sub(sub(root,'work'),'work-title',TITLE)
    sub(root,'movement-title',TITLE)
    ident = sub(root,'identification')
    sub(ident,'creator','J. S. Knight',type='composer')
    sub(sub(ident,'encoding'),'software','Forgotten Staves — manual transcription')
    sub(ident,'source','New York, C. H. Ditson & Co., 1876. Plate 29259.')
    spec = sub(sub(root,'part-list'),'score-part',id='P1')
    sub(spec,'part-name','Piano')
    sub(sub(spec,'score-instrument',id='P1-I1'),'instrument-name','Piano')
    midi = sub(spec,'midi-instrument',id='P1-I1')
    sub(midi,'midi-channel',1)
    sub(midi,'midi-program',1)
    part = sub(root,'part',id='P1')
    pending = {1:[], 2:[]}
    for i in range(1,122):
        m = sub(part,'measure',number=i)
        page, system = source(i)
        if i > 1 and i in SYSTEMS[page]:
            sub(m,'print',**{'new_page' if system == 1 else 'new_system':'yes'})
        if i in (1,57,115):
            atr = sub(m,'attributes')
            if i == 1:
                sub(atr,'divisions',DIV)
            key = sub(atr,'key')
            if i == 57:
                sub(key,'cancel',1)
            sub(key,'fifths',fifths(i))
            sub(key,'mode','major')
            if i == 1:
                meter = sub(atr,'time')
                sub(meter,'beats',2)
                sub(meter,'beat-type',4)
                sub(atr,'staves',2)
                for j, (sign,line) in enumerate([('G',2),('F',4)],1):
                    clef = sub(atr,'clef',number=j)
                    sub(clef,'sign',sign)
                    sub(clef,'line',line)
        if i == 21:
            sub(sub(m,'barline',location='left'),'bar-style','heavy-light')
        for staff, row in enumerate(BARS[i],1):
            if staff == 2:
                sub(sub(m,'backup'),'duration',2*DIV)
            pending[staff] = write_staff(m,i,staff,row,pending[staff])
        if i in (4,20,36,40,56,72,88,112,114,121):
            sub(sub(m,'barline',location='right'),'bar-style',
                'light-heavy' if i in (36,112,121) else 'light-light')
    if any(pending.values()):
        raise ValueError('Unclosed tie')
    ET.indent(root, space='  ')
    XML.write_bytes(ET.tostring(root,encoding='utf-8',xml_declaration=True)+b'\n')

# Read the serialized part in MusicXML cursor order. No source pitch strings
# enter playback. Exclude simultaneous chord members and non-metric graces.
def check(test, message):
    if not test:
        raise ValueError(message)

def meta(kind, data):
    return bytes([255,kind]) + vlq(len(data)) + data

def vlq(n):
    check(0 <= n < (1 << 28), f'Illegal delta {n}')
    data = [n & 127]
    while n >= 128:
        n >>= 7
        data.insert(0, 128 | (n & 127))
    return bytes(data)

def read_score():
    root = ET.parse(XML).getroot()
    measures = root.findall('part/measure')
    check(len(measures) == 121 and len(root.findall('part')) == 1, 'Part or measure count')
    check(not root.findall('.//repeat') and not root.findall('.//ending'), 'Playback repeat')
    conductor = [(0,meta(3,root.findtext('work/work-title').encode()))]
    events, open_ties, slurs, rows = [], {}, set(), []
    grace = {1:0, 2:0}
    velocity = None
    start = 0
    for idx, m in enumerate(measures,1):
        check(int(m.get('number')) == idx, f'Numbering at {idx}')
        a = m.find('attributes')
        if a is not None:
            if a.find('time') is not None:
                div = int(a.findtext('divisions'))
                beats, unit = int(a.findtext('time/beats')), int(a.findtext('time/beat-type'))
                check((beats,unit) == (2,4) and PPQ % div == 0, 'Meter or divisions')
                check(a.findtext('staves') == '2', 'Missing grand staff')
                conductor.append((start,meta(88,bytes([beats,2,24,8]))))
            if a.find('key') is not None:
                key = int(a.findtext('key/fifths'))
                conductor.append((start,meta(89,bytes([key,0]))))
        target = div * beats * 4 // unit
        tick = PPQ // div
        cursor, last = 0, None
        totals, groups, rests, graces = ([0,0,0] for _ in range(4))
        for x in m:
            if x.tag in ('direction','sound'):
                sound = x if x.tag == 'sound' else x.find('sound')
                pos = start + cursor*tick
                if sound is not None:
                    if 'tempo' in sound.attrib:
                        us = round(60000000 / float(sound.get('tempo')))
                        conductor.append((pos,meta(81,us.to_bytes(3,'big'))))
                    if 'dynamics' in sound.attrib:
                        velocity = round(0.9*float(sound.get('dynamics')))
                for words in x.findall('direction-type/words'):
                    conductor.append((pos,meta(6,words.text.encode())))
            elif x.tag == 'backup':
                check(cursor == target == int(x.findtext('duration')),f'm.{idx} backup')
                cursor, last = 0, None
            elif x.tag == 'forward':
                raise ValueError(f'm.{idx} uncovered time')
            elif x.tag == 'note':
                staff = int(x.findtext('staff'))
                where = f'm.{idx}, staff {staff}'
                check(staff in (1,2) and int(x.findtext('voice')) == staff, where)
                chord = x.find('chord') is not None
                is_grace = x.find('grace') is not None
                is_rest = x.find('rest') is not None
                dur = int(x.findtext('duration','0'))
                if is_grace:
                    check(dur == 0 and not is_rest,where+' grace')
                elif is_rest and x.find('rest').get('measure') == 'yes':
                    check(dur == target,where+' bar rest')
                else:
                    base = {'half':8,'quarter':4,'eighth':2,'16th':1}[x.findtext('type')]
                    dots = len(x.findall('dot'))
                    check(dur == sum(base/(2**j) for j in range(dots+1)),where+' written value')
                if chord:
                    check(last and last[:2] == (staff,dur) and not is_rest,where+' chord')
                    _, _, onset, end, loudness = last
                else:
                    check(cursor == totals[staff],where+' gap or overlap')
                    onset = start + cursor*tick + grace[staff]
                    end = start + (cursor+dur)*tick
                    if is_grace:
                        end = onset + PPQ//8
                        grace[staff] += PPQ//8
                        graces[staff] += 1
                    else:
                        grace[staff] = 0
                        groups[staff] += 1
                        totals[staff] += dur
                        cursor += dur
                    if is_rest:
                        rests[staff] += dur
                        last = None
                        continue
                    if x.find('notations/articulations/staccato') is not None:
                        end = onset + (end-onset)//2
                    accent = x.find('notations/articulations/accent') is not None
                    loudness = velocity - (8 if staff == 2 else 0) + 12*accent - 9*is_grace
                    last = (staff,dur,onset,end,loudness)
                name = x.findtext('pitch/step')
                pitch = (int(x.findtext('pitch/octave'))+1)*12 + int(x.findtext('pitch/alter','0'))
                pitch += dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)[name]
                check(21 <= pitch <= 108 and end > onset,where+' pitch or length')
                for slur in x.findall('notations/slur'):
                    number = (staff,slur.get('number'))
                    if slur.get('type') == 'start':
                        check(number not in slurs,where+' nested slur number')
                        slurs.add(number)
                    else:
                        check(number in slurs,where+' orphan slur')
                        slurs.remove(number)
                tie = [t.get('type') for t in x.findall('tie')]
                check(tie == [t.get('type') for t in x.findall('notations/tied')],where+' ties')
                ident = staff,pitch
                if 'stop' in tie:
                    event = open_ties.pop(ident)
                    check(event[1] == onset,where+' discontinuous tie')
                    event[1] = end
                else:
                    check(ident not in open_ties,where+' unclosed tie')
                    event = [onset,end,staff,pitch,loudness]
                    events.append(event)
                if 'start' in tie:
                    open_ties[ident] = event
        check(cursor == target and totals[1:] == [target,target] and not any(grace.values()),
              f'm.{idx} totals {totals[1:]} expected {target}')
        for s in (1,2):
            rows.append([idx,*source(idx),s,key,target,totals[s]-rests[s],rests[s],
                         totals[s],groups[s],graces[s],'PASS'])
        start += target*tick
    check(not open_ties and not slurs,'Unresolved ties or slurs')
    with (HERE/'validation.csv').open('w',newline='',encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow('measure page system staff fifths expected_16ths notes_16ths rests_16ths total_16ths metric_events graces status'.split())
        writer.writerows(rows)
    return conductor, events, start

def midi_track(entries, end):
    data = bytearray()
    last = 0
    for pos, msg in sorted(entries,key=lambda e:e[0]):
        data += vlq(pos-last) + msg
        last = pos
    data += vlq(end-last) + meta(47,b'')
    return b'MTrk'+struct.pack('>I',len(data))+data

def write_midi(conductor, events, end):
    data = b'MThd' + struct.pack('>IHHH',6,1,3,PPQ) + midi_track(conductor,end)
    for s, label in enumerate([b'Piano - treble',b'Piano - bass'],1):
        channel = s-1
        entries = [(0,meta(3,label)),(0,bytes([192+channel,0]))]
        for begin, stop, staff, pitch, v in events:
            if staff == s:
                entries.append((begin,bytes([144+channel,pitch,v])))
                entries.append((stop,bytes([128+channel,pitch,0])))
        data += midi_track(entries,end)
    MID.write_bytes(data)

def verify_midi(expected, end):
    # Independent byte readback for the explicit-status subset emitted here.
    with MID.open('rb') as f:
        def take(n):
            b = f.read(n)
            check(len(b) == n,'Truncated MIDI')
            return b
        def variable():
            value = 0
            while True:
                b = take(1)[0]
                value = value*128 + (b & 127)
                if b < 128:
                    return value
        check(take(4) == b'MThd' and struct.unpack('>IHHH',take(10)) == (6,1,3,PPQ),'MIDI header')
        actual = []
        for track in range(3):
            check(take(4) == b'MTrk','MIDI track')
            size = int.from_bytes(take(4),'big')
            limit = f.tell()+size
            time, playing = 0, {}
            while f.tell() < limit:
                time += variable()
                status = take(1)[0]
                if status == 255:
                    kind = take(1)[0]
                    take(variable())
                    if kind == 47:
                        check(f.tell() == limit and time == end,'MIDI end')
                elif status >> 4 == 12:
                    check(take(1) == b'\0','Piano program')
                else:
                    check(status >> 4 in (8,9) and 1+(status & 15) == track,'MIDI channel')
                    pitch, vel = take(2)
                    if status >> 4 == 9:
                        check(pitch not in playing and 0 < vel < 128,'Overlapping or silent key')
                        playing[pitch] = (time,vel)
                    else:
                        onset, velocity = playing.pop(pitch)
                        actual.append([onset,time,track,pitch,velocity])
            check(not playing and time == end,'Track duration or held note')
        check(not f.read(1) and sorted(actual) == sorted(expected),'MIDI note mismatch')

def main():
    build()
    conductor, events, end = read_score()
    write_midi(conductor, events, end)
    verify_midi(events, end)
    print(f'PASS: 121 measures, 242 staff totals, {len(events)} MIDI attacks, {end} ticks at {PPQ} PPQ.')

if __name__ == '__main__':
    main()

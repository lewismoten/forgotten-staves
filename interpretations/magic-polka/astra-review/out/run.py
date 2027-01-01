#!/usr/bin/env python3
"""Rebuild the two piano scores from the manual readings below. No input files."""
import argparse
import csv
import io
from pathlib import Path
import re
import xml.etree.ElementTree as ET

OUT = Path(__file__).resolve().parent
DIV = 12
BAR = 2 * DIV
# Written pitches, C4 = middle C. F in the Coda defaults to F sharp.
# Each space separates onsets, + joins chord members, - is a rest.
# g = small unslashed sixteenth, t = triplet sixteenth, s = sixteenth,
# e = eighth, q = quarter, d = dotted quarter, h = half. / breaks a beam.
# . ^ ! mark staccato, strong accent, staccatissimo. Parentheses mark slurs.
# The data follow the physical systems. Upper staff first, lower staff second.
TRIO = [
    # 003, system 1
    ("g/eee/s/s (G5 E5+E6.) D5+D6. C5+C6. - D5+D6", "eee/e C3 G3+C4+E4 G3+C4+E4 -"),
    ("eee/s/s C5+C6. A4+A5. G4+G5. - A5", "eee/e C3 G3+C4+E4 G3+C4+E4 -"),
    ("ssss/ee (G5 B5 C6 D6) E6. F6.", "ee/ee C3 E3+G3+C4 A2 G3+A3+C#4"),
    ("ess/sse D6. (F5 G5 F5 E5 D5)", "eee/e D3 F3+A3+D4 F3+A3+D4 -"),
    # 003, system 2
    ("g/eee/s/s (A5 F5+F6.) E5+E6. D5+D6. - E5+E6", "eee/e D3 A3+D4+F4 A3+D4+F4 -"),
    ("eee/s/s D5+D6. C5+C6. B4+B5. - A5", "eee/e F3 A3+D4+F4 A3+D4+F4 -"),
    ("ssss/ee (G5. A5. B5. C6.) D6. E6.", "ee/ee G3 B3+D4 G2 F3+G3+B3"),
    ("ess/sse C6. E5 F5 E5 D5 C5", "eee/e C3+C4 G3+C4+E4 G3+C4+E4 -"),
    ("g/eee/s/s (C5 C5+C6.) Bb4+Bb5. Ab4+Ab5. - (C6", "eee/e F2+F3 F3+Ab3+C4 F3+Ab3+C4 -"),
    # 003, system 3
    ("ess/sse G5) (C5 D5 E5 D5 C5)", "eee/e C3 E3+G3+C4 E3+G3+C4 -"),
    ("eee/s/s Eb5+Eb6 D5+D6 C5+C6 - Eb6", "eee/e Ab2+Ab3 Eb3+Ab3+C4 Eb3+Ab3+C4 -"),
    ("ess/sse Bb5 (Eb5 F5 G5 F5 Eb5)", "eee/e Eb2+Eb3 Eb3+G3+Bb3 Eb3+G3+Bb3 -"),
    ("eee/s/s G5+G6 Ab5+Ab6 G5+G6 - D6", "ee/ee Bn2 F3+G3 B2 F3+G3"),
    ("ess/sse F6 (Eb6 D6) (Eb6 D6 C6)", "ee/ee C3 Eb3+G3 C3 Eb3+G3"),
    # 003, system 4
    ("ess/ess D6^ (Eb6 D6) C6^ (D6 C6)", "ee/ee Ab2^ D3+F3 Ab2^ D3+F#3"),
    ("ess/sse Bn5 (G5 A5 B5 C6 D6)", "e/e/q G2+G3 - -"),
    ("g/eee/s/s (E5 E5+E6.) D5+D6. C5+C6. - D5+D6", "eee/e C3 G3+C4+E4 G3+C4+E4 -"),
    ("eee/s/s C5+C6. A4+A5. G4+G5. - A5", "eee/e C3 G3+C4+E4 G3+C4+E4 -"),
    ("ssss/ee (G5 B5 C6 D6) E6. F6.", "ee/ee C3 E3+G3+C4 A2 G3+A3+C#4"),
    # 003, system 5
    ("ess/sse D6 (F5 G5 F5 E5 E5)", "ee/e/e D3 F3+A3+D4 F3+A3+D4 -"),
    ("g/eee/s/s (A5 F5+F6.) E5+E6. D5+D6. - E5+E6", "eee/e D3 F3+A3+D4 F3+A3+D4 -"),
    ("eee/s/s D5+D6. C5+C6. B4+B5. - A5", "eee/e F3 A3+D4+F4 A3+D4+F4 -"),
    ("ssss/ee (G5 A5 B5 C6) D6. E6.", "ee/ee G3 B3+D4 G2 F3+G3+B3"),
    ("ess/q C6 (E5 D5 C5)", "ee/q C3+C4 C4+E4 C4+E4"),
]
CODA = [
    # 003, system 6
    ("ttte/ttte G4 A4 G4 D4 G4 A4 G4 D4", "ee/ee G2+G3 D3+G3+B3 G2+G3 D3+G3+B3"),
    ("ssss/ee (G4 A4 B4 C5) D5. D5.", "eeee G2+G3 D3+G3+B3 D3+G3+B3 D3+G3+B3"),
    ("ttte/ess (E5 F5 E5 G4) (G5 F5 E5)", "ee/ee C3 E3+G3+C4 C3 E3+G3+C4"),
    ("egss/ess E5 (E5 (D5) C#5) (D5 C#5 B4)", "eeee G2+G3 D3+G3+B3 D3+G3+B3 D3+G3+B3"),
    # 004, system 1
    ("ttte/ttte C5 D5 C5 D4 C5 D5 C5 D4", "ee/ee F2+F3 D3+A3+C4 F2+F3 D3+A3+C4"),
    ("ssss/ess (B4 A4 B4 C5) D5 (C#5 B4)", "eee/e G2+G3 D3+G3+B3 D3+G3+B3 -"),
    ("ttte/ttte A4 B4 A4 F5 E5 F5 E5 A5", "ee/ee A2 F3+A3+D4 A2 G3+A3+C#4"),
    ("ettt/ee D5 E5 D5 C#5 D5. D5.", "eee/e D3 F3+A3+D4 F3+A3+D4 -"),
    ("ssss/ee (D5+F5 D6) D6. D6. D6 A4+C5", "e/eee D2+D3 D3+A3+C4 D3+A3+C4 D3+A3+C4"),
    # 004, system 2
    ("ssss/ee (G4+B4 E5) E5. E5. E5 B4+D5", "eeee G2+G3 D3+G3+B3 D3+G3+B3 D3+G3+B3"),
    ("ssss/sse (C5+D5 C6) C6. B5. (A5 G#5 A5)", "ee/ee F3 A3+C4+D4 D3 A3+C4+D4"),
    ("ssss/sse (B4+D5 B5) B5. A5. (G5 F5 G5)", "eeee G3 B3+D4 B3+D4 B3+D4"),
    ("ssss/ee (D5+F5 D6) D6. D6. D6 A4+C5", "e/eee D2+D3 D3+A3+C4 D3+A3+C4 D3+A3+C4"),
    ("ssss/ee (G4+B4 E5) E5. E5. E5. B4+D5.", "eeee G2+G3 D3+G3+B3 D3+G3+B3 D3+G3+B3"),
    # 004, system 3
    ("ssss/sse A4+C#5 B5 B5. A5. (F5 E#5 F5)", "ee/ee A2 G3+A3+C#4 A2 F3+A3+D4"),
    ("ess/ee B4+G5. A4+F5. G4+E5. F4+D5 D5", "ee/q A2 G3+A3+C#4 D3+F3+A3+D4"),
    ("ee/ess B4+B5. D5+D6. D5+D6. (E5+E6 D5+D6)", "ee/ee G3. B3+D4. G3. B3+D4."),
    ("ee/sse C5+C6. D5+D6. (B5 D6 G6)", "ee/ee F3. A3+C4+D4. G3. B3+D4."),
    ("ee/ess B4+B5. D5+D6. D5+D6. (G5+G6 F5+F6)", "ee/ee G3. B3+D4. B2. D3+G3."),
    # 004, system 4
    ("ee/sse F5+F6^ E5+E6. (E6 D6 C6)", "ee/ee C#3 E3+G3+A3 D3 F3+A3+D4"),
    ("ee/ess B4+B5. D5+D6. D5+D6. (E5+E6 D5+D6)", "ee/ee G3. B3+D4. G3. B3+D4."),
    ("ee/sse C5+C6. D5+D6. (B5 D6 G6)", "ee/ee F3. A3+C4+D4. G3. B3+D4."),
    ("ssss/sse (G5 F5 G5 A5 B5 G5 D5)", "ee/ee Eb3 G3+Bb3+C#4 D3 B3+D4"),
    ("ess/ee C5+C6 B4+B5 A4+A5 G4+G5 D5", "ee/q D3 F3+A3+C4 G3+B3"),
    # 004, system 5
    ("ssss/ssss (D#5 E5 E#5 F5) (A5 G5 D#5 B4)", "ee/ee C3 E3+G3+C4 D3 G3+B3+D4"),
    ("ssss/ssss (D5 C5 A4 F4) (E5 D5 B4 D4)", "ee/ee F3 A3+C4+D4 A3 B3+D4+F4"),
    ("ssss/ssss (D#5 E5 E#5 F5 A5 G5 D#5 B4)", "ee/ee C3 E3+G3+C4 D3 G3+B3+D4"),
    ("ssss/ssss (D5 C5 A4 F4 G4 B4 C5 C#5)", "ee/q D3 F3+C4+D4 G3+B3+D4"),
    ("ssss/ssss (D5 E5 E#5 F5 G5 B5 C6 C#6", "q/e/e (D3+A3+C4 G3+B3) -"),
    # 004, system 6
    ("ssss/ssss D6 E6 E#6 F6) (G5 B4 C5 C#5)", "q/e/e (D4+A4+C5^ G4+B4) -"),
    ("ssss/ssss (D5 E5 E#5 F5 G5 G#5 A5 A#5)", "ssss/ssss (D4 E4 E#4 F4 G4 G#4 A4 A#4)"),
    ("e/e/q B5! - -", "e/e/q B4! - -"),
    ("h B3+D4+G4", "h G2+G3"),
    ("e/e/q B3+D4+G4 - -", "e/e/q G2+G3 - -"),
]

# Additional stem of a shared bass head. The sign gives the held stem direction.
HOLDS = {
    'T': {4: ('up','d D3'), 10: ('up','d C3'), 13: ('up','qq B2 B2'),
          14: ('down','qq C3 C3'), 15: ('down','qq Ab2 Ab2'), 20: ('up','d D3')},
    'C': {8: ('up','d D3'), 18: ('up','qq F3 G3'), 19: ('up','qq G3 B2'),
          20: ('up','qq C#3 D3'), 23: ('up','qq Eb3 D3'), 25: ('down','qq C3 D3')},
}
# Directions are pinned to exact offsets in twelfths of a quarter.
MARKS = {
    'T': {1: {0:'p'}, 9:{0:'mf ped',24:'release'}, 10:{0:'p'},
          11:{0:'mf ped',24:'release'}, 12:{0:'ped',24:'release'},
          13:{0:'scherz.'}, 15:{0:'<',24:'end'}, 16:{0:'f'}, 17:{0:'p'}},
    'C': {1:{0:'p'}, 9:{0:'f ped',24:'release'}, 10:{0:'ped',24:'release'},
          11:{0:'p'}, 13:{0:'f ped',24:'release'}, 14:{0:'ped',24:'release'},
          15:{0:'f'}, 17:{0:'p',6:'Staccato.'}, 19:{12:'cres'},
          20:{0:'<',6:'end >',12:'end dim.'}, 21:{0:'p'},
          23:{0:'fz 8va',24:'stop8'}, 24:{0:'loco.',18:'8va'},
          25:{0:'p Legato.'}, 26:{24:'stop8'}, 27:{0:'loco.'},
          29:{0:'f >',15:'end p'}, 30:{0:'f >',12:'end p 8va'},
          31:{0:'ff Brillante.'}, 32:{6:'stop8 loco.'}, 33:{0:'ff'}, 34:{12:'FINE.'}},
}
SYSTEMS = {'T': (1,5,10,15,20), 'C': (1,5,10,15,20,25,30)}
LENGTH = dict(g=0,t=2,s=3,e=6,q=12,d=18,h=24)
TYPES = dict(g='16th',t='16th',s='16th',e='eighth',q='quarter',d='quarter',h='half')
ART = {'.':'staccato','^':'strong-accent','!':'staccatissimo'}


def add(parent, tag, text=None, **attrs):
    child = ET.SubElement(parent, tag, {k:str(v) for k,v in attrs.items()})
    if text is not None:
        child.text = str(text)
    return child


def direction(m, mark):
    above = mark in ('Legato.', 'loco.', '8va', 'stop8')
    d = add(m, 'direction', placement='above' if above else 'below')
    dt = add(d, 'direction-type')
    if mark in ('p','mf','f','ff','fz'):
        add(add(dt,'dynamics'), mark)
    elif mark in ('ped','release'):
        add(dt, 'pedal', type='start' if mark == 'ped' else 'stop', line='no', sign='yes')
    elif mark in ('8va','stop8'):
        add(dt,'octave-shift',type='down' if mark=='8va' else 'stop',size=8,number=1)
    elif mark in ('<','>','end'):
        add(dt, 'wedge', type={'<':'crescendo','>':'diminuendo','end':'stop'}[mark])
    else:
        add(dt,'words',mark,**{'font-weight':'bold'})
    add(d,'staff',1)
    if mark == 'FINE.':
        add(d,'sound',fine='yes')


def clef(attrs, staff, sign):
    c = add(attrs, 'clef', number=staff)
    add(c, 'sign', sign)
    add(c, 'line', 2 if sign=='G' else 4)


def parse(row):
    pattern, *tokens = row.split()
    if len(tokens) != len(pattern.replace('/','')):
        raise ValueError(row)
    i = 0
    for group in pattern.split('/'):
        beamed = [j for j,code in enumerate(group) if code!='g']
        for j,code in enumerate(group):
            beams = []
            if code in 'est' and len(beamed)>1:
                at = beamed.index(j)
                beams.append('begin' if not at else 'end' if at==len(beamed)-1 else 'continue')
                if code in 'st':
                    left = at>0 and group[beamed[at-1]] in 'st'
                    right = at+1<len(beamed) and group[beamed[at+1]] in 'st'
                    beams.append('continue' if left and right else 'end' if left else 'begin' if right else 'backward hook')
            tuplet = None
            if code=='t':
                if group.count('t')!=3 or 'ttt' not in group:
                    raise ValueError(row)
                tuplet = ('start',None,'stop')[j-group.index('t')]
            yield code, tokens[i], beams, tuplet
            i += 1


def octave_up(n, tick):
    return n==23 or (n==24 and tick>=18) or n in (25,26) or (n==30 and tick>=12) or n==31 or (n==32 and tick==0)


def pitch(note, name, key, alter_state, shift, show):
    step, sign, octave = re.fullmatch(r'([A-G])([#bn]?)([1-7])', name).groups()
    default = int(key and step=='F')
    alt = {'#':1,'b':-1,'n':0,'':default}[sign]
    p = add(note,'pitch')
    add(p,'step',step)
    if alt:
        add(p,'alter',alt)
    add(p,'octave',int(octave)+shift)
    prior = alter_state.get((step,octave),default)
    alter_state[step,octave] = alt
    if show and (prior!=alt or sign=='n'):
        return {-1:'flat',0:'natural',1:'sharp'}[alt]


def stream(m, section, n, voice, row, held=None):
    staff = 1 if voice==1 else 2
    marks = MARKS[section].get(n,{}).copy() if voice==1 else {}
    alter_state = {}
    tick = 0
    for code, token, beams, tuplet in parse(row):
        for mark in marks.pop(tick,'').split():
            direction(m,mark)
        chord = token.strip('().^!').split('+')
        shift = int(section=='C' and staff==1 and octave_up(n,tick))
        tie = None
        if section=='C' and n in (33,34) and tick==0:
            tie = 'start' if n==33 else 'stop'
        for idx,name in enumerate(chord):
            note = add(m,'note')
            if code=='g':
                add(note,'grace',slash='no')
            if idx:
                add(note,'chord')
            acc = None
            if name=='-':
                add(note,'rest')
            else:
                acc = pitch(note,name,section=='C',alter_state,shift,voice!=3)
                if section=='T' and voice==1 and (n,tick) in ((11,21),(12,18)):
                    acc='flat'  # repeated at the end of this bar in the print
            if code!='g':
                add(note,'duration',LENGTH[code])
            if tie:
                add(note,'tie',type=tie)
            add(note,'voice',voice)
            add(note,'type',TYPES[code])
            if code=='d':
                add(note,'dot')
            if acc:
                add(note,'accidental',acc)
            if code=='t':
                tm = add(note,'time-modification')
                add(tm,'actual-notes',3)
                add(tm,'normal-notes',2)
            if name!='-':
                if voice==3:
                    stem=held
                elif voice==2 and held:
                    stem='up' if held=='down' else 'down'
                elif voice==1:
                    stem='up' if code=='g' or (section=='C' and n in (1,2,26,33,34) and (n!=2 or tick<12)) else 'down'
                else:
                    stem='up' if section=='C' and (n in (30,31,32) or (n in (9,13) and tick==0)) else 'down'
                add(note,'stem',stem)
            add(note,'staff',staff)
            if not idx:
                for level,kind in enumerate(beams,1):
                    add(note,'beam',kind,number=level)
            if tie or (not idx and (tuplet or any(x in token for x in '().^!'))):
                nt = add(note,'notations')
                if tie:
                    add(nt,'tied',type=tie)
                if not idx:
                    # One slur per staff at a time. At C4 D5 two slurs meet.
                    sn = staff
                    if ')' in token:
                        add(nt,'slur',number=sn,type='stop')
                    if '(' in token:
                        add(nt,'slur',number=sn,type='start',placement='below' if code=='g' or (section=='C' and (n in (2,26) or (n==31 and staff==2))) else 'above')
                    if tuplet:
                        add(nt,'tuplet',type=tuplet,**({'bracket':'no'} if tuplet=='start' else {}))
                    for char,tag in ART.items():
                        if char in token:
                            add(add(nt,'articulations'),tag,**({'type':'up'} if char=='^' else {}))
        tick += LENGTH[code]
    for mark in marks.pop(tick,'').split():
        direction(m,mark)
    if voice==3 and tick==18:
        fwd = add(m,'forward')
        add(fwd,'duration',6)
        add(fwd,'voice',voice)
        add(fwd,'staff',staff)
        tick += 6
    if tick!=BAR or marks:
        raise ValueError((section,n,voice,tick,marks,row))


def score(section, title, data):
    r = ET.Element('score-partwise',version='4.0')
    add(add(r,'work'),'work-title','Magic Polka')
    add(r,'movement-title','Magic Polka — '+title)
    ident = add(r,'identification')
    add(ident,'creator','Henry G. Thunder',type='composer')
    add(ident,'source','Henry McCaffrey, Baltimore, 1852. Printed '+('p. 4' if section=='T' else 'pp. 4–5')+'. LOC 2023805450.')
    pl = add(r,'part-list')
    sp = add(pl,'score-part',id='P1')
    add(sp,'part-name','Piano')
    add(add(sp,'score-instrument',id='P1-I1'),'instrument-name','Piano')
    midi = add(sp,'midi-instrument',id='P1-I1')
    add(midi,'midi-channel',1)
    add(midi,'midi-program',1)
    part = add(r,'part',id='P1')
    for n,(rh,lh) in enumerate(data,1):
        m = add(part,'measure',number=n,id=f'{section}{n:02d}')
        if n!=1 and n in SYSTEMS[section]:
            add(m,'print',**{'new-system':'yes'})
        if section=='T' and n==9:
            line = add(m,'barline',location='left')
            add(line,'bar-style','heavy-light')
            add(line,'repeat',direction='forward')
        if n==1:
            a=add(m,'attributes')
            add(a,'divisions',DIV)
            k=add(a,'key')
            add(k,'fifths',int(section=='C'))
            add(k,'mode','major')
            t=add(a,'time')
            add(t,'beats',2)
            add(t,'beat-type',4)
            add(a,'staves',2)
            add(a,'part-symbol','brace')
            clef(a,1,'G')
            clef(a,2,'F')
        if section=='C' and n in (30,33):
            clef(add(m,'attributes'),2,'G' if n==30 else 'F')
        stream(m,section,n,1,rh)
        add(add(m,'backup'),'duration',BAR)
        hold,extra=HOLDS[section].get(n,(None,None))
        stream(m,section,n,2,lh,hold)
        if extra:
            add(add(m,'backup'),'duration',BAR)
            stream(m,section,n,3,extra,hold)
        if section=='T' and n in (8,24):
            line=add(m,'barline',location='right')
            add(line,'bar-style','light-heavy')
            add(line,'repeat',direction='backward')
        if section=='C' and n in (8,34):
            add(add(m,'barline',location='right'),'bar-style','heavy-heavy' if n==8 else 'light-heavy')
    ET.indent(r,space='  ')
    return ET.tostring(r,encoding='utf-8',xml_declaration=True)+b'\n'


def concordance():
    # Columns describe physical locations, not necessarily the export's clefs.
    buf = io.StringIO()
    writer = csv.writer(buf,lineterminator='\n')
    writer.writerow(['xml_id','scan','system','bar_in_system','reference','upper_export_m','lower_export_m','export_detail'])
    covered = {}
    def row(section,n,pg,system,j,ref,u,l,detail):
        writer.writerow([f'{section}{n:02d}',pg+'.jpg',system,j,ref,u,l,detail])
        covered.setdefault(ref,set()).update((u,l))
    for n in range(1,25):
        system = 1+sum(n>=v for v in (5,10,15,20))
        j = n-SYSTEMS['T'][system-1]+1
        u = [0,4,14,19,29][system-1]+j
        l = u+5 if system in (2,4) else u
        detail = 'P3 staves 1 and 2' if system==1 else 'P2 successive blocks' if u!=l else 'P1 and P2'
        row('T',n,'003',system,j,'003.mvt1.mxl',u,l,detail)
    for n in range(1,5):
        row('C',n,'003',6,n,'003.mvt2.mxl',n,n,'P1 and P2')
    for n in range(5,35):
        system,j = divmod(n-5,5)
        u = [1,11,21,26,31,36][system]+j
        l = u+5 if system<2 else u
        detail = 'P2 successive blocks' if system<2 else 'P1 and P2'
        if n==32:
            detail='First portion of 38, detached B and rests'
        if n in (33,34):
            u -= 1
            l -= 1
        if n==33:
            detail='Second portion of 38, half-note chord after bass clef'
        row('C',n,'004',system+1,j+1,'004.mxl',u,l,detail)
    for ref,count in [('003.mvt1.mxl',34),('003.mvt2.mxl',4),('004.mxl',39)]:
        if covered[ref]!=set(range(1,count+1)):
            raise ValueError('Missing export references for '+ref)
    return buf.getvalue().encode()


def verify(blob,section):
    """Read the serialized MusicXML as a time stream, including all backups."""
    root=ET.fromstring(blob)
    measures=root.findall('part/measure')
    expected=24 if section=='T' else 34
    if len(measures)!=expected or len(root.findall('part'))!=1:
        raise ValueError('Unexpected score structure')
    active=set()
    counts=[0,0]
    def pair(kind,key,start):
        item=(kind,key)
        if (item in active)==start:
            raise ValueError((label,'unmatched',kind,key))
        if start:
            active.add(item)
        else:
            active.remove(item)
    for i,m in enumerate(measures,1):
        label=m.get('id')
        if label!=f'{section}{i:02d}':
            raise ValueError(label)
        cursor=0
        totals={}
        sounded=set()
        last=None
        onsets={}
        for x in m:
            dur=int(x.findtext('duration','0'))
            if x.tag=='backup':
                if cursor!=BAR or dur!=BAR:
                    raise ValueError((label,'backup',cursor,dur))
                cursor-=dur
                last=None
            elif x.tag=='direction':
                for e in x.find('direction-type'):
                    if e.tag in ('pedal','wedge','octave-shift'):
                        pair(e.tag,1,e.get('type')!='stop')
            elif x.tag in ('note','forward'):
                v=int(x.findtext('voice'))
                st=int(x.findtext('staff'))
                if st!=(1 if v==1 else 2):
                    raise ValueError((label,v,st))
                if x.tag=='note':
                    value={'16th':3,'eighth':6,'quarter':12,'half':24}[x.findtext('type')]
                    if x.find('dot') is not None:
                        value=value*3//2
                    if x.find('time-modification') is not None:
                        value=value*2//3
                    if x.find('grace') is not None:
                        value=0
                    if dur!=value:
                        raise ValueError((label,'duration',dur,value))
                if x.find('chord') is None:
                    start=cursor
                    if totals.get(v,0)!=cursor:
                        raise ValueError((label,'voice offset',v,cursor))
                    cursor+=dur
                    totals[v]=cursor
                    last=(v,st,dur,start)
                elif not last or last[:3]!=(v,st,dur):
                    raise ValueError((label,'chord'))
                else:
                    start=last[3]
                if x.find('pitch') is not None and dur:
                    sounded.add(st)
                    pitch_key=tuple(x.findtext('pitch/'+k,'0') for k in ('step','alter','octave'))
                    if v==3 and pitch_key not in onsets.get((2,start),set()):
                        raise ValueError((label,'unshared held note',pitch_key))
                    onsets.setdefault((v,start),set()).add(pitch_key)
                    if v!=3:
                        counts[st-1]+=1
                    for tie in x.findall('tie'):
                        pair('tie',(st,pitch_key),tie.get('type')=='start')
                for e in x.findall('notations/slur')+x.findall('notations/tuplet'):
                    pair(e.tag,(st,e.get('number')),e.get('type')=='start')
                for e in x.findall('beam'):
                    if e.text in ('begin','end'):
                        pair('beam',(st,e.get('number')),e.text=='begin')
        if cursor!=BAR or sounded!={1,2} or not {1,2}<=totals.keys() or set(totals.values())!={BAR}:
            raise ValueError((label,cursor,sounded,totals))
    if active:
        raise ValueError(active)
    print(f'{section}: {expected} bars, two staves, {counts[0]} upper and {counts[1]} lower pitched heads (excluding graces and shared stems).')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true',help='validate and compare with saved files without writing')
    args=parser.parse_args()
    products={'concordance.csv':concordance()}
    for section,name,title,data in [('T','Trio','Trio',TRIO),('C','Coda','Coda al Fine',CODA)]:
        blob=score(section,title,data)
        verify(blob,section)
        products[name+'.musicxml']=blob
    for name,blob in products.items():
        path=OUT/name
        if args.check:
            if not path.is_file() or path.read_bytes()!=blob:
                raise SystemExit('Missing or different: '+name)
        else:
            path.write_bytes(blob)
    print('All outputs match.' if args.check else 'Rebuilt '+', '.join(products))


if __name__=='__main__':
    main()

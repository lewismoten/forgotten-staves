"""Build the Forgotten Staves edition from score.txt, then perform the XML.
All score coordinates are (one-based bar, zero-based sixteenth within bar).
"""
from collections import defaultdict
from pathlib import Path
import re
from struct import pack
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
TITLE = "Fifth Avenue Galop"
KEYS = {1: -3, 47: -4, 61: -3, 87: -2, 104: -4, 132: -3}
PATTERNS = {
    'T': '3e 3gbe 2b 3gbe', 'R': '3e 3gbe 3gbe 3gbe',
    'V': '3f 3abd 2b 3abd', 'W': '2b 3abd 3f 3abd',
    'A': '2a 3cea 2a 3cea', 'B': '3d 3fb 2b 3fb',
    'C': '3d 3fb 3e 3gd', 'D': '3e 3gd 3e 3gd',
    'J': '2b 3bd 3f 3bd', 'K': '2f 3ae 3f 3ae',
    'L': '2a 4e 3ac 4e', 'M': '3d 4d 3fb 4d',
}
SHIFTS = [((4,0),(4,4)), ((89,2),(94,8)), ((97,0),(100,8)),
          ((132,6),(144,6)), ((157,2),(163,4))]
TIES = {(32,4): 'start', (33,0): 'stop', (35,0): 'start', (35,4): 'stop'}
SLURS = [((9,0),(9,7)), ((13,0),(13,7)), ((17,0),(18,0)),
         ((39,0),(39,7)), ((52,0),(53,4)), ((64,0),(65,7)),
         ((68,0),(69,7)), ((76,0),(77,7)), ((89,0),(89,6))]
ARPS = {(29,0,2), (89,0,1), (97,0,1)} | {
    (m,t,1) for m in (87,88,95,96) for t in (0,4)}
FERMATAS = {(29,0,1), (103,6,1)} | {
    (m,0,s) for m in (131,163) for s in (1,2)}
ACCENTS = {(13,0,1), (161,4,1), (162,0,1), (162,4,1),
           (161,4,2), (162,0,2), (162,4,2)}
DOTS = {(m,t,2) for m in range(6,17) for t in (0,2,4,6)} | {
    (m,t,1) for m in (37,38) for t in (0,4)} | {
    (m,t,1) for m in (86,89) for t in (0,2,4,6)} | {
    (85,t,1) for t in (2,3,4,6)}
WORDS = {
    (1,0): ['INTRODUCTION.', 'Brillante.'], (5,0): ['GALOP.'],
    (6,0): ['staccato.'], (17,0): ['legato.'], (43,0): ['brill: et marcato.'],
    (47,0): ['rit:'], (48,0): ['a tempo.'], (54,0): ['ben legato.'],
    (59,0): ['dolce'], (62,0): ['staccato.'], (64,4): ['dolce.'],
    (85,2): ['brill.'], (87,0): ['dolce et brill.'],
    (117,0): ['dolce et ben legato.'], (133,0): ['con brio.'],
    (155,4): ['presto.'],
}
DYNAMICS = {(6,0):'f', (18,0):'ff', (30,0):'mf', (62,0):'f', (86,2):'ff',
            (123,0):'p', (145,0):'f', (161,0):'ff', (163,0):'sfz'}
WEDGES = [
    ((2,4),(4,2),'<'), ((13,6),(14,2),'<'), ((27,0),(28,8),'<'),
    ((44,4),(44,8),'<'), ((45,0),(45,8),'>'), ((47,4),(47,8),'>'),
    ((52,0),(52,8),'<'), ((53,0),(53,8),'>'), ((83,2),(84,8),'<'),
    ((102,4),(102,8),'<'), ((125,4),(126,2),'<'), ((154,0),(154,8),'<')]
# Each pair gives the beginning and last bar of a complete pedal stroke.
PEDALS = [((m,0),(n,8)) for m,n in [
    (6,6),(7,7),(8,8),(9,10),(11,12),(13,15),(17,18),(19,19),
    (21,22),(23,24),(25,27),(48,49),(50,51),(62,64),(65,65),
    (66,68),(70,71),(72,74),(76,76),(77,78),(79,80),(83,83),
    (85,85),(86,86),(87,89),(91,94),(104,105),
    (133,135),(136,139),(141,142)]] + [
    ((1,4),(2,4)), ((52,0),(53,4)), ((99,0),(100,8)), ((106,0),(107,4)), ((108,0),(109,4))
] + [((m,t),(m,t+4)) for m in (28,84) for t in (0,4)]
# Time and velocity choices in the performance are editorial.
TEMPI = {(1,0):136, (4,0):116, (5,0):144, (29,0):90, (29,6):144,
         (47,0):128, (47,4):112, (47,6):96, (48,0):144,
         (103,6):60, (104,0):144, (131,0):84, (131,4):144,
         (155,4):172, (163,0):66, (163,4):144}
VELOCITY = {(1,0):80, (17,0):82, (48,0):73, (54,0):68, (59,0):59,
            (64,4):72, (87,0):78, (104,0):72, (117,0):66, (133,0):90}
VELOCITY.update({k:{'p':57,'mf':76,'f':91,'ff':104,'sfz':116}[v]
                 for k,v in DYNAMICS.items()})

def lines():
    bars, systems = {}, {}
    for line in (HERE/'score.txt').read_text(encoding='utf-8').splitlines():
        line = line.partition('#')[0].strip()
        if not line:
            continue
        if line.startswith('@'):
            systems[len(bars)+1] = line[1:]
            continue
        number, data = line.split(maxsplit=1)
        n = int(number)
        assert n == len(bars)+1
        if data.startswith('='):
            data = bars[int(data[1:])]
        bars[n] = data
    assert len(bars) == 163 and len(systems) == 24
    return bars, systems

def events(data):
    tokens = PATTERNS.get(data,data).split()
    rhythm = tokens.pop(0) if tokens[0].isdigit() else {
        1:'8', 2:'44', 3:'422', 4:'2222', 5:'21122'}[len(tokens)]
    assert len(rhythm) == len(tokens) and sum(map(int,rhythm)) == 8, data
    tick = 0
    for dur,token in zip(map(int,rhythm),tokens):
        yield tick,dur,token
        tick += dur

def pitches(token, key, raised):
    if token == 'r':
        return
    octave, last = int(token[0])+int(raised), -1
    assert re.fullmatch(r'[1-7](?:[=-]?[a-g])+',token), token
    for sign,step in re.findall(r'([=-]?)([a-g])',token):
        rank = 'cdefgab'.index(step)
        if rank <= last:
            octave += 1
        last = rank
        alter = {'=':0, '-':-1, '':-int(step in 'beadgcf'[:-key])}[sign]
        yield step.upper(), octave, alter, sign

def sub(parent, tag, value=None, **attrs):
    elem = ET.SubElement(parent, tag, {k.replace('_','-'):str(v) for k,v in attrs.items()})
    if value is not None:
        elem.text = str(value)
    return elem

def clef(attr, staff, sign):
    c = sub(attr,'clef',number=staff)
    sub(c,'sign',sign)
    sub(c,'line',2 if sign == 'G' else 4)

def header():
    root = ET.Element('score-partwise',version='4.0')
    sub(sub(root,'work'),'work-title',TITLE)
    sub(root,'movement-title',TITLE)
    ident = sub(root,'identification')
    sub(ident,'creator','Musicus',type='composer')
    sub(ident,'source','New York, Wm. A. Pond & Co., 1873. Plate 0171, pp. 3–7.')
    sp = sub(sub(root,'part-list'),'score-part',id='P1')
    sub(sp,'part-name','Piano')
    inst = sub(sp,'score-instrument',id='P1-I1')
    sub(inst,'instrument-name','Piano')
    midi = sub(sp,'midi-instrument',id='P1-I1')
    sub(midi,'midi-channel',1)
    sub(midi,'midi-program',1)
    return root, sub(root,'part',id='P1')

def directions(meas, m):
    # Offset directions from the beginning of the bar. Octave changes are
    # instead inserted at the exact note boundary for sequential importers.
    def mark(staff, time, kind, value=None, placement='below', **attrs):
        d = sub(meas,'direction',placement=placement)
        obj = sub(sub(d,'direction-type'),kind,value,**attrs)
        if time:
            sub(d,'offset',time,sound='yes')
        sub(d,'staff',staff)
        return obj
    for (bar,t),texts in WORDS.items():
        if m == bar:
            for text in texts:
                if text in ('INTRODUCTION.','GALOP.','Brillante.'):
                    mark(1,t,'words',text,'above',font_weight='bold')
                else:
                    mark(2 if text == 'staccato.' else 1,t,'words',text,font_style='italic')
    for (bar,t),dyn in DYNAMICS.items():
        if m == bar:
            sub(mark(1,t,'dynamics'),dyn)
    for a,b,shape in WEDGES:
        if m == a[0]:
            mark(1,a[1],'wedge',type='crescendo' if shape == '<' else 'diminuendo')
        if m == b[0]:
            mark(1,b[1],'wedge',type='stop')
    for a,b in sorted(PEDALS):
        if m == a[0]:
            mark(1,a[1],'pedal',type='start',line='no',sign='yes')
        if m == b[0]:
            mark(1,b[1],'pedal',type='stop',line='no',sign='yes')

def octave_mark(meas,kind):
    d = sub(meas,'direction',placement='above')
    sub(sub(d,'direction-type'),'octave-shift',type=kind,size=8)
    sub(d,'staff',1)

def beams(m,staff,all_notes,i):
    # The long groups run across both beats. Split the two-beat figures
    # with mixed flags and the pairs separated by the print's changes of stem.
    def level(j):
        if not 0 <= j < len(all_notes):
            return 0
        _,dur,token = all_notes[j]
        return {1:2,2:1}.get(dur,0) if token != 'r' else 0
    t,dur,_ = all_notes[i]
    split = None
    if (staff==1 and m in (2,85,101,102)) or (staff==2 and m==54):
        split = 4
    if staff==1 and m in (157,160):
        split = 2
    for n in range(1,level(i)+1):
        left = level(i-1)>=n and t!=split
        right = level(i+1)>=n and t+dur!=split
        if left or right:
            yield n, ('continue' if left and right else 'end' if left else 'begin')

def write_voice(meas,m,staff,voice,data,key):
    seq = list(events(data))
    seen = {}
    for i,(t,dur,token) in enumerate(seq):
        pos = (m,t)
        loc = (m,t,staff)
        if loc == (1,4,2):
            clef(sub(meas,'attributes'),2,'G')
        if staff == 1 and voice == 1 and any(a == pos for a,b in SHIFTS):
            octave_mark(meas,'down')
        raised = staff == 1 and any(a <= pos < b for a,b in SHIFTS)
        if loc == (117,0,1):
            grace = sub(meas,'note')
            sub(grace,'grace',slash='yes')
            p = sub(grace,'pitch')
            sub(p,'step','C')
            sub(p,'octave',5)
            sub(grace,'voice',1)
            sub(grace,'type','eighth')
            sub(grace,'stem','up')
            sub(grace,'staff',1)
        chord = list(pitches(token,key,raised))
        tie = TIES.get(pos) if staff==1 else None
        for j,tone in enumerate(chord or [None]):
            note = sub(meas,'note')
            if j:
                sub(note,'chord')
            if tone:
                step,octave,alter,sign = tone
                p = sub(note,'pitch')
                sub(p,'step',step)
                if alter:
                    sub(p,'alter',alter)
                sub(p,'octave',octave)
            elif dur==8:
                sub(note,'rest',measure='yes')
            else:
                sub(note,'rest')
            sub(note,'duration',dur)
            if tie:
                sub(note,'tie',type=tie)
            sub(note,'voice',voice)
            if tone or dur!=8:
                sub(note,'type',{1:'16th',2:'eighth',4:'quarter',6:'quarter',8:'half'}[dur])
            if dur==6:
                sub(note,'dot')
            if tone:
                k = (step,octave)
                default = -int(step.lower() in 'beadgcf'[:-key])
                if seen.get(k,default)!=alter or (sign and k not in seen):
                    sub(note,'accidental','flat' if alter else 'natural')
                seen[k] = alter
                if m==3 and staff==1:
                    sub(note,'stem','up' if voice==1 else 'down')
            sub(note,'staff',staff)
            if not j:
                for level,kind in beams(m,staff,seq,i):
                    sub(note,'beam',kind,number=level)
            ns = ET.Element('notations')
            if tie:
                sub(ns,'tied',type=tie)
            if staff==1 and not j:
                for a,b in SLURS:
                    if pos in (a,b):
                        sub(ns,'slur',type='start' if pos==a else 'stop',number=1)
            if j==0 and (loc in DOTS or loc in ACCENTS):
                art = sub(ns,'articulations')
                if loc in DOTS:
                    sub(art,'staccato')
                if loc in ACCENTS:
                    sub(art,'strong-accent',type='up')
            if loc in FERMATAS and not j:
                sub(ns,'fermata',type='upright')
            if loc in ARPS:
                sub(ns,'arpeggiate')
            if len(ns):
                note.append(ns)
        if staff==1 and any(b==(m,t+dur) for a,b in SHIFTS):
            octave_mark(meas,'stop')
    if staff==2 and m in (3,101,102):
        clef(sub(meas,'attributes'),2,'G' if m==101 else 'F')

def score():
    bars,systems = lines()
    root,part = header()
    for m,data in bars.items():
        meas = sub(part,'measure',number=m)
        if m in systems and m!=1:
            if systems[m].endswith('.1'):
                sub(meas,'print',new_page='yes')
            else:
                sub(meas,'print',new_system='yes')
        if m in KEYS:
            key = KEYS[m]
            attr = sub(meas,'attributes')
            if m==1:
                sub(attr,'divisions',4)
            k = sub(attr,'key')
            if m in (87,132):
                sub(k,'cancel',KEYS[61 if m==87 else 104])
            sub(k,'fifths',key)
            sub(k,'mode','major')
            if m==1:
                for staff in (1,2):
                    time = sub(attr,'time',number=staff)
                    sub(time,'beats',2)
                    sub(time,'beat-type',4)
                sub(attr,'staves',2)
                clef(attr,1,'G')
                clef(attr,2,'F')
        directions(meas,m)
        upper,lower = data.split(' | ')
        # m. 3 has a separate upper line of repeated quarters.
        voices = [(1,1,upper),(2,3,lower)]
        if '/' in upper:
            low,high = upper.split(' / ')
            voices = [(1,1,high),(1,2,low),(2,3,lower)]
        for idx,(staff,voice,notes) in enumerate(voices):
            if idx:
                sub(sub(meas,'backup'),'duration',8)
            write_voice(meas,m,staff,voice,notes,key)
        if m in (4,29,46,60,86,103,116,131,163):
            sub(sub(meas,'barline',location='right'),'bar-style',
                'light-heavy' if m==163 else 'light-light')
    ET.indent(root,space='  ')
    return (b'<?xml version="1.0" encoding="UTF-8"?>\n' +
            ET.tostring(root,encoding='utf-8')+b'\n')

PPQ = 480
UNIT = PPQ//4
END = 163*8*UNIT

def ticks(pos):
    m,t = pos
    return ((m-1)*8+t)*UNIT

def velocity(pos,staff):
    value = max((p,v) for p,v in VELOCITY.items() if p<=pos)[1]
    for a,b,shape in WEDGES:
        if a<=pos<b:
            value += (1 if shape=='<' else -1)*(
                14*(ticks(pos)-ticks(a))//(ticks(b)-ticks(a)))
    if (*pos,staff) in ACCENTS:
        value += 8
    return min(127,value - (11 if staff==2 else 0))

def read_score(xml):
    """Resolve offsets, chords, grace notes and ties from the serialized score."""
    root = ET.fromstring(xml)
    assert len(root.findall('part'))==1
    measures = root.findall('part/measure')
    assert len(measures)==163
    keys, pedals, attacks, tied = {}, [], [], {}
    for m,measure in enumerate(measures,1):
        assert int(measure.get('number'))==m
        times = [(x.get('number'),x.findtext('beats'),x.findtext('beat-type'))
                 for x in measure.findall('attributes/time')]
        assert times == ([('1','2','4'),('2','2','4')] if m==1 else [])
        for k in measure.findall('attributes/key'):
            keys[m] = int(k.findtext('fifths'))
        cursor = 0
        totals = defaultdict(int)
        for obj in measure:
            if obj.tag=='backup':
                cursor -= int(obj.findtext('duration'))
                assert cursor==0
            elif obj.tag=='direction':
                pedal = obj.find('direction-type/pedal')
                if pedal is not None:
                    offset = int(obj.findtext('offset','0'))
                    pedals.append((ticks((m,cursor+offset)),pedal.get('type')))
            elif obj.tag=='note':
                staff = int(obj.findtext('staff'))
                voice = int(obj.findtext('voice'))
                dur = int(obj.findtext('duration','0'))
                if obj.find('chord') is None:
                    assert cursor==totals[staff,voice]
                    pos = (m,cursor)
                    cursor += dur
                    totals[staff,voice] += dur
                    index = 0
                else:
                    index += 1
                pitch = obj.find('pitch')
                if pitch is None:
                    continue
                key = (12*(int(pitch.findtext('octave'))+1)
                       + 'C D EF G A B'.index(pitch.findtext('step'))
                       + int(pitch.findtext('alter','0')))
                assert 21<=key<=108, (pos,key)
                tie = obj.find('tie')
                onset = ticks(pos)
                if tie is not None and tie.get('type')=='start':
                    tied[staff,key] = (onset,dur)
                    continue
                if tie is not None:
                    start,prev = tied.pop((staff,key))
                    assert start+prev*UNIT == onset
                    dur += prev
                    onset = start
                v = velocity(pos,staff)
                detached = obj.find('notations/articulations/staccato') is not None
                detached |= staff==2 and (6<=m<=16 or 62<=m<=72)
                gate = 50 if detached else 94
                if obj.find('notations/fermata') is not None:
                    gate = 100
                off = onset + dur*UNIT*gate//100
                if obj.find('grace') is not None:
                    onset -= 54
                    off = onset+44
                    v -= 15
                if obj.find('notations/arpeggiate') is not None:
                    onset += index*24
                assert 0<=onset<off<=END
                attacks.append((staff,onset,off,key,v))
        assert cursor==8
        assert dict(totals)==({(1,1):8,(1,2):8,(2,3):8} if m==3
                              else {(1,1):8,(2,3):8}), (m,totals)
    assert not tied and keys==KEYS
    return keys,pedals,sorted(attacks)

def vlq(n):
    assert n>=0
    result = [n & 127]
    while n>=128:
        n >>= 7
        result.insert(0,128 | (n & 127))
    return bytes(result)

def track(name,events):
    label = name.encode('ascii')
    body = bytearray(b'\x00\xff\x03'+vlq(len(label))+label)
    prev = 0
    for tick,priority,msg in sorted(events):
        body += vlq(tick-prev)+msg
        prev = tick
    body += vlq(END-prev)+b'\xff\x2f\x00'
    return b'MTrk'+pack('>I',len(body))+body

def perform(xml):
    keys,pedals,notes = read_score(xml)
    conductor = [(0,0,b'\xff\x58\x04\x02\x02\x18\x08')]
    for m,value in keys.items():
        conductor.append((ticks((m,0)),1,b'\xff\x59\x02'+pack('>bB',value,0)))
    for pos,bpm in TEMPI.items():
        us = (60000000+bpm//2)//bpm
        conductor.append((ticks(pos),2,b'\xff\x51\x03'+us.to_bytes(3,'big')))
    tracks = [track(TITLE,conductor)]
    for channel,name in enumerate(('Piano upper','Piano lower')):
        events = [(0,0,bytes([192+channel,0]))]
        for tick,kind in pedals:
            # A small gap clears the previous harmony before the next attack.
            down = kind=='start'
            events.append((tick if down else tick-16,2,
                           bytes([176+channel,64,127 if down else 0])))
        for staff,on,off,key,v in notes:
            if staff==channel+1:
                events.append((on,3,bytes([144+channel,key,v])))
                events.append((off,1,bytes([128+channel,key,0])))
        tracks.append(track(name,events))
    smf = b'MThd'+pack('>IHHH',6,1,3,PPQ)+b''.join(tracks)
    verify_midi(smf,notes)
    return smf,len(notes)

def verify_midi(smf,notes):
    """Read back this writer's explicit-status SMF and match each attack and release."""
    assert smf[:14] == b'MThd'+pack('>IHHH',6,1,3,PPQ)
    data = iter(smf[14:])
    def read(n):
        return bytes(next(data) for _ in range(n))
    def var():
        n = 0
        while True:
            b = next(data)
            n = (n<<7) + (b&127)
            if b<128:
                return n
    played,live,keys = [],{},{}
    for track_id in range(3):
        assert read(4)==b'MTrk'
        length = int.from_bytes(read(4),'big')
        rest = data
        data = iter(read(length))
        tick = 0
        pedal = False
        while True:
            tick += var()
            status = next(data)
            if status==255:
                kind = next(data)
                value = read(var())
                if kind==47:
                    assert tick==END and not live and not pedal and not list(data)
                    break
                if kind==89:
                    keys[1+tick//(8*UNIT)] = value[0]-256
                if kind==88:
                    assert tick==0 and value[:2]==bytes([2,2])
                continue
            assert status&15 == track_id-1
            a = next(data)
            if status>>4==12:
                assert a==0
                continue
            b = next(data)
            if status>>4==9:
                assert a not in live and 0<b<=127
                live[a] = tick,b
            elif status>>4==8:
                on,v = live.pop(a)
                played.append((track_id,on,tick,a,v))
            else:
                assert status>>4==11 and a==64 and bool(b)!=pedal
                pedal = bool(b)
        data = rest
    assert not list(data) and keys==KEYS and sorted(played)==notes

def main():
    if not __debug__:
        raise RuntimeError('Run without -O to enable the score and MIDI checks.')
    xml = score()
    smf,count = perform(xml)
    (HERE/'fifth-avenue-galop-combined.musicxml').write_bytes(xml)
    (HERE/'transcription.mid').write_bytes(smf)
    print(f'163 measures, 24 systems, {count} sounded notes. XML and MIDI checks passed.')

if __name__ == '__main__':
    main()

"""Build the printed score, then read its XML to perform the two routes."""
import sys
sys.dont_write_bytecode = True
import hashlib
import re
import struct
import xml.etree.ElementTree as ET
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from score import bars, marks, systems

HERE = Path(__file__).resolve().parent
TITLE = '“The Evening Star” March'
XML_NAME = 'evening-star-march-combined.musicxml'
Q = 480
U = Q // 4
TEMPO = 116
LENGTH = {'1':U, '2':2*U, '3':3*U, '4':Q, '6':6*U, '8':2*Q,
          'T':Q//6, 'g':0, 'j':0}
TYPES = {'1':'16th','2':'eighth','3':'eighth','4':'quarter','6':'quarter',
         '8':'half','T':'16th','g':'eighth','j':'16th'}
PITCH = re.compile(r'([A-G])([bn#]?)([1-6])')
TOKEN = re.compile(r'((?:[A-G][bn#]?[1-6])+|r|s)(?::([123468Tgj]))?([@.>~t()?]*)')
ALTER = {'n':0, 'b':-1, '#':1}
SUPPLIED = {107:('E',2),110:('D',5),111:('A',4),112:('E',3),113:('E',2)}
ACC = {-1:'flat',0:'natural',1:'sharp'}

def span(n):
    return {1:2*U,148:6*U}.get(n,2*Q)

@dataclass
class Event:
    pos: int
    what: str
    kind: str
    flags: str
    staff: int
    pitches: list

def read_score():
    assert sorted(bars) == list(range(1,149))
    rows = {}
    for n, voices in bars.items():
        rows[n] = {}
        for v,line in voices.items():
            offset = 0
            events = rows[n][v] = []
            for word in line.split():
                what,kind,flags = TOKEN.fullmatch(word).groups()
                kind = kind or '2'
                staff = 2 if v in (3,4) or '@' in flags else 1
                pitches = [(s,int(o),ALTER.get(a,-int(s=='B')),a)
                           for s,a,o in PITCH.findall(what)]
                events.append(Event(offset,what,kind,flags,staff,pitches))
                offset += LENGTH[kind]
            assert offset==span(n),(n,v,line,offset)
    return rows

def add(parent,tag,value=None,**attrs):
    node = ET.SubElement(parent,tag,{k.replace('_','-'):str(v) for k,v in attrs.items()})
    if value is not None:
        node.text = str(value)
    return node

def header():
    root = ET.Element('score-partwise', version='4.0')
    add(add(root,'work'),'work-title',TITLE)
    add(root,'movement-title',TITLE)
    ident = add(root,'identification')
    add(ident,'creator','F. Fanciulli',type='composer')
    add(ident,'rights','Copyright, 1893, by F. Fanciulli. Public domain.')
    add(add(ident,'encoding'),'software','Forgotten Staves / evening-star-march')
    add(ident,'source','Washington, D.C., Hugo Worch & Co., 1893, piano solo, pp. 3–7')
    part = add(add(root,'part-list'),'score-part',id='P1')
    add(part,'part-name','Piano')
    add(part,'part-abbreviation','Pno.')
    inst = add(part,'score-instrument',id='P1-I1')
    add(inst,'instrument-name','Piano')
    midi = add(part,'midi-instrument',id='P1-I1')
    add(midi,'midi-channel',1)
    add(midi,'midi-program',1)
    return root,add(root,'part',id='P1')

def attributes(m):
    a = add(m,'attributes')
    add(a,'divisions',Q)
    k = add(a,'key')
    add(k,'fifths',-1)
    add(k,'mode','major')
    for staff in (1,2):
        t = add(a,'time',number=staff)
        add(t,'beats',2)
        add(t,'beat-type',4)
    add(a,'staves',2)
    for i,sign,line in [(1,'G',2),(2,'F',4)]:
        c = add(a,'clef',number=i)
        add(c,'sign',sign)
        add(c,'line',line)
    add(m,'sound',tempo=TEMPO)

def barline(m,n,left):
    ending = ({21:1,22:2,37:1,39:2} if left else {21:1,22:2,38:1,40:2}).get(n)
    repeat = n in ((6,23) if left else (21,38))
    style = None
    if repeat:
        style = 'heavy-light' if left else 'light-heavy'
    elif not left:
        if n in (5,22,40,58,90,148):
            style = 'light-heavy'
        elif n in (56,116):
            style = 'light-light'
    if not (ending or style):
        return
    b = add(m,'barline',location='left' if left else 'right')
    if style:
        add(b,'bar-style',style)
    if ending:
        add(b,'ending',number=ending,type='start' if left else 'stop')
    if repeat:
        if left:
            add(b,'repeat',direction='forward')
        else:
            add(b,'repeat',direction='backward',times=2)

def directions(m,n):
    for off,text in marks.get(n,{}).items():
        d = add(m,'direction',placement='above' if text in ('TRIO.','D.C.','Variante Clarinets') or n==6 else 'below')
        for item in text.split():
            dt = add(d,'direction-type')
            if item in ('ff','f','p','pp','sf'):
                add(add(dt,'dynamics'),item)
            elif item in ('<','>','!'):
                add(dt,'wedge',type={'<':'crescendo','>':'diminuendo','!':'stop'}[item])
            elif item in ('TRIO.','Variante'):
                add(dt,'words',item,font_weight='bold',font_size=14)
            else:
                add(dt,'words',item,font_style='italic')
        if off:
            add(d,'offset',off*U,sound='yes')
        add(d,'staff',2 if n==37 else 1)
        if text=='D.C.':
            add(d,'sound',dacapo='yes')
    if n==57:
        # A playback-only editorial stop after the resolving chord.
        add(add(m,'sound',fine='yes'),'offset',2*U)

def beams(note,events,i):
    e = events[i]
    def level(j):
        if not 0<=j<len(events):
            return 0
        x = events[j]
        if x.pos//Q!=e.pos//Q or x.what in ('r','s') or (x.kind=='j')!=(e.kind=='j'):
            return 0
        return {'T':2,'1':2,'2':1,'3':1,'j':2}.get(x.kind,0)
    prev,cur,nxt = level(i-1),level(i),level(i+1)
    if not (prev or nxt):
        return
    for k in range(1,cur+1):
        if prev>=k and nxt>=k:
            value = 'continue'
        elif prev>=k:
            value = 'end'
        elif nxt>=k:
            value = 'begin'
        else:
            value = 'backward hook' if prev else 'forward hook'
        add(note,'beam',value,number=k)

def make_xml():
    rows = read_score()
    root,part = header()
    starts = {x:page for page,ns in systems.items() for x in ns}
    tied = defaultdict(set)
    slurred = set()
    for n,voices in rows.items():
        m = add(part,'measure',number=n)
        if n in (1,148):
            m.set('implicit','yes')
        if n in starts and n!=1:
            page = starts[n]
            if n==systems[page][0]:
                add(m,'print',new_page='yes',page_number=page)
            else:
                add(m,'print',new_system='yes')
        if n==1:
            attributes(m)
        barline(m,n,True)
        directions(m,n)
        seen = {}
        for vi,(v,events) in enumerate(voices.items()):
            if vi:
                add(add(m,'backup'),'duration',span(n))
            for i,e in enumerate(events):
                dur,flags = LENGTH[e.kind],e.flags
                if e.what=='s':
                    fwd = add(m,'forward')
                    add(fwd,'duration',dur)
                    add(fwd,'voice',v)
                    add(fwd,'staff',e.staff)
                    continue
                incoming = tied[v]
                tied[v] = set()
                if '~' in flags:
                    following = rows[n+1][v][0].pitches
                    tied[v] = {p[:3] for p in e.pitches} & {p[:3] for p in following}
                    assert tied[v] and (n==33 or len(tied[v])==len(e.pitches))
                for j,pitch in enumerate(e.pitches or [None]):
                    note = add(m,'note')
                    if dur==0:
                        if e.kind=='g':
                            add(note,'grace',slash='yes')
                        else:
                            add(note,'grace')
                    if j:
                        add(note,'chord')
                    ties = []
                    accidental = None
                    if pitch:
                        step,octave,alter,sign = pitch
                        p = add(note,'pitch')
                        add(p,'step',step)
                        if alter or sign:
                            add(p,'alter',alter)
                        add(p,'octave',octave)
                        if pitch[:3] in incoming:
                            ties.append('stop')
                            incoming.remove(pitch[:3])
                        if pitch[:3] in tied[v]:
                            ties.append('start')
                        key = e.staff,step,octave
                        old = seen.get(key,-int(step=='B'))
                        if 'stop' not in ties and (alter!=old or (sign and key not in seen)):
                            accidental = ACC[alter]
                        seen[key] = alter
                    else:
                        add(note,'rest')
                    if dur:
                        add(note,'duration',dur)
                    for t in ties:
                        add(note,'tie',type=t)
                    add(note,'voice',v)
                    add(note,'type',TYPES[e.kind],**({'size':'cue'} if v==5 else {}))
                    if e.kind in ('3','6'):
                        add(note,'dot')
                    if accidental:
                        supplied = '?' in flags and (step,octave)==SUPPLIED[n]
                        add(note,'accidental',accidental,**({'editorial':'yes','parentheses':'yes'} if supplied else {}))
                    if e.kind=='T':
                        tm = add(note,'time-modification')
                        add(tm,'actual-notes',3)
                        add(tm,'normal-notes',2)
                    if pitch:
                        if v==5 or (v==1 and (2 in voices or '@' in flags)) or (v==3 and 4 in voices):
                            add(note,'stem','up')
                        elif v in (2,4) or (v==1 and 5 in voices) or (v==3 and 20<=n<=22):
                            add(note,'stem','down')
                    add(note,'staff',e.staff)
                    if not j:
                        beams(note,events,i)
                    nt = ET.Element('notations')
                    for t in ties:
                        add(nt,'tied',type=t)
                    if not j:
                        for sym in flags:
                            if sym in '()':
                                assert (v in slurred)==(sym==')'), (n,v,e)
                                (slurred.add if sym=='(' else slurred.remove)(v)
                                add(nt,'slur',number=v,type='start' if sym=='(' else 'stop')
                        if e.kind=='T':
                            if i==0 or events[i-1].kind!='T':
                                add(nt,'tuplet',type='start',number=1,bracket='no')
                            if events[i+1].kind!='T':
                                add(nt,'tuplet',type='stop',number=1)
                        if '.' in flags or '>' in flags:
                            art = add(nt,'articulations')
                            if '.' in flags:
                                add(art,'staccato')
                            if '>' in flags:
                                add(art,'accent')
                    if 't' in flags and j==len(e.pitches)-1:
                        add(add(nt,'ornaments'),'trill-mark')
                    if len(nt):
                        note.append(nt)
                assert not incoming,(n,v,e)
        barline(m,n,False)
    assert not slurred and not any(tied.values())
    ET.indent(root,space='  ')
    return (b'<?xml version="1.0" encoding="utf-8"?>\n'
            b'<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 4.0 Partwise//EN" '
            b'"http://www.musicxml.org/dtds/partwise.dtd">\n'
            +ET.tostring(root,encoding='utf-8')+b'\n')

# Playback reads the serialized score. All offsets and durations are integer ticks.
def route(measures,dc):
    """Walk the two simple, non-nested repeats and optionally take one D.C."""
    n,repeat_start,second,returning = 1,None,False,False
    result = []
    while n in measures:
        m = measures[n]
        if m.find("barline/repeat[@direction='forward']") is not None:
            repeat_start = n
        if m.find("barline/ending[@type='start'][@number='1']") is not None and (second or returning):
            while measures[n].find("barline/ending[@type='stop'][@number='1']") is None:
                n += 1
            n += 1
            assert measures[n].find("barline/ending[@type='start'][@number='2']") is not None
            second = False
            continue
        fine = m.find("sound[@fine='yes']")
        if returning and fine is not None:
            result.append((n,int(fine.findtext('offset'))))
            break
        result.append((n,span(n)))
        assert len(result)<300
        if m.find("barline/repeat[@direction='backward']") is not None:
            assert repeat_start and not second and not returning
            n,second = repeat_start,True
        elif dc and not returning and m.find("direction/sound[@dacapo='yes']") is not None:
            returning,n = True,1
        else:
            n += 1
    return result

@dataclass
class Attack:
    pos: int
    dur: int
    voice: int
    pitch: int
    ties: set
    accent: bool
    short: bool
    trill: bool

def decode(m,n):
    pos = 0
    notes = []
    for child in m:
        dur = int(child.findtext('duration','0'))
        if child.tag=='backup':
            assert pos==span(n)==dur
            pos -= dur
        elif child.tag=='forward':
            pos += dur
        elif child.tag=='note':
            if child.find('chord') is None:
                onset = pos
                pos += dur
            p = child.find('pitch')
            if p is None:
                continue
            num = (12*(1+int(p.findtext('octave'))) + 'C D EF G A B'.index(p.findtext('step'))
                   + int(p.findtext('alter','0')))
            notes.append(Attack(onset,dur,int(child.findtext('voice')),num,
                       {t.get('type') for t in child.findall('tie')},
                       child.find('.//accent') is not None,child.find('.//staccato') is not None,
                       child.find('.//trill-mark') is not None))
        assert 0<=pos<=span(n)
    assert pos==span(n)
    return notes

# Editorial velocity contour. Sforzandi and printed hairpins are approximated.
LEVELS = [(1,0,91),(6,0,78),(12,4,89),(13,3,90),(15,0,98),(16,4,109),
          (17,4,88),(18,0,79),(19,3,69),(20,0,106),(22,4,91),(23,0,91),
          (26,4,94),(27,2,100),(29,4,107),(30,4,91),(39,6,80),(40,4,67),
          (41,0,57),(48,0,63),(49,4,73),(50,0,81),(51,4,99),(52,3,82),
          (53,4,72),(54,4,62),(56,4,99),(57,2,57),(73,0,65),(75,0,71),
          (90,6,106),(98,4,101),(102,4,46),(106,4,100),(108,0,108),
          (109,0,101),(110,7,111),(112,6,86),(113,2,75),(114,4,101),
          (115,2,57),(131,0,65),(133,0,71)]

def velocity(n,a):
    value = next(val for bar,off,val in reversed(LEVELS) if (bar,off*U)<=(n,a.pos))
    value += 9*a.accent + (3 if a.pos==0 else 0)
    if a.voice in (3,4):
        value -= 9 if a.pos%Q==0 else 15
    if a.voice==5:
        value -= 11
    return min(127,value)

def perform(measures,order):
    # Each entry is [start, end, velocity]. Sustain ties before applying release.
    tracks = [defaultdict(list) for _ in range(3)]
    held = {}
    clock = 0
    markers = []
    for n,length in order:
        markers.append((clock,'m. '+str(n)))
        attacks = decode(measures[n],n)
        grace_delay = {}
        for a in attacks:
            if a.pos>=length:  # two after-notes are realized with the trill
                continue
            v,p = a.voice,a.pitch
            tr = tracks[2 if v==5 else 1 if v in (3,4) else 0]
            key = (v,p)
            start = clock+a.pos
            end = min(clock+length,start+a.dur)
            vel = velocity(n,a)
            if not a.dur:
                delay = 48
                tr[p].append([start,start+delay-3,vel-6])
                grace_delay[v] = delay
                continue
            start += grace_delay.pop(v,0)
            if a.trill:
                # Trill only the E5, holding C5 in the second occurrence.
                for k,delta in enumerate((0,1,0,1,0,1,-2,0)):
                    tr[76+delta].append([start+60*k,start+60*k+57,vel-4])
                assert p==76
                continue
            if 'stop' in a.ties:
                sound = held.pop(key)
                assert sound[1]==start
                sound[1] = end
            else:
                sound = [start,end,vel]
                tr[p].append(sound)
            if 'start' in a.ties:
                held[key] = sound
            else:
                duration = end-sound[0]
                if a.short:
                    sound[1] -= duration*48//100
                elif v in (3,4) and duration<=Q//2:
                    sound[1] -= duration*21//100
                else:
                    sound[1] -= min(20,duration//12)
        assert not grace_delay
        clock += length
    assert not held
    return tracks,markers,clock

def vlq(number):
    assert 0<=number<1<<28
    buf = [number&127]
    number >>= 7
    while number:
        buf.insert(0,128|(number&127))
        number >>= 7
    return bytes(buf)

def meta(tag,data):
    if isinstance(data,str):
        data = data.encode('ascii')
    return bytes([255,tag])+vlq(len(data))+data

def track_chunk(name,events,finish):
    stream = bytearray(b'\x00'+meta(3,name))
    last = 0
    for tick,priority,msg in sorted(events):
        stream.extend(vlq(tick-last)+msg)
        last = tick
    stream.extend(vlq(finish-last)+meta(47,b''))
    return b'MTrk'+struct.pack('>I',len(stream))+stream

def midi(xml,dc):
    doc = ET.fromstring(xml)
    measures = {int(m.get('number')):m for m in doc.findall('part/measure')}
    assert int(measures[1].findtext('attributes/divisions'))==Q
    order = route(measures,dc)
    expected = list(range(1,22))+list(range(6,21))+list(range(22,39))+list(range(23,37))+list(range(39,149))
    if dc:
        expected += list(range(1,21))+list(range(22,37))+list(range(39,58))
    assert [n for n,_ in order]==expected
    tracks,markers,finish = perform(measures,order)
    tempo = int(measures[1].find('sound').get('tempo'))
    conductor = [(0,0,meta(81,round(60000000/tempo).to_bytes(3,'big'))),
                 (0,1,meta(88,bytes([2,2,24,8]))),(0,2,meta(89,bytes([255,0])))]
    conductor += [(tick,3,meta(6,label)) for tick,label in markers]
    # Single merged SMF Format 0 track (all 3 piano/cue channels + the
    # conductor meta events in one MTrk), not one MTrk chunk per part.
    # Root cause of the real "silence from 0:00, brief audio only around
    # the Variante cue entrance" bug: the real owner's standalone MIDI
    # player does not correctly layer multiple simultaneous MTrk chunks in
    # a Format 1 file -- it renders only the LAST track's notes (here,
    # track index 3, 'Piano - Variante (Clarinets)'), dropping both real
    # piano parts (tracks 1-2) for the entire piece. Confirmed with a real
    # fluidsynth render: every track's content is independently correct
    # and audible end-to-end when properly layered by a standards-
    # compliant synth, and the reported audible window (~1:45-2:01) plus
    # the return to silence match, tick-for-tick, the Variante track's own
    # internal phrase/rest structure in isolation -- strong evidence only
    # that one track was ever rendered. Format 0 (one track, all channel
    # events merged chronologically) has no "other tracks" to drop, so
    # this failure mode cannot occur regardless of how track-layering-
    # naive the player is.
    all_events = list(conductor)
    all_events.append((0,0,bytes([192,0])))
    all_events.append((0,0,bytes([193,0])))
    all_events.append((0,0,bytes([194,0])))
    names = ['Piano - upper','Piano - lower','Piano - Variante (Clarinets)']
    for ch,name in enumerate(names):
        for pitch,sounds in tracks[ch].items():
            # Shared unison at m.20 has two notated durations, one piano key.
            merged = {}
            for start,end,level in sounds:
                if start in merged:
                    assert pitch==62 and ch==0
                    end = max(end,merged[start][0])
                merged[start] = end,level
            prev = -1
            for start,(end,level) in sorted(merged.items()):
                assert prev<=start<end<=finish,(name,pitch,prev,start,end)
                all_events.extend([(start,2,bytes([144+ch,pitch,level])),
                                    (end,1,bytes([128+ch,pitch,0]))])
                prev = end
    data = b'MThd'+struct.pack('>IHHH',6,0,1,Q)
    data += track_chunk('The Evening Star March - F. Fanciulli',all_events,finish)
    return data

def main():
    paths = [HERE/name for name in (XML_NAME,'transcription-written.mid','transcription.mid')]
    paths[0].write_bytes(make_xml())
    encoded = paths[0].read_bytes()
    for path,dc in zip(paths[1:],(False,True)):
        path.write_bytes(midi(encoded,dc))
    for path in paths:
        print(hashlib.sha256(path.read_bytes()).hexdigest(),path.name,sep='  ')

if __name__=='__main__':
    main()

"""Rebuild Wald's Mazurka from the hand-entered score. Python 3.9+."""
import csv
import re
import struct
import xml.etree.ElementTree as ET
from pathlib import Path
from itertools import groupby
from collections import defaultdict

BASE = Path(__file__).resolve().parent
DIV = 2640  # factors of 4, 5, 6, 10 and 11
TITLE = 'Mazurka, Op. 58 (Poland)'
KEY = {1: 2, 57: 5, 89: -4, 125: 2}
METER = {1: 4, 9: 3}
TEMPO = {1: 72, 9: 132, 29: 132, 49: 132, 57: 120, 89: 120, 105: 144,
         121: 80, 124: 64, 125: 132, 145: 132, 169: 184}
WORDS = {1: 'Introduction. Maestoso.', 9: 'Tempo di Mazurka', 29: 'a tempo',
         49: 'a tempo', 57: 'Grazioso', 89: 'a tempo', 105: 'poco più animato',
         109: 'cresc.', 117: 'cresc.', 121: 'Maestoso.', 124: 'rit.',
         125: 'Tempo di Mazurka', 145: 'a tempo', 157: 'cresc.',
         169: 'Presto.', 170: 'cresc.'}
DYN = {}
for d, bars in {
    'f': [1,3,7,38,40,44,46,49,64,72,73,75,80,81,83,96,104,105,113,121,
          134,136,140,142,145,153,169,177,178],
    'mf': [9,29,57,65,89,97],
    'pf': [61,69,93,101],
    'sfz': [8,17,37,39,43,45,67,77,99,133,135,139,141],
    'ff': [112,160,165,176],
}.items():
    for bar in bars:
        DYN[bar] = d
WEDGE = {1:2, 3:2, 5:2, 73:0, 75:0, 81:0, 83:0, 105:1, 107:1, 113:0, 115:0, 164:0}
# 8va brackets. Positions in quarter units, end exclusive.
OTTAVA = [(7,3,7,4), (77,0,80,1), (113,0,120,3), (175,2.75,176,1)]
ACC = {'bb':-2, 'b':-1, 'n':0, '#':1, 'x':2}
ACCNAME = ['flat-flat', 'flat', 'natural', 'sharp', 'double-sharp']
SEMI = dict(zip('cdefgab', [0,2,4,5,7,9,11]))
TUP = {'Q': (5,4), 'T': (10,8), 'U': (11,8), 'S': (6,4)}
TYPES = {'0':'16th', '1':'16th', '2':'eighth', '3':'eighth', '4':'quarter',
         '6':'quarter', '8':'half', '12':'half', '16':'whole',
         'Q':'16th', 'T':'32nd', 'U':'32nd', 'S':'16th'}
PITCH = re.compile(r'([a-g])(bb|b|n|#|x)?([0-8])')
PAT = re.compile(r'(\d+|[QTUS])?(r|(?:[a-g](?:bb|b|n|#|x)?[0-8])+)([()>.~^*]*)')
def require(condition, info):
    if not condition:
        raise ValueError(info)

def shift(s, octaves):
    return PITCH.sub(lambda m:m[0][:-1]+str(int(m[3])+octaves), s)

def source():
    score, loc = {}, {}
    for line in (BASE/'score.txt').read_text().splitlines():
        if line.startswith('@'):
            page, sy = map(int, line[1:].split('.'))
            continue
        num, body = line.split(' ', 1)
        n = int(num)
        require(n == len(score)+1, line)
        loc[n] = (page, sy)
        hands = []
        for i, s in enumerate(body.split(' | ')):
            if s == 'down':
                s = shift(hands[0], -1)
            elif s.startswith('='):
                ref, _, amount = s[1:].partition('+')
                s = shift(score[int(ref)][i], int(amount or 0)//12)
            hands.append(s)
        require(len(hands)==2, line)
        score[n] = hands
    counts = [[4,4,4,4],[4,4,4,5,5],[4]*5,[5,5,4,4,4],[4]*5,[4]*5,
              [4]*5,[4]*4,[4,4,5,4,5]]
    expected = [(p,s) for p,systems in enumerate(counts,3)
                for s,num in enumerate(systems,1) for _ in range(num)]
    require(list(loc.values())==expected, 'page/system counts do not match')
    return score, loc

def parse(s, key):
    events = []
    pos = 0
    for token in s.split():
        m = PAT.fullmatch(token)
        require(m, token)
        k, notes, marks = m.groups()
        k = k or '4'
        dur = DIV//TUP[k][0] if k in TUP else int(k)*DIV//4
        chord = []
        for step, accidental, octv in PITCH.findall(notes):
            alt = ACC.get(accidental, int(step in 'fcgdaeb'[:max(0,key)]) -
                          int(step in 'beadgcf'[:max(0,-key)]))
            chord.append((step,alt,int(octv),accidental))
        numbers = [pitch(*p[:3]) for p in chord]
        require(numbers==sorted(set(numbers)), token)
        events.append((pos,dur,k,chord,marks))
        pos += dur
    return events, pos

def pitch(step, alt, octv):
    return 12*(1+octv)+SEMI[step.lower()]+alt

def el(node, tag, value=None, **attrs):
    e = ET.SubElement(node, tag, {k:str(v) for k,v in attrs.items()})
    if value is not None:
        e.text = str(value)
    return e

def direction(m, tag, value=None, above=False, offset=0, **attrs):
    d = el(m,'direction',placement='above' if above else 'below')
    obj = el(el(d,'direction-type'),tag,value,**attrs)
    if offset:
        el(d,'offset',int(offset*DIV))
    el(d,'staff',1)
    return obj

def clef(attr, staff, g):
    c = el(attr,'clef',number=staff)
    el(c,'sign','G' if g else 'F')
    el(c,'line',2 if g else 4)

def directions(m,n):
    if n in WORDS:
        direction(m,'words',WORDS[n],not WORDS[n].startswith(('rit','cresc','poco')),
                  **{'font-style':'italic' if n not in (1,9,121,125) else 'normal'})
    if n==121:
        direction(m,'words','marcato.',offset=2)
    if n in DYN:
        off = 2 if n in (38,40,44,46,134,136,140,142) else 0
        if n in (64,72,96,104,160,165):
            off = 1
        if DYN[n]=='pf':
            direction(m,'words','pf',offset=off,**{'font-style':'italic','font-weight':'bold'})
        else:
            el(direction(m,'dynamics',offset=off),DYN[n])
    if n in TEMPO:
        el(m,'sound',tempo=TEMPO[n])

def beams(events, i):
    """Group fast runs by beat and recurring dotted pairs by their continuous beam."""
    def levels(j):
        if j<0 or j>=len(events):
            return 0
        pos,dur,k,notes,_=events[j]
        if not notes or k=='0':
            return 0
        return {'32nd':3, '16th':2, 'eighth':1}.get(TYPES[k],0)
    def connected(j):
        if not levels(j):
            return False
        if events[i][0]//DIV==events[j][0]//DIV:
            return True
        # continuous dotted and even eighth-note figures
        earlier,later=sorted([i,j])
        return (events[earlier][2]==events[later][2]=='2' or
                (events[earlier][2]=='1' and events[later][2] in ('2','3')
                 and earlier>0 and events[earlier-1][2]=='3'))
    left,right=connected(i-1),connected(i+1)
    if not left and not right:
        return
    for lev in range(1,levels(i)+1):
        a=left and levels(i-1)>=lev
        b=right and levels(i+1)>=lev
        if a and b:
            label='continue'
        elif a or b:
            label='end' if a else 'begin'
        else:
            label='backward hook' if left else 'forward hook'
        yield lev,label

def xml(score,loc):
    root = ET.Element('score-partwise',version='4.0')
    work = el(root,'work')
    el(work,'work-title',TITLE)
    el(root,'movement-title',TITLE)
    ident = el(root,'identification')
    el(ident,'creator','Franz Wald',type='composer')
    el(ident,'source','Dances of the Nations, No. 4. The John Church Co., Cincinnati, 1891. pp. 3–11.')
    sp = el(el(root,'part-list'),'score-part',id='P1')
    el(sp,'part-name','Piano')
    el(el(sp,'score-instrument',id='P1-I1'),'instrument-name','Piano')
    mi = el(sp,'midi-instrument',id='P1-I1')
    el(mi,'midi-channel',1)
    el(mi,'midi-program',1)
    part = el(root,'part',id='P1')
    tied = {}
    reference = []
    for n,hands in score.items():
        page,sy = loc[n]
        m = el(part,'measure',number=n)
        if n==6:
            m.set('implicit','yes')
        if n>1 and loc[n-1] != loc[n]:
            el(m,'print',**{('new-page' if sy==1 else 'new-system'):'yes'})
        if n in KEY or n in METER or n==177:
            a = el(m,'attributes')
            if n==1:
                el(a,'divisions',DIV)
            if n in KEY:
                sig = el(a,'key')
                if n in (89,125):
                    el(sig,'cancel',key)
                key = KEY[n]
                el(sig,'fifths',key)
            if n in METER:
                meter = METER[n]
                t = el(a,'time',**({'symbol':'common'} if n==1 else {}))
                el(t,'beats',meter)
                el(t,'beat-type',4)
            if n==1:
                el(a,'staves',2)
                clef(a,1,True)
            if n in (1,177):
                clef(a,2,False)
        length = DIV*(3 if n==6 else meter)
        directions(m,n)
        for hand,body in enumerate(hands):
            voices = body.split(' / ')
            for layer,s in enumerate(voices):
                voice = 1+hand*4+layer
                staff = 2 if n<=4 else hand+1
                if hand or layer:
                    el(el(m,'backup'),'duration',length)
                events,total = parse(s,key)
                require(total==length,(n,voice,total,length))
                slurs = 0
                seen = {}
                for i,(pos,dur,k,chord,marks) in enumerate(events):
                    if hand==0:
                        if n in WEDGE and pos==DIV*WEDGE[n]:
                            direction(m,'wedge',type='crescendo')
                        for start,b,end,c in OTTAVA:
                            if n==start and pos==DIV*b:
                                direction(m,'octave-shift',above=True,type='down',size=8)
                    if n==173 and hand==1 and pos==DIV:
                        clef(el(m,'attributes'),2,True)
                    prev = events[i-1][2] if i else None
                    after = events[i+1][2] if i+1<len(events) else None
                    endtie = voice in tied
                    if endtie:
                        require(tied.pop(voice)==chord,(n,'tie'))
                    if '~' in marks:
                        tied[voice]=chord
                    slurs += marks.count('(')-marks.count(')')
                    require(0<=slurs<=1,(n,'slur'))
                    for j,p in enumerate(chord or [None]):
                        note = el(m,'note')
                        single_grace = k=='0' and prev!='0' and after!='0'
                        if not dur:
                            el(note,'grace',slash='yes' if single_grace and n!=8 else 'no')
                        if j:
                            el(note,'chord')
                        if p:
                            step,alt,octv,acc = p
                            v = el(note,'pitch')
                            el(v,'step',step.upper())
                            if alt:
                                el(v,'alter',alt)
                            el(v,'octave',octv)
                            reference.append((n,voice,pos,dur,pitch(step,alt,octv)))
                        else:
                            el(note,'rest',**({'measure':'yes'} if dur==length else {}))
                        if dur:
                            el(note,'duration',dur)
                        ties = (['stop'] if endtie else [])+(['start'] if '~' in marks else [])
                        for mode in ties:
                            el(note,'tie',type=mode)
                        el(note,'voice',voice)
                        if p or dur!=length:
                            el(note,'type',('quarter' if n==8 else 'eighth') if single_grace else TYPES[k])
                            if k in ('3','6','12'):
                                el(note,'dot')
                        if p:
                            idx=(step,octv)
                            if (acc and seen.get(idx)!=alt) or (idx in seen and seen[idx]!=alt):
                                el(note,'accidental',ACCNAME[alt+2])
                            seen[idx]=alt
                        if k in TUP:
                            tm=el(note,'time-modification')
                            el(tm,'actual-notes',TUP[k][0])
                            el(tm,'normal-notes',TUP[k][1])
                        if p and (len(voices)>1 or n<=4):
                            el(note,'stem','down' if (layer or n<=4 and hand) else 'up')
                        el(note,'staff',staff)
                        if not j and k=='0' and not single_grace:
                            for level in (1,2):
                                el(note,'beam','begin' if after=='0' else 'end',number=level)
                        if not j and dur:
                            for level,label in beams(events,i):
                                el(note,'beam',label,number=level)
                        tup = k in TUP and (prev!=k or after!=k)
                        ornament = None
                        if n!=8 and not j:
                            if k=='0' and prev!='0':
                                ornament='start'
                            elif k!='0' and prev=='0':
                                ornament='stop'
                        if ties or '*' in marks or (not j and (marks or tup or ornament)):
                            no=el(note,'notations')
                            for mode in ties:
                                el(no,'tied',type=mode)
                            if not j:
                                if ornament:
                                    el(no,'slur',type=ornament,number=2)
                                for ch,mode in [('(','start'),(')','stop')]:
                                    if ch in marks:
                                        el(no,'slur',type=mode,number=voice)
                                if tup:
                                    el(no,'tuplet',type='start' if prev!=k else 'stop',number=1)
                                if '>' in marks or '.' in marks:
                                    el(el(no,'articulations'),'accent' if '>' in marks else 'staccato')
                                if '^' in marks:
                                    el(no,'fermata')
                            if '*' in marks:
                                el(no,'arpeggiate')
                    if hand==0 and dur:
                        for start,b,end,c in OTTAVA:
                            if n==end and pos+dur==DIV*c:
                                direction(m,'octave-shift',above=True,type='stop',size=8)
                        if n in WEDGE and pos+dur==length:
                            direction(m,'wedge',type='stop')
                require(not slurs,n)
        if n in (8,56,88,124,178):
            el(el(m,'barline',location='right'),'bar-style','light-heavy' if n==178 else 'light-light')
    require(not tied,tied)
    ET.indent(root)
    file=BASE/'mazurka.musicxml'
    ET.ElementTree(root).write(file,encoding='utf-8',xml_declaration=True)
    return file,reference

def readback(file,reference):
    """Walk the serialized MusicXML in document order and recover playback events."""
    root = ET.parse(file).getroot()
    require(len(root.findall('part'))==1 and not root.findall('.//repeat'),'form')
    require(root.findtext('.//staves')=='2','grand staff')
    for kind, begin, finish in [('slur','start','stop'),('tuplet','start','stop'),
                                ('octave-shift','down','stop'),('wedge','crescendo','stop'),
                                ('beam','begin','end')]:
        opened=defaultdict(int)
        for obj in root.iter(kind):
            idx=obj.get('number','1')
            what=obj.get('type',obj.text)
            opened[idx]+=int(what==begin)-int(what==finish)
            require(opened[idx]>=0,(kind,idx))
        require(not any(opened.values()),kind)
    seq = root.findall('part/measure')
    require(len(seq)==178 and seq[-1].findtext('barline/bar-style')=='light-heavy','extent')
    keys,meters,tempi,notes,heads,starts = {},{},{},[],[],{}
    pending = {}
    ticks = 0
    for n,m in enumerate(seq,1):
        require(int(m.get('number'))==n,n)
        starts[n] = ticks
        if m.find('attributes/key') is not None:
            keys[n]=int(m.findtext('attributes/key/fifths'))
        if m.find('attributes/time') is not None:
            meters[n]=int(m.findtext('attributes/time/beats'))
            require(m.findtext('attributes/time/beat-type')=='4',n)
        if m.find('sound') is not None:
            tempi[n]=int(m.find('sound').get('tempo'))
        pos = 0
        end = {}
        stat = defaultdict(list)
        expected=DIV*(4 if n<=8 and n!=6 else 3)
        for elmt in m:
            if elmt.tag=='backup':
                pos -= int(elmt.findtext('duration'))
                require(pos==0,(n,'backup'))
            if elmt.tag!='note':
                continue
            v=int(elmt.findtext('voice'))
            dur=int(elmt.findtext('duration','0'))
            require((dur==0)==(elmt.find('grace') is not None),n)
            typ = elmt.findtext('type')
            if dur and typ:
                units = {'whole':4*DIV,'half':2*DIV,'quarter':DIV,'eighth':DIV//2,
                         '16th':DIV//4,'32nd':DIV//8}[typ]
                if elmt.find('dot') is not None:
                    units=units*3//2
                num=int(elmt.findtext('time-modification/actual-notes','1'))
                den=int(elmt.findtext('time-modification/normal-notes','1'))
                require(dur*num==units*den,(n,typ,dur))
            if elmt.find('chord') is None:
                start=pos
                require(end.get(v,0)==pos,(n,pos,v))
                pos+=dur
                end[v]=pos
                group = [start,dur,[],elmt.find('.//accent') is not None,
                         elmt.find('.//staccato') is not None,elmt.find('.//arpeggiate') is not None]
                stat[v].append(group)
            else:
                require(group[1]==dur,(n,'chord duration'))
            p=elmt.find('pitch')
            if p is not None:
                num=pitch(p.findtext('step'),int(p.findtext('alter','0')),int(p.findtext('octave')))
                require(21<=num<=108,(n,num))
                heads.append((n,v,start,dur,num))
                group[2].append((num,{t.get('type') for t in elmt.findall('tie')}))
        require(set(end.values())=={expected} and {1,5} <= set(end),(n,end))
        for v, groups in stat.items():
            for start,it in groupby(groups,key=lambda a:a[0]):
                gs=list(it)
                require(gs[-1][1]>0 and all(g[1]==0 for g in gs[:-1]),(n,'graces'))
                span=min(DIV//12,gs[-1][1]//(2*len(gs)))
                for idx,(pos,dur,ch,accent,short,rolled) in enumerate(gs):
                    onset=ticks+pos+idx*span
                    stop=ticks+pos+dur if dur else onset+span
                    if short:
                        stop=onset+(stop-onset)//2
                    for degree,(num,ties) in enumerate(ch):
                        on=onset+(degree*DIV//24 if rolled else 0)
                        k=(v,num)
                        if 'stop' in ties:
                            note=pending.pop(k)
                            require(note[1]==onset,(n,'tie gap'))
                            note[1]=stop
                        else:
                            note=[on,stop,v,num,n,accent,dur==0]
                            notes.append(note)
                        if 'start' in ties:
                            pending[k]=note
        ticks+=expected
    require(not pending and heads==reference,'XML pitch, duration or tie mismatch')
    require((keys,meters,tempi)==(KEY,METER,TEMPO),'signature or tempo mismatch')
    require(ticks==541*DIV,ticks)
    return notes,starts,ticks

def vlq(val):
    require(0<=val<2**28,val)
    b=[val&127]
    val >>= 7
    while val:
        b.insert(0,128|(val&127))
        val >>= 7
    return bytes(b)

def meta(code,b):
    return bytes([255,code])+vlq(len(b))+b

def track(events,last):
    out=bytearray()
    t=0
    for tick,priority,data in sorted(events):
        out+=vlq(tick-t)+data
        t=tick
    out+=vlq(last-t)+meta(47,b'')
    return b'MTrk'+struct.pack('>I',len(out))+out

def midi(notes,starts,last):
    conductor=[(0,0,meta(3,('Franz Wald - '+TITLE).encode()))]
    hands=[[(0,0,meta(3,name)),(0,1,bytes([192+i,0]))]
           for i,name in enumerate([b'Piano RH',b'Piano LH'])]
    base={}
    vel=84
    for n,t in starts.items():
        if n in TEMPO:
            conductor.append((t,2,meta(81,round(60000000/TEMPO[n]).to_bytes(3,'big'))))
        if n in METER:
            conductor.append((t,2,meta(88,bytes([METER[n],2,24,8]))))
        if n in KEY:
            conductor.append((t,2,meta(89,bytes([KEY[n]%256,int(n in (1,125))]))))
        if n in WORDS:
            conductor.append((t,3,meta(6,(str(n)+' '+WORDS[n]).encode('latin-1'))))
        vel={'f':90,'ff':106,'mf':76,'pf':72}.get(DYN.get(n),vel)
        base[n]=vel
    expected=[]
    for a,b,v,num,n,accent,grace in notes:
        chan=0 if v==1 else 1
        level=base[n]+(9 if accent else 0)-(10 if grace else 0)-chan*5
        if DYN.get(n)=='sfz' and a==starts[n]:
            level+=19
        if n in WEDGE:
            level+=round(12*(a-starts[n])/(3*DIV))
        for first,goal in [(109,112),(117,120),(157,160),(170,176)]:
            if first<=n<goal:
                level+=round(14*(a-starts[first])/(starts[goal]-starts[first]))
        level=min(level,125)
        hands[chan].append((a,3,bytes([144+chan,num,level])))
        hands[chan].append((b,2,bytes([128+chan,num,0])))
        expected.append((a,b,chan,num,level))
    data=b'MThd'+struct.pack('>IHHH',6,1,3,DIV)
    data+=b''.join(track(e,last) for e in [conductor]+hands)
    f=BASE/'mazurka.mid'
    f.write_bytes(data)
    verify_midi(f,expected,last)
    return len(expected)

def verify_midi(f,expected,last):
    """Decode every event of this explicit-status SMF and match complete note spans."""
    data=f.read_bytes()
    require(struct.unpack('>4sIHHH',data[:14])==(b'MThd',6,1,3,DIV),'MIDI header')
    at=14
    recovered=[]
    def uint():
        nonlocal at
        val=0
        while True:
            byte=data[at]
            at+=1
            val=val*128+(byte&127)
            if byte<128:
                return val
    for i in range(3):
        tag,size=struct.unpack('>4sI',data[at:at+8])
        require(tag==b'MTrk',tag)
        at+=8
        end=at+size
        active={}
        t=0
        while at<end:
            t+=uint()
            status=data[at]
            at+=1
            if status==255:
                code=data[at]
                at+=1
                size=uint()
                at+=size
                if code==47:
                    require(t==last and at==end,'MIDI end')
            elif status>>4==12:
                at+=1
            else:
                require(status>>4 in (8,9),'MIDI status')
                ch=status&15
                num,level=data[at:at+2]
                at+=2
                k=ch,num
                if status>>4==9:
                    require(k not in active and 0<level<128,(k,t))
                    active[k]=(t,level)
                else:
                    start,vel=active.pop(k)
                    require(t>start,(k,start,t))
                    recovered.append((start,t,ch,num,vel))
        require(not active and t==last and at==end,'MIDI track')
    require(at==len(data) and sorted(recovered)==sorted(expected),'MIDI readback mismatch')

# Exceptions are specific to this impression. They do not indicate measured probabilities.
REVIEW = {
    1: 'Five descending sixteenths without a numeral on beat 3. Read as 5 in 4. Printed 10 on beat 4 read as 10 in 8.',
    3: 'Printed 11 above the last run. Read both hands as 11 thirty-seconds in the time of 8.',
    5: 'As in m. 1, infer 5 in 4 on beat 3 and 10 in 8 on beat 4. Both hands are one octave higher than m. 1.',
    6: 'Quarter note and two quarter rests on each staff. Retain three beats under common time. No fourth beat supplied.',
    8: 'Small unflagged bass octave before the whole notes interpreted as a grace octave. Its performance length is unspecified.',
    24: 'Carry the upper LH D4 over the system break into m. 25 as a tie.',
    25: 'Opening LH D4 continues the curved line from m. 24. Read as a tie by analogy with mm. 17–20.',
    28: 'Last RH beat read as eighth, sixteenth rest, low F-sharp sixteenth. LH top notes F-sharp4 then E4.',
    48: 'Last RH dotted eighth and sixteenth rest retained. Compare the different stem in m. 144.',
    63: 'Natural on bass G3, sharp on upper E4 of the close LH chord. Last RH interval F-sharp4 and B4.',
    68: 'Spot to right of high D-sharp6 could be a dot. Read half note after the first beat, matching LH and m. 100.',
    74: 'High ledger lines read as E6 with G-sharp6, then D-sharp6 with F-sharp6.',
    80: '8va ends after the arpeggiated quarter. The accented half is D-sharp5 at ordinary pitch.',
    83: 'Retain the B-sharp4 and the final B5 to B-sharp5, with both low Fs double sharp.',
    85: 'Densely spaced high ledger lines read as F-double-sharp6 with A-sharp6 after each A-sharp5 grace.',
    87: 'Read the double sharp in both octaves. The second A-sharp5 with F-double-sharp6 repeats the first.',
    95: 'Read natural on D4 of the LH A-flat3, C4, D4 chord. Last RH interval is E-flat4 with A-flat4.',
    109: 'The second-beat LH chord has G3 in the middle, unlike the B-flat3 in m. 117.',
    117: 'Retain B-flat3 as middle note of the second-beat LH chord. The octave sign continues over the RH.',
    123: 'Read the crowded RH flats as G-flat4, C-flat5, E-double-flat5. Last bass G octave has no flat and is natural.',
    124: 'Supply G-flat5 by octave doubling in the RH half chord. Only the lower G has an explicit flat. Retain E-double-flat in the bass.',
    125: 'Low octave at the signature change has two explicit flats. Preserve C-flat1 and C-flat2, sounding B0 and B1.',
    144: 'The last RH quarter plus a sixteenth rest overfills the bar. Read dotted eighth and sixteenth rest as in m. 48. LH starts on single F-sharp3.',
    154: 'High ledger lines read G6 with B6, then F-sharp6 with A6.',
    175: 'The 8va starts over the last sixteenth chord and continues to beat 1 of m. 176.',
    176: 'Read the 8va through the first chord only. Lower staff is still treble here and returns to bass for m. 177.'
}

def readable(line,key):
    result=[]
    for voice in line.split(' / '):
        tokens=[]
        for pos,dur,k,chord,marks in parse(voice,key)[0]:
            name='+'.join(step.upper()+['bb','b','','#','x'][alt+2]+str(octv)
                          for step,alt,octv,acc in chord) or 'rest'
            value={'0':'gr','1':'16','2':'8','3':'8.','4':'4','6':'4.',
                   '8':'2','12':'2.','16':'1','Q':'16[5/4]','T':'32[10/8]',
                   'U':'32[11/8]','S':'16[6/4]'}[k]
            tokens.append(name+'/'+value+('~' if '~' in marks else ''))
        result.append(' '.join(tokens))
    return ' || '.join(result)

def report(score,loc,heads,count,starts,last):
    with (BASE/'measures.csv').open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f)
        w.writerow(['measure','page','system','bar_in_system','fifths','meter','actual_quarters',
                    'section_or_direction','RH','LH','confidence','review_note'])
        for n,(rh,lh) in score.items():
            if n in KEY:
                key=KEY[n]
            bar=bar+1 if loc.get(n-1)==loc[n] else 1
            beats=(starts.get(n+1,last)-starts[n])//DIV
            w.writerow([n,*loc[n],bar,key,'4/4' if n<9 else '3/4',beats,WORDS.get(n,''),
                        readable(rh,key),readable(lh,key),'review' if n in REVIEW else 'high',
                        REVIEW.get(n,'')])
    seconds=sum((starts.get(n+1,last)-starts[n])/DIV*60/TEMPO[max(k for k in TEMPO if k<=n)]
                for n in score)
    lines=['Wald • Mazurka, Op. 58 • local validation',
           f'{len(score)} measures, {len(set(loc.values()))} systems, 9 pages, 2 staves',
           f'{last//DIV} quarter beats, {DIV} ticks per quarter, playback {seconds:.2f} s',
           f'{len(heads)} pitched noteheads including grace notes and tie continuations',
           f'{count} MIDI attacks, {len(heads)-count} tie continuations',
           f'{len(REVIEW)} measures with review notes in measures.csv',
           'All checks passed',
           '  Consecutive numbering and manually counted system lengths',
           '  Independent voice lengths, including three beats in m. 6',
           '  XML reparse, pitches, onsets, durations, chord alignment and tie continuity',
           '  XML signatures, tempos, final barline and absence of repeat elements',
           '  Balanced slurs, beams, tuplets, wedges and octave shifts',
           '  MIDI round trip, track lengths, attacks, releases, velocities and channels',
           'These tests check encoding and playback consistency. They cannot certify a visual reading.',
           '', 'Page   Systems (inclusive measure numbers)']
    for page in range(3,12):
        spans=[]
        for (p,sy),ns in groupby(score,key=loc.get):
            if p==page:
                bars=list(ns)
                spans.append(f'{bars[0]}–{bars[-1]}')
        lines.append(f'{page:4}   '+', '.join(spans))
    result='\n'.join(lines)+'\n'
    (BASE/'validation.txt').write_text(result,encoding='utf-8')
    print(result,end='')

def main():
    score,loc=source()
    file,heads=xml(score,loc)
    notes,starts,last=readback(file,heads)
    count=midi(notes,starts,last)
    report(score,loc,heads,count,starts,last)

if __name__=='__main__':
    main()

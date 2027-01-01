"""Rebuild the reading edition and its two listening copies. No scan processing."""
from __future__ import annotations
from collections import Counter, defaultdict
from copy import deepcopy
from pathlib import Path
import csv
import re
import xml.etree.ElementTree as ET

import mido
import music21 as m21
from score import rows

HERE = Path(__file__).resolve().parent
XML = HERE / 'transcription.musicxml'
DIV = 12
DUR = {'h':24,'q':12,'e':6,'d':9,'s':3,'t':4}
TYPE = dict(h='half',q='quarter',e='eighth',d='eighth',s='16th',t='eighth')
KEYS = {1:-3,34:-4,64:-5}
TEMPO = {1:62,15:152}
SYSTEMS = [1,15,21,27,34,39,45,51,57,63,68,73,78,83]
STARTS = (15,34,64)
ENDINGS = [(28,30,1),(31,33,2),(50,50,1),(51,51,2),(72,75,1),(76,79,2)]
ACCENTS = {(n,3): ix for n,ix in {
    22:(0,1,2,3),26:(0,1,2),27:(0,2),28:(0,2),29:(0,2),30:(0,),
    31:(0,2),85:(0,1),86:(0,1),87:(0,)}.items()}
for n in (41,44,50,79):
    ACCENTS[n,1]=(0,)
for n in (53,55,57):
    for voice in (1,3):
        ACCENTS[n,voice]=(0,1)
# (start measure, first event after the line). Event indices are zero-based.
OCTAVES = [(1,(14,1)), (64,(71,2)), (78,(81,6))]
# Check written pitches by name as well as by MIDI number.
PITCH = re.compile(r'([A-G])([bn]?)([1-7])')
def signature(n):
    return next(KEYS[k] for k in reversed(KEYS) if k<=n)

def raised(n,i):
    return int(any(start<=n and (n,i)<end for start,end in OCTAVES))

def sub(parent, tag, value=None, **attrs):
    e=ET.SubElement(parent,tag,{k.replace('_','-'):str(v) for k,v in attrs.items()})
    if value is not None:
        e.text=str(value)
    return e

def direction(m,tag,value=None,below=False,offset=0,sound=None,**attrs):
    obj=sub(m,'direction',placement='below' if below else 'above')
    sub(sub(obj,'direction-type'),tag,value,**attrs)
    if offset:
        sub(obj,'offset',offset)
    sub(obj,'staff',1)
    if sound:
        sub(obj,'sound',**sound)
    return obj

def directions(m,n):
    if n==1:
        direction(m,'words','INTRODUCTION.',font_weight='bold',default_y=115)
    if n in TEMPO:
        direction(m,'words','Adagio.' if n==1 else 'Vivace.',font_weight='bold',
                  default_y=90 if n==1 else 35,sound={'tempo':TEMPO[n]})
    if n in (15,64):
        d=direction(m,'dynamics',below=True,offset=12 if n==64 else 0)
        sub(d.find('direction-type/dynamics'),'ff')
    if n==34:
        # Historical sign looks like a modern coda. Here it is the target of D.S.
        direction(m,'segno',sound={'segno':'S'})
        direction(m,'words','Alto marcato.',below=True,offset=12,font_style='italic')
    if n in (38,59,65,72):
        direction(m,'words',{38:'Soprano marcato.',59:'crescendo',65:'sempre',72:'trem.'}[n],
                  below=True,offset=12 if n==59 else 0,font_style='italic')
    if n==79:
        direction(m,'words','D.S.  𝄌',below=True,font_weight='bold')
    if n==80:
        direction(m,'words','CODA.',font_weight='bold',default_y=102,sound={'coda':'C'})
    if n in [x[0] for x in OCTAVES]:
        direction(m,'octave-shift',type='down',size=8,number=1)

def left(m,n):
    start=next((v for a,b,v in ENDINGS if a==n),None)
    if n in STARTS or start:
        bl=sub(m,'barline',location='left')
        sub(bl,'bar-style','heavy-light' if n in STARTS else 'regular')
        if start:
            sub(bl,'ending',f'{start}.',number=start,type='start')
        if n in STARTS:
            sub(bl,'repeat',direction='forward')

def right(m,n):
    end=next((v for a,b,v in ENDINGS if b==n),None)
    if not end and n not in (63,88):
        return
    if n==79:
        # First encounter returns to S. On return, C is the next bar.
        # No earlier 'To Coda' words can be established in this printing.
        sub(m,'sound',dalsegno='S',tocoda='C')
    bl=sub(m,'barline',location='right')
    sub(bl,'bar-style','regular' if n==51 else 'light-light' if n==33 else 'light-heavy')
    if end:
        sub(bl,'ending',number=end,type='stop')
    if end==1 or n==79:
        # At 79 the dots reinforce the D.S., not another simple loop.
        sub(bl,'repeat',direction='backward')

def get_voices(n):
    for staff,(music,rhythms) in enumerate(rows[n],1):
        for j,(part,rhy) in enumerate(zip(music.split('|'),rhythms.split('|'),strict=True)):
            tokens=part.split()
            assert len(tokens)==len(rhy) and sum(DUR[u] for u in rhy)==24,(n,tokens,rhy)
            yield staff,2*staff-1+j,tokens,rhy

def groups(n,v,tokens,rhy):
    # Group eighths in pairs unless a longer beam is visible.
    if n in range(80,85):
        return [(i,i+1) for i in (1,4) if i+1<len(tokens) and 'X' not in tokens[i:i+2]]
    if n in (85,86) and v==1:
        return [(0,2),(3,5)]
    if rhy=='essee':
        return [(0,2),(3,4)]
    if rhy=='qds':
        return [(1,2)]
    if rhy=='eeee' and ((v==3 and n in [22,26,34,35,36,38,42,46,50,52,54,56,58])
                        or (v==1 and n in [28,31,32,52,54,56,58]) or 76<=n<=78):
        return [(0,3)]
    return [(i,i+1) for i in (0,2) if i+1<len(tokens) and
            all(x in 'eds' for x in rhy[i:i+2]) and 'R' not in tokens[i:i+2]]

def write_voice(m,n,staff,v,tokens,rhy,pending,expected):
    accidental_state={}
    beamed=groups(n,v,tokens,rhy)
    t=0
    for i,(raw,r) in enumerate(zip(tokens,rhy,strict=True)):
        hidden=raw=='X'
        tremolo=72<=n<=75 and staff==2
        tie_out=raw.endswith('~')
        token=raw.rstrip('~')
        notes=PITCH.findall(token)
        assert token in ('R','X') or (notes and ''.join(''.join(p) for p in notes)==token)
        if v==1 and 80<=n<=84 and not hidden and t%12!=8:
            direction(m,'words','l.h.' if i%3==0 else 'r.h.',font_size=9,
                      default_y=42 if i%3==0 else 65)
        if v==3 and n in (83,84) and not hidden and t%12!=8:
            di=direction(m,'words','l.h.' if t%12==0 else 'r.h.',font_size=9)
            di.find('staff').text='2'
        ties_next=set()
        for k,ps in enumerate(notes or [None]):
            x=sub(m,'note',**({'print_object':'no','print_spacing':'yes'} if hidden else {}))
            if k:
                sub(x,'chord')
            accidental=None
            tie_in=False
            if ps:
                step,acc,o=ps
                octv=int(o)+(raised(n,i) if staff==1 else 0)
                key=(step,octv)
                base=-int(step in 'BEADG'[:abs(signature(n))])
                alt={'n':0,'b':-1,'':base}[acc]
                if acc and (key not in accidental_state or accidental_state[key]!=alt):
                    accidental='natural' if acc=='n' else 'flat'
                elif not acc:
                    assert accidental_state.get(key,base)==base,(n,ps)
                accidental_state[key]=alt
                p=sub(x,'pitch')
                sub(p,'step',step)
                if alt:
                    sub(p,'alter',alt)
                sub(p,'octave',octv)
                name=(step,alt,octv)
                if name in pending[v]:
                    tie_in=True
                    pending[v].remove(name)
                if tie_out:
                    ties_next.add(name)
                expected[n,staff].append((t,DUR[r],name,tie_in,tie_out))
            else:
                sub(x,'rest',**({'measure':'yes'} if n==14 else {}))
                expected[n,staff].append((t,DUR[r],None,False,False))
            sub(x,'duration',DUR[r])
            ties=(['stop'] if tie_in else [])+(['start'] if tie_out else [])
            for which in ties:
                sub(x,'tie',type=which)
            sub(x,'voice',v)
            if n!=14 or staff!=2:
                sub(x,'type','half' if tremolo else TYPE[r])
            if r=='d':
                sub(x,'dot')
            if accidental:
                sub(x,'accidental',accidental)
            if r=='t' or tremolo:
                tm=sub(x,'time-modification')
                sub(tm,'actual-notes',3 if r=='t' else 2)
                sub(tm,'normal-notes',2 if r=='t' else 1)
            if ps:
                if v in (1,2) and '|' in rows[n][0][0]:
                    sub(x,'stem','up' if v==1 else 'down')
                elif 80<=n<=84:
                    sub(x,'stem','down' if t%12==0 or (n>=83 and t%12==8 and (n==84 or t>=12)) else 'up')
                elif tremolo:
                    sub(x,'stem','up')
            sub(x,'staff',staff)
            if not k:
                for a,b in beamed:
                    if a<=i<=b:
                        sub(x,'beam','begin' if a==i else 'end' if i==b else 'continue',number=1)
                        if r=='s':
                            sub(x,'beam',('begin' if rhy=='essee' and i==1 else
                                         'end' if rhy=='essee' else 'backward hook'),number=2)
            nt=ET.Element('notations')
            for which in ties:
                sub(nt,'tied',type=which)
            if not k:
                if r=='t' and v==1 and n in (80,81,82,83,85,86) and (n!=83 or i<3):
                    if i%3!=1:
                        sub(nt,'tuplet',type='start' if i%3==0 else 'stop',number=1)
                if 80<=n<=83 and i<6 and v==1 and (n!=83 or i<3) and i%3!=1:
                    sub(nt,'slur',type='start' if i%3==0 else 'stop',number=1,placement='below')
                if (n==1 or n==14 and i==0) and v==1:
                    orn=sub(nt,'ornaments')
                    if n==1:
                        sub(orn,'trill-mark')
                    sub(orn,'wavy-line',type='start' if n==1 else 'stop',number=1)
                if tremolo:
                    sub(sub(nt,'ornaments'),'tremolo',3,type='start' if i==0 else 'stop')
                if i in ACCENTS.get((n,v),()):
                    sub(sub(nt,'articulations'),'accent')
            if len(nt):
                x.append(nt)
        assert not pending[v],('unmatched tie',n,v,pending[v])
        pending[v]=ties_next
        t+=DUR[r]
        if v==1 and any((n,i+1)==end for _,end in OCTAVES):
            direction(m,'octave-shift',type='stop',size=8,number=1)

def make_xml():
    assert sorted(rows)==list(range(1,89))
    root=ET.Element('score-partwise',version='4.0')
    title='Company B. Galop.'
    sub(sub(root,'work'),'work-title',title)
    sub(root,'movement-title',title)
    ident=sub(root,'identification')
    sub(ident,'creator','Jno. P. Dougherty',type='composer')
    sub(ident,'rights','Copyright 1881, Chester, Pa.')
    enc=sub(ident,'encoding')
    sub(enc,'software','Company B. Galop — manual transcription')
    sub(enc,'encoding-description','Reading edition. See README and confidence.csv for conjectural readings.')
    sub(ident,'source','Printed pp. 3–5, scans 002–004')
    sp=sub(sub(root,'part-list'),'score-part',id='P1')
    sub(sp,'part-name','Piano')
    sub(sub(sp,'score-instrument',id='P1-I1'),'instrument-name','Piano')
    instr=sub(sp,'midi-instrument',id='P1-I1')
    sub(instr,'midi-channel',1)
    sub(instr,'midi-program',1)
    part=sub(root,'part',id='P1')
    pending=defaultdict(set)
    expected=defaultdict(list)
    for n in sorted(rows):
        m=sub(part,'measure',number=n)
        if n in SYSTEMS[1:]:
            sub(m,'print',**({'new_page':'yes'} if n in (34,63) else {'new_system':'yes'}))
        left(m,n)
        if n in KEYS or n in (78,83):
            attr=sub(m,'attributes')
            if n==1:
                sub(attr,'divisions',DIV)
            if n in KEYS:
                k=sub(attr,'key')
                sub(k,'fifths',KEYS[n])
                sub(k,'mode','major')
            if n==1:
                time=sub(attr,'time')
                sub(time,'beats',2)
                sub(time,'beat-type',4)
                sub(attr,'staves',2)
            if n in (1,78,83):
                for staff in ([1,2] if n==1 else [2]):
                    cl=sub(attr,'clef',number=staff)
                    treble=staff==1 or n==78
                    sub(cl,'sign','G' if treble else 'F')
                    sub(cl,'line',2 if treble else 4)
        directions(m,n)
        for staff,v,tok,rhy in get_voices(n):
            if v!=1:
                sub(sub(m,'backup'),'duration',24)
            write_voice(m,n,staff,v,tok,rhy,pending,expected)
        if n==88:
            direction(m,'words','Fin de Galop',below=True,default_y=-175,halign='right')
        right(m,n)
    assert not any(pending.values())
    ET.indent(root,space='  ')
    XML.write_bytes(b'<?xml version="1.0" encoding="utf-8"?>\n'
        b'<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 4.0 Partwise//EN" '
        b'"http://www.musicxml.org/dtds/partwise.dtd">\n'+ET.tostring(root,encoding='utf-8')+b'\n')
    return expected

WRITTEN=list(range(1,89))
EXPANDED=[i for a,b in ((1,30),(15,27),(31,50),(34,49),(51,75),(64,71),(76,88))
          for i in range(a,b+1)]

def events(measure):
    """Return each chord member separately, preserving individual tie information."""
    for e in measure.recurse().notesAndRests:
        start=e.getOffsetInHierarchy(measure)
        for el in e.notes if e.isChord else [e]:
            yield start, e.quarterLength, el, bool(e.articulations)

def check_score(s,expected,order):
    assert len(s.parts)==2
    for staff,p in enumerate(s.parts,1):
        bars=list(p.getElementsByClass(m21.stream.Measure))
        assert [m.number for m in bars]==order
        assert p.highestTime==2*len(order)
        first=bars[0]
        assert first.timeSignature.ratioString=='2/4' and first.keySignature.sharps==-3
        assert first.clef.sign==('G' if staff==1 else 'F')
        for index,m in enumerate(bars):
            assert m.highestTime==2 and m.offset==2*index
            assert m.barDuration.quarterLength==2
            if m.number in KEYS:
                assert m.keySignature.sharps==KEYS[m.number]
            for voice in list(m.voices) or [m]:
                pos=0
                for e in voice.notesAndRests:
                    assert pos==e.offset and e.quarterLength>0,(m.number,staff,pos,e)
                    pos=m21.common.opFrac(pos+e.quarterLength)
                assert pos==2
            actual=[]
            for onset,duration,e,_ in events(m):
                name=None
                if not e.isRest:
                    q=e.pitch
                    assert 21<=q.midi<=108
                    name=(q.step,q.accidental.alter if q.accidental else 0,q.octave)
                typ=e.tie.type if e.tie else None
                actual.append((onset*DIV,duration*DIV,name,typ in ('stop','continue'),
                               typ in ('start','continue')))
            assert Counter(actual)==Counter(expected[m.number,staff]),(m.number,staff,actual,expected[m.number,staff])

def expand(s):
    # Keep all barlines and all six brackets. The written D.S. with its
    # crosshair does not become a standalone music21 repeat command.
    copy=deepcopy(s)
    return copy.expandRepeats()

PPQ=480
def performance(part,staff):
    # Derive all notes from the imported (or expanded) music21 stream.
    active={}
    for j,m in enumerate(part.getElementsByClass(m21.stream.Measure)):
        base=j*2*PPQ
        n=m.number
        for offset,dur,e,accent in events(m):
            if e.isRest:
                continue
            pitch=e.pitch.midi
            vel=({1:64,2:56} if n<=14 else {1:94,2:80})[staff]
            if 34<=n<=58:
                vel-=13
            if 59<=n<=63:
                vel+=4*(n-61)
            if accent:
                vel+=10
            start=base+int(offset*PPQ)
            end=start+int(dur*PPQ)
            if staff==1 and (n<=13 or n==14 and offset==0):
                # A continuous Bb5-C6 trill, then the written resolution.
                assert pitch==82
                if n==14:
                    yield start,end,pitch,vel
                else:
                    for k in range(16):
                        tick=start+k*PPQ//8
                        yield tick,tick+PPQ//8,pitch+2*(k%2),vel-5*(k%2)
                continue
            if staff==2 and 72<=n<=75:
                for k in range(8):
                    tick=base+int(offset)*PPQ//8+k*PPQ//4
                    yield tick,tick+PPQ//8,pitch,vel-12
                continue
            typ=e.tie.type if e.tie else None
            if typ in ('continue','stop'):
                a,until,vel=active.pop(pitch)
                assert until==start
                start=a
            if typ in ('start','continue'):
                assert pitch not in active
                active[pitch]=(start,end,vel)
            else:
                yield start,end,pitch,vel
    assert not active

def write_midi(s,order,file):
    midi=mido.MidiFile(type=1,ticks_per_beat=PPQ)
    end=2*PPQ*len(order)
    def track(name,items):
        tr=midi.add_track(name)
        last=0
        for t,priority,msg in sorted(items,key=lambda x:x[:2]):
            assert last<=t<=end
            tr.append(msg.copy(time=t-last))
            last=t
        tr.append(mido.MetaMessage('end_of_track',time=end-last))
    meta=[(0,0,mido.MetaMessage('time_signature',numerator=2,denominator=4))]
    for i,n in enumerate(order):
        tick=i*2*PPQ
        if n in TEMPO:
            meta.append((tick,1,mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(TEMPO[n]))))
        if n in KEYS:
            meta.append((tick,2,mido.MetaMessage('key_signature',key={1:'Eb',34:'Ab',64:'Db'}[n])))
        if n in SYSTEMS or n in (64,72,76,79,80):
            meta.append((tick,3,mido.MetaMessage('marker',text=f'm. {n}')))
    track('Company B. Galop - Jno. P. Dougherty',meta)
    wanted=Counter()
    for ch,p in enumerate(s.parts):
        items=[(0,-1,mido.Message('program_change',channel=ch,program=0))]
        for a,b,pitch,vel in performance(p,ch+1):
            assert a<b and 0<vel<128
            wanted[ch,pitch,a,b,vel]+=1
            items.append((a,1,mido.Message('note_on',channel=ch,note=pitch,velocity=vel)))
            items.append((b,0,mido.Message('note_off',channel=ch,note=pitch,velocity=0)))
        track(['Piano - upper staff','Piano - lower staff'][ch],items)
    midi.save(file)
    # Check actual file bytes, not just the in-memory object.
    result=mido.MidiFile(file)
    assert len(result.tracks)==3 and result.ticks_per_beat==PPQ
    actual=Counter()
    for tr in result.tracks:
        t=0
        live={}
        for msg in tr:
            t+=msg.time
            if msg.type=='note_on':
                assert (msg.channel,msg.note) not in live
                live[msg.channel,msg.note]=(t,msg.velocity)
            elif msg.type=='note_off':
                a,vel=live.pop((msg.channel,msg.note))
                actual[msg.channel,msg.note,a,t,vel]+=1
        assert not live and t==end
    assert actual==wanted
    return f'{file.name}: {len(order)} bars, {len(order)*2} quarters, {sum(actual.values())} attacks, {result.length:.2f} seconds'

def check_document():
    root=ET.parse(XML).getroot()
    assert len(root.findall('part'))==1
    bars=root.findall('part/measure')
    assert [int(m.get('number')) for m in bars]==WRITTEN
    assert [(i,int(m.findtext('attributes/key/fifths'))) for i,m in enumerate(bars,1)
            if m.find('attributes/key') is not None]==list(KEYS.items())
    for kind,locations in [('forward',list(STARTS)),('backward',[30,50,75,79])]:
        assert [i for i,m in enumerate(bars,1)
                if m.find(f"barline/repeat[@direction='{kind}']") is not None]==locations
    for attr,value,n in [('segno','S',34),('dalsegno','S',79),('tocoda','C',79),('coda','C',80)]:
        assert bars[n-1].find(f".//sound[@{attr}='{value}']") is not None
    assert bars[77].findtext('attributes/clef/sign')=='G'
    assert bars[82].findtext('attributes/clef/sign')=='F'
    assert len(root.findall('.//tremolo'))==8
    assert len(root.findall('.//octave-shift'))==6
    with (HERE/'confidence.csv').open(encoding='utf-8',newline='') as f:
        readings=list(csv.DictReader(f))
    assert [int(row['measure']) for row in readings]==WRITTEN
    for n,row in enumerate(readings,1):
        page=3+(n>=34)+(n>=63)
        first={3:1,4:34,5:63}[page]
        starts=[s for s in SYSTEMS if first<=s<=n]
        assert int(row['printed_page'])==page and row['scan']==f'00{page-1}.jpg'
        assert int(row['system_on_page'])==len(starts) and int(row['bar_in_system'])==n-starts[-1]+1
        assert row['confidence'] in ('high','medium','low') and row['reading_and_basis']

def main():
    if not __debug__:
        raise SystemExit('Run without -O so the transcription checks are active.')
    expected=make_xml()
    check_document()
    s=m21.converter.parse(XML,forceSource=True)
    check_score(s,expected,WRITTEN)
    for p in s.parts:
        assert [(b.getFirst().number,b.getLast().number,b.numberRange[0])
                for b in p.recurse().getElementsByClass(m21.spanner.RepeatBracket)]==ENDINGS
    ex=expand(s)
    check_score(ex,expected,EXPANDED)
    check_score(s,expected,WRITTEN)
    print(f'{XML.name}: 2 staves, 88 written measures, all voices in 2/4. '
          f'{sum(ev[2] is not None for row in expected.values() for ev in row)} pitched noteheads.')
    print(write_midi(s,WRITTEN,HERE/'transcription.mid'))
    print(write_midi(ex,EXPANDED,HERE/'transcription-repeats-expanded.mid'))

if __name__=='__main__':
    main()

"""Build, reopen and audit the engraved score, then perform that XML once."""
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
import re
import xml.etree.ElementTree as ET

import mido
import music21 as m
from score import bars

HERE = Path(__file__).resolve().parent
XML = HERE / 'carnival-march-brillante-combined.musicxml'
MID = HERE / 'transcription.mid'
TITLE = 'Carnival. March Brillante'
SYSTEMS = [
    [1,7,13,20,27], [34,41,48,55,62,69], [76,81,87,93,99,105],
    [112,119,126,133,139,144], [150,155,160,165,170,175]
]
# Positive wedges grow, negative ones diminish. Values are bar numbers.
CRES = [4,6,12,16,19,21,22,23,27,29,32,36,37,39,43,48,52,56,
        59,61,64,68,69,71,76,84,92,100,107,109,113,115,117,123,
        125,129,131,133,142,144,147,150,154,157,159,160,161,165,
        167,170,174,175,177]
DIM = [1,3,9,10,11,13,14,15,17,18,20,25,26,28,30,31,33,34,35,38,
       41,42,45,46,47,49,50,51,53,54,55,57,58,60,62,63,65,66,67,
       70,73,80,81,86,96,97,106,111,112,119,121,122,127,128,135,
       137,139,141,148,149,151,152,153,155,156,158,163,164,166,
       168,169,171,172,173,176]
DYNAMICS = {1:'ff',21:'f',35:'f',53:'f',67:'f',75:'f',106:'ff',
            107:'f',122:'ff',123:'f',137:'ff',139:'ff',159:'f',173:'f'}
# Where the original brings the staves close, shorten wedge endpoints
# to the nearest attack. These are offsets in quarter notes.
HAIRPINS = {n:(0,1.75,1 if n in CRES else -1) for n in CRES+DIM}
for n in [1,139]: HAIRPINS[n]=(.75,1.5,-1)
for n in [4,16,23,142,154,161]: HAIRPINS[n]=(1,1.75,1)
for n in [3,141]: HAIRPINS[n]=(.5,1.5,-1)
for n in [36,68,174]: HAIRPINS[n]=(1,1.75,1)
for n in [12,150]: HAIRPINS[n]=(0,.75,1)
for n in [73,106,122]: HAIRPINS[n]=(.5,1.75,-1)
for n in [111,119,127,135]: HAIRPINS[n]=(0,1.75,-1)


def make_note(symbol, dur, flats, state):
    if symbol in ('r','_'):
        el = m.note.Rest()
        el.style.hideObjectOnPrint = symbol == '_'
    else:
        pitches = []
        groups = re.findall(r'([a-g])([n#-]?)([1-7])', symbol)
        assert ''.join(''.join(g) for g in groups) == symbol and groups, symbol
        for letter, modifier, octave in groups:
            default = '-' if letter in 'bead'[:flats] else 'n'
            want = modifier or default
            prev = state.get((letter,octave), default)
            p = m.pitch.Pitch(letter.upper()+octave)
            if want != 'n' or prev != want or modifier:
                p.accidental = m.pitch.Accidental({'#':1, '-':-1, 'n':0}[want])
                p.accidental.displayStatus = prev != want or (
                    bool(modifier) and (letter,octave) not in state)
            state[letter,octave] = want
            pitches.append(p)
        el = m.note.Note(pitches[0]) if len(pitches)==1 else m.chord.Chord(pitches)
    el.quarterLength = Q(1,6) if dur=='t' else Q(int(dur),4)
    return el


def beam(events):
    """Beam sixteenths by beat and simpler figures across the measure."""
    for lev in (1,2):
        for i,e in enumerate(events):
            if e.isRest or e.quarterLength > 1/(2**lev): continue
            def joins(j):
                if j<0 or j>=len(events): return False
                other=events[j]
                if other.isRest or other.quarterLength > 1/(2**lev): return False
                if lev==2 or len(events)>=5:
                    return int(e.offset)==int(other.offset)
                return True
            left, right = joins(i-1), joins(i+1)
            if left or right:
                e.beams.append('continue' if left and right else 'stop' if left else 'start')
            elif lev==2 and len(e.beams):
                e.beams.append('partial', 'left' if e.offset%1==.75 else 'right')


def enter(container, spec, n, staff, state, part):
    rhythm, *symbols = spec.split()
    if n == 72:
        rhythm += 'ttt'
        symbols += (['e4e5','f4f5','g4g5'] if staff==1 else ['e2e3','f2f3','g2g3'])
    notes, pending, last = [], None, None
    for i,(dur,sym) in enumerate(zip(rhythm, symbols, strict=True)):
        if sym == '.': sym=last
        last=sym
        g=None
        if '/' in sym:
            before,sym=sym.split('/')
            g=make_note(before,'2',3,state).getGrace()
            g.duration.slash=True
            g.stemDirection='up'
            container.append(g)
        flats=4 if 73<=n<=138 or (n==72 and i>=3) else 3
        ev=make_note(sym.rstrip('~'),dur,flats,state)
        if pending:
            assert [p.nameWithOctave for p in pending.pitches]==[p.nameWithOctave for p in ev.pitches]
            ev.tie=m.tie.Tie('stop')
            pending=None
        if sym.endswith('~'):
            ev.tie=m.tie.Tie('start')
            pending=ev
        if dur=='t':
            t=ev.duration.tuplets[0]
            if rhythm[i-1]!='t': t.type='start'
            elif i==len(rhythm)-1 or rhythm[i+1]!='t': t.type='stop'
            t.bracket=False
        if staff==2 and n in (1,2,3,139,140,141) and not i:
            ev.articulations.append(m.articulations.Accent())
        if n in (20,158) and staff==1 and ev.isNote:
            ev.stemDirection='up' if len(symbols)==3 else 'down'
        container.append(ev)
        if g is not None:
            curve=m.spanner.Slur(g,ev)
            curve.placement='below'
            part.insert(0,curve)
        notes.append(ev)
    assert pending is None
    assert container.highestTime==(1.5 if n==178 else 2), (staff,n,spec,container.highestTime)
    if n==72:
        beam(notes[:2])
        beam(notes[3:])
    else:
        beam(notes)
    if staff==2 and n==137:
        part.insert(0,m.spanner.Slur(notes[1],notes[2]))
    if staff==2 and n==138:
        part.insert(0,m.spanner.Slur(part.measure(137).notes[-1],notes[0]))
    if staff==1 and n in (12,16,32,56,64,76,81,84,87,92,97,100,103,104,150,154,161,170):
        start = 3 if n in (12,150) else 1 if n in (32,56,64,81,87,97,103,104,170) else 0
        part.insert(0,m.spanner.Slur(notes[start],notes[-1]))
    if staff==1 and n==72: part.insert(0,m.spanner.Slur(notes[3],notes[-1]))


def compose():
    score=m.stream.Score()
    score.metadata=m.metadata.Metadata(title=TITLE, composer='Emile De Coen')
    score.metadata.copyright='Boston, White, Smith & Co., 1884'
    parts=[]
    for staff in (1,2):
        p=m.stream.PartStaff(id='Piano'+str(staff))
        p.partName='Piano'
        inst=m.instrument.Piano()
        inst.partId='P1'
        inst.instrumentId='I1'
        p.insert(0,inst)
        parts.append(p)
        for n, pair in enumerate(bars,1):
            mm=m.stream.Measure(number=n)
            if n==1:
                mm.insert(0, m.clef.TrebleClef() if staff==1 else m.clef.BassClef())
                mm.insert(0,m.meter.TimeSignature('2/4'))
            if n in (1,139): mm.insert(0,m.key.KeySignature(-3))
            if n==73: mm.insert(0,m.key.KeySignature(-4))
            if n in [8,24,56,74,138,146,162]: mm.rightBarline=m.bar.Barline('double')
            if n==178:
                mm.rightBarline=m.bar.Barline('final')
                mm.paddingRight=.5
            if staff==1:
                if n in [s[0] for s in SYSTEMS[1:]]:
                    mm.insert(0,m.layout.PageLayout(isNew=True))
                elif n>1 and any(n in s for s in SYSTEMS):
                    mm.insert(0,m.layout.SystemLayout(isNew=True))
            state={}
            layers=pair[staff-1].split('|')
            for j,spec in enumerate(layers):
                container=mm if len(layers)==1 else m.stream.Voice(id=str(j+1))
                enter(container,spec,n,staff,state,p)
                if container is not mm: mm.insert(0,container)
            if staff==1:
                if n in DYNAMICS:
                    dyn=m.dynamics.Dynamic(DYNAMICS[n])
                    dyn.placement='below'
                    mm.insert(.5 if n in (1,139) else 0,dyn)
                if n in (1,8,52,75):
                    words={1:'Moderato.',8:'Tempo March Brillante.',52:'cres.',75:'Trio.'}[n]
                    tx=m.expressions.TextExpression(words)
                    tx.placement='below' if n==52 else 'above'
                    tx.style.fontStyle='italic' if n==52 else 'bold'
                    mm.insert({8:1.5,52:1}.get(n,0),tx)
            p.append(mm)
        score.insert(0,p)
    score.insert(0,m.layout.StaffGroup(parts,name='Piano',symbol='brace',barTogether=True))
    return score


def finish_xml():
    """Keep the mid-bar signature, breaks and performance marks explicit."""
    root=ET.parse(XML).getroot()
    measures=root.findall('part/measure')
    assert len(measures)==len(bars) and len(root.findall('part'))==1
    assert root.findtext('.//staves')=='2'
    enc=root.find('identification/encoding')
    enc.remove(enc.find('encoding-date'))
    for kind in ['new-system','new-page']:
        ET.SubElement(enc,'supports',element='print',attribute=kind,type='yes',value='yes')
    div=int(root.findtext('.//divisions'))
    # The signature change precedes the last eighth, not the next downbeat.
    change=measures[72].find('attributes')
    measures[72].remove(change)
    lead=measures[71]
    where=list(lead).index(lead.find('note[time-modification]'))
    mid=ET.fromstring('<barline location="middle"><bar-style>light-light</bar-style></barline>')
    lead.insert(where,mid)
    lead.insert(where+1,change)
    measures[-1].set('implicit','yes')
    for n,mm in enumerate(measures,1):
        for dr in mm.findall('direction'):
            words=dr.findtext('direction-type/words')
            if words in ('Moderato.','Tempo March Brillante.'):
                ET.SubElement(dr,'sound',tempo='88' if n==1 else '116')
        # Voice 5 is consistently reserved for the lower staff.
        for note in mm.findall('note'):
            if note.findtext('staff')=='2':
                note.find('voice').text='5'
        if n in HAIRPINS:
            a,b,sign=HAIRPINS[n]
            idx=list(mm).index(mm.find('note'))
            for t,what in ((a,'crescendo' if sign>0 else 'diminuendo'),(b,'stop')):
                dr=ET.Element('direction',placement='below')
                typ=ET.SubElement(dr,'direction-type')
                ET.SubElement(typ,'wedge',type=what,number='1')
                ET.SubElement(dr,'offset').text=str(round(t*div))
                ET.SubElement(dr,'staff').text='1'
                mm.insert(idx,dr)
                idx+=1
    ET.indent(root,space='  ')
    XML.write_bytes(b'<?xml version="1.0" encoding="utf-8"?>\n'
                    b'<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 4.0 Partwise//EN" '
                    b'"http://www.musicxml.org/dtds/partwise.dtd">\n'
                    + ET.tostring(root,encoding='utf-8')+b'\n')


def fingerprint(mm):
    """Compare individual tone slots, including grace notes and ties."""
    return Counter((Q(ev.offset),Q(ev.quarterLength),p.nameWithOctave,
                    ev.tie.type if ev.tie else '',ev.duration.isGrace)
                   for ev in mm.flatten().notes for p in ev.pitches)


def audit(source, parsed):
    assert len(parsed.parts)==2
    for p in parsed.parts:
        keys=[(ks.getOffsetInHierarchy(p),ks.sharps)
              for ks in p.recurse().getElementsByClass(m.key.KeySignature)]
        assert keys==[(0,-3),(143.5,-4),(276,-3)], keys
    total=0
    for pre,post in zip(source.parts,parsed.parts,strict=True):
        assert pre.highestTime==post.highestTime==355.5
        before=list(pre.getElementsByClass(m.stream.Measure))
        after=list(post.getElementsByClass(m.stream.Measure))
        assert len(before)==len(after)==178
        for i,(a,b) in enumerate(zip(before,after),1):
            assert a.number==b.number==i
            assert a.offset==b.offset==2*(i-1)
            assert a.highestTime==b.highestTime==(1.5 if i==178 else 2)
            x,y=fingerprint(a),fingerprint(b)
            assert x==y,(i,x-y,y-x)
            total+=sum(x.values())
    print(f'XML round trip OK: {total} written pitches on two staves, 178 measures.')


PPQ=960
def midi_from_xml(parsed):
    """No repeat expansion. Read marks and tempo from the file as well."""
    root=ET.parse(XML)
    div=int(root.findtext('.//divisions'))
    out=mido.MidiFile(type=1,ticks_per_beat=PPQ)
    length=int(parsed.highestTime*PPQ)
    def tick(q): return round(q*PPQ)
    def emit(name,events):
        tr=out.add_track(name)
        now=0
        for pos,_,msg in sorted(events,key=lambda it:it[:2]):
            assert now<=pos<=length
            tr.append(msg.copy(time=pos-now))
            now=pos
        tr.append(mido.MetaMessage('end_of_track',time=length-now))
    meta=[(0,0,mido.MetaMessage('time_signature',numerator=2,denominator=4))]
    wedges={}
    base={}
    for mm in root.findall('part/measure'):
        num=int(mm.get('number'))
        origin=2*(num-1)
        t=Q(0)
        for e in mm:
            if e.tag=='backup': break
            if e.tag=='note' and e.find('chord') is None:
                t+=Q(int(e.findtext('duration','0')),div)
            if e.tag=='attributes' and e.find('key') is not None:
                name={'-3':'Eb','-4':'Ab'}[e.findtext('key/fifths')]
                meta.append((tick(origin+t),1,mido.MetaMessage('key_signature',key=name)))
            if e.tag!='direction': continue
            qt=t+Q(int(e.findtext('offset','0')),div)
            snd=e.find('sound')
            if snd is not None and 'tempo' in snd.attrib:
                meta.append((tick(origin+qt),2,mido.MetaMessage('set_tempo',
                           tempo=mido.bpm2tempo(float(snd.get('tempo'))))))
            text=e.findtext('direction-type/words')
            if text and text!='cres.':
                meta.append((tick(origin+qt),3,mido.MetaMessage('marker',text=text)))
            dyn=e.find('direction-type/dynamics')
            if dyn is not None:
                base[origin+qt]={'ff':98,'f':87}[dyn[0].tag]
            w=e.find('direction-type/wedge')
            if w is not None:
                if w.get('type')=='stop':
                    wedges[num]=(start,qt,sign)
                else:
                    start,sign=qt,(1 if w.get('type')=='crescendo' else -1)
    emit(TITLE,meta)
    expected=Counter()
    for ch,part in enumerate(parsed.parts):
        events=[(0,-1,mido.Message('program_change',channel=ch,program=0))]
        pending={}
        def strike(pitch,on,off,velocity):
            expected[ch,pitch,on]+=1
            events.extend([(on,1,mido.Message('note_on',channel=ch,note=pitch,velocity=velocity)),
                           (off,0,mido.Message('note_off',channel=ch,note=pitch,velocity=0))])
        for mm in part.getElementsByClass(m.stream.Measure):
            grace=[]
            for ev in mm.flatten().notes:
                if ev.duration.isGrace:
                    grace.extend(ev.pitches)
                    continue
                t=mm.offset+ev.offset
                vel=next((v for when,v in reversed(base.items()) if when<=t),88)
                if mm.number in wedges:
                    a,b,sign=wedges[mm.number]
                    vel+=sign*round(14*(max(0,min(1,(ev.offset-a)/(b-a)))-.5))
                vel+=3 if ev.offset==0 else 0
                if ch: vel-=11
                if ev.articulations: vel+=7
                on=tick(t)
                off=tick(t+ev.quarterLength)
                if grace:
                    gdur=min(PPQ//16,(off-on)//4)
                    for gp in grace: strike(gp.midi,on,on+gdur,vel-12)
                    grace=[]
                    on+=gdur
                kind=ev.tie.type if ev.tie else None
                for pit in ev.pitches:
                    key=pit.midi
                    if kind=='start':
                        assert key not in pending
                        pending[key]=(on,vel)
                    else:
                        start_at,v=pending.pop(key) if kind=='stop' else (on,vel)
                        strike(key,start_at,off,v)
            assert not grace
        assert not pending
        emit('Piano upper' if not ch else 'Piano lower',events)
    out.save(MID)
    actual=Counter()
    check=mido.MidiFile(MID)
    for tr in check.tracks:
        t=0
        active=set()
        for ev in tr:
            t+=ev.time
            if ev.type=='note_on':
                assert ev.note not in active and ev.velocity>0
                actual[ev.channel,ev.note,t]+=1
                active.add(ev.note)
            elif ev.type=='note_off': active.remove(ev.note)
        assert not active and t==length
    assert actual==expected
    print(f'MIDI verified: {sum(actual.values())} attacks, {length} ticks, {check.length:.2f} seconds.')


def main():
    source=compose()
    source.write('musicxml',fp=XML,makeNotation=False)
    finish_xml()
    parsed=m.converter.parse(XML,forceSource=True)
    audit(source,parsed)
    midi_from_xml(parsed)

if __name__=='__main__':
    main()


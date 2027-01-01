"""Build the 1893 piano reading, then audit it against the supplied OMR."""
from collections import Counter, defaultdict
from pathlib import Path
from fractions import Fraction
from xml.etree import ElementTree as ET
import csv
import re
import music21 as m21
import mido

HERE = Path(__file__).resolve().parent
BASE = HERE / 'dragoons-march-corrected.musicxml'
SYSTEMS = [[1,6,10,14], [18,23,28,33,38,44], [50,55,60,66,71,76],
           [82,89,95,101,106,113], [118,124,130,136,141,146],
           [152,157,162,168,173], [178,183,188,193,198]]
LOC = {}
for page, systems in enumerate(SYSTEMS,3):
    for sys, first in enumerate(systems,1):
        for n in range(first,204):
            LOC[n] = (page,sys,n-first+1)
# All internal times are in sixteenths. An x is white space in the source.
LENGTH = {'0':0, 'h':1, '':2, '1':2, '2':4, '3':6, '4':8, '6':12}
TYPE = {0:'eighth', 1:'16th', 2:'eighth', 4:'quarter', 6:'quarter', 8:'half', 12:'half'}
KEY = {s:-int(s in 'BEA') for s in 'CDEFGAB'}
DYNAMICS = {2:'f',12:'ff',34:'ff',37:'mf',50:'mf',66:'f',78:'f',82:'mf',
            98:'f',114:'ff',120:'mf',136:'f',152:'ff',155:'mf',160:'ff',
            163:'mf',180:'f',199:'ff',202:'fz'}
WORDS = {1:'Tempo di Promenade.',16:'rall.',18:'Tempo di Marcia Allegro.',
         62:'cresc.',132:'cresc.',188:'poco a poco accel. e cresc.'}
# Quarter notes per minute, editorial performance choices.
TEMPO = {1:120,16:102,17:85,18:156,188:156,191:160,194:164,196:168,198:172}
WEDGES = {11:'crescendo',36:'diminuendo',41:'crescendo',44:'crescendo',
          49:'diminuendo',77:'crescendo',119:'diminuendo',154:'diminuendo',
          159:'crescendo',162:'crescendo',179:'crescendo',198:'crescendo'}
EXTRA_DYN = {134:(6,'fz'),135:(0,'fz'),167:(10,'mf'),187:(8,'mf'),195:(10,'f'),201:(10,'ff')}
DOUBLE = {17,33,49,65,81,97,107,119,135,151,167,187}
ACCENTS = {}
def accent(numbers,staff,times=(0,6),voice=0):
    for n in numbers:
        ACCENTS[n,staff,voice] = times
accent([12,34,35,42,43,49,62,63,78,79,112,114,132,133,152,153,160,161,
        167,180,181,184,185,188,190,196,197,200,202],2)
accent([16],2,(2,4,6,8,10))
accent([25,48,118,135,143,166],2,(6,))
accent([119],2)
accent([115,203],2,(0,))
accent([18,19,20,21,26,27,28,29,136,137,138,139,144,145,146,147,198],1,voice=1)
accent([82,83,90,91,102,104,112,188,190,196,197,198,200],1)
accent([113,115,194],1,(0,))
accent([199],1,(6,),1)

def read():
    bars = {}
    for line in (HERE/'reading.txt').read_text().splitlines():
        if not line or line.startswith('#'):
            continue
        num, line = line.split(' ',1)
        n = int(num)
        assert n == len(bars)+1
        bars[n] = []
        for hand, s in enumerate(line.split('|')):
            s = s.strip()
            if s.startswith('@'):
                bars[n].append(bars[int(s[1:])][hand])
                continue
            voices = []
            for v in s.split('/'):
                seq = []
                t = 0
                for word in v.split():
                    dur, body, tie = re.fullmatch(r'([0-6h]?)([^~]+)(~?)',word).groups()
                    d = LENGTH[dur]
                    pitches = []
                    if body not in ('r','x'):
                        pieces = re.findall(r'([#=-]?)([a-gA-G])([,\x27]*)',body)
                        assert ''.join(''.join(x) for x in pieces)==body, (n,word)
                        for acc, letter, marks in pieces:
                            octave = 3 + int(letter.islower()) + marks.count("'") - marks.count(',')
                            step = letter.upper()
                            alt = {'':KEY[step], '=':0, '#':1, '-':-1}[acc]
                            pitches.append((step,alt,octave))
                    seq.append((t,d,pitches,bool(tie),body=='x'))
                    t += d
                assert t == (2 if n==1 else 6 if n==203 else 12), (n,hand,t)
                voices.append(seq)
            bars[n].append(voices)
        assert len(bars[n])==2
    assert len(bars)==203
    return bars

def sub(el,tag,value=None,**attrs):
    child = ET.SubElement(el,tag,{k.replace('_','-'):str(v) for k,v in attrs.items()})
    if value is not None:
        child.text = str(value)
    return child

def barline(meas,loc,style=None,ending=None,repeat=None):
    bar = sub(meas,'barline',location=loc)
    if style:
        sub(bar,'bar-style',style)
    if ending:
        sub(bar,'ending',number=ending[0],type=ending[1])
    if repeat:
        sub(bar,'repeat',direction=repeat)

def direction(meas,tag,value=None,t=0,above=False,**attrs):
    dr = sub(meas,'direction',placement='above' if above else 'below')
    dt = sub(dr,'direction-type')
    if tag=='dynamics':
        sub(sub(dt,tag),value)
    else:
        sub(dt,tag,value,**attrs)
    if t:
        sub(dr,'offset',t)
    sub(dr,'staff',1)
    return dr

def directions(meas,n):
    if n in WORDS:
        direction(meas,'words',WORDS[n],above=n in (1,18), **(
            dict(font_weight='bold',font_size=13) if n in (1,18) else dict(font_style='italic')))
    if n in TEMPO:
        sub(meas,'sound',tempo=TEMPO[n])
    if n in DYNAMICS:
        direction(meas,'dynamics',DYNAMICS[n])
    if n in EXTRA_DYN:
        t,dyn = EXTRA_DYN[n]
        direction(meas,'dynamics',dyn,t)
    if n in WEDGES:
        direction(meas,'wedge',t=6 if n in (49,77,119) else 0,type=WEDGES[n])
        direction(meas,'wedge',t=11,type='stop')
    if n==203:
        sub(direction(meas,'words','Fine.',4,font_style='italic',font_weight='bold'),
            'sound',fine='yes')

def build(bars):
    root = ET.Element('score-partwise',version='4.0')
    sub(sub(root,'work'),'work-title','The Dragoons March (Two Step)')
    ident = sub(root,'identification')
    sub(ident,'creator','Charles S. Hill',type='composer')
    sub(ident,'creator','Geo. Lowell Tracy',type='arranger')
    sub(ident,'source','Wm. A. Pond & Co., 1893, pp. 3–9. Plate 12,795.')
    defaults = sub(root,'defaults')
    scale = sub(defaults,'scaling')
    sub(scale,'millimeters',6.5)
    sub(scale,'tenths',40)
    sp = sub(sub(root,'part-list'),'score-part',id='P1')
    sub(sp,'part-name','Piano')
    sub(sub(sp,'score-instrument',id='P1-I1'),'instrument-name','Piano')
    mi = sub(sp,'midi-instrument',id='P1-I1')
    sub(mi,'midi-channel',1)
    sub(mi,'midi-program',1)
    part = sub(root,'part',id='P1')
    pending = defaultdict(set)
    for n,staves in bars.items():
        measure = sub(part,'measure',number=n,implicit='yes' if n in (1,203) else 'no')
        page,system,col = LOC[n]
        if col==1 and n!=1:
            sub(measure,'print',**({'new_page':'yes'} if system==1 else {'new_system':'yes'}))
        if n==82:
            barline(measure,'left','heavy-light',repeat='forward')
        if n in (108,114):
            barline(measure,'left',ending=(1 if n==108 else 2,'start'))
        if n==1:
            attr = sub(measure,'attributes')
            sub(attr,'divisions',4)
            sub(sub(attr,'key'),'fifths',-3)
            time = sub(attr,'time')
            sub(time,'beats',6)
            sub(time,'beat-type',8)
            sub(attr,'staves',2)
            for i,sign in enumerate('GF',1):
                clef = sub(attr,'clef',number=i)
                sub(clef,'sign',sign)
                sub(clef,'line',i*2)
        if n==18:  # Meter restated at the start of the Allegro on p. 4.
            time = sub(sub(measure,'attributes'),'time')
            sub(time,'beats',6)
            sub(time,'beat-type',8)
        directions(measure,n)
        back = 0
        for staff,voices in enumerate(staves,1):
            state = {}
            for vi,seq in enumerate(voices):
                voice = vi+1 if staff==1 else vi+5
                if back:
                    sub(sub(measure,'backup'),'duration',back)
                back = 0
                for j,(t,d,pitches,tied,space) in enumerate(seq):
                    prev = seq[j-1] if j else None
                    nxt = seq[j+1] if j+1<len(seq) else None
                    stops = pending[voice]
                    assert stops.issubset(pitches), (n,staff,stops,pitches)
                    pending[voice] = set(pitches) if tied else set()
                    back += d
                    for k,p in enumerate(pitches or [None]):
                        note = sub(measure,'note',**({'print_object':'no'} if space else {}))
                        if not d:
                            sub(note,'grace',slash='yes')
                        if k:
                            sub(note,'chord')
                        if p:
                            step,alter,octave = p
                            pitch = sub(note,'pitch')
                            sub(pitch,'step',step)
                            if alter:
                                sub(pitch,'alter',alter)
                            sub(pitch,'octave',octave)
                        else:
                            sub(note,'rest')
                        if d:
                            sub(note,'duration',d)
                        ties = (['stop'] if p in stops else [])+(['start'] if tied else [])
                        for kind in ties:
                            sub(note,'tie',type=kind)
                        sub(note,'voice',voice)
                        sub(note,'type',TYPE[d])
                        if d in (6,12):
                            sub(note,'dot')
                        if p:
                            if state.get((step,octave),KEY[step])!=alter or (
                                (n,staff,t,step) in COURTESIES):
                                sub(note,'accidental',{-1:'flat',0:'natural',1:'sharp'}[alter])
                            state[step,octave] = alter
                            if len(voices)>1:
                                sub(note,'stem','down' if vi==1 else 'up')
                        sub(note,'staff',staff)
                        if not k and p and d in (1,2):
                            def joins(other):
                                return other and other[1]==d and other[2] and other[0]//6==t//6
                            left,right = joins(prev), joins(nxt)
                            if left or right:
                                for level in range(1,3 if d==1 else 2):
                                    sub(note,'beam','continue' if left and right else
                                        'end' if left else 'begin',number=level)
                        nt = ET.Element('notations')
                        for kind in ties:
                            sub(nt,'tied',type=kind)
                        if p and k==0:
                            if not d:
                                sub(nt,'slur',type='start',number=1)
                            if prev and not prev[1]:
                                sub(nt,'slur',type='stop',number=1)
                            if staff==1 and vi==0 and n in (193,194,195,134) and (n==134 or not j or not nxt):
                                sub(nt,'slur',type='start' if nxt else 'stop',number=2)
                            if n==189 and j in (0,1):
                                sub(nt,'slur',type='start' if j==0 else 'stop',number=staff+1)
                            if staff==1 and n==88 and t in (0,4) and vi!=1:
                                sub(nt,'slur',type='start' if t==0 else 'stop',number=3,placement='above')
                            if staff==1 and n==88 and (vi,t) in ((1,0),(2,4)):
                                sub(nt,'slur',type='start' if t==0 else 'stop',number=4,placement='below')
                            if staff==1 and (n,t) in ((101,2),(102,0)):
                                sub(nt,'slur',type='start' if n==101 else 'stop',number=2)
                            if n==17 and t==6 and vi==0:
                                sub(nt,'fermata','normal',type='upright')
                            if d and t in ACCENTS.get((n,staff,vi),()):
                                sub(sub(nt,'articulations'),'accent')
                        if n in (72,73) and staff==2 and p:
                            sub(nt,'arpeggiate')
                        if len(nt):
                            note.append(nt)
        if n==113:
            barline(measure,'right','light-heavy',(1,'stop'),'backward')
        if n==114:
            barline(measure,'right',ending=(2,'discontinue'))
        if n in DOUBLE or n==203:
            barline(measure,'right','light-heavy' if n==203 else 'light-light')
    assert not any(pending.values())
    ET.indent(root)
    BASE.write_bytes(b'<?xml version="1.0" encoding="utf-8"?>\n'
                     b'<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 4.0 Partwise//EN" '
                     b'"http://www.musicxml.org/dtds/partwise.dtd">\n'+ET.tostring(root,encoding='utf-8')+b'\n')
    return root

COURTESIES = {(n,1,t,step) for n,t,step in [
    (33,2,'A'),(38,4,'A'),(49,6,'A'),(53,4,'E'),(61,4,'E'),(64,0,'B'),
    (78,0,'D'),(103,0,'A'),(117,0,'F'),(125,0,'A'),(131,4,'E'),(134,0,'B'),
    (151,2,'A'),(156,4,'A'),(167,6,'A'),(171,4,'E'),(182,0,'B'),
    (193,6,'A'),(198,6,'A')]} | {(25,2,4,'A'),(143,2,4,'A'),(115,2,0,'A')}

STRAIGHT = list(range(1,204))
EXPANDED = list(range(1,114))+list(range(82,108))+list(range(114,204))
PPQ = 480
UNIT = PPQ//4
VELOCITY = {'mf':76,'f':88,'ff':103,'fz':108}

def notes_of(event):
    return event.notes if event.isChord else [event]

def verify_score(score,order,bars):
    """Check the actual parsed notes on both staves, including repeat skips."""
    assert len(score.parts)==2
    for h,part in enumerate(score.parts):
        measures = list(part.getElementsByClass('Measure'))
        assert [x.number for x in measures]==order
        offset = 0
        for n,meas in zip(order,measures):
            size = 2 if n==1 else 6 if n==203 else 12
            assert meas.offset*4==offset and meas.highestTime*4==size, (n,h,meas.offset)
            for v in meas.voices:
                assert v.highestTime*4==size
            expected = Counter((t,d,p) for seq in bars[n][h] for t,d,ps,_,_ in seq for p in ps)
            seen = Counter()
            for ev in meas.recurse().notes:
                for pitch in ev.pitches:
                    seen[ev.getOffsetInHierarchy(meas)*4,ev.quarterLength*4,
                         (pitch.step,pitch.alter,pitch.octave)] += 1
            assert expected==seen,(n,h,expected-seen,seen-expected)
            offset += size
        assert offset==score.highestTime*4
    for p in score.parts:
        assert p.highestTime==score.highestTime

def midi(score,path):
    """Render the given parsed stream exactly once. No implicit repeat traversal."""
    out = mido.MidiFile(type=1,ticks_per_beat=PPQ)
    end = round(PPQ*score.highestTime)
    def track(name,events):
        tr = out.add_track(name)
        last = 0
        for tick,_,msg in sorted(events,key=lambda e:e[:2]):
            tr.append(msg.copy(time=tick-last))
            last = tick
        assert last<=end
        tr.append(mido.MetaMessage('end_of_track',time=end-last))
    meta = [(0,0,mido.MetaMessage('time_signature',numerator=6,denominator=8,clocks_per_click=36)),
            (0,0,mido.MetaMessage('key_signature',key='Eb'))]
    for meas in score.parts[0].getElementsByClass('Measure'):
        n = meas.number
        tick = round(meas.offset*PPQ)
        if n in TEMPO:
            meta.append((tick,1,mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(TEMPO[n]))))
        if n in (1,18,82,108,114,188,203):
            label = WORDS.get(n) or {82:'Repeat',108:'1.',114:'2.',203:'Fine.'}[n]
            meta.append((tick,2,mido.MetaMessage('marker',text=label)))
    track('The Dragoons March - Charles S. Hill, arr. Geo. Lowell Tracy',meta)
    for h,part in enumerate(score.parts):
        events = [(0,-1,mido.Message('program_change',channel=h,program=0))]
        held = {}
        level = 80
        for meas in part.getElementsByClass('Measure'):
            n = meas.number
            start = round(meas.offset*PPQ)
            if n in DYNAMICS:
                level = VELOCITY[DYNAMICS[n]]
            notes = list(meas.recurse().notes)
            graces = {ev.getOffsetInHierarchy(meas) for ev in notes if ev.duration.isGrace}
            for ev in notes:
                off = ev.getOffsetInHierarchy(meas)
                t = round(off*4)
                tick = start+UNIT*t
                end_tick = tick+round(ev.quarterLength*PPQ)
                if ev.duration.isGrace:
                    end_tick = tick+PPQ//8
                elif off in graces:
                    tick += PPQ//8
                velocity = level-7*h
                if n in EXTRA_DYN and t>=EXTRA_DYN[n][0]:
                    velocity = VELOCITY[EXTRA_DYN[n][1]]-7*h
                if n in WEDGES:
                    velocity += (1 if WEDGES[n]=='crescendo' else -1)*t
                if n in (62,63,132,133) or 188<=n<=198:
                    velocity += (n-188 if n>=188 else t//2)
                if any(isinstance(a,m21.articulations.Accent) for a in ev.articulations):
                    velocity += 9
                for k,note in enumerate(notes_of(ev)):
                    pitch = note.pitch.midi
                    tie = note.tie.type if note.tie else None
                    if tie in ('stop','continue'):
                        assert held.pop(pitch)==tick, (n,pitch)
                    else:
                        assert pitch not in held
                        attack = tick+(k*15 if h==1 and n in (72,73) else 0)
                        events.append((attack,1,mido.Message('note_on',channel=h,note=pitch,
                                                             velocity=min(127,velocity))))
                    if tie in ('start','continue'):
                        held[pitch] = end_tick
                    else:
                        events.append((end_tick,0,mido.Message('note_off',channel=h,note=pitch,velocity=0)))
            if n in EXTRA_DYN and EXTRA_DYN[n][1]!='fz':
                level = VELOCITY[EXTRA_DYN[n][1]]
        assert not held
        track('Piano - '+('treble' if h==0 else 'bass'),events)
    out.save(path)
    attacks = 0
    for tr in mido.MidiFile(path).tracks:
        assert sum(msg.time for msg in tr)==end
        active = set()
        for msg in tr:
            if msg.type=='note_on':
                assert msg.note not in active
                active.add(msg.note)
                attacks += 1
            elif msg.type=='note_off':
                active.remove(msg.note)
        assert not active
    print(path.name, len(score.parts[0].getElementsByClass('Measure')), 'bars,',
          score.highestTime, 'quarters,', attacks, 'attacks')

# Audit the serialized XML with rational cursors, separately from music21's
# playback reading. Backup and forward can move an onset without changing pitch.
def snapshot(root):
    result = []
    for h in (1,2):
        parts = root.findall('part')
        part = parts[0] if len(parts)==1 else parts[h-1]
        assert len(part)==203
        fifths = clef = None
        for n,meas in enumerate(part,1):
            assert int(meas.get('number'))==n
            tick = previous = Fraction(0)
            voices = {}
            marks,events,lines = [],[],[]
            for item in meas:
                tag = item.tag
                if tag=='attributes':
                    if item.find('divisions') is not None:
                        div = int(item.findtext('divisions'))
                    fifths = item.findtext('key/fifths',fifths)
                    for c in item.findall('clef'):
                        if int(c.get('number',h))==h:
                            clef = c.findtext('sign')+c.findtext('line')
                elif tag=='barline':
                    names = [x.text if x.tag=='bar-style' else x.get('direction') if x.tag=='repeat'
                             else 'ending '+x.get('number')+' '+x.get('type') for x in item]
                    lines.append(item.get('location','right')+' '+' '.join(names))
                elif tag=='direction' and int(item.findtext('staff',h))==h:
                    when = tick+Fraction(int(item.findtext('offset',0)),div)
                    for x in item.findall('direction-type/*'):
                        if x.tag=='dynamics':
                            mark = x[0].tag
                        elif x.tag=='words':
                            mark = x.text
                        else:
                            mark = x.tag+' '+x.get('type','')
                        marks.append(f'{when} {mark}')
                elif tag=='sound' and h==1 and item.get('tempo'):
                    marks.append(f"{tick} playback q={item.get('tempo')}")
                elif tag in ('backup','forward','note'):
                    d = Fraction(int(item.findtext('duration','0')),div)
                    if tag!='note':
                        tick += d if tag=='forward' else -d
                        continue
                    if item.find('chord') is None:
                        previous = tick
                        tick += d
                    if int(item.findtext('staff',h))!=h:
                        continue
                    voice = voices.setdefault(item.findtext('voice','1'),len(voices)+1)
                    if item.find('pitch') is not None:
                        a = int(item.findtext('pitch/alter',0))
                        note = item.findtext('pitch/step')+{-1:'b',0:'',1:'#'}[a]+item.findtext('pitch/octave')
                    else:
                        note = 'space' if item.get('print-object')=='no' else 'rest'
                    tie = ''.join({'stop':'<','start':'>'}[x.get('type')] for x in item.findall('tie'))
                    events.append([str(previous),str(d),voice,note,tie])
                    for x in item.findall('notations/*'):
                        if x.tag=='tied':
                            continue
                        value = x[0].tag if x.tag=='articulations' else (x.tag+' '+x.get('type','')).strip()
                        marks.append(f'{previous} {value}')
            result.append(dict(events=sorted(events),marks=sorted(set(marks)),lines=lines,
                               key=fifths,clef=clef,implicit=meas.get('implicit','no')))
    return result

def merge_check(old):
    # Compare pitch multisets recursively, including nested Voice objects.
    rows = []
    for scan,first,last in [(4,50,81),(5,82,117)]:
        page = m21.converter.parse(HERE.parent/f'omr/{scan:04}.mxl',forceSource=True)
        assert len(page.parts)==4
        parts = [list(p.getElementsByClass('Measure')) for p in page.parts]
        assert all(len(p)==last-first+1 for p in parts)
        for n in range(first,last+1):
            for h in (0,1):
                regular,dummy = [parts[i][n-first] for i in (h,h+2)]
                raw = Counter(x.nameWithOctave.replace('-','b') for x in regular.pitches+dummy.pitches)
                merged = Counter(e[3] for e in old[203*h+n-1]['events'] if e[3] not in ('rest','space'))
                assert not (regular.pitches and dummy.pitches)
                if not raw:
                    finding = 'No pitches in either export part'
                elif raw==merged:
                    finding = 'Pitch multiset retained'
                else:
                    finding = 'Nested Voice pitches lost'
                rows.append([n,('treble','bass')[h],scan+1,len(regular.pitches),len(dummy.pitches),
                             len(dummy.voices),len(dummy.notes),sum(merged.values()),finding])
    return rows

def baseline():
    import json
    import hashlib
    data = HERE/'source.json'
    old = HERE.parent/'dragoons-march-combined.musicxml'
    if old.exists() and (HERE.parent/'diagnostics/duration-check-before.txt').exists():
        xml = old.read_bytes()
        flags = (HERE.parent/'diagnostics/duration-check-before.txt').read_text()
        lists = [list(map(int,re.findall(r'measure (\d+):',s))) for s in flags.split("DON'T sum")[1:]]
        assert list(map(len,lists))==[55,99]
        source = dict(sha256=hashlib.sha256(xml).hexdigest(),flags=lists,staves=snapshot(ET.fromstring(xml)))
        if (HERE.parent/'omr/0004.mxl').exists() and (HERE.parent/'omr/0005.mxl').exists():
            source['merge'] = merge_check(source['staves'])
        elif data.exists():
            source['merge'] = json.loads(data.read_text()).get('merge',[])
        data.write_text(json.dumps(source,separators=(',',':'))+'\n')
    return json.loads(data.read_text())

def describe(events):
    groups = defaultdict(list)
    for off,length,v,p,tie in events:
        groups[v,Fraction(off),Fraction(length)].append(p+tie)
    return ' | '.join(f'v{v}@{t}+{d} '+','.join(notes)
                      for (v,t,d),notes in sorted(groups.items())) or '(empty)'

def difference(a,b):
    def by_time(events):
        result = defaultdict(list)
        for t,d,v,p,tie in events:
            result[Fraction(t)].append(f'{p}{tie} ({d})')
        return result
    old,new = by_time(a), by_time(b)
    for t in sorted(old.keys()|new.keys()):
        removed = list((Counter(old[t])-Counter(new[t])).elements())
        added = list((Counter(new[t])-Counter(old[t])).elements())
        if removed or added:
            return f'At {t} ql, '+', '.join(removed or ['no attack'])+' becomes '+', '.join(added or ['no attack'])+'.'
    return 'Separate the printed voices while retaining their sounding pitches.'

def classify(a,b):
    def project(events,*keys):
        return Counter(tuple(ev[k] for k in keys) for ev in events)
    def sound(events):
        return [ev for ev in events if ev[3] not in ('rest','space')]
    before,after = sound(a),sound(b)
    kinds = []
    if project(before,3)!=project(after,3):
        kinds.append('pitch or note count')
    elif project(before,0,3)!=project(after,0,3) and project(before,0)==project(after,0):
        kinds.append('pitch order')
    if project(before,0,1)!=project(after,0,1):
        kinds.append('onset or duration')
    elif not kinds and project(before,0,1,3)!=project(after,0,1,3):
        kinds.append('pitch placement')
    if Counter(tuple(x) for x in a if x[3] in ('rest','space'))!=Counter(
            tuple(x) for x in b if x[3] in ('rest','space')):
        kinds.append('rest or space')
    if any(x[1]=='0' for x in before+after) and project([x for x in before if x[1]=='0'],0,3)!=project(
            [x for x in after if x[1]=='0'],0,3):
        kinds.append('grace')
    if project([x for x in before if x[4]],0,3,4)!=project([x for x in after if x[4]],0,3,4):
        kinds.append('tie')
    if max([x[2] for x in a]+[1])!=max([x[2] for x in b]+[1]) or not kinds:
        kinds.append('voice allocation')
    return ', '.join(kinds)

DETAILS = {
 (1,1):'The pickup is a single G4 eighth.',
 (1,2):'An eighth rest aligns with the opening G4 pickup.',
 (12,2):'Two accented dotted-quarter octaves, C3–C4 then G2–G3.',
 (16,1):'Sustained C5/F5 below a rest and tied C6.',
 (17,1):'Separate stem directions distinguish the upper line from the dotted lower dyad.',
 (31,2):'The second beat repeats the Bb3/D4 chord, unlike m. 23.',
 (88,1):'Nested Voice notes lost at merge. Sustained Eb5, two dotted G4s and two offbeat Bb4s.',
 (89,1):'Six single beamed eighths follow the layered treble bar.',
 (95,2):'The bass octave and Bb3 leading into F3/Ab3/Bb3/D4 are visible. No bass pitches in the page export.',
 (97,2):'The tied Bb3 enters G3/Bb3/Eb4, followed by eighth, quarter and eighth rests. No bass pitches in the page export.',
 (134,1):'The upper Gb5–Eb5 figure sounds above a held Gb4/Bb4.',
 (158,2):'Four attacks, ending with F#3/A3/C4. No sustained whole note.',
 (163,1):'Single Bb4 on the downbeat, unlike m. 45.',
 (198,2):'Blank lower staff. Both moving lines are on the upper staff. Hidden rest preserves alignment.',
 (199,1):'Two C octaves in separate voices lead to the rest and dotted chord.',
 (199,2):'The octave enters on beat two. The first beat is blank.',
 (201,1):'A tied four-note chord releases to the lower three-note sixteenth.',
 (202,1):'Dotted-half G3/Bb3/Eb4 tied across the barline into m. 203.',
 (203,1):'The tied quarter chord and eighth rest end at Fine.',
 (203,2):'Printed dotted-quarter Eb1/Eb2 octave fills the final half bar.'}
def audit(root):
    source = baseline()
    corrected = snapshot(root)
    with (HERE/'merge.csv').open('w',newline='',encoding='utf-8') as f:
        out = csv.writer(f)
        out.writerow(['measure','staff','printed_page','main_pitches','dummy_pitches',
                      'dummy_nested_voices','dummy_direct_note_or_chord_events','combined_pitches','finding'])
        out.writerows(source['merge'])
    changes,review = [],[]
    changed = set()
    flags = source['flags']
    for n in STRAIGHT:
        page,sys,col = LOC[n]
        for h in (1,2):
            i = 203*(h-1)+n-1
            a,b = source['staves'][i],corrected[i]
            loc = [n,'treble' if h==1 else 'bass',page,sys,col]
            issue = []
            if n in flags[h-1]:
                issue.append('duration')
            if (n,h) in [(88,1),(95,2),(97,2),(198,2),(202,1)]:
                issue.append('zero notes')
            def log(field,old,new,reason):
                changes.append(loc+[field,old,new,reason])
            aa,bb = a['events'],b['events']
            status = 'match'
            if aa!=bb:
                changed.add(n)
                status = classify(aa,bb)
                reason = DETAILS.get((n,h))
                if not reason:
                    reason = 'Read from the printed staff at the indicated page, system and bar.'
                    if 'grace' in status:
                        reason = 'Small flagged approach note precedes the full-size beamed notes.'
                    elif 'tie' in status and h==2 and 82<=n<=111:
                        reason = 'Carry the common tone under the curved marks into the following bass chord.'
                    elif 'voice' in status:
                        reason = 'Follow the printed stems, beams and vertical alignment to separate simultaneous notes from successive attacks.'
                    elif 'rest' in status:
                        reason = 'Follow the printed note values and intervening rests on this staff.'
                    elif 'pitch' in status:
                        reason = 'Use the visible noteheads, three-flat signature and local accidentals on this staff.'
                    elif 'tie' in status:
                        reason = 'Use the printed arcs between matching noteheads to determine sustained pitches.'
                if (n,h) not in DETAILS:
                    reason += ' '+difference(aa,bb)
                log(status,describe(aa),describe(bb),reason)
            for field,why in [
                ('clef','The lower staff remains in bass clef. No change is printed.'),
                ('key','The printed upper staff has three flats throughout.'),
                ('implicit','Mark the short opening pickup or final half bar as incomplete.'),
                ('lines','The forward repeat precedes m. 82. Ending 1 spans 108–113 and ending 2 covers 114.'),
                ('marks','Re-read performance marks. Numeric playback tempos are editorial.')]:
                if a[field]!=b[field]:
                    def show(v):
                        return (', '.join(v) or '(none)') if isinstance(v,list) else v
                    log(field,show(a[field]),show(b[field]),why)
            review.append(loc+[' + '.join(issue),status,describe(aa),describe(bb),DETAILS.get((n,h),'')])
    for name,extra,rows in [('changes.csv',['field','old_value','new_value','reason'],changes),
                            ('review.csv',['flag','event_comparison','old_events','new_events','note'],review)]:
        with (HERE/name).open('w',newline='',encoding='utf-8') as f:
            out = csv.writer(f)
            out.writerow(['measure','staff','printed_page','system','bar_in_system']+extra)
            out.writerows(rows)
    print(len(changed),'measures with event edits,',len(set(row[0] for row in changes)),
          'including notation changes,',len(review),'staff bars reviewed')
    print('No event edits:',sorted(set(STRAIGHT)-changed))

def main():
    bars = read()
    root = build(bars)
    s = m21.converter.parse(BASE,forceSource=True)
    verify_score(s,STRAIGHT,bars)
    midi(s,HERE/'dragoons-march-straight.mid')
    expanded = s.expandRepeats()
    verify_score(expanded,EXPANDED,bars)
    midi(expanded,HERE/'dragoons-march-expanded.mid')
    audit(root)

if __name__=='__main__':
    main()

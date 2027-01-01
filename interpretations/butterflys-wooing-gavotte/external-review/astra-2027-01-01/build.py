"""Build the Verner transcription with only the Python standard library."""
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
import re
import struct
import xml.etree.ElementTree as ET
import check

ROOT = Path(__file__).resolve().parent
TITLE = "Butterfly’s Wooing Gavotte"
DIV = 480
BAR = DIV * 4
DURS = {'w': ('whole', BAR), 'h': ('half', 2*DIV),
        'q': ('quarter', DIV), 'e': ('eighth', DIV//2)}
ACC = {'bb': -2, 'b': -1, 'n': 0, '#': 1}
SIGNS = {-2:'flat-flat', -1:'flat', 0:'natural', 1:'sharp'}
DYN = {'pp':39, 'p':53, 'mf':76, 'f':91}
PITCH = re.compile(r'([a-g])(bb|b|n|#)?([1-7])')
TOKEN = re.compile(r"([whqe])(\.?)(r|_|(?:[a-g](?:bb|b|n|#)?[1-7])+)(['^*!~()]*)(?:/([1-5]))?")


@dataclass
class Event:
    start: int
    duration: int
    kind: str
    dotted: bool
    notes: list
    hidden: bool
    marks: str
    finger: str
    beam: str = ''


def parse_voice(tokens, flats, octave, bar, staff):
    events, accidentals = [], {}
    t = 0
    for raw in tokens.split():
        match = TOKEN.fullmatch(raw)
        if not match:
            raise ValueError((bar, raw))
        length, dot, body, marks, finger = match.groups()
        kind, dur = DURS[length]
        if dot:
            dur += dur//2
        notes = []
        for step, acc, octv in PITCH.findall(body):
            k = (step, octv)
            if acc:
                accidentals[k] = ACC[acc]
            alt = accidentals.get(k, -int(step in 'beadgcf'[:abs(flats)]))
            notes.append((step.upper(), alt, int(octv)+octave, bool(acc)))
        events.append(Event(t, dur, kind, bool(dot), notes, body == '_', marks, finger))
        t += dur
    if t != BAR:
        raise ValueError(f'm.{bar} staff {staff} totals {t}/{DIV} beats')
    # The print uses both pairs and groups of four. Keep the two-note
    # gestures separate in the high register and the Con Spirito theme.
    pairs = octave or 60 <= bar <= 75 or bar in (77, 79)
    span = DIV if pairs else 2*DIV
    groups = defaultdict(list)
    for e in events:
        # Individually flagged notes in the hand-crossing passages.
        if staff == 2 and bar in (57,58,59) and e.start < 3*DIV:
            continue
        if bar == 69 and e.start < 3*DIV:
            continue
        if e.kind == 'eighth' and e.notes:
            groups[e.start//span].append(e)
    for group in groups.values():
        if len(group) < 2:
            continue
        if len(group) == 3 and group[0].start % DIV:
            group = group[1:]
        for j, e in enumerate(group):
            e.beam = 'begin' if not j else 'end' if j == len(group)-1 else 'continue'
    return events


def location(tag):
    bar, beat = tag.split(':')
    return int(bar), int(float(beat)*DIV)


def numbers(ranges):
    for spec in ranges:
        a, b = spec.split('-')
        yield from range(int(a), int(b)+1)


class Edition:
    def __init__(self):
        self.music, self.layout, self.keys = {}, {}, {}
        self.marks = defaultdict(list)
        self.double, self.high = set(), set()
        self.tempo = {}
        raw = {}
        for line in (ROOT/'score.txt').read_text(encoding='utf-8').splitlines():
            if not line.strip() or line.startswith('#'):
                continue
            tag, *args = line.split()
            if tag.startswith('@'):
                page, system = map(int, tag[1:].split('.'))
                if args:
                    key = int(args[0])
            elif tag == 'key':
                key = int(args[0])
            elif tag.isdigit():
                m = int(tag)
                assert m == len(raw)+1
                self.layout[m] = page, system
                self.keys[m] = key
                raw[m] = line.split(maxsplit=1)[1]
            elif tag == 'repeat':
                self.first, self.last = map(int, args)
            elif tag == 'double':
                self.double.update(map(int, args))
            elif tag == 'ottava':
                a, b = map(int, args)
                self.high.update(range(a, b+1))
                self.marks[a].append((0, 'octave', 'down'))
                self.marks[b].append((BAR, 'octave', 'stop'))
            elif tag == 'pedals':
                for m in numbers(args):
                    self.marks[m].append((0, 'pedal', 'start'))
                    self.marks[m].append((BAR, 'release', 'stop'))
            elif tag == 'bpm':
                for entry in args:
                    loc, bpm = entry.split('=')
                    self.tempo[location(loc)] = int(bpm)
            else:
                m, off = location(tag)
                self.marks[m].append((off, args[0], ' '.join(args[1:])))
        for m, body in raw.items():
            voices = {}
            top, lower = body.split('|')
            for staff, part in enumerate((top, lower), 1):
                for i, v in enumerate(part.split(';')):
                    number = 1 if staff == 1 else i+2
                    voices[number] = parse_voice(v, self.keys[m], int(staff == 1 and m in self.high), m, staff)
            self.music[m] = voices


def sub(node, tag, value=None, **attrs):
    child = ET.SubElement(node, tag, {k.replace('_','-'):str(v) for k,v in attrs.items()})
    if value is not None:
        child.text = str(value)
    return child


def direction(parent, kind, value, offset):
    staff = 2 if kind in ('bass','under','pedal','bdyn') else 1
    place = 'above' if kind in ('tempo','above','bass','octave','bdyn') else 'below'
    d = sub(parent, 'direction', placement=place)
    dt = sub(d, 'direction-type')
    sound = {}
    if kind in ('dyn', 'bdyn'):
        sub(sub(dt,'dynamics'),value)
        sound['dynamics'] = round(DYN[value]*100/90)
    elif kind == 'octave':
        sub(dt, 'octave-shift', type=value, size=8, number=1)
    elif kind == 'wedge':
        sub(dt, 'wedge', type=value, number=1)
    elif kind == 'pedal':
        sub(dt, 'pedal', type=value, line='no', sign='yes')
        sound['damper_pedal'] = 'yes' if value == 'start' else 'no'
    else:
        assert kind in ('tempo','above','below','bass','under'), kind
        if kind == 'tempo' and value[0].isupper():
            sub(dt, 'words', value, font_weight='bold', font_size=13)
        else:
            sub(dt, 'words', value, font_style='italic')
    if offset:
        sub(d, 'offset', offset, sound='yes')
    sub(d, 'staff', staff)
    if sound:
        sub(d, 'sound', **sound)


def add_event(parent, e, voice, poly, pending):
    staff = 1 if voice == 1 else 2
    outgoing = set()
    for j, p in enumerate(e.notes or [None]):
        attrs = {'print_object':'no', 'print_spacing':'yes'} if e.hidden else {}
        note = sub(parent, 'note', **attrs)
        if j:
            sub(note, 'chord')
        if p:
            step, alt, octv, explicit = p
            pitch = sub(note, 'pitch')
            sub(pitch,'step',step)
            if alt:
                sub(pitch,'alter',alt)
            sub(pitch,'octave',octv)
        else:
            sub(note,'rest',**({'measure':'yes'} if e.duration == BAR else {}))
        sub(note,'duration',e.duration)
        ties = []
        if p and p[:3] in pending:
            ties.append('stop')
            pending.remove(p[:3])
        if '~' in e.marks:
            ties.append('start')
            outgoing.add(p[:3])
        for tie in ties:
            sub(note,'tie',type=tie)
        sub(note,'voice',voice)
        sub(note,'type',e.kind)
        if e.dotted:
            sub(note,'dot')
        if p and explicit:
            sub(note,'accidental',SIGNS[alt])
        if p and staff == 2 and poly:
            sub(note,'stem','up' if voice in (2,4) else 'down')
        sub(note,'staff',staff)
        if not j and e.beam:
            sub(note,'beam',e.beam,number=1)
        n = sub(note, 'notations')
        for tie in ties:
            sub(n,'tied',type=tie)
        if not j:
            for char, mode in ((')','stop'),('(','start')):
                if char in e.marks:
                    sub(n,'slur',type=mode,number=voice)
            if e.finger:
                sub(sub(n,'technical'),'fingering',e.finger)
            if "'" in e.marks or '^' in e.marks:
                art = sub(n,'articulations')
                if '^' in e.marks:
                    sub(art,'accent')
                if "'" in e.marks:
                    sub(art,'staccato')
            if '!' in e.marks:
                sub(n,'fermata',type='upright' if staff == 1 else 'inverted')
        if '*' in e.marks:
            sub(n,'arpeggiate')
        if not len(n):
            note.remove(n)
    if pending:
        raise ValueError(('unresolved tie', pending))
    pending.update(outgoing)


def xml_score(ed):
    root = ET.Element('score-partwise',version='4.0')
    sub(sub(root,'work'),'work-title',TITLE)
    ident = sub(root,'identification')
    sub(ident,'creator','H. C. Verner',type='composer')
    sub(ident,'rights','Copyright MDCCCXCIII by W. C. Warner.')
    sub(sub(ident,'encoding'),'software','Verner hand transcription')
    defaults = sub(root,'defaults')
    scale = sub(defaults,'scaling')
    sub(scale,'millimeters',7)
    sub(scale,'tenths',40)
    page = sub(defaults,'page-layout')
    sub(page,'page-height',1697)
    sub(page,'page-width',1200)
    margins = sub(page,'page-margins',type='both')
    for side in ('left','right','top','bottom'):
        sub(margins,side+'-margin',70)
    sub(sub(defaults,'system-layout'),'system-distance',126)
    sub(sub(defaults,'staff-layout',number=2),'staff-distance',90)
    sp = sub(sub(root,'part-list'),'score-part',id='P1')
    sub(sp,'part-name','Piano')
    sub(sub(sp,'score-instrument',id='P1-I1'),'instrument-name','Piano')
    inst = sub(sp,'midi-instrument',id='P1-I1')
    sub(inst,'midi-channel',1)
    sub(inst,'midi-program',1)
    part = sub(root,'part',id='P1')
    ties = defaultdict(set)
    for m, voices in ed.music.items():
        bar = sub(part,'measure',number=m)
        if m > 1 and ed.layout[m] != ed.layout[m-1]:
            new = 'new-page' if ed.layout[m][0] != ed.layout[m-1][0] else 'new-system'
            sub(bar,'print',**{new:'yes'})
        if m == 1 or ed.keys[m] != ed.keys[m-1]:
            a = sub(bar,'attributes')
            if m == 1:
                sub(a,'divisions',DIV)
            key = sub(a,'key')
            if m == 98:
                sub(key,'cancel',-5,location='right')
            sub(key,'fifths',ed.keys[m])
            sub(key,'mode','major')
            if m == 1:
                time = sub(a,'time')
                sub(time,'beats',4)
                sub(time,'beat-type',4)
                sub(a,'staves',2)
                for i, (sign, line) in enumerate((('G',2),('F',4)),1):
                    clef = sub(a,'clef',number=i)
                    sub(clef,'sign',sign)
                    sub(clef,'line',line)
        if m == ed.first:
            bl = sub(bar,'barline',location='left')
            sub(bl,'bar-style','heavy-light')
            sub(bl,'repeat',direction='forward')
        for (num, off), bpm in ed.tempo.items():
            if num == m:
                s = sub(bar,'sound',tempo=bpm)
                if off:
                    sub(s,'offset',off)
        # Place directions on the upper time line at their precise offsets.
        directions = sorted(ed.marks[m], key=lambda x:x[0])
        for v, events in voices.items():
            if v != 1:
                sub(sub(bar,'backup'),'duration',BAR)
            for i, event in enumerate(events):
                if v == 1:
                    until = event.start+event.duration
                    for off, kind, val in directions:
                        if event.start <= off < until:
                            direction(bar,kind,val,off-event.start)
                if v == 1 and not i and m == ed.first:
                    sub(bar,'sound',dynamics=round(100*DYN['f']/90),time_only='2')
                add_event(bar,event,v,len(voices)>2,ties[v])
            if v == 1:
                for off, kind, val in directions:
                    if off == BAR:
                        if kind == 'release':
                            sub(bar,'sound',damper_pedal='no')
                        else:
                            direction(bar,kind,val,0)
        if m in ed.double or m in (ed.last,len(ed.music)):
            bl = sub(bar,'barline',location='right')
            sub(bl,'bar-style','light-light' if m in ed.double else 'light-heavy')
            if m == ed.last:
                sub(bl,'repeat',direction='backward',times=2)
    assert not any(ties.values())
    ET.indent(root,space='  ')
    header = ('<?xml version="1.0" encoding="UTF-8"?>\n'
              '<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 4.0 Partwise//EN" '
              '"http://www.musicxml.org/dtds/partwise.dtd">\n')
    return header.encode()+ET.tostring(root,encoding='utf-8')+b'\n'


def vlq(n):
    if n < 0:
        raise ValueError('negative MIDI delta')
    data = [n & 127]
    n >>= 7
    while n:
        data.insert(0, 128 | (n & 127))
        n >>= 7
    return bytes(data)


def meta(kind, data):
    return bytes([255, kind])+vlq(len(data))+data


def track(events, end):
    stream = bytearray()
    last = 0
    for tick, priority, data in sorted(events):
        stream.extend(vlq(tick-last)+data)
        last = tick
    stream.extend(vlq(end-last)+meta(47,b''))
    return b'MTrk'+struct.pack('>I',len(stream))+stream


def midi_pitch(p):
    step, alter, octv, _ = p
    return (octv+1)*12 + dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)[step]+alter


def velocities(ed, order):
    # Convert text and hairpins into a modest velocity envelope.
    levels = []
    current = DYN['mf']
    start = None
    seen = set()
    adjustments = {'cresc.':14, 'dim.':-14}
    for i,m in enumerate(order):
        for off, kind, val in sorted(ed.marks[m],key=lambda x:x[0]):
            t = (i*BAR+off)//(DIV//2)
            if kind in ('dyn','bdyn'):
                current = DYN['f' if m == ed.first and m in seen else val]
                levels.append((t,current,False))
            if val in adjustments:
                levels.extend([(t,current,False),(t+6,current+adjustments[val],True)])
                current += adjustments[val]
            if kind == 'wedge':
                if val == 'stop':
                    current += change
                    levels.append((t,current,True))
                    start = None
                else:
                    start = t
                    levels.append((start,current,False))
                    change = 13 if val == 'crescendo' else -13
        seen.add(m)
    assert start is None
    curve = [0]*(8*len(order))
    pos, v = 0, 70
    for when, target, gradual in sorted(levels,key=lambda x:x[0]):
        for j in range(pos, when):
            curve[j] = v + (round((target-v)*(j-pos)/(when-pos)) if gradual else 0)
        pos, v = when, target
    curve[pos:] = [v]*(len(curve)-pos)
    return curve


def midi(ed, expand=False):
    order = list(ed.music)
    if expand:
        order[ed.last:ed.last] = range(ed.first,ed.last+1)
    velocities_at = velocities(ed,order)
    conductor = [(0,0,meta(3,b"Butterfly's Wooing Gavotte - H. C. Verner")),
                 (0,1,meta(88,bytes([4,2,24,8])))]
    piano = [(0,0,meta(3,b'Piano')),(0,1,bytes([192,0]))]
    previous = None
    active = {}
    notes = []
    for i,m in enumerate(order):
        base = i*BAR
        if ed.keys[m] != previous:
            conductor.append((base,1,meta(89,bytes([ed.keys[m] & 255,0]))))
            previous = ed.keys[m]
        for (num, off), bpm in ed.tempo.items():
            if m == num:
                us = (60000000+bpm//2)//bpm
                conductor.append((base+off,2,meta(81,us.to_bytes(3,'big'))))
        conductor.append((base,3,meta(6,f'm. {m}'.encode('ascii'))))
        for off, kind, value in ed.marks[m]:
            if kind in ('pedal','release'):
                on = value == 'start'
                piano.append((base+off,4 if on else 3,bytes([176,64,100 if on else 0])))
        for v, events in ed.music[m].items():
            for e in events:
                t = base + e.start
                velocity = velocities_at[t//(DIV//2)]
                if v != 1:
                    velocity -= 8
                if (21 <= m <= 36 or 45 <= m <= 60 or 82 <= m <= 97):
                    velocity += {1:-6,2:13,3:-2,4:7}[v]
                if '^' in e.marks:
                    velocity += 9
                for j,p in enumerate(e.notes):
                    pitch = midi_pitch(p)
                    key = (v,pitch)
                    if key in active:
                        note = active.pop(key)
                        assert note[1] == t
                        note[1] += e.duration
                    else:
                        onset = t+(j*21 if '*' in e.marks else 0)
                        vel = max(25,min(113,velocity+(3 if j == len(e.notes)-1 else 0)))
                        note = [onset,t+e.duration,pitch,vel]
                        notes.append(note)
                    if '~' in e.marks:
                        active[key] = note
                    elif "'" in e.marks:
                        note[1] -= e.duration*46//100
    assert not active
    # A held LH key is sometimes struck again by the RH. Release that
    # key first on this single piano channel, retaining both attacks.
    last_for_pitch = {}
    for note in sorted(notes):
        start,end,pitch,vel = note
        previous = last_for_pitch.get(pitch)
        if previous and previous[1] > start:
            if previous[0] == start:
                raise ValueError('duplicate piano attack')
            previous[1] = start
        last_for_pitch[pitch] = note
    for start,end,pitch,vel in notes:
        piano.append((start,5,bytes([144,pitch,vel])))
        piano.append((end,2,bytes([128,pitch,0])))
    end = len(order)*BAR
    return (b'MThd'+struct.pack('>IHHH',6,1,2,DIV)+track(conductor,end)+track(piano,end))


def main():
    ed = Edition()
    (ROOT/check.XML).write_bytes(xml_score(ed))
    (ROOT/check.MIDI).write_bytes(midi(ed))
    (ROOT/check.EXPANDED).write_bytes(midi(ed,True))
    check.main()


if __name__ == '__main__':
    main()

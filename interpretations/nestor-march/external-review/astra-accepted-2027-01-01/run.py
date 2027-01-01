"""Build the two-staff performing edition from the manual reading in score.txt."""
from collections import Counter, defaultdict
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
import re
from xml.etree import ElementTree as ET

import mido
from music21 import chord, converter, stream

HERE = Path(__file__).resolve().parent
SYSTEMS = {6, 11, 17, 23, 27, 31, 35, 40, 44, 50, 56, 62, 66, 71, 75}
STARTS = {6, 23, 44, 62}
# (left, right, ending number)
ENDINGS = [(21,21,1), (22,22,2), (38,38,1), (39,39,2),
           (58,59,1), (60,61,2), (77,77,1), (78,78,2)]
# Independent playback specification. Used only as an assertion.
ORDER = [i for a,b in [(1,21),(6,20),(22,38),(23,37),(39,59),
                       (44,57),(60,77),(62,76),(78,78)] for i in range(a,b+1)]
# Offsets in quarter notes.
DYNAMICS = {1:(0,'ff'), 4:(2,'mf'), 18:(0,'mf'), 21:(2,'mf'),
            23:(0,'ff'), 40:(0,'ff'), 43:(1,'f'), 56:(0,'ff'),
            59:(1,'f'), 62:(0,'ff')}
HAIRPINS = {17:1, 55:1}
UNITS = {'w':16,'h.':12,'h':8,'q.':6,'q':4,'e':2,'s':1,'g':0,'z':0}
TYPES = dict(w='whole',h='half',q='quarter',e='eighth',s='16th',g='eighth',z='16th')
PITCH = re.compile(r'([A-G])([#bn]?)([1-6])(~?)')
ALT = {'n':0, 'b':-1, '#':1}
SIGNS = {'n':'natural', 'b':'flat', '#':'sharp'}
KEYS = {1: 'FC', 40: 'F'}


def resolve_staff(i, voices):
    """Read ink in onset order, even when a second voice starts later."""
    onsets = []
    for v, source in enumerate(voices):
        off = 0
        for j, token in enumerate(source.split()):
            clean = token.strip('[]()!*')
            match = re.fullmatch(r'(r|x|(?:[A-G][#bn]?[1-6]~?)+)(w|h\.?|q\.?|e|s|g|z)?', clean)
            assert match, (i, token)
            name, length = match.groups()
            length = length or 'q'
            onsets.append((off, bool(UNITS[length]), v, j, token, name, length))
            off += UNITS[length]
        assert off == 16, (i, v, off, source)
    sharps = KEYS[40 if i >= 40 else 1]
    local = {}
    resolved = [[] for _ in voices]
    for _, _, v, _, token, name, length in sorted(onsets):
        pitches = []
        for letter, sign, octave, tie_out in PITCH.findall(name):
            pos = (letter, octave)
            if sign:
                local[pos] = ALT[sign]
            alt = local.get(pos, int(letter in sharps))
            pitches.append((letter, alt, octave, tie_out, SIGNS.get(sign)))
        resolved[v].append((token, name, length, pitches))
    return resolved


def add(parent, name, value=None, **attrs):
    item = ET.SubElement(parent, name, {k.replace('_','-'):str(v) for k,v in attrs.items()})
    if value is not None:
        item.text = str(value)
    return item


def barline(m, i, left):
    end = next((k for a,b,k in ENDINGS if (a if left else b) == i), None)
    repeat = i in STARTS if left else end == 1
    double = not left and i in (5,22,39,43,61,78)
    if not (repeat or double or end):
        return
    bar = add(m, 'barline', location='left' if left else 'right')
    if repeat or double:
        style = 'heavy-light' if left else 'light-heavy' if repeat or i == 78 else 'light-light'
        add(bar, 'bar-style', style)
    if end:
        add(bar, 'ending', str(end) if left else None, number=end, type='start' if left else 'stop')
    if repeat:
        add(bar, 'repeat', direction='forward' if left else 'backward')


def directions(m, i):
    if i == 40:
        d = add(m, 'direction', placement='above')
        add(add(d,'direction-type'), 'words', 'Trio.', font_weight='bold', font_size=16)
        add(d,'staff',1)
    if i in DYNAMICS:
        off, dyn = DYNAMICS[i]
        d = add(m, 'direction', placement='below')
        add(add(add(d,'direction-type'),'dynamics'), dyn)
        if off:
            add(d,'offset',off*4)
        add(d,'staff',1)
    if i in HAIRPINS:
        for off, kind in [(HAIRPINS[i],'crescendo'),(4,'stop')]:
            d = add(m, 'direction', placement='below')
            add(add(d,'direction-type'), 'wedge', type=kind, number=1)
            add(d,'offset',off*4)
            add(d,'staff',1)


def write_voice(m, i, staff, voice, multi, source, pending):
    offset, beam = 0, None
    for token, name, length, pitches in source:
        units = UNITS[length]
        if '[' in token:
            assert not beam
            beam = 'begin'
        elif ']' in token:
            assert beam
            beam = 'end'
        elif beam:
            beam = 'continue'
        for idx, pitch in enumerate(pitches or [None]):
            n = add(m, 'note')
            if name == 'x':
                n.set('print-object','no')
                n.set('print-spacing','no')
            if units == 0:
                add(n,'grace',slash='yes' if length == 'g' else 'no')
            if idx:
                add(n, 'chord')
            ties = []
            show = None
            if pitch:
                letter, alt, octave, tie_out, show = pitch
                p = add(n,'pitch')
                add(p,'step',letter)
                if alt:
                    add(p,'alter',alt)
                add(p,'octave',octave)
                key = (staff,letter,octave,alt)
                now = (i-1)*16 + offset
                if key in pending:
                    assert pending.pop(key) == now, (i, token, key)
                    ties.append('stop')
                if tie_out:
                    pending[key] = now + units
                    ties.append('start')
            else:
                rest = add(n,'rest', **({'measure':'yes'} if length == 'w' else {}))
                if multi and voice == 3 and name == 'r':
                    add(rest,'display-step','B')
                    add(rest,'display-octave',3)
            if units:
                add(n,'duration',units)
            for kind in ties:
                add(n,'tie',type=kind)
            if i == 20 and staff == 2 and offset == 4:
                add(n,'footnote','Printed quarter rest read as an eighth to fit 4/4.')
                add(n,'level','editorial',reference='yes')
            add(n,'voice',voice)
            add(n,'type',TYPES[length[0]])
            if length.endswith('.'):
                add(n,'dot')
            if show:
                add(n,'accidental',show)
            if pitch and length != 'w':
                stem = None
                if multi:
                    stem = 'up' if voice % 2 else 'down'
                if staff == 1 and i in (25,76) and offset < 8:
                    stem = 'down'
                if length in ('g','z'):
                    stem = 'up' if length == 'g' else 'down'
                if beam and not multi:
                    stem = 'up' if (i in (42,58) and offset < 8) or (i == 60) else 'down'
                if stem:
                    add(n,'stem',stem)
            add(n,'staff',staff)
            if beam and not idx:
                add(n,'beam',beam,number=1)
                if length in ('s','z'):
                    add(n,'beam',beam,number=2)
            if ties or (not idx and any(c in token for c in '()!*')):
                marks = add(n,'notations')
                for kind in ties:
                    add(marks,'tied',type=kind)
                if not idx:
                    if '(' in token:
                        add(marks,'slur',number=1,type='start',placement='above')
                    if ')' in token:
                        add(marks,'slur',number=1,type='stop')
                    if '!' in token or '*' in token:
                        add(add(marks,'articulations'),'accent' if '!' in token else 'staccato',
                            placement='above' if '!' in token else 'below')
        offset += units
        if beam == 'end':
            beam = None
    assert not beam and offset == 16, (i, staff, voice, offset, source)


def build_xml():
    root = ET.Element('score-partwise', version='4.0')
    add(add(root,'work'),'work-title','Nestor March')
    ident = add(root,'identification')
    add(ident,'creator','T. H. Rollinson',type='composer')
    add(ident,'rights','Copyright MDCCCXCI by Oliver Ditson Company.')
    add(ident,'source','Oliver Ditson Company, Boston, 1891. Plate 54901-3, pp. 3–5.')
    sp = add(add(root,'part-list'),'score-part',id='P1')
    add(sp,'part-name','Piano')
    add(add(sp,'score-instrument',id='P1-I1'),'instrument-name','Piano')
    midi = add(sp,'midi-instrument',id='P1-I1')
    add(midi,'midi-channel',1)
    add(midi,'midi-program',1)
    part = add(root,'part',id='P1')
    pending = {}
    for line in (HERE/'score.txt').read_text(encoding='utf-8').splitlines():
        if not line.strip() or line.startswith(';'):
            continue
        num, row = line.split(maxsplit=1)
        i = int(num)
        assert i == len(part)+1
        m = add(part,'measure',number=i)
        if i in SYSTEMS:
            add(m,'print',**({'new_page':'yes'} if i in (23,50) else {'new_system':'yes'}))
        barline(m,i,True)
        if i in KEYS:
            attrs = add(m,'attributes')
            if i == 1:
                add(attrs,'divisions',4)
            key = add(attrs,'key')
            add(key,'fifths',len(KEYS[i]))
            add(key,'mode','major')
            time = add(attrs,'time',symbol='common')
            for tag in ('beats','beat-type'):
                add(time,tag,4)
            if i == 1:
                add(attrs,'staves',2)
                for j,(sign,ln) in enumerate([('G',2),('F',4)],1):
                    clef = add(attrs,'clef',number=j)
                    add(clef,'sign',sign)
                    add(clef,'line',ln)
        directions(m,i)
        hands = row.split('|')
        assert len(hands) == 2
        for staff, hand in enumerate(hands,1):
            voices = resolve_staff(i, hand.split('/'))
            for v,source in enumerate(voices):
                voice = 2*staff-1+v
                if voice != 1:
                    add(add(m,'backup'),'duration',16)
                write_voice(m,i,staff,voice,len(voices)>1,source,pending)
        barline(m,i,False)
    assert len(part) == 78 and not pending
    ET.indent(root,space='  ')
    header = ('<?xml version="1.0" encoding="utf-8"?>\n'
              '<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 4.0 Partwise//EN" '
              '"http://www.musicxml.org/dtds/partwise.dtd">\n')
    return (header+ET.tostring(root,encoding='unicode')+'\n').encode()


def validate(score, order):
    assert len(score.parts) == 2
    count = 0
    for part in score.parts:
        bars = list(part.getElementsByClass(stream.Measure))
        assert [m.number for m in bars] == order, [(m.number,m.numberSuffix) for m in bars]
        ts = key = None
        for j,m in enumerate(bars):
            if m.timeSignature is not None:
                ts = m.timeSignature
            if m.keySignature is not None:
                key = m.keySignature
            assert key.sharps == (2 if m.number < 40 else 1) and key.mode == 'major'
            assert ts.ratioString == '4/4' and ts.symbol == 'common'
            assert m.offset == j*4 and m.highestTime == ts.barDuration.quarterLength
            for voice in list(m.voices) or [m]:
                end = 0
                for event in voice.notesAndRests:
                    assert event.offset == end, (m.number, part.id, voice.id, event, end)
                    end += event.quarterLength
                assert end == ts.barDuration.quarterLength, (m.number,part.id,voice.id,end)
                count += 1
    return count


def load_scores(data):
    score = converter.parseData(data.decode(),format='musicxml')
    print('Written voice-bars checked:',validate(score,list(range(1,79))))
    playback = deepcopy(score).expandRepeats()
    print('Playback voice-bars checked:',validate(playback,ORDER))
    return playback


PPQ = 480
BAR = PPQ*4


def written_attacks(xml):
    """Independently predict MIDI onsets from the serialized notation."""
    root = ET.fromstring(xml)
    expected = defaultdict(list)
    exceptions = Counter()
    declarations = []
    steps = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)
    for m in root.findall('part/measure'):
        i = int(m.get('number'))
        attrs = m.find('attributes')
        if attrs is not None:
            declarations.append((i, attrs.findtext('key/fifths')))
            assert attrs.findtext('key/mode') == 'major'
            assert attrs.find('time').get('symbol') == 'common'
            assert attrs.findtext('time/beats') == attrs.findtext('time/beat-type') == '4'
        positions = defaultdict(int)
        notes = []
        for n in m.findall('note'):
            voice = n.findtext('voice')
            if n.find('chord') is None:
                start = positions[voice]
                positions[voice] += int(n.findtext('duration', '0')) * PPQ // 4
            if n.find('pitch') is not None:
                notes.append((start, n))
        assert all(end == BAR for end in positions.values())
        state = {}
        graces = defaultdict(list)
        for start, n in sorted(notes, key=lambda pair: pair[0]):
            staff = int(n.findtext('staff'))
            step = n.findtext('pitch/step')
            octave = int(n.findtext('pitch/octave'))
            pos = staff, step, octave
            ink = n.findtext('accidental')
            if ink:
                state[pos] = {'natural':0, 'sharp':1, 'flat':-1}[ink]
            in_key = step == 'F' or (step == 'C' and i < 40)
            alter = int(n.findtext('pitch/alter', '0'))
            assert alter == state.get(pos, int(in_key)), (i, pos, ink, alter)
            if in_key and alter != 1:
                exceptions[i, staff, step, octave, alter] += 1
            pitch = 12 * (octave + 1) + steps[step] + alter
            group = graces[n.findtext('voice')]
            if n.find('grace') is not None:
                group.append(pitch)
                continue
            attacks = expected[i, staff]
            for k, p in enumerate(reversed(group), 1):
                attacks.append((start - k * (PPQ // 8), p))
            group.clear()
            if n.find("tie[@type='stop']") is None:
                attacks.append((start, pitch))
        assert not any(graces.values())
    assert declarations == [(1, '2'), (40, '1')]
    # The F-natural in 76 applies to the next F5, but not the F4 below.
    assert exceptions == {(3,1,'C',5,0):1, (58,2,'F',4,0):1, (76,1,'F',5,0):2}
    assert Counter(expected[22, 1]) == Counter(
        (t, p) for t in range(2 * PPQ, BAR, PPQ // 2) for p in (74, 86))
    print('Written pitches checked:', len(root.findall('part/measure/note/pitch')))
    return expected


def performance(part, channel):
    """Return absolute-tick attacks from a repeat-expanded music21 staff."""
    attacks = []
    held = {}
    level = 102
    for m in part.getElementsByClass(stream.Measure):
        i = m.number
        change, dyn = DYNAMICS.get(i,(4,None))
        new_level = {'mf':78,'f':90,'ff':102}.get(dyn,level)
        for voice in list(m.voices) or [m]:
            grace = []
            for obj in voice.notes:
                off = obj.offset
                t = int((m.offset+off)*PPQ)
                if obj.duration.isGrace:
                    grace.append(obj.pitch.midi)
                    continue
                marks = {a.name for a in obj.articulations}
                velocity = (level if off < change else new_level) - 7*channel
                if i in HAIRPINS and off > HAIRPINS[i]:
                    velocity += round(12*(off-HAIRPINS[i])/(4-HAIRPINS[i]))
                if 'accent' in marks:
                    velocity += 12
                for k, pitch in enumerate(grace):
                    start = t-(len(grace)-k)*(PPQ//8)
                    attacks.append([start,start+PPQ//8,pitch,velocity-12])
                grace.clear()
                end = t + int(obj.quarterLength*PPQ)
                if 'staccato' in marks:
                    end = (t+end)//2
                for n in obj.notes if isinstance(obj,chord.Chord) else [obj]:
                    pitch = n.pitch.midi
                    tie = n.tie.type if n.tie else None
                    if tie in ('continue','stop'):
                        event = held.pop(pitch)
                        assert event[1] == t
                        event[1] = end
                    else:
                        event = [t,end,pitch,velocity]
                        attacks.append(event)
                    if tie in ('start','continue'):
                        assert pitch not in held
                        held[pitch] = event
            assert not grace
        level = new_level
    assert not held
    # A single piano key must be released for its reattack (shared D3, 24/32).
    previous = {}
    for event in sorted(attacks):
        start,end,pitch,velocity = event
        if pitch in previous and previous[pitch][1] > start:
            assert pitch == 50 and ORDER[start//BAR] in (24,32)
            previous[pitch][1] = start
        previous[pitch] = event
    return sorted(attacks)


def build_midi(score, written):
    from io import BytesIO
    data = mido.MidiFile(type=1,ticks_per_beat=PPQ)
    total = int(score.highestTime*PPQ)
    assert total == 137*BAR
    meta = data.add_track('Nestor March - T. H. Rollinson')
    meta.append(mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(144)))
    last = 0
    for m in score.parts[0].getElementsByClass(stream.Measure):
        if m.timeSignature:
            t = int(m.offset*PPQ)
            ts = m.timeSignature
            meta.append(mido.MetaMessage('time_signature',time=t-last,
                        numerator=ts.numerator,denominator=ts.denominator,
                        clocks_per_click=24))
            meta.append(mido.MetaMessage('key_signature',key=m.keySignature.asKey('major').tonic.name))
            last = t
    meta.append(mido.MetaMessage('end_of_track',time=total-last))
    expected = []
    for channel, part in enumerate(score.parts):
        track = data.add_track(('Piano RH','Piano LH')[channel])
        track.append(mido.Message('program_change',program=0,channel=channel))
        events = []
        attacks = performance(part,channel)
        expected.append(attacks)
        for start,end,pitch,vel in attacks:
            assert 0 <= start < end <= total
            events.extend([(start,1,pitch,vel),(end,0,pitch,0)])
        last = 0
        for tick,on,pitch,vel in sorted(events):
            track.append(mido.Message('note_on' if on else 'note_off',
                         channel=channel,note=pitch,velocity=vel,time=tick-last))
            last = tick
        track.append(mido.MetaMessage('end_of_track',time=total-last))
    buf = BytesIO()
    data.save(file=buf)
    # Verify the serialized MIDI, including rests at the end and simultaneous releases.
    check = mido.MidiFile(file=BytesIO(buf.getvalue()))
    keys, meters = [], []
    for idx,track in enumerate(check.tracks):
        clock, sounding, actual = 0, {}, []
        for msg in track:
            clock += msg.time
            if msg.type == 'key_signature':
                keys.append((idx, clock, msg.key))
            elif msg.type == 'time_signature':
                meters.append((idx, clock, msg.numerator, msg.denominator, msg.clocks_per_click))
            elif msg.type == 'note_on':
                assert msg.note not in sounding
                sounding[msg.note] = (clock,msg.velocity)
            elif msg.type == 'note_off':
                start,vel = sounding.pop(msg.note)
                actual.append([start,clock,msg.note,vel])
        assert clock == total and not sounding
        if idx:
            assert sorted(actual) == expected[idx-1]
            reference = Counter((bar*BAR+t, p) for bar, i in enumerate(ORDER)
                                for t, p in written[i, idx])
            assert Counter((t, p) for t, _, p, _ in actual) == reference
    assert keys == [(0, 0, 'D'), (0, 69*BAR, 'G')]
    assert meters == [(0, 0, 4, 4, 24), (0, 69*BAR, 4, 4, 24)]
    print('MIDI attacks checked:',sum(map(len,expected)), 'over', total//BAR, 'bars')
    return buf.getvalue()


def main():
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true',help='rebuild in memory and compare both files and hashes')
    parser.add_argument('--xsd', type=Path, help='validate against a local MusicXML 4.0 musicxml.xsd')
    args = parser.parse_args()
    if not __debug__:
        raise RuntimeError('Run without -O so all validation assertions are enabled.')
    xml = build_xml()
    if args.xsd:
        from lxml import etree
        schema = etree.XMLSchema(etree.parse(str(args.xsd)))
        schema.assertValid(etree.fromstring(xml))
        print('MusicXML 4.0 schema validation passed.')
    written = written_attacks(xml)
    playback = load_scores(xml)
    files = {'transcription.musicxml':xml, 'transcription.mid':build_midi(playback, written)}
    manifest = ''.join(f'{sha256(data).hexdigest()}  {name}\n' for name,data in files.items())
    print(manifest,end='')
    files['SHA256SUMS'] = manifest.encode('ascii')
    for name,data in files.items():
        path = HERE/name
        if args.check:
            assert data == path.read_bytes(), f'Byte mismatch: {name}'
        else:
            path.write_bytes(data)
    if args.check:
        print('All files byte-identical.')


if __name__ == '__main__':
    main()

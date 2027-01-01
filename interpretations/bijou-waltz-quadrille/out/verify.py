"""Optional independent readback with music21 and Mido. Does not write the score."""
from pathlib import Path
from collections import Counter
import mido
from music21 import converter, stream, chord, meter, key

folder = Path(__file__).resolve().parent
score = converter.parse(str(folder/'bijou.musicxml'), forceSource=True)
midi = mido.MidiFile(folder/'bijou.mid')
assert len(score.parts)==2 and midi.type==1 and len(midi.tracks)==3
ppq = midi.ticks_per_beat
expected, actual = Counter(), Counter()
meters = {1:'3/4',9:'6/8',17:'3/4',35:'6/8',43:'3/4',69:'2/4',
          84:'3/4',110:'6/8',117:'3/4',135:'2/4',144:'3/4',162:'2/4',176:'3/4'}
keys = {1:0,9:-1,19:-2,35:-1,45:-2,69:-1,86:-2,102:0,110:-1,
        119:-2,135:-1,146:-2,162:-1,178:-2}
short = {9:.5,34:2.5,35:.5,60:2.5,68:2.5,136:.5,193:2.5}
boundaries = {}
for hand, part in enumerate(score.parts):
    measures = list(part.getElementsByClass(stream.Measure))
    assert len(measures)==201
    clock = 0
    held = {}
    for j,b in enumerate(measures,1):
        assert b.number==j and b.offset==clock, (hand,j,b.offset,clock)
        boundaries[j]=clock*ppq
        ts = meters.get(j,meters[max(k for k in meters if k<=j)])
        fifths = keys[max(k for k in keys if k<=j)]
        assert (b.timeSignature or b.getContextByClass(meter.TimeSignature)).ratioString==ts
        assert (b.keySignature or b.getContextByClass(key.KeySignature)).sharps==fifths
        length = short.get(j,2 if ts=='2/4' else 3)
        assert b.duration.quarterLength==length,(hand,j,b.duration)
        grace = 0
        for event in b.flatten().notes:
            start = ppq*(clock+event.offset)
            if event.duration.isGrace:
                grace = ppq//(4 if j==135 else 8)
                end = start+grace
            else:
                end = start+event.quarterLength*ppq
                start += grace
                grace = 0
            for n in event.notes if isinstance(event,chord.Chord) else [event]:
                p = n.pitch.midi
                t = n.tie.type if n.tie else None
                onset = held.pop(p) if t in ('continue','stop') else start
                if t in ('start','continue'):
                    held[p]=onset
                else:
                    expected[hand,p,onset,end]+=1
        clock+=length
    assert not held and clock==556.5
state = {}
for track in midi.tracks:
    tick = 0
    active = {}
    for msg in track:
        tick += msg.time
        if msg.type=='time_signature':
            state[tick,'time']=f'{msg.numerator}/{msg.denominator}'
        if msg.type=='key_signature':
            state[tick,'key']=msg.key
        if msg.type in ('note_on','note_off'):
            k = msg.channel,msg.note
            if msg.type=='note_on' and msg.velocity:
                assert k not in active
                active[k]=tick
            else:
                actual[(*k,active.pop(k),tick)]+=1
    assert not active and tick==556.5*ppq
for j,ts in meters.items():
    assert state[boundaries[j],'time']==ts
for j,fifths in keys.items():
    assert state[boundaries[j],'key']=={0:'C',-1:'F',-2:'Bb'}[fifths]
assert actual==expected,(actual-expected,expected-actual)
print(f'Passed: 2 × 201 measures, 556.5 quarters, {sum(actual.values())} matching attacks and releases.')

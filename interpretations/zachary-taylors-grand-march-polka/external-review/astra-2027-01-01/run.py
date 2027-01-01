from pathlib import Path
import json, re, tempfile, copy
import xml.etree.ElementTree as ET

out = Path(__file__).resolve().parent
tempfile.tempdir = str(out)

import music21 as m
from music21 import stream, bar, dynamics, articulations as art

title = "Gen. Zachary Taylor's Grand March Polka"

# Each row contains RH | LH | confidence and reading notes.
# C and F take the key signature. n cancels it.
# Adjacent pitches form a chord. A numeric field references
# the corresponding hand of an earlier measure.
# *D2 means 16 alternating D2/D3 thirty-second-note pairs.
# Duration suffixes are defined in length below.

data="""D4F4A4 D4F4A4. D4F4A4/ D4F4A4 D4F4A4. D4F4A4/|*D2|H D octaves in 32nds
D4Fn4G#4 D4F4A4. D4F4A4/ D4F4 D4F4A4. D4F4A4/|*D2|M Crowded F natural and G sharp, worn beat 2, two heads on beat 3
D4F4D5 D4F4. D4F4/ D4F4 D4G#4|*B1|M Upper D by signature, final accidental read as G sharp
C4E4A4 r: r/ E4A4C5/ E4A4C5 r: r/ A4C5E5A5/|*A1|M Ledger C sharp, two rest groups, faded low A strokes
A4C5E5A5+ A4. A4/|A1A2+ r|H Fermata and pickup joined across systems
G4 A4. A4/ F4 A4. A4/|A2 C3E3G3A3 D3 F3A3|M Thick second bass chord, fourth a dyad
D5 F4 A4 A4. B4/|D3 F3A3D4 D3 F3A3D4|H D to F sharp leap
A4 G4 E4 A4. B4/|A2 C3E3G3A3 A2 C3E3G3A3|M Close G and A in both bass chords
A4 F4 D4 A4. A4/|7|H Descending triad
6|E3G3B3D4 A3C4 D3F3A3D4 D3F3A3D4|M Dense bass stacks, check inner tones
7|7|H As 7, crescendo
A4 G4 E4 C4|A2 E3G3A3 A2 E3G3A3|M Ledger C sharp and thinner bass chords than 8
D4 D4F4A4D5 D4F4A4D5 A4. A4/|D3 D2A2D3 D2A2D3 r|H First ending, beat four transferred from repeat entry
D4 D4F4A4D5 D4F4A4D5-|D3 D2A2D3 D2A2D3-|H Second ending, half notes
A3: B3: C4: D4: E4 C4|A2 E3 G3 E3|H Two ledger lines at start
D4: E4: F4: G4: A4 F4|A2 D3 F3 D3|H Treble rises from D
15|15|H Matches 15 across page turn
16|7|H Bass changes from 16
G4: A4: B4: C5: D5 B4|G3 B3D4 G3 B3D4|H High bass dyads
A4 D5 F5-|7|H Half note F sharp
E5: F5: G5: E5: C5: A4: B4: C5:|G2 B2E3 A2 E3G3|H Two groups of four
D5 A4: F4: D4-|D3 F3A3 D3 F3A3|H Eighth pair on beat two
A4: G#4: A4: G#4: A4: G#4: A4: G#4:|A2 C3E3A3 A2 C3E3A3|H G sharp throughout
A4 C5 E5 C5|A2 A3E4G4 A3E4G4 A3E4G4|M High A E G bass stacks
D5: C5: D5: C5: D5: C5: D5: C5:|7|H Alternating D and C sharp
D5 A4 F4 D4|D3 F3A3D4 F3A3D4 F3A3D4|H Three bass chords
23|23|H As 23
24|24|M High stacks as 24
25|7|H As 25
26|26|H As 26
A4 C5 E5! C5:|12|H Dotted quarter, single flagged eighth
20|7|H As 20
21|21|H As 21
D5 D4 D4-|D3F3 D2D3F3 D2D3F3-|M Low D and split stemming, compared with 50
A4: B4: C5: D5: E5 C5|A3 E4 G4 E4|H High bass ledger notes
20|D3F3 A3 D4 A3|H Opening bass third
F5: E5: D5: C5: B4: A4: B4: C5:|E3G#3 D4 E3G#3 D4|H G sharp in bass
A4 D4C5 A4-|A3C4 E4 A3C4 E4|M Low D shares the second stem with C sharp
A4: B4: C5: D5: E5: C5: E5: C5:|35|H Eight attacks under crescendo
20|36|H As 36
37|37|H As 37
A4 C5 A4-|A3C4 E4 A3C4-|H Half notes in both hands
E4G4A4: E4G4A4: E4G4A4: E4G4A4: E4G4A4-|A2: B2: C3: D3: E3 C3|M Displaced G and A, unclear natural sign target, both natural
D4F4A4: D4F4A4: D4F4A4: D4F4A4: D4F4A4-|D3: E3: F3: G3: A3 F3|H Four D triads then half
D4G4B4: D4G4B4: D4G4B4: D4G4B4: D4F4A4 F4D5|G3: A3: B3: C4: D4 B3|M Chord changes, last dyad has broken stem
E4G4B4 E4G#4B4 E4A4C5 A4|E4 E3 A3 A2|M Blotted inner heads, G sharp on second beat
35|12|H Treble as 35, bass as 31
20|7|H As 20
21|21|H As 21
34|34|M D octave cadence as 34, final double bar"""

rows = []
for line in data.splitlines():
    row = line.split('|')
    for h, s in enumerate(row[:2]):
        if s.isdigit():
            row[h] = rows[int(s)-1][h]
        if s.startswith('*'):
            row[h] = (
                s[1:] + '~ ' + s[1] + str(int(s[2])+1) + '~ '
            ) * 16
    rows.append(row)

score = stream.Score()
score.metadata = m.metadata.Metadata(
    title=title, composer='Samuel Ackerman'
)
score.metadata.add('arranger', 'Asahel Abbot')

parts = [stream.PartStaff(id=i) for i in ('RH', 'LH')]
length = {
    '~': .125, '/': .25, ':': .5, '.': .75,
    '!': 1.5, '-': 2, '+': 3
}

def event(s):
    q = length.get(s[-1], 1)
    s = s[:-1] if s[-1] in length else s
    if s == 'r':
        return m.note.Rest(quarterLength=q)
    ps = re.findall('[A-G][n#]?[1-5]', s)
    assert ''.join(ps) == s
    ps = [
        p[0]+'#'+p[1]
        if len(p) == 2 and p[0] in 'CF'
        else p.replace('n', '')
        for p in ps
    ]
    obj = m.note.Note(ps[0]) if len(ps) == 1 else m.chord.Chord(ps)
    return obj.augmentOrDiminish(q)

dyn = {
    1:'ff', 5:'fff', 13:'ff', 35:'f',
    37:'p', 39:'f', 41:'p', 43:'ff'
}
acc = {
    6:[0], 7:[0], 8:[0,2], 9:[0,1,2],
    10:[0], 11:[0], 12:[0,2],
    13:[0,1,2], 14:[0,1,2]
}

for hand, p in enumerate(parts):
    p.insert(0, m.instrument.Piano())

    for i, row in enumerate(rows, 1):
        b = stream.Measure(number=i)

        if i == 1:
            b.insert(0, m.clef.BassClef() if hand else m.clef.TrebleClef())
            b.insert(0, m.key.KeySignature(2))
            b.insert(0, m.meter.TimeSignature('4/4'))

        if i == 6:
            b.leftBarline = bar.Repeat(direction='start')
        if i == 13:
            b.rightBarline = bar.Repeat(direction='end')
        if i in (14, 34, 50):
            b.rightBarline = bar.Barline('final' if i == 50 else 'double')

        for j, s in enumerate(row[hand].split()):
            e = event(s)

            if i == 43 and not hand and j == 0:
                e.pitches[1].accidental = m.pitch.Accidental('natural')
                e.pitches[1].accidental.displayStatus = True

            if i == 5 and j == 0:
                e.expressions.append(m.expressions.Fermata())

            dot = (
                6 <= i <= 10
                or (not hand and (
                    i <= 4 or i == 5 and j
                    or i == 13 and j >= 3
                    or 15 <= i <= 20
                    or i == 22 and j in (0,3)
                ))
                or i in (24,26)
            )

            spike = (
                i in (15,16) and j < (2 if hand else 4)
                or not hand and (
                    17 <= i <= 19 and j < 4
                    or i == 47 and j < 4
                    or i in (21,23,25,27,29,33,35,37,39,41,49)
                )
                or 43 <= i <= 45 and j < 4
            )

            if not e.isRest:
                if spike:
                    e.articulations.append(art.Staccatissimo())
                elif dot:
                    e.articulations.append(art.Staccato())
                if not hand and j in acc.get(i, []):
                    e.articulations.append(art.Accent())

            b.append(e)

        if not hand:
            if i in dyn:
                b.insert(0, dynamics.Dynamic(dyn[i]))
            if i in (5,13):
                b.insert(3, dynamics.Dynamic('p'))
            if i == 5:
                b.insert(3, m.expressions.TextExpression('Allegro'))
            if i == 17:
                b.insert(0, m.layout.PageLayout(isNew=True))
            if i in (3,6,11,23,28,34,40,46):
                b.insert(0, m.layout.SystemLayout(isNew=True))

        p.append(b)

        if not hand:
            notes = list(b.notes)
            C, D = dynamics.Crescendo, dynamics.Diminuendo
            if i <= 3:
                wedges = [(C,0,2), (D,3,-1)]
            elif i in (23,25,27,29):
                wedges = [(C,0,3), (D,4,-1)]
            elif i in (4,11,12,15,35,39):
                wedges = [(C,0,-1)]
            elif i == 16:
                wedges = [(D,0,-1)]
            else:
                wedges = []
            for kind, a, z in wedges:
                p.insert(b.offset, kind(notes[a], notes[z]))

    score.insert(0, p)

score.insert(0, m.layout.StaffGroup(
    parts, symbol='brace', barTogether=True
))

# Export a single piano part with two staves.
root = ET.fromstring(
    m.musicxml.m21ToXml.GeneralObjectExporter(score).parse()
)
bars = root.findall('part/measure')

# Restore the opening groups of four thirty-second notes.
for b in bars[:4]:
    for n in b.findall('note'):
        if n.findtext('staff') == '2':
            beams = n.findall('beam')
            beams[0].text = beams[-1].text

# Explicit one-bar volta brackets with both endpoints.
for i in (13,14):
    b = bars[i-1]
    left = ET.Element('barline', location='left')
    b.insert(0, left)
    right = b.find("barline[@location='right']")
    ET.SubElement(left, 'ending', number=str(i-12), type='start')
    right.insert(
        int(i == 14),
        ET.Element('ending', number=str(i-12), type='stop')
    )

ET.indent(root)
xml = ET.tostring(root, encoding='utf-8', xml_declaration=True)

# Validate the exported XML after reading it back.
read = m.converter.parseData(xml, format='musicxml')
assert len(read.parts) == 2 and len(rows) == 50

seq = [
    b.number for b in
    read.expandRepeats().parts[0].getElementsByClass(stream.Measure)
]
assert seq == list(range(1,14)) + list(range(6,13)) + list(range(14,51))

checks = []

def fingerprint(b):
    return [
        (e.offset, e.quarterLength, sorted(x.midi for x in e.pitches))
        for e in b.flatten().notesAndRests
    ]

for h, p in enumerate(read.parts):
    bars = list(p.getElementsByClass(stream.Measure))
    assert len(bars) == 50

    for i, b in enumerate(bars, 1):
        ts = b.timeSignature or b.getContextByClass(m.meter.TimeSignature)
        events = fingerprint(b)
        assert events == fingerprint(parts[h].measure(i)), (i,h,events)

        total = sum(q for _,q,_ in events)
        count = sum(len(ps) for _,_,ps in events)
        ok = (
            ts.ratioString == '4/4'
            and total == ts.barDuration.quarterLength == b.highestTime == 4
        )

        checks.append(dict(
            hand=('RH','LH')[h],
            measure=i,
            meter=ts.ratioString,
            quarters=total,
            notes=count,
            passed=ok,
            dropout=bool(
                not count and 1 < i < 50
                and bars[i-2].notes and bars[i].notes
            )
        ))

assert all(c['passed'] for c in checks)

# Remove repeat instructions from a separate playback copy.
play = copy.deepcopy(read)
for obj in list(play.recurse().getElementsByClass(
        (bar.Repeat, m.spanner.RepeatBracket))):
    play.remove(obj, recurse=True)

mf = m.midi.translate.streamToMidiFile(play)
mid = mf.writestr()

# Check the MIDI bytes against all written pitch/onset pairs.
test = m.midi.MidiFile()
test.readstr(mid)
hits = []

for track in test.tracks:
    tick = 0
    for e in track.events:
        if e.isDeltaTime():
            tick += e.time
        if e.isNoteOn():
            hits.append((tick, e.pitch))

assert sorted(hits) == sorted(
    (round(e.getOffsetInHierarchy(read) * test.ticksPerQuarterNote), p.midi)
    for e in read.recurse().notes for p in e.pitches
)

onsets = len(hits)
report = dict(
    music21=m.__version__,
    checks=checks,
    zero=[c for c in checks if not c['notes']],
    dropouts=[c for c in checks if c['dropout']],
    midi_note_ons=onsets
)

print("Staff-measures checked", len(checks))
print("Passed", sum(c['passed'] for c in checks))
print("Zero-note measures", report['zero'])
print("Dropouts", report['dropouts'])
print("MIDI note-ons", onsets)

md = f"""# {title}

Samuel Ackerman, arranged by Asahel Abbot. C. Holt Jr., New York, 1848.
Manual reading of scans/001.jpg and scans/002.jpg, without OMR or other editions.
Page 1 covers 1–16 and page 2 covers 17–50. The final double bar ends the piece.

The printed forward repeat splits bar 5 after three beats. To keep full 4/4
bars I join the Allegro pickup to 5 and copy that same beat to the end of 13,
where the print jumps to it. The forward repeat moves to 6. No silent padding.
The two endings are 13 and 14. MIDI plays 1–50 once, including both endings
and the transferred pickup. Tempo and fermata timing are left to the exporter.
Beam groups, stems, breaks, articulation shapes and hairpin limits are editorial
where ambiguous. The natural in 43 is shown on G as a courtesy.

Run ~/.venvs/forgotten-staves/bin/python3 -B run.py with music21 {m.__version__}.
The script checked {len(checks)} staff measures after XML reimport. All balance
to four quarters. Zero-note staff measures {len(report['zero'])}. Isolated
dropouts {len(report['dropouts'])}. All {onsets} MIDI pitch and onset pairs
match the unexpanded score. These checks cannot verify the visual readings.

## Measure notes

H means high confidence in pitches and rhythm. M means provisional.
Review the flagged chords and accidentals against the scans before publication.

"""

md += ''.join(f"{i}. {r[2]}\n" for i,r in enumerate(rows,1))

files = {
    'transcription.musicxml': xml,
    'transcription.mid': mid,
    'duration-check.json': json.dumps(report, indent=2).encode(),
    'README.md': md.encode(),
}

for name, content in files.items():
    (out/name).write_bytes(content)

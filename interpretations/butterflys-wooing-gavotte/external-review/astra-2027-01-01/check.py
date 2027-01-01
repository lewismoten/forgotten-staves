"""Independent audit of the serialized MusicXML and the two MIDI files."""
from collections import Counter, defaultdict
from pathlib import Path
from fractions import Fraction
import csv
import struct
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent
XML = 'butterflys-wooing-gavotte-combined.musicxml'
MIDI = 'transcription.mid'
EXPANDED = 'transcription-repeats-expanded.mid'
TYPES = {'whole': 4, 'half': 2, 'quarter': 1, 'eighth': Fraction(1,2)}
KEYS = {1:-4,21:-3,37:-4,45:-5,82:-4,86:-5,98:-4}
SYSTEMS = {3:[1,5,10,16], 4:[21,26,31,36,41], 5:[45,49,53,57,61],
           6:[65,70,74,78,82], 7:[86,91,96,101,106]}
# Direct counts after each pair of clefs, indexed by first written measure.
# The changes at 37 and 98 occur inside systems and are checked separately.
OPENINGS = {
    1:(4,4), 5:(4,4), 10:(4,4), 16:(4,4),
    21:(3,3), 26:(3,3), 31:(3,3), 36:(3,3), 41:(4,4),
    45:(5,5), 49:(5,5), 53:(5,5), 57:(5,5), 61:(5,5),
    65:(5,5), 70:(5,5), 74:(5,5), 78:(5,5), 82:(4,4),
    86:(5,5), 91:(5,5), 96:(5,5), 101:(4,4), 106:(4,4)
}
COMMENTS = {
    1:'D-flat is the fourth sign before 4/4 on each staff. 8va on this bar only. Ledger-line chord reading checked against m.5.',
    2:'End of 8va interpreted at preceding barline.',
    4:'Isolated dot by high half chord not counted as augmentation.',
    10:'Second eighth read as E-flat, distinct from m.9. Pedal onset approximate.',
    12:'Low A-flat halves restruck. Upper chords tied. Fermatas.',
    13:'Start repeat without a new signature. Second pass starts forte.',
    19:'First bass note C, different from m.3.',
    20:'After the end repeat both staves preview 3 flats for m.21.',
    28:'Three fermatas per staff. F4 held. Lower voice B-flat to A-natural to A-flat.',
    36:'Last three-flat bar. Double bar after the rests.',
    37:'After the double bar in system 4.4 each staff has 4 flats before the notes.',
    44:'After the double bar both staves preview 5 flats for m.45.',
    52:'Separate bass rest under A-flat. Read the high E-flat curve as a slur.',
    60:'Double bar without a courtesy signature. Con Spirito begins across the system break.',
    67:'Crowded D-flat/E-flat/G-natural/B-flat arpeggios.',
    69:'Held chord continues to an eighth under the fermata.',
    81:'Double bar without a courtesy signature. Four flats on next system.',
    82:'No cancellation natural. Bass starts low D-flat.',
    83:'Four-flat G natural retained despite parallel m.46.',
    84:'Four-flat G natural retained despite parallel m.47.',
    85:'Single barline without a courtesy signature before the page turn.',
    86:'The fifth bass flat sits on the B line. Read as G-flat to match the treble.',
    89:'E-flat curve below the note read as a tie.',
    97:'Second bar of system 7.3. Double bar before main theme returns.',
    98:'After the double bar each staff has 4 flats followed by a G-natural cancellation.',
    111:'Two pairs of tied half chords. Final pp and double bar.'
}


def audit():
    root = ET.parse(ROOT/XML).getroot()
    if len(root.findall('part')) != 1 or root.findtext('part/measure/attributes/staves') != '2':
        raise ValueError('expected one two-staff part')
    rows, errors, attacks, actual_keys, repeats = [], [], {}, {}, []
    slurs, ties = set(), set()
    page, system = 3, 1
    for m, bar in enumerate(root.findall('part/measure'),1):
        issues = []
        if bar.get('number') != str(m):
            issues.append('measure number out of sequence')
        if bar.find("print[@new-page='yes']") is not None:
            page += 1
            system = 1
        elif bar.find("print[@new-system='yes']") is not None:
            system += 1
        keys = bar.findall('attributes/key')
        if keys:
            sig = keys[0]
            key = int(sig.findtext('fifths'))
            if len(keys) != 1 or 'number' in sig.attrib or sig.findtext('mode') != 'major':
                issues.append('expected one major signature shared by both staves')
            cancellations = [(c.text,c.get('location')) for c in sig.findall('cancel')]
            if cancellations != ([('-5','right')] if m == 98 else []):
                issues.append('unexpected key cancellation')
            actual_keys[m] = key
        elif m == 1:
            raise ValueError('missing opening signature')
        if bar.find('attributes/time') is not None:
            n = int(bar.findtext('attributes/time/beats'))
            d = int(bar.findtext('attributes/time/beat-type'))
            meter = Fraction(4*n,d)
        if bar.find('attributes/divisions') is not None:
            div = int(bar.findtext('attributes/divisions'))
        target = meter*div
        cursor, last, silent = 0, None, defaultdict(int)
        totals, pitches = defaultdict(int), Counter()
        for item in bar:
            if item.tag == 'attributes' and item.find('key') is not None and totals:
                issues.append('signature follows the first note or rest')
            if item.tag == 'barline':
                for r in item.findall('repeat'):
                    repeats.append((m,r.get('direction')))
            if item.tag == 'backup':
                cursor -= int(item.findtext('duration'))
                if cursor != 0:
                    issues.append(f'backup lands on tick {cursor}')
                last = None
            if item.tag == 'forward':
                issues.append('unexpected forward')
                cursor += int(item.findtext('duration'))
            if item.tag != 'note':
                continue
            dur = int(item.findtext('duration'))
            st, v = int(item.findtext('staff')), int(item.findtext('voice'))
            k = (st,v)
            if TYPES[item.findtext('type')]*div*(Fraction(3,2) if item.find('dot') is not None else 1) != dur:
                issues.append(f'voice {v} duration/type disagreement')
            if item.find('chord') is None:
                if totals[k] != cursor:
                    issues.append(f'voice {v} discontinuity at tick {cursor}')
                last = k,dur
                totals[k] += dur
                cursor += dur
                if item.get('print-object') == 'no':
                    silent[st] += dur
            elif last != (k,dur):
                issues.append(f'voice {v} stray chord member')
            for slur in item.findall('notations/slur'):
                num = slur.get('number')
                if slur.get('type') == 'start':
                    if num in slurs:
                        issues.append('overlapping slur number '+num)
                    slurs.add(num)
                else:
                    if num not in slurs:
                        issues.append('unmatched slur '+num)
                    slurs.discard(num)
            if item.find('pitch') is not None:
                midi = 12*(1+int(item.findtext('pitch/octave'))) + int(item.findtext('pitch/alter','0'))
                midi += dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)[item.findtext('pitch/step')]
                ident = k,midi
                if item.find("tie[@type='stop']") is not None:
                    if ident not in ties:
                        issues.append(f'no tie start for {ident}')
                    ties.discard(ident)
                else:
                    pitches[midi] += 1
                if item.find("tie[@type='start']") is not None:
                    ties.add(ident)
        attacks[m] = pitches
        if cursor != target or meter != 4 or {s for s,v in totals} != {1,2}:
            issues.append('wrong final cursor, meter or staff count')
        for (s,v), length in totals.items():
            if length != target:
                issues.append(f'staff {s} voice {v} has {Fraction(length,div)} beats, expected {meter}')
        comment = COMMENTS.get(m,'')
        if m in (21,22,23,25,26,27,29,30,31,33,34,35):
            comment = 'Opening dotted half normalized to half tied to eighth. Printed sequence totals 4.5.'
        if m in (46,54,83,91):
            comment = (comment+' B-flat to B-double-flat in bass staff.').strip()
        if m in (45,49,53,66,82,86,90):
            comment = (comment+' Shared piano key rearticulated in MIDI halfway through beat 3.').strip()
        if m in OPENINGS:
            treble, bass = OPENINGS[m]
            if (treble,bass) != (-key,-key):
                issues.append('key disagrees with printed clef counts')
            comment = f'Clefs followed by {treble} treble flats and {bass} bass flats. {comment}'.strip()
        lengths = [str(Fraction(totals[s,v],div)) if (s,v) in totals else ''
                   for s,v in ((1,1),(2,2),(2,3),(2,4))]
        rows.append([m,f'{page-1:04}.jpg',page,system,key,'4/4',str(meter),*lengths,
                     str(Fraction(silent[1],div)),str(Fraction(silent[2],div)),sum(pitches.values()),
                     'FAIL' if issues else 'OK',' / '.join(issues),comment])
        errors.extend(f'm.{m} {issue}' for issue in issues)
    with (ROOT/'changes.csv').open('w',encoding='utf-8',newline='') as out:
        w = csv.writer(out,lineterminator='\n')
        w.writerow('measure scan page system fifths meter target_quarters treble_v1 bass_v2 bass_v3 bass_v4 hidden_treble_quarters hidden_bass_quarters note_attacks balance issues reading'.split())
        w.writerows(rows)
    if len(rows) != 111 or actual_keys != KEYS or repeats != [(13,'forward'),(20,'backward')]:
        errors.append('unexpected measure count, keys or repeats')
    if ties or slurs:
        errors.append('unfinished ties or slurs')
    if list(OPENINGS) != [m for starts in SYSTEMS.values() for m in starts]:
        errors.append('incomplete system signature audit')
    if [(r[2],r[3],r[0]) for i,r in enumerate(rows) if not i or r[2:4] != rows[i-1][2:4]] != [
            (p,i,m) for p,starts in SYSTEMS.items() for i,m in enumerate(starts,1)]:
        errors.append('page or system breaks differ from scan map')
    if errors:
        raise SystemExit('\n'.join(errors))
    print(f'{len(rows)} measures, {len(SYSTEMS)} pages, 24 systems. All voices balance in 4/4.')
    return attacks


def varlen(data, pos):
    value = 0
    while True:
        c = data[pos]
        pos += 1
        value = 128*value+(c & 127)
        if c < 128:
            return value,pos


def audit_midi(filename, order, attacks):
    data = (ROOT/filename).read_bytes()
    header,size,fmt,count,div = struct.unpack('>4sIHHH',data[:14])
    if (header,size,fmt,count) != (b'MThd',6,1,2):
        raise ValueError('invalid header')
    pos = 14
    actual, markers, down = defaultdict(Counter), [], set()
    signatures = []
    for track in range(count):
        name,size = struct.unpack('>4sI',data[pos:pos+8])
        pos += 8
        end = pos+size
        time = 0
        while pos < end:
            delta,pos = varlen(data,pos)
            time += delta
            status = data[pos]
            pos += 1
            if status == 255:
                kind = data[pos]
                length,pos = varlen(data,pos+1)
                if kind == 6:
                    markers.append((time,data[pos:pos+length].decode()))
                elif kind == 0x59:
                    fifths, mode = struct.unpack('>bB',data[pos:pos+length])
                    signatures.append((track,time,fifths,mode))
                pos += length
            elif status == 192:
                pos += 1
            elif status in (128,144,176):
                key,val = data[pos:pos+2]
                pos += 2
                if status == 144:
                    if key in down or not val:
                        raise ValueError(f'{filename} overlapping pitch {key} at {time}')
                    down.add(key)
                    actual[time//(div*4)][key] += 1
                if status == 128:
                    down.remove(key)
            else:
                raise ValueError(f'unexpected MIDI event {status}')
        if name != b'MTrk' or pos != end or time != len(order)*4*div or down:
            raise ValueError('MIDI length or note release error')
    if markers != [(i*div*4,f'm. {m}') for i,m in enumerate(order)] or pos != len(data):
        raise ValueError('MIDI order or size mismatch')
    expected = [(0,i*div*4,KEYS[m],0) for i,m in enumerate(order) if m in KEYS]
    if signatures != expected:
        raise ValueError(f'{filename} wrong key events (track, tick, fifths, mode): {signatures}')
    for i,m in enumerate(order):
        if actual[i] != attacks[m]:
            raise ValueError(f'{filename} m.{m} pitches or attack counts differ from XML')
    print(f'{filename} matches XML, {len(signatures)} key events, {len(order)} bars and {sum(sum(c.values()) for c in actual.values())} attacks.')


def main():
    attacks = audit()
    audit_midi(MIDI,list(range(1,112)),attacks)
    audit_midi(EXPANDED,list(range(1,21))+list(range(13,112)),attacks)


if __name__ == '__main__':
    main()

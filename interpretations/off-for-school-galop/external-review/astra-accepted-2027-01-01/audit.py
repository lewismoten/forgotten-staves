"""Read both the two-part OMR and the single-part piano score without an OMR engine."""
import csv
from dataclasses import dataclass, field
from fractions import Fraction as F
from xml.etree import ElementTree as ET


@dataclass
class Event:
    at: F
    duration: F
    grace: bool
    voice: str
    pitches: list = field(default_factory=list)

    def label(self):
        what = '+'.join(self.pitches) or 'rest'
        return f"{self.at}:{what}[{'grace' if self.grace else self.duration}]"


@dataclass
class StaffBar:
    target: F
    key: int
    clef: str
    events: list = field(default_factory=list)
    marks: list = field(default_factory=list)
    signs: list = field(default_factory=list)

    def total(self):
        return sum((e.duration for e in self.events), F(0))

    def longest_voice(self):
        # A no-pitch staff goes to the separate silence review. Keep rests
        # within pitched bars, including any entire resting parallel voices.
        if not any(e.pitches for e in self.events):
            return None
        sums = {}
        for e in self.events:
            sums[e.voice] = sums.get(e.voice, F(0)) + e.duration
        return max(sums.values())

    def summary(self):
        return ' '.join(e.label() for e in self.events) or '(empty)'


def read_xml(path):
    score = {}
    parts = ET.parse(path).findall('part')
    assert len(parts) in (1, 2)
    for index, part in enumerate(parts, 1):
        staffs = [index] if len(parts) == 2 else [1, 2]
        clefs = {}
        divisions = key = target = None
        for i, m in enumerate(part.findall('measure'), 1):
            assert i == int(m.get('number'))
            a = m.find('attributes')
            if a is not None:
                if a.find('divisions') is not None:
                    divisions = int(a.findtext('divisions'))
                if a.find('key') is not None:
                    key = int(a.findtext('key/fifths'))
                if a.find('time') is not None:
                    target = F(4 * int(a.findtext('time/beats')), int(a.findtext('time/beat-type')))
                for c in a.findall('clef'):
                    staff = int(c.get('number', index))
                    clefs[staff] = c.findtext('sign') + c.findtext('line')
                    if c.find('clef-octave-change') is not None:
                        clefs[staff] += ' octave ' + c.findtext('clef-octave-change')
            for staff in staffs:
                score[i, staff] = StaffBar(target, key, clefs[staff])
            cursor = F(0)
            for n in m:
                staff = int(n.findtext('staff', str(index)))
                bar = score[i, staff]
                if n.tag == 'barline':
                    rep = n.find('repeat')
                    value = 'repeat ' + rep.get('direction') if rep is not None else n.findtext('bar-style')
                    bar.signs.append(n.get('location') + ' ' + value)
                elif n.tag == 'direction':
                    for item in n.findall('direction-type/*'):
                        label = {'dynamics': lambda: item[0].tag, 'words': lambda: item.text,
                                 'metronome': lambda: 'quarter=' + item.findtext('per-minute')}
                        bar.signs.append(f"{cursor}:" + label.get(item.tag, lambda: item.tag)())
                elif n.tag in ('forward', 'backup'):
                    cursor += F(int(n.findtext('duration')), divisions) * (1 if n.tag == 'forward' else -1)
                elif n.tag == 'note':
                    grace = n.find('grace') is not None
                    dur = F(0) if grace else F(int(n.findtext('duration')), divisions)
                    if n.find('chord') is None:
                        event = Event(cursor, dur, grace, n.findtext('voice', '1'))
                        bar.events.append(event)
                        cursor += dur
                    else:
                        assert event is bar.events[-1] and event.duration == dur
                    p = n.find('pitch')
                    name = 'rest'
                    if p is not None:
                        sign = {-1: 'b', 0: '', 1: '#'}[int(p.findtext('alter', '0'))]
                        name = p.findtext('step') + sign + p.findtext('octave')
                        event.pitches.append(name)
                    else:
                        assert n.find('rest') is not None
                    for tag in n.findall('notations/articulations/*') + n.findall('tie') + n.findall('notations/slur'):
                        bar.marks.append(f"{event.at}:{name} {tag.tag} {tag.get('type', '')}".strip())
                    if grace:
                        assert n.find('duration') is None and n.find('grace').get('slash') == 'yes'
        assert i == 80
    return score


def verify(score):
    """Check both the sum and the actual sequence of written onsets on each staff."""
    assert len(score) == 160
    for (i, staff), bar in score.items():
        assert bar.target == 2 and bar.key == (-1 if i <= 40 else -2)
        assert bar.clef == ('G2' if staff == 1 else 'F4')
        elapsed = 0
        for e in bar.events:
            assert e.at == elapsed and (e.grace or e.duration > 0), (i, staff, e)
            assert len(e.pitches) == len(set(e.pitches))
            elapsed += e.duration
        assert elapsed == bar.target == bar.total(), (i, staff, elapsed)
    assert [(i, s) for (i, s), b in score.items() if not any(e.pitches for e in b.events)] == [(8, 2), (40, 2)]
    assert [i for (i, s), b in score.items() for e in b.events if e.grace] == [9, 10, 13, 14, 17, 18]
    assert [i for (i, s), b in score.items() for e in b.events if e.duration == F(1, 6)] == [1]*3+[7]*3+[16]*3
    assert [i for (i, s), b in score.items() for sign in b.signs if 'segno' in sign] == [9, 80]
    assert [i for (i, s), b in score.items() for sign in b.signs if 'repeat' in sign] == [9, 24, 25, 40]
    print('XML verified: 80 bars, 160 continuous staff-bars,', sum(len(e.pitches) for b in score.values() for e in b.events), 'pitch attacks.')


RH = {
    1: 'Printed 3 over the three short Cs. Use 3:2 sixteenths.',
    4: 'Quarter rest after the chord.',
    5: 'Omit the anomalous dot at G5. Both beams show eighth plus two sixteenths.',
    7: 'Triplet sixteenths after F5.',
    9: 'Slashed E grace into D, then quarter C and eighth A.',
    10: 'Slashed E grace into D, then quarter C and eighth A.',
    11: 'One descending beam of four eighths.',
    12: 'Restore dotted E5 before the eighth rest.',
    13: 'Slashed F grace into E, quarter D, eighth C.',
    14: 'Slashed F grace into E, quarter D, eighth C. No triplet.',
    16: 'Triplet sixteenths after A4.',
    17: 'E5 grace before D5. No additional resting voices.',
    18: 'Slashed E grace into D, then quarter C and eighth A.',
    22: 'Three single A5 attacks in eighth, quarter, eighth rhythm.',
    27: 'Three F-major chords in eighth, quarter, eighth rhythm.',
    31: 'Three F-major chords in eighth, quarter, eighth rhythm.',
    32: 'Four eighths on one rising beam, including C5.',
    33: 'Two complete quarter chords with all three heads on each stem.',
    35: 'Three F-major chords in eighth, quarter, eighth rhythm.',
    46: 'Two dyads, dotted quarter and eighth. No low G4.',
    51: 'Ordinary treble clef. Descending eighths begin on F5.',
    52: 'Dotted F4 followed by eighth rest in ordinary treble clef.',
    53: 'Restore treble register, starting on F4.',
    54: 'A octaves then G octaves, dotted quarter and eighth.',
    55: 'Four even octaves F, F-sharp, G, A in ordinary treble clef.',
    56: 'Restore treble register and quarter rest after the cadence.',
    57: 'G5 above the top line without a ledger. Reattack the lower triad.',
    58: 'Dotted quarter and eighth on one staff voice.',
    60: 'Restore the four beamed sixteenths and quarter G4.',
    62: 'Single flagged C5 ends the bar.',
    63: 'One eighth-note beam. C, C-sharp, D, E-natural.',
    69: 'No initial rest. Two flats still in force, including E-flat.',
    70: 'Dotted F/A and flagged E-flat/G dyads.',
    71: 'Two flats and two complete D/B-flat dyads in the middle.',
    72: 'Printed quarter rest after the undotted dyad, unlike m. 48.',
    79: 'Four even octaves including G4/G5, as in m. 55.',
    80: 'Quarter rest before the terminal double bar.'
}
for i in (41, 49, 50, 65, 66, 73, 74):
    RH[i] = 'Dotted D/F followed by a single flagged C-sharp/E-natural dyad.'
LH = {
    4: 'Restore C4 in the F chord and the following quarter rest.',
    6: 'Two identical four-note chords on C3, no extra voice.',
    11: 'Restore C3 at beat two and keep all four eighths.',
    12: 'Four beamed eighths. Both offbeats have G, B-flat, C.',
    13: 'Restore alternating E3 and C3 with three-note offbeats.',
    17: 'Even accompaniment eighths, one beam.',
    22: 'Three D minor chords in eighth, quarter, eighth rhythm.',
    40: 'Full-measure rest occupies two quarter units in 2/4.',
    45: 'Retain the displaced E-flat head on the third eighth.',
    54: 'F octave followed by three E-flat/F/A chords.',
    56: 'B-flat, F, B-flat and a quarter rest.',
    58: 'Descending G minor arpeggio, four beamed eighths.',
    59: 'D4 above the C4 ledger on each offbeat.',
    60: 'Three G minor chords through D4, ending with a quarter.',
    63: 'Printed natural on E3 carries to the second chord.',
    64: 'Two quarter chords, first through C4, second through E-flat4.',
    69: 'Restore F octave and all three E-flat/F/A offbeats.',
    70: 'The E-flat in each offbeat is still in the signature.',
    75: 'One accompaniment pattern. No simultaneous whole-bar rest.',
    77: 'Four even eighths on a single beam, no triplet sign.',
    78: 'Include A3 on the first offbeat too.',
}
for i in (1, 2, 7, 16, 39, 80):
    LH[i] = 'Quarter rest follows the quarter chord.'
for i in (9, 10, 14, 18):
    LH[i] = 'First eighth begins on the downbeat. Remove the spurious forward shift.'
for i in (26, 29, 34, 37, 38):
    LH[i] = 'Both offbeats show the full G3/B-flat3/C4 chord.'
for i in (41, 42, 49, 51, 52, 67, 68, 71, 72, 73, 74):
    LH[i] = 'B-flat bass and three D/F/B-flat chords. Top heads sit above the staff without ledgers.'


DIRECTIONS = {
    1: 'Printed Allegro and mf. Keep 120 only for playback.',
    9: 'Segno, forward repeat and mf at the start of the strain.',
    25: 'Repeat dots to the right of the opening barline, with ff.',
    80: 'Two heavy strokes with a sign above the end. No written jump.'
}


def compare(old, new, here):
    rows = []
    counts = [set(), set()]
    flagged = [set(), set()]
    silent = [[], []]
    with (here / 'balance.csv').open('w', newline='', encoding='utf-8') as fp:
        writer = csv.writer(fp)
        writer.writerow(['measure', 'target_quarters',
                         'old_longest_RH', 'old_longest_LH', 'new_longest_RH', 'new_longest_LH',
                         'old_flag', 'new_flag', 'old_sum_RH', 'old_sum_LH', 'new_sum_RH', 'new_sum_LH'])
        for i in range(1, 81):
            totals, voices = [], []
            for index, score in enumerate((old, new)):
                for staff in (1, 2):
                    b = score[i, staff]
                    totals.append(b.total())
                    longest = b.longest_voice()
                    voices.append(longest if longest is not None else 'silent')
                    if longest is None:
                        silent[index].append((i, staff))
                    elif longest != b.target:
                        flagged[index].add(i)
                    if b.total() != b.target:
                        counts[index].add(i)
            writer.writerow([i, new[i, 1].target, *voices, *(int(i in s) for s in flagged), *totals])
    print('Longest voice, pitched staves only, flags before/after:', [len(s) for s in flagged])
    print('Separately reviewed zero-pitch staff-bars before/after:', silent)
    print('Literal staff sums (including simultaneous voices) before/after:', [len(s) for s in counts])
    for i in range(1, 81):
        page = 3 if i <= 24 else 4 if i <= 50 else 5
        for staff, hand in [(1, 'RH'), (2, 'LH')]:
            a, b = old[i, staff], new[i, staff]
            def diff(field, before, after, reason):
                if before != after:
                    rows.append([i, page, hand, field, before or '(none)', after or '(none)', reason])
            diff('clef in force', a.clef, b.clef, 'Standard treble G on line 2 and bass F on line 4 throughout.')
            diff('key in force', f'{a.key} fifths', f'{b.key} fifths', 'Both staves show two flats in this system.')
            if a.summary() != b.summary():
                diff('events', a.summary(), b.summary(), (RH if staff == 1 else LH).get(i, 'Manual entry from the printed staff.'))
            diff('marks', ', '.join(a.marks), ', '.join(b.marks),
                 'Short slur from the grace into D5.' if i == 9 else
                 'No clear corresponding tie or articulation in the print. Keep separate attacks.')
            if staff == 1:
                diff('directions and bars', ', '.join(a.signs), ', '.join(b.signs),
                     DIRECTIONS.get(i, 'Follow the printed barline and directions.'))
        if i in (69, 75):
            rows.append([i, page, 'both', 'explicit key instruction', '0 fifths' if i == 69 else '-2 fifths',
                         '(none)', 'The two-flat key established at m. 41 continues across both system breaks.'])
    with (here / 'changes.csv').open('w', newline='', encoding='utf-8') as fp:
        writer = csv.writer(fp)
        writer.writerow(['measure', 'printed_page', 'hand', 'field', 'old_value', 'new_value', 'reason'])
        writer.writerows(rows)
    print(len(rows), 'changes, including', sum(r[3] == 'events' for r in rows), 'changed staff event sequences.')

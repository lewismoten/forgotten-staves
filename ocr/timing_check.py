"""Report exact note endpoints in quarter beats for partwise MusicXML."""
import argparse
import csv
from fractions import Fraction
from pathlib import Path
import sys
from xml.etree import ElementTree as ET


def inspect(path):
    score = ET.parse(path).getroot()
    for node in score.iter():
        node.tag = node.tag.split('}')[-1]
    if score.tag != 'score-partwise':
        raise ValueError('Expected uncompressed score-partwise MusicXML')
    for part in score.findall('part'):
        divisions = meter = None
        for m in part.findall('measure'):
            cursor = Fraction(0)
            start = None
            ends = {}
            for item in m:
                if item.tag == 'attributes':
                    if item.find('divisions') is not None:
                        divisions = Fraction(item.findtext('divisions'))
                    time = item.find('time')
                    if time is not None:
                        meter = sum((Fraction(4 * sum(map(int, a.text.split('+'))), int(b.text))
                                     for a, b in zip(time.findall('beats'), time.findall('beat-type'))), Fraction(0)) or None
                    continue
                if item.tag not in ('note', 'backup', 'forward'):
                    continue
                if item.find('grace') is not None:
                    continue
                if not divisions:
                    raise ValueError('Missing MusicXML divisions')
                duration = Fraction(item.findtext('duration', '0')) / divisions
                if item.tag != 'note':
                    cursor += duration if item.tag == 'forward' else -duration
                    start = None
                    continue
                if item.find('chord') is None:
                    start = cursor
                    cursor += duration
                if start is None:
                    raise ValueError('Chord without a preceding note in measure ' + m.get('number', '?'))
                key = (item.findtext('staff', '1'), item.findtext('voice', '1'))
                ends[key] = max(ends.get(key, 0), start + duration)
            extent = max(ends.values(), default=Fraction(0))
            flag = ('unknown meter' if meter is None else 'over' if extent > meter
                    else 'full' if extent == meter else 'implicit short' if m.get('implicit') == 'yes'
                    else 'short')
            detail = ' | '.join(f'staff {s} voice {v} = {end}' for (s,v),end in sorted(ends.items()))
            yield [part.get('id'), m.get('number'), meter, extent, flag, detail]


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('score', type=Path)
    args = parser.parse_args()
    writer = csv.writer(sys.stdout, lineterminator='\n')
    writer.writerow(['part', 'measure', 'meter_quarters', 'last_end', 'status', 'voice_endpoints'])
    writer.writerows(inspect(args.score))

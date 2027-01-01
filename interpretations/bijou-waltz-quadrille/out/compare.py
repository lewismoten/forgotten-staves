"""Optional, read-only comparison of the two transcriptions. Never called by run.py."""
from collections import Counter
from fractions import Fraction
from pathlib import Path
from zipfile import ZipFile
import csv
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
# Original local measure numbers in score order. None denotes a non-musical
# slice at a signature change. A tuple denotes a missed barline in the MXL.
alignment = {
    '0002': [*range(1,9), None, *range(9,35), None],
    '0003.mvt1': [*range(35,55), (55,56), *range(57,61)],
    '0003.mvt2': [*range(61,67), (67,68), None, *range(69,79)],
    '0004.mvt1': [*range(79,84), None, *range(84,102)],
    '0004.mvt2': [*range(102,110), None, *range(110,119), None],
    '0005.mvt1': [*range(119,135)],
    '0005.mvt2': [*range(135,146), None, *range(146,151), (151,152), *range(153,162), None],
    '0006.mvt1': [*range(162,194)],
    '0006.mvt2': [*range(194,202)]
}


def profiles(root):
    key = meter = '?'
    for m in root.findall('part/measure'):
        if m.find('attributes/divisions') is not None:
            div = int(m.findtext('attributes/divisions'))
        key = m.findtext('attributes/key/fifths',key)
        ts = m.find('attributes/time')
        if ts is not None:
            meter = ts.findtext('beats')+'/'+ts.findtext('beat-type')
        events = [Counter(),Counter()]
        marks = Counter()
        t = Fraction(0)
        for n in m:
            if n.tag in ('forward','backup'):
                t += (1 if n.tag=='forward' else -1)*Fraction(int(n.findtext('duration')),div)
            elif n.tag=='note':
                d = Fraction(int(n.findtext('duration','0')),div)
                if n.find('chord') is None:
                    start = t
                    t += d
                staff = int(n.findtext('staff','1'))
                p = n.find('pitch')
                name = 'rest'
                if p is not None:
                    a = int(p.findtext('alter','0'))
                    name = p.findtext('step')+'b'*(-a)+'#'*a+p.findtext('octave')
                for tie in n.findall('tie'):
                    name += {'start':'~','stop':'<' }[tie.get('type')]
                events[staff-1][(start,d,name)] += 1
                for e in n.findall('./notations/*')+n.findall('./notations/articulations/*'):
                    if e.tag in ('slur','accent','fermata','staccato','tenuto'):
                        marks[f"{staff}@{start} {e.tag} {e.get('type','')}".strip()] += 1
            elif n.tag=='direction':
                for e in n.findall('direction-type/*'):
                    mark = (e.text or '').strip() or e.tag
                    if e.tag=='dynamics':
                        mark += ' '+e[0].tag
                    marks[mark] += 1
        yield m.get('number'), f'{key} fifths, {meter}', *events, marks


def fmt(c):
    return ' '.join(f'{i}@{p}+{d}q' if isinstance(a,tuple) else a
                    for a in sorted(c.elements())
                    for p,d,i in [a if isinstance(a,tuple) else ('','','')])


def compare():
    new = {int(b[0]):b[1:] for b in profiles(ET.parse(HERE/'bijou.musicxml'))}
    seen = []
    for f, mapping in alignment.items():
        with ZipFile(HERE.parent/'omr'/(f+'.mxl')) as z:
            src = ET.fromstring(z.read('META-INF/container.xml')).find('.//rootfile')
            score = ET.fromstring(z.read(src.get('full-path')))
        for (local,sig,rh,lh,marks),num in zip(profiles(score),mapping,strict=True):
            if num is None:
                yield f,local,'after '+str(seen[-1]),'extra slice',fmt(rh)+' | '+fmt(lh),'no additional bar'
                continue
            if isinstance(num,tuple):
                seen.extend(num)
                for idx,raw in enumerate((rh,lh),1):
                    yield (f,local,'+'.join(map(str,num)),f'merged span, staff {idx}',fmt(raw),
                           ' | '.join(fmt(new[n][idx]) for n in num))
                yield (f,local,'+'.join(map(str,num)),'span markings',fmt(marks),
                       ' | '.join(fmt(new[n][3]) for n in num))
                continue
            seen.append(num)
            fixed = new[num]
            if sig!=fixed[0]:
                yield f,local,num,'signature state',sig,fixed[0]
            for kind,raw,edited in zip(('upper','lower','markings'),(rh,lh,marks),fixed[1:]):
                if raw!=edited:
                    yield f,local,num,kind,fmt(raw-edited),fmt(edited-raw)
    assert seen==list(range(1,202))


if __name__=='__main__':
    with (HERE/'changes.csv').open('w',newline='',encoding='utf-8') as out:
        writer=csv.writer(out,lineterminator='\n')
        writer.writerow(['omr_stem','local_measure','edition_measure','scope','omr_only','edition_only'])
        writer.writerows(compare())

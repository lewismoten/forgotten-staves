"""Independent, read-only cross-check of the source, engraved notes and MIDI bytes."""
from collections import Counter
from io import BytesIO
from pathlib import Path
import re
from struct import unpack
from xml.etree import ElementTree as ET

HERE = Path(__file__).resolve().parent


def source_attacks():
    """Build separate reference events directly from the manual rows, in MIDI ticks."""
    attacks = Counter()
    counts = [0, 0]
    duration = {'e': 240, 's': 120, 'q': 480, 'q.': 720, 'g': 0, 't': 80, 'm': 960}
    for row in (HERE / 'score.txt').read_text(encoding='utf-8').splitlines():
        if '|' not in row or row.startswith('#'):
            continue
        number, *hands = row.split('|')
        for channel, hand in enumerate(hands):
            tick = (int(number) - 1) * 960
            wait = 0
            for word in hand.replace('/', ' ').split():
                d = duration[re.search(r'[eqgstm]\.?$', word).group()]
                end = tick + (d or 60)
                for name, alter, octave in re.findall(r'([A-G])([b#]?)(\d)', word):
                    key = (int(octave) + 1) * 12 + [9, 11, 0, 2, 4, 5, 7][ord(name) - 65]
                    key += int(alter == '#') - int(alter == 'b')
                    attacks[channel, tick + wait, end, key] += 1
                    counts[channel] += 1
                tick += d
                wait = 0 if d else 60
            assert tick == int(number) * 960
    return attacks, counts


def vlq(stream):
    value = 0
    while True:
        byte = stream.read(1)[0]
        value = 128 * value + (byte & 127)
        if byte < 128:
            return value


def check_midi():
    fp = BytesIO((HERE / 'transcription.mid').read_bytes())
    assert unpack('>4sIHHH', fp.read(14)) == (b'MThd', 6, 1, 3, 480)
    notes = Counter()
    meta = []
    for track in range(3):
        tag, length = unpack('>4sI', fp.read(8))
        assert tag == b'MTrk'
        data = BytesIO(fp.read(length))
        pending = {}
        tick = 0
        while True:
            tick += vlq(data)
            status = data.read(1)[0]
            if status == 255:
                code = data.read(1)[0]
                raw = data.read(vlq(data))
                if code == 47:
                    assert tick == 76800 and data.tell() == length and not pending
                    break
                if track == 0:
                    meta.append((tick, code, raw))
            else:
                kind, channel = divmod(status, 16)
                assert track == channel + 1
                if kind == 12:
                    assert data.read(1) == bytes([0])
                    continue
                pitch, velocity = data.read(2)
                if kind == 9:
                    assert 0 < velocity <= 127 and pitch not in pending
                    pending[pitch] = tick
                else:
                    assert kind == 8 and tick > pending[pitch]
                    notes[channel, pending.pop(pitch), tick, pitch] += 1
    assert not fp.read()
    assert meta == [(0, 81, (500000).to_bytes(3, 'big')), (0, 88, bytes([2, 2, 24, 8])),
                    (0, 89, bytes([255, 0])), (38400, 89, bytes([254, 0]))]
    expected, counts = source_attacks()
    assert notes == expected, (notes - expected, expected - notes)
    print('MIDI matches source by hand, onset, release and pitch:', counts, 'attacks, 80 seconds.')


def check_notation():
    # Cross-check printed type, dots, accidental spelling and tuplet ratio against durations.
    score = ET.parse(HERE / 'off-for-school-galop-combined.musicxml')
    measures = score.findall('part/measure')
    assert len(measures) == 80
    assert not score.findall('.//sound[@dalsegno]') and not score.findall('.//sound[@dacapo]')
    assert [(m.get('number'), m.findtext('attributes/key/fifths')) for m in measures
            if m.find('attributes/key') is not None] == [('1', '-1'), ('41', '-2')]
    for i, m in enumerate(measures, 1):
        defaults = 'B' if i <= 40 else 'BE'
        written = {}
        assert [b.text for b in m.findall('backup/duration')] == ['24']
        for n in m.findall('note'):
            if n.find('rest') is not None and n.find('rest').get('measure') == 'yes':
                assert i in (8, 40) and n.findtext('duration') == '24'
                continue
            d = {'quarter': 12, 'eighth': 6, '16th': 3}[n.findtext('type')]
            if n.find('dot') is not None:
                d = 3 * d // 2
            if n.find('time-modification') is not None:
                assert n.findtext('time-modification/actual-notes') == '3'
                assert n.findtext('time-modification/normal-notes') == '2'
                d = 2 * d // 3
            if n.find('grace') is None:
                assert d == int(n.findtext('duration'))
            if n.find('pitch') is not None:
                step = n.findtext('pitch/step')
                key = n.findtext('staff'), step, n.findtext('pitch/octave')
                if n.find('accidental') is not None:
                    written[key] = {'natural': 0, 'sharp': 1, 'flat': -1}[n.findtext('accidental')]
                assert written.get(key, -int(step in defaults)) == int(n.findtext('pitch/alter', '0'))
    print('XML note values and written accidentals agree with encoded durations and pitches.')


if __name__ == '__main__':
    check_notation()
    check_midi()

"""Independent acceptance criteria for this edition and this set of scans."""

import sys, json, csv
from pathlib import Path

sys.path.insert(0, "ocr")
from review import read, parse
from page_check import systems
import mido
from fractions import Fraction as F

layout = json.loads(Path("counts/layout.json").read_text())
assert [[len(t["x"]) - 1 for t in lines] for lines in layout.values()] == [
    [5] * 4,
    [4, 5, 5, 5, 5],
    [5, 4, 5, 5, 5],
]
assert all(
    abs(x - y) < 8
    for x, y in zip(layout["004.mxl"][1]["x"], [311, 660, 973, 1266, 1530])
)
r = list(csv.DictReader(open("counts/systems.csv")))
assert [
    (z["page"], z["system"], z["difference"]) for z in r if z["difference"] != "0"
] == [("004.mxl", "2", "1")]
xml = parse("out/Devils-Blast-Galop.musicxml")
assert systems(xml.find("part")) == [5] * 4 + [4, 5, 5, 5, 5] + [5, 4, 5, 5, 5]
assert not json.loads(Path("after/report.json").read_text())["issues"]
bars = read(xml)[0]
for i, ev in bars.items():
    for hand in (1, 2):
        spans = sorted((t, t + d) for s, t, _, d, _ in ev if s == hand)
        assert all(0 <= a < b <= 2 for a, b in spans)
for m in [24, 27]:
    assert "F##5" in {n for _, _, n, _, _ in bars[m]}
assert sum(len(m.findall("note/grace")) for m in xml.findall("part/measure")) == 3
assert [
    m.get("number")
    for m in xml.findall("part/measure")
    if m.find("barline/repeat") is not None
] == ["37", "52"]
for suffix, route in [
    ("written", list(range(1, 69))),
    ("expanded", list(range(1, 53)) + list(range(37, 69))),
]:
    midi = mido.MidiFile("out/Devils-Blast-Galop-" + suffix + ".mid")
    assert [int(m.text[1:]) for m in midi.tracks[0] if m.type == "marker"] == route
    assert all(sum(m.time for m in track) == len(route) * 960 for track in midi.tracks)
    assert sum(m.type == "note_on" for track in midi.tracks for m in track) == sum(
        len(bars[i]) + (i in [53, 57, 61]) for i in route
    )
print(
    "Validated scan counts, layout, repeat boundaries, staff timing, grace notes and both MIDI routes."
)

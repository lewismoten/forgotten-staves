"""Read back the XML for MIDI, comparison and regression checks."""

import sys, csv, json, re

sys.path.insert(0, "ocr")
from review import read, fmt, parse
from build import *
from pathlib import Path
import mido as md
from fractions import Fraction as F
from collections import Counter

rows, keys, flags = read(parse(base + ".musicxml"))
assert not flags and len(rows) == N
for i, p, s, k in keys:
    assert k == plan["keys"][str(max(int(j) for j in plan["keys"] if int(j) <= i))]
for a, b, n in plan["parallel"]:
    for i in range(n):
        assert fmt(rows[a + i]) == fmt(rows[b + i])
old, _, _ = read(parse(str(next(Path("current").glob("*combined.musicxml")))))
with open("out/changes.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow("bar old_bar hand old_only new_only reviewed".split())
    for i, notes in rows.items():
        prev = i if not sea or i < 61 else i - 1 if 63 <= i <= 92 else None
        for hand in [1, 2]:
            x, y = [
                Counter(e for e in events if e[0] == hand)
                for events in [old.get(prev, []), notes]
            ]
            w.writerow(
                [
                    i,
                    prev,
                    hand,
                    fmt((x - y).elements()),
                    fmt((y - x).elements()),
                    fmt(y.elements()),
                ]
            )
        target = []
        for v, s in enumerate(bars[i], 1):
            t = 0
            for group, d in unpack(s):
                target.extend(
                    (min(v, 2), F(t, 12), pitch, F(d, 12))
                    for pitch in group
                    if pitch != "-"
                )
                t += d
            assert t == duration(i)
        assert sorted(target) == sorted(e[:4] for e in notes)


def midi(path, order):
    mid = md.MidiFile(type=1, ticks_per_beat=480)

    offsets = []
    total = 0
    for i in order:
        offsets.append(total)
        total += duration(i) * 40

    def track(events):
        tr = mid.add_track()
        last = 0
        for t, priority, msg in sorted(events, key=lambda x: x[:2]):
            assert t >= last and int(t) == t
            tr.append(msg.copy(time=int(t) - last))
            last = int(t)
        tr.append(md.MetaMessage("end_of_track", time=total - last))

    meta = md.MetaMessage
    msg = md.Message
    control = [
        (0, 0, meta("set_tempo", tempo=500000)),
        (0, 0, meta("time_signature", numerator=2, denominator=4)),
    ]
    for j, i in enumerate(order):
        control.append((offsets[j], 1, meta("marker", text=f"m{i}")))
        if str(i) in plan["keys"]:
            control.append(
                (
                    offsets[j],
                    0,
                    meta(
                        "key_signature",
                        key={0: "C", 1: "G", 2: "D"}[plan["keys"][str(i)]],
                    ),
                )
            )
    track(control)
    attacks = 0
    for staff in [1, 2]:
        events = [
            (0, 0, meta("track_name", name=["Treble", "Bass"][staff - 1])),
            (0, 0, msg("program_change", channel=staff - 1, program=0)),
        ]
        tied = {}
        for j, i in enumerate(order):
            for s, t, p, d, ties in rows[i]:
                if s != staff:
                    continue
                key = (
                    12 * (int(p[-1]) + 1)
                    + "C D EF G A B".index(p[0])
                    + p.count("#")
                    - p.count("b")
                )
                at = offsets[j] + 480 * t
                end = at + 480 * d
                vel = {"p": 54, "f": 84, "ff": 99}.get(
                    dynamics.get(max([a for a in dynamics if a <= i], default=0)), 75
                ) - (staff - 1) * 10
                ix = None
                if staff == 1:
                    u = 0
                    for ix, (chord, length) in enumerate(unpack(bars[i][0])):
                        if u == t * 12:
                            break
                        u += length
                    if (i, ix) in grace:
                        if p == chord[0]:
                            k = {"E5": 76, "G5": 79, "A3": 57}[grace[i, ix]]
                            events.extend(
                                [
                                    (at, 2, msg("note_on", note=k, velocity=63)),
                                    (at + 48, 1, msg("note_off", note=k)),
                                ]
                            )
                            attacks += 1
                        at += 48
                if sea and (
                    (i == 63 and t > 0) or (staff == 1 and (i, ix) in grace and i < 98)
                ):
                    end -= 60
                if "stop" in ties:
                    assert tied.pop(key) == at
                else:
                    events.append(
                        (at, 2, msg("note_on", note=key, velocity=vel, channel=s - 1))
                    )
                    attacks += 1
                if "start" in ties:
                    tied[key] = end
                else:
                    events.append(
                        (end, 1, msg("note_off", note=key, velocity=0, channel=s - 1))
                    )
        assert not tied
        track(events)
    mid.save(path)
    saved = md.MidiFile(path)
    seen = 0
    for tr in saved.tracks:
        active = set()
        tick = 0
        for m in tr:
            tick += m.time
            if m.type == "note_on":
                assert m.note not in active
                active.add(m.note)
                seen += 1
            elif m.type == "note_off":
                active.remove(m.note)
        assert not active and tick == total
    assert seen == attacks
    print(path, len(order), "bars", seen, "attacks", saved.length, "seconds")


written = list(range(1, N + 1))
midi(base + "-written.mid", written)
midi(base + "-expanded.mid", expanded)

from build import *


def write(name, order):
    mf = mido.MidiFile(ticks_per_beat=480)
    for hand in (1, 2):
        tr = mf.add_track("Right" if hand == 1 else "Left")
        tr.append(mido.Message("program_change", channel=hand - 1, program=0))
        if hand == 1:
            tr.append(mido.MetaMessage("set_tempo", tempo=500000))
            tr.append(mido.MetaMessage("time_signature", numerator=2, denominator=4))
        events = []
        clock = 0
        vol = 68
        for i in order:
            vol = {
                4: 101,
                5: 76,
                8: 90,
                9: 76,
                12: 90,
                13: 76,
                22: 90,
                39: 76,
                55: 100,
                60: 76,
                72: 90,
                76: 76,
                112: 95,
            }.get(i, vol)
            if hand == 1:
                events.append((clock, 0, mido.MetaMessage("marker", text="m" + str(i))))
            for j, seq in enumerate(bars[i]):
                if stave(i, j) != hand:
                    continue
                pos = clock
                for k, (ch, d) in enumerate(seq):
                    ticks = d * 40
                    actual = ticks or 48
                    if k and seq[k - 1][1] == 0:
                        actual -= 48
                    for p in ch:
                        links = tie(i, j, k, p)
                        num = (
                            (int(p[-1]) + 1) * 12
                            + "C D EF G A B".index(p[0])
                            + ("#" in p)
                            - ("b" in p)
                        )
                        for start in [True, False]:
                            if ("stop" if start else "start") in links:
                                continue
                            end = actual
                            events.append(
                                (
                                    pos if start else pos + end,
                                    2 if start else 1,
                                    mido.Message(
                                        "note_on" if start else "note_off",
                                        channel=hand - 1,
                                        note=num,
                                        velocity=vol - 12 * (hand - 1) if start else 0,
                                    ),
                                )
                            )
                    pos += actual
                assert pos == clock + length(i) * 40
            clock += length(i) * 40
        last = 0
        active = set()
        for tick, priority, msg in sorted(events, key=lambda e: e[:2]):
            if priority == 1:
                active.remove(msg.note)
            if priority == 2:
                assert msg.note not in active, (tick, msg)
                active.add(msg.note)
            tr.append(msg.copy(time=tick - last))
            last = tick
        assert not active
        tr.append(mido.MetaMessage("end_of_track", time=clock - last))
    mf.save(base + name + ".mid")
    print(name, mido.MidiFile(base + name + ".mid").length)


def span(a, b):
    return list(range(a, b + 1))


write("-written", span(1, 122))
write(
    "",
    span(1, 20)
    + span(5, 19)
    + span(21, 37)
    + span(22, 36)
    + span(38, 91)
    + span(60, 87)
    + span(92, 111)
    + span(96, 111)
    + span(5, 19)
    + span(21, 36)
    + span(38, 53)
    + span(112, 122),
)

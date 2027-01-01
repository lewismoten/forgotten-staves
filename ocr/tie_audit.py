"""Inspect immediate neighbours of MusicXML playback ties, in written order."""

from fractions import Fraction as F
from pathlib import Path
from collections import defaultdict
import argparse, csv
from score_check import parse


def audit(root):
    for part in root.findall("part"):
        lanes = defaultdict(list)
        div = None
        origin = F(0)
        for pos, m in enumerate(part.findall("measure"), 1):
            t = end = F(0)
            for n in m:
                if n.tag == "attributes" and n.find("divisions") is not None:
                    div = F(n.findtext("divisions"))
                if (
                    n.tag not in ("note", "forward", "backup")
                    or n.find("grace") is not None
                ):
                    continue
                d = F(n.findtext("duration", "0")) / div
                if n.tag != "note":
                    t += d if n.tag == "forward" else -d
                    end = max(end, t)
                    continue
                lane = (n.findtext("staff", "1"), n.findtext("voice", "1"))
                if n.find("chord") is None:
                    start = t
                    t += d
                    lanes[lane].append((pos, start, origin + start, {}))
                end = max(end, start + d)
                p = n.find("pitch")
                if p is None:
                    continue
                key = (
                    p.findtext("step"),
                    F(p.findtext("alter", "0")),
                    p.findtext("octave"),
                )
                lanes[lane][-1][3][key] = (d, {x.get("type") for x in n.findall("tie")})
            origin += end
        for lane, attacks in lanes.items():
            attacks.sort(key=lambda x: x[2])
            for j, (pos, onset, t, group) in enumerate(attacks):
                for key, (duration, links) in group.items():
                    for link in sorted(links):
                        forward = link == "start"
                        other = "stop" if forward else "start"
                        idx = j + (1 if forward else -1)
                        neighbour = ""
                        if not 0 <= idx < len(attacks):
                            reason = "end of lane"
                        else:
                            q, u, v, adjacent = attacks[idx]
                            neighbour = f"{q}@{u}"
                            if not adjacent:
                                reason = "rest intervenes"
                            elif key not in adjacent:
                                reason = "different pitch"
                            elif (
                                t + duration != v
                                if forward
                                else v + adjacent[key][0] != t
                            ):
                                reason = "time mismatch"
                            elif other not in adjacent[key][1]:
                                reason = "missing reciprocal mark"
                            else:
                                reason = "paired"
                        yield [
                            part.get("id"),
                            *lane,
                            pos,
                            str(onset),
                            key[0],
                            str(key[1]),
                            key[2],
                            link,
                            neighbour,
                            reason,
                        ]


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("score")
    p.add_argument("csv")
    a = p.parse_args()
    with open(a.csv, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(
            "part staff voice position onset step alter octave link neighbour result".split()
        )
        w.writerows(audit(parse(a.score)))

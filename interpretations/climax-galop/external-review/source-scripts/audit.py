import xml.etree.ElementTree as E


def read(f):
    parts = []
    for p in E.parse(f).findall("part"):
        bars = []
        for m in p.findall("measure"):
            div = int(m.findtext("attributes/divisions", locals().get("div", 1)))
            t = 0
            events = []
            for n in m:
                d = round(float(n.findtext("duration", 0)) * 12 / div)
                if n.tag == "backup":
                    t -= d
                if n.tag == "forward":
                    t += d
                if n.tag != "note":
                    continue
                if n.find("chord") is None:
                    start = t
                    t += d
                a = int(float(n.findtext("pitch/alter", 0)))
                events.append(
                    (
                        start,
                        d,
                        n.findtext("pitch/step", "-")
                        + {0: "", 1: "#", -1: "b"}.get(a, "?")
                        + n.findtext("pitch/octave", ""),
                        n.findtext("staff", "1"),
                    )
                )
            bars.append(events)
        parts.append(bars)
    return parts


def show(es):
    return " ".join(x + (":" + str(d) if d != 6 else "") for t, d, x, s in es)


if __name__ == "__main__":
    for i, bar in enumerate(zip(*read("source.xml")), 1):
        print(i, *[show(b) for b in bar], sep=" | ")

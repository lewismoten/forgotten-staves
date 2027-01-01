title = "Fame Quickstep"
composer = "E. Mack (1880)"
base = "out/Fame-Quickstep"
plan = dict(
    segments=64,
    meter="2",
    keys={"1": 1, "17": 2, "33": 1, "49": 0},
    pages={"002.mxl": [4] * 4, "003.mxl": [5] * 5, "004.mxl": [4, 4, 5, 5, 5]},
    parallel=[[1, 9, 6], [17, 25, 6], [1, 33, 5], [7, 39, 10]],
)


def vamp(b, c):
    return b + (" " + c) * 3


G, D, d, b, a, c, g, v, h = [
    vamp(*x.split())
    for x in [
        "G3 B3D4",
        "D3 F#3C4",
        "C#3 G3A3",
        "D3 F#3A3",
        "A3 C#4G4",
        "C3 E3G3",
        "D3 F3G3",
        "G3 B3F4",
        "G3 D4F4",
    ]
]
bars = {}


def put(start, lines, lh):
    for i, (x, y) in enumerate(zip(lines.split("|"), lh, strict=True), start):
        bars[i] = (x, y)


def copy(i, j, n):
    for k in range(n):
        bars[j + k] = bars[i + k]


put(
    1,
    "B5 - D5 -|C5 - A4 -|G4 B4 D5:12|D5 C#5 D5 E5|D5 C5 A4:12|A4 C#5 D5 E5|D5 B4 G4:12|- F#5 G5 A5",
    [G, D, G, G, D, D, G, G],
)
copy(1, 9, 6)
put(15, "D5:12 C5 B4|G4 G4 G4 -", [D, "G3B3 G3B3 G3B3 -"])
put(
    17,
    "A4 - B5 -|B5 - B5 -|B5 A5 F#5:12|- F#5 G5 F#5|F#5 E5 A4:12|- E5 F#5 E5|E5 D5 A4:12|- A4 G#4 B4",
    [d, d, b, b, a, a, b, b],
)
copy(17, 25, 6)
put(31, "F#5:12 E5:12|D5 D5 D5 -", [a, "D4F#4 D4F#4 D4F#4 -"])
copy(1, 33, 16)
bars[38] = (bars[6][0], vamp("D3", "F#3"))
for i, (x, y) in enumerate(
    zip(
        "G4E4 B4A4 G4E4 D5C5 B4G4 E5D5 C5G4 A5F5 G4E4 B4A4 G4E4 D5C5 B4G4 E5D5 A4B4".split(),
        [c, g, c, c, v, v, c, c, c, g, c, c, v, v, h],
    ),
    49,
):
    bars[i] = (x[:2] + ":12 " + x[2:] + ":12", y)
bars[64] = ("C5 C5 C5 -", "C4E4 C4E4 C4E4 -")
ties = {(i, 1, 2): "start" for i in [3, 5, 11, 13, 35, 37, 43, 45]}
ties.update({(i + 1, 1, 0): "stop" for i, v, j in list(ties)})
grace = {}
slurs = {}
dynamics = {}
words = {1: "Quickstep"}
expanded = list(range(1, 65)) + list(range(1, 17))

title = "Sounds from the Sea Shore Galop"
composer = "Chas. N. Weisenborn (1878)"
base = "out/Sounds-from-the-Sea-Shore-Galop"
plan = dict(
    segments=99,
    meter="2",
    keys={"1": 1, "25": 2, "42": 1},
    partial={"24": "1", "25": "1"},
    pages={
        "002.mxl": [5, 6, 6, 7],
        "003.mxl": [5] * 5,
        "004.mxl": [5] * 5,
        "005.mxl": [5, 5, 4, 4, 7],
    },
    parallel=[
        [9, 17, 1],
        [11, 19, 4],
        [26, 34, 3],
        [9, 42, 8],
        [9, 50, 6],
        [58, 64, 4],
        [9, 72, 8],
        [9, 80, 5],
        [86, 90, 4],
    ],
    alignment={
        "004.mxl": {"3": [11, None, None, 13, 14]},
        "005.mxl": {"5": [None] * 7},
    },
)


def L(x, c):
    return x + x[:-1] + str(int(x[-1]) + 1) + (" " + c) * 3


bars = {}
grace = {}


def add(i, r, l):
    bars[i] = (r, l)


def copy(i, j, n):
    for k in range(n):
        bars[j + k] = bars[i + k]
        for a in (0, 2):
            if (i + k, a) in grace:
                grace[j + k, a] = grace[i + k, a]


add(1, "D4D5:12 - E4E5", "D2D3:12 - E2E3")
add(2, "F#4F#5 G4G5 A4A5 B4B5", "F#2F#3 G2G3 A2A3 B2B3")
add(3, "C5C6:12 C#5C#6:12", "C3C4:12 C#3C#4:12")
add(4, "D5D6:18 -:3 D#5D#6:3", "D3D4:18 -")
D = "D3F#3A3C4"
add(5, "E5E6 - - D5D6", f"- {D} {D} -")
add(6, "C5C6 - - B4B5", bars[5][1])
add(7, "A4A5 - G4G5 -", f"- {D} - {D}")
add(8, "F#4F#5 - E4E5 -", bars[7][1])
G = L("G2", "D3G3B3")
add(9, "D4D5 G4B4 G4B4 E4E5", G)
add(10, "F#4F#5 G4G5 A4A5 B4B5", G)
add(11, "B4B5 - A4A5 -", L("C2", "E3A3C4"))
add(12, "G#4G#5 - A4A5 -", L("E2", "E3A3C4"))
for i in [11, 12, 28, 29]:
    for j in [0, 2]:
        grace[i, j] = "E5" if i < 20 else "G5"
add(13, "F#4F#5 C5D5 C5D5 G4G5", L("D2", D))
add(14, "G#4G#5 A4A5 E4E5 F#4F#5", L("D2", D))
add(15, "G4G5 E5E6 D5D6 B4B5", G)
add(16, "A4A5:12 G4G5:12", G)
copy(9, 17, 6)
add(18, bars[10][0], L("D2", "D3G3B3"))
add(23, "G4G5:12 -:12", G)
add(24, "-:12", "G2G3:12")
add(25, "- G4G5", "-:12")
d = "F#3A3D4"
e = "G3B3E4"
a = "G3A3C#4"
add(26, "F#4D5F#5:12 - G4G5", L("D2", d))
add(27, "A4A5 B4B5 C#5C#6 D5D6", L("F#2", d))
add(28, "C#5C#6 - B4B5 -", L("G2", e))
add(29, "A#4A#5 - B4B5 -", L("G2", e))
add(30, "E4E5:12 - F#4F#5", L("E2", a))
add(31, "G4G5 A4A5 B4B5 C#5C#6", L("A2", a))
add(32, "E5E6 D5D6 C#5C#6 D5D6", L("D2", d))
add(33, "A4A5:12 -:12", L("F#2", d))
copy(26, 34, 6)
add(37, bars[29][0], L("E2", e))
add(38, bars[30][0], L("A1", a))
add(40, "D5D6:12 C#5C#6:12", "D2D3:12 E2E3:12")
add(41, "C5C6 A4A5 F#4F#5 E4E5", "F#2F#3:12 D2D3:12")
for i, n in [(42, 8), (50, 6), (72, 8), (80, 6)]:
    copy(9, i, n)
copy(23, 56, 1)
add(57, "-:12 - E4E5", "G2G3:12 -:12")


def pulse(q):
    return f"- {q}:3 {q}:3 {q} {q}"


q = "D4F#4C5D5"
z = "D4G4B4D5"
add(58, pulse(q), "D2D3:12 - E2E3")
add(59, f"- {q} - {q}", "F#2F#3 - D2D3 -")
add(60, f"- {z} - {z}", "G2G3 - D2D3 -")
add(61, bars[60][0], "B1B2 - G1G2 -")
add(62, "- B3E4G4 - B3E4A4", "G2G3 - A1A2 -")
add(63, "A3D#4F#4B4 B4:3 B4:3 B4 B4", "B1B2 B3:3 B3:3 B3 B3")
copy(58, 64, 4)
add(68, "- B3E4G4C5 B3E4G4C5 E4A4C5E5", "C2C3:12 - A1A2")
add(69, "- C4G4B4D5 - A3G4B4", "C2C3 - A1A2 -")
add(70, "B3E4G4 - B3E4G4 -", "G1G2 A1A2 G1G2 A1A2")
add(71, "A3C4F#4B4:12 - E4E5", "B1B2:12 -:12")
add(85, bars[14][0], f"D2D3 {D} {D} D2D3")
z = "G4B4D5G5"
add(86, pulse(z), "G2G3:12 - F#2F#3")
add(87, pulse(z).rsplit(" ", 1)[0] + " G4C5E5G5", "F2F3:12 - E2E3")
add(88, pulse("G4C5Eb5G5"), "Eb2Eb3:12 -:12")
add(89, pulse("A4C5D5F#5"), "D2D3:12 -:12")
copy(86, 90, 4)
add(94, z + " - -:12", "G2G3 - -:12")
add(95, "-:24", "-:24")
add(96, "B4D5G5B5 - -:12", "G3B3D4G4 - -:12")
copy(95, 97, 1)
add(98, "G3:24", "G1G2:24")
copy(98, 99, 1)
grace[98, 0] = "A3"
ties = {(i, v, 0): k for i, k in [(98, "start"), (99, "stop")] for v in (1, 2)}
slurs = {(i, j): ["start", "stop"][j] for i in (16, 49, 79) for j in (0, 1)}
dynamics = {
    1: "ff",
    4: "f",
    8: "p",
    9: "f",
    16: "p",
    17: "f",
    23: "p",
    25: "f",
    33: "p",
    34: "f",
    42: "f",
    49: "p",
    50: "f",
    58: "ff",
    64: "ff",
    79: "p",
    80: "f",
    86: "ff",
    90: "ff",
    98: "ff",
}
words = {1: "Introduction", 9: "Tempo di Galop"}
expanded = list(range(1, 62)) + [58, 59] + list(range(62, 100))

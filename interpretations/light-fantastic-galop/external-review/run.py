#!/usr/bin/env python3
"""Hand-entered reading of Demorest's 1870 print. No image, OMR or score input."""
from pathlib import Path
import argparse
import re
import struct
import xml.etree.ElementTree as ET
from collections import defaultdict

OUT = Path(__file__).resolve().parent
BASE = OUT / "light-fantastic-galop"
TITLE = "The Light Fantastic Galop"
DIV = 12                       # MusicXML units per quarter
PPQ = 480
TEMPO = 132                    # editorial, MIDI only
SYSTEMS = {2: (7,6,7,6), 3: (6,6,6,5,6), 4: (7,7,7,7,8,6), 5: (6,6,6,6,6,8)}
KEYS = {1:-1, 39:-2, 88:-1}
REPEATS = {5:20, 21:36, 39:54, 92:107}
ENDINGS = {35:(36,1), 37:(38,2), 54:(54,1), 55:(55,2)}

# Each row is one printed bar. Pitches are staff positions BEFORE 8va.
# Unmarked B and E follow the signature. #, n, b explicitly override it.
# h q Q W e d s t g M = half, quarter, dotted quarter, double-dotted
# quarter, eighth, dotted eighth, sixteenth, triplet 16th, grace, bar rest.
# r = rest. / separates beams. An O after the duration makes an octave.
# Named groups below abbreviate recurring figures, not extra performed repeats.
GROUPS = {
    "F": "eF3 eA3C4 eC3 eA3C4",
    "V": "eE3 eG3B3C4 eC3 eG3B3C4",
    "D": "eF#3 eA3C4 eD3 eA3C4",
    "G": "eG3 eB3D4 eD3 eB3D4",
    "B": "eB1B2 / eF3B3D4 eF3B3D4 eF3B3D4",
    "B2": "eB2 eF3B3D4 eD3 eB3D4",
    "Cm": "eE3 eG3C4 eG3C4 eG3C4",
    "C7": "eC3 eE3G3C4 eE3 eC4E4",
    "F7": "eF3 eA3C4E4 eA3C4E4 eA3C4E4",
    "F7b": "eF3 eA3C4E4 eF3 eA3C4E4",
    "endB": "eB1B2 / eF3B3D4 eF3B3D4 er",
    "cad": "eF3 eA3C4E4 / eF3 eOF2",
    "dom": "eB2D3F3B3 er eOF2 er",
    "run": "gG5 eF5 sr sE5 eF5 sr sA5",
    "step": "eOG4 eOA4 eOB4 eOC5",
    "fall": "eOE5 eOD5 eOB4 eOG4",
    "chrom": "eC3 eG#3Bn3 eC3 eGn3Bb3",
}
SCORE = """
# 2.1
1  qOC4 qOG4                       | qOC2 qOG2
2  qOD5 er eOC5                    | qOD3 er eOC3
3  eOB4 eOG4 eOE4 eOD4             | eOB2 eOG2 eOE2 eOD2
4  eOC4 er eC5E5G5C6 sr sC5        | eOC2 er eC3E3G3C4 er
5  run                             | F
6  QC6 sr sC5                      | F
7  run                             | F
# 2.2
8  QC6 sr sC6                      | F
9  eB5 sr sF#5 eG5 sr sB5          | V
10 eA5 sr sE5 eFn5 sr sA5          | F
11 dG5 / sOF4 eOE4 eOD4              | eG3 eBn3D4 / eOG2 eF3G3Bn3
12 eOC4 / sC5 sC5 er eC5           | eOC2 er eG4Bb4 er
13 run                             | F
# 2.3
14 QC6 sr sC5                      | F
15 run                             | F
16 QC6 sr sOB4                     | eF3 eA3C4 eA3C4 er
17 eOG4 eOG4 eOA4 eOBn4            | eOG2 eOF3 eOE3 eOD3
18 eOC5 eOG4 dOE5 sOC5             | eOC3 eG3C4E4 qG3C4E4
19 eOBn4 eOG4 eOF4 eOD4            | eOG2 eF3G3Bn3 eOG2 eF3G3Bn3
20 qOC4 qC5E5G5C6                  | qOC2 qC3E3G3C4
# 2.4
21 qOC5 dOD5 sOE5                  | F
22 qOF5 dOC5 sOC#5                 | F
23 qOD5 dOB4 sOA4                  | eE3 eB3C4 eC3 eB3C4
24 QOG4 sr sOC5                    | V
25 qOE5 qOE5                       | V
26 eOE5 / eC6 eB5 eG5              | V
# 3.1
27 qOF5 qOF5                       | F
28 eOF5 / eD6 eC6 eA5              | F
29 qOC5 dOD5 sOE5                  | F
30 qOF5 dOC5 sOC#5                 | F
31 qOD5 dOD5 sOC5                  | D
32 qOB4 er eOA4                    | G
# 3.2
33 step                            | eE3 eB3C4 eC3 eG3C4
34 fall                            | V
35 eOF4 er dOF4 sOF4               | eF3A3C4 er eOF2 er
36 eOF4 eOE4 eOD4 eOC#4            | Mr
37 eOF4 er er tC5 tD5 tE5          | eF3A3C4 er qOC3
38 eF5 er eA3C4F4 eF4              | eOF2 er eOF2 er
# 3.3
39 qF4 dD5 sB4                     | B
40 qF4 er eF#4                     | B2
41 qG4 dE5 sC5                     | Cm
42 WG4 sG#4                        | C7
43 qA4 eC5 eE5                     | F7
44 eG5 eF5 eG5 eF5                 | F7b
# 3.4
45 eE5G5 eD5F5 dF5D6 sE5C6         | B
46 qD5B5 er eF4                    | endB
47 qF4 dD5 sB4                     | B
48 qF4 dr sF#4                     | B2
49 qG4 dE5 sC5                     | Cm
# 3.5
50 qG4 qG#4                        | eC3 eG3C4 eE3 eC4E4
51 qA4 eC5 eE5                     | F7
52 eG5 eF5 / eG4 eE4A4             | cad
53 eD4B4 er eC5E5F5A5 er           | dom
54 eB4D5F5B5 er qF4                | eOB1 er qr
55 qB4D5F5B5 dOD5 sOE5             | qOB1 qr
# 4.1
56 qOD5 dOD5 sOE5                  | eF#3 eA3C4D4 eD3 eA3C4D4
57 qOD5 qOB4                       | G
58 qOA4 qOC5                       | eF#3 eA3C4D4 eD3 eA3C4D4
59 QOB4 sr sOBn4                   | qG3B3D4 qr
60 qOC5 dOC5 sOD5                  | eEn3 eG3B3C4 eC3 eG3B3C4
61 qOC5 qOA4                       | F
62 eOG4 eOF#4 eOG4 eOA4            | eEn3 eB3C4 eC3 eG3B3C4
# 4.2
63 qOFn4 dr sOF4                   | qF3A3C4 dr sOF2
64 eOF4 eOF4 eOA4 eOB4             | eOF2 eOF2 eOA2 eOB2
65 qOC5 dr sOF4                    | qOC3 dr sOF2
66 eOF4 eOF4 / eOC5 eOD5           | eOF2 eOF2 eOC3 eOD3
67 qOE5 dr sOF4                    | qOE3 dr sOF2
68 eOF4 eOF4 / eOC5 eOE5           | eOF2 eOF2 eOC3 eOE3
69 eOA5 eOF5 eOE5 eOC5             | eOA3 eOF3 eOE3 eOC3
# 4.3
70 qOA4 qOG4                       | qOA2 qOG2
71 qOF4 er eF4                     | qOF2 qr
72 qF4 dD5 sB4                     | B
73 QF4 sr sF#4                     | eOB1 / eF3B3D4 eD3 eB3D4
74 qG4 dE5 sC5                     | Cm
75 QG4 sr sG#4                     | C7
76 qA4 eC5 eE5                     | F7
# 4.4
77 eG5 eF5 eG5 eF5                 | F7b
78 eE5G5 eD5F5 dF5D6 sE5C6         | B
79 QD5B5 sr sF4                    | endB
80 qF4 dD5 sB4                     | B
81 QF4 sr sF#4                     | B2
82 qG4 dE5 sC5                     | Cm
83 QG4 sr sG#4                     | C7
# 4.5
84 qA4 eC5 eE5                     | F7
85 eG5 eF5 / eG4 eE4A4             | cad
86 eD4B4 er eC5E5F5A5 er           | dom
87 qB4D5F5B5 qr                    | qOB1 qr
88 qOC4 qOG4                       | qOC2 qOG2
89 qOD5 er eOC5                    | qOD3 er eOC3
90 eOB4 eOG4 eOE4 eOD4             | eOB2 eOG2 eOE2 eOD2
91 eOC4 er eC5E5G5C6 sr sC5        | eOC2 er eC3E3G3C4 er
# 4.6
92 run                             | F
93 QC6 sr sC5                      | F
94 run                             | F
95 QC6 sr sC6                      | F
96 eB5 sr sF#5 eG5 sr sB5          | V
97 eA5 sr sE5 eFn5 sr sA5          | F
# 5.1
98 dOG4 sOF4 eOE4 eOD4             | eG3 eBn3D4 / eOG2 eF3G3Bn3
99 eOC4 / sC5 sC5 er eC5           | eOC2 er eG4Bb4 er
100 run                            | F
101 QC6 sr sC5                     | F
102 run                            | F
103 QOC5 sr sOB4                   | eF3 eA3C4 eA3C4 er
# 5.2
104 eOG4 eOG4 eOA4 eOBn4           | eOG2 eOF3 eOE3 eOD3
105 eOC5 eOG4 dOE5 sOC5            | eOC3 eG3C4E4 qG3C4E4
106 eOBn4 eOG4 eOF4 eOD4           | eOG2 eF3G3Bn3 eOG2 eF3G3Bn3
107 qOC4 qC5E5G5C6                 | qOC2 qC3E3G3C4
108 qOC5 dOD5 sOE5                 | F
109 qOF5 dOC5 sOC#5                | F
# 5.3
110 qOD5 dOB4 sOA4                 | V
111 QOG4 sr sOC5                   | V
112 qOE5 qOE5                      | V
113 eOE5 / eC6 eB5 eG5             | V
114 qOF5 qOF5                      | F
115 eOF5 / eD6 eC6 eA5             | F
# 5.4
116 qOC5 dOD5 sOE5                 | F
117 qOF5 dOC5 sOC#5                | F
118 qOD5 dOD5 sOC5                 | D
119 qOB4 er eOA4                   | G
120 step                           | V
121 fall                           | V
# 5.5
122 eOF4 eOE4 eOF4 eOG4            | F
123 eOA4 eOG4 eOF4 eOD4            | F
124 qOC4 qC5                       | eE3 eG3B3C4 eE3 eG3B3C4
125 qBn4D5 qBb4E5                  | chrom
126 eF5 eE5 eF5 eG5                | F
127 eA5 eG5 eF5 eD5                | F
# 5.6
128 eC5 er qC5                     | V
129 qBn4D5 qBb4E5                  | chrom
130 eA4C5F5 er qB4C5E5             | eF3A3C4 er qOC2
131 eA4C5F5 er qB3C4E4             | eOF2 er qOC2
132 QA3C4F4 sr sA4C5F5A5           | QOF2 sr sOF3
133 eA4C5F5A5 er dr sA3C4F4        | eOF3 er dr sOF2
134 hA3C4F4                        | hOF2
135 qA3C4F4 qr                     | qOF2 qr
"""

# Positions are (measure, zero-based event including rests and grace notes).
# Octave and wedge stops are boundaries. Slur stops are noteheads.
OCTAVES = [
    ((26,1),(26,4)), ((28,1),(28,4)), ((31,1),(38,1)),
    ((113,1),(113,4)), ((115,1),(115,4)), ((118,1),(124,1)),
    ((132,2),(133,1)),
]
SLURS = [
    ((8,2),(9,0)), ((9,2),(9,3)), ((9,5),(10,0)), ((10,2),(10,3)),
    ((10,5),(11,0)), ((37,3),(37,5)), ((39,0),(39,2)), ((40,2),(41,2)),
    ((43,0),(43,2)), ((45,2),(46,0)), ((46,2),(47,2)), ((49,0),(49,2)),
    ((51,0),(53,0)), ((72,0),(72,2)), ((76,0),(77,3)), ((78,2),(79,0)),
    ((80,0),(81,0)), ((82,0),(82,2)), ((84,0),(84,2)),
    ((95,2),(96,0)), ((96,2),(96,3)), ((96,5),(97,0)), ((97,2),(97,3)),
    ((124,1),(125,1)), ((128,2),(130,0)),
]
STACCATO = {(96,0),(96,3),(97,0),(97,3),(126,0),(130,0)}
for n in (5,7,13,15,92,94,100,102):
    SLURS.extend([((n,0),(n,1)), ((n,3),(n,4)), ((n,6),(n+1,0))])
    STACCATO.update([(n,1),(n,4)])
MARCATO = {(53,2),(54,0),(86,2),(87,0),(126,0),(130,0)}
BASS_MARCATO = {(53,2),(54,0),(86,2),(87,0)}
DYNAMICS = {
    (1,0):"ff", (5,0):"f", (20,1):"fz", (21,0):"ff", (24,2):"mf",
    (29,0):"ff", (39,0):"p", (47,0):"p", (71,2):"p", (80,0):"p",
    (88,0):"ff", (92,0):"f", (100,0):"f", (107,1):"fz", (108,0):"ff",
    (112,0):"mf", (116,0):"ff",
}
WORDS = {(5,0):"GALOP.", (5,1):"stacc:", (39,0):"TRIO.", (56,0):"brill:",
         (63,2):"marcato", (92,1):"stacc:"}
CRESC = [((17,0),(17,4)), ((33,0),(33,4)), ((43,1),(44,4)),
         ((47,1),(48,1)), ((51,1),(52,2)), ((64,2),(65,1)), ((66,0),(67,1)),
         ((68,0),(68,4)), ((76,0),(76,3)), ((84,1),(84,3)), ((104,0),(104,4)),
         ((120,0),(120,4)), ((124,1),(125,2)), ((128,2),(130,1))]
DIM = [((3,0),(4,1)), ((11,0),(12,1)), ((18,0),(18,2)), ((19,0),(19,4)),
       ((28,1),(28,4)), ((34,0),(34,4)), ((36,0),(36,4)), ((45,2),(46,1)),
       ((52,2),(53,1)), ((69,1),(69,4)), ((77,1),(77,4)), ((85,0),(85,4)),
       ((89,2),(90,4)), ((98,0),(99,1)), ((105,2),(105,4)), ((106,0),(106,4)),
       ((121,0),(121,4))]
DURS = dict(h=24,q=12,Q=18,W=21,e=6,d=9,s=3,t=2,g=0,M=24)
TYPES = dict(h="half",q="quarter",Q="quarter",W="quarter",e="eighth",
             d="eighth",s="16th",t="16th",g="eighth")
SEMIS = dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)
ACC = {"n":0, "#":1, "b":-1}
SYMBOL = {"n":"natural","#":"sharp","b":"flat"}


def parse_line(line):
    """Resolve just the abbreviations and the printed beam groups."""
    tokens = GROUPS.get(line,line).split()
    result, groups, group = [], [], []
    for token in tokens + ["/"]:
        if token == "/" or token[0] not in "edst" or token in ("er","dr"):
            if len(group) > 1:
                groups.append(group)
            group = []
        if token == "/":
            continue
        if token[0] in "edst" and token not in ("er","dr"):
            group.append(len(result))
        result.append(token)
    beams = defaultdict(list)
    for group in groups:
        # A 16th rest at the left or right is outside the beam.
        while group and result[group[0]].endswith("r"):
            group.pop(0)
        while group and result[group[-1]].endswith("r"):
            group.pop()
        notes = [i for i in group if not result[i].endswith("r")]
        if len(notes)<2:
            continue
        for j,i in enumerate(notes):
            beams[i].append("begin" if j==0 else "end" if i==notes[-1] else "continue")
            if result[i][0] in "st":
                left = i-1 in notes and result[i-1][0] in "st"
                right = i+1 in notes and result[i+1][0] in "st"
                if left or right:
                    beams[i].append("continue" if left and right else "end" if left else "begin")
                else:
                    beams[i].append("backward hook" if j>0 else "forward hook")
    assert sum(DURS[t[0]] for t in result)==2*DIV, line
    return result, beams


def bars():
    result = {}
    for row in SCORE.splitlines():
        if not row or row.startswith("#"):
            continue
        n, content = row.split(maxsplit=1)
        assert int(n)==len(result)+1
        rh,lh = content.split("|")
        result[int(n)] = (parse_line(rh.strip()),parse_line(lh.strip()))
    assert len(result)==sum(map(sum,SYSTEMS.values()))==135
    return result


def add(parent, tag, value=None, **attrs):
    obj = ET.SubElement(parent, tag, {k.replace("_","-"):str(v) for k,v in attrs.items()})
    if value is not None:
        obj.text = str(value)
    return obj


def clef(attrs,staff,sign):
    c = add(attrs,"clef", number=staff)
    add(c,"sign",sign)
    add(c,"line",2 if sign=="G" else 4)


def barline(m,n,side):
    left = side=="left"
    repeating = n in (REPEATS if left else REPEATS.values())
    ending = ENDINGS.get(n) if left else next((v for v in ENDINGS.values() if v[0]==n),None)
    style = "heavy-light" if left else "light-heavy"
    if not repeating and n!=135:
        style = "light-light" if not left and n in (38,55,87) else "regular"
    if repeating or ending or style!="regular":
        b = add(m,"barline",location=side)
        add(b,"bar-style",style)
        if ending:
            num=ending[1]
            add(b,"ending",f"{num}." if left else None,number=num,type="start" if left else "stop")
        if repeating:
            add(b,"repeat",direction="forward" if left else "backward")


def directions(m,pos):
    def put(kind,above=False,**attrs):
        d=add(m,"direction",placement="above" if above else "below")
        t=add(d,"direction-type")
        x=add(t,kind,**attrs)
        add(d,"staff",1)
        return x
    for name,spans in (("octave-shift",OCTAVES),("wedge",CRESC),("wedge",DIM)):
        for start,stop in spans:
            if pos in (start,stop):
                if name=="octave-shift":
                    put(name,True,type="down" if pos==start else "stop",size=8)
                else:
                    kind = "crescendo" if spans is CRESC else "diminuendo"
                    put(name,type=kind if pos==start else "stop")
    if pos in DYNAMICS:
        add(put("dynamics"),DYNAMICS[pos])
    if pos in WORDS:
        s=WORDS[pos]
        if s.isupper():
            put("words",True,font_weight="bold",font_size="14").text=s
        else:
            put("words",font_style="italic").text=s


def pitches(spec,n,pos,staff):
    if spec=="r":
        return [None]
    octaves=spec.startswith("O")
    spec=spec.removeprefix("O")
    parts=re.findall(r"([A-G])([#nb]?)([1-7])",spec)
    assert parts and "".join("".join(p) for p in parts)==spec
    if octaves:
        (step,a,octave),=parts
        parts.append((step,a,str(int(octave)+1)))
    shifted=staff==1 and any(a<=pos<b for a,b in OCTAVES)
    flats="BE" if 39<=n<88 else "B"
    return [(s,ACC.get(a,-int(s in flats)),int(o)+shifted,a) for s,a,o in parts]


def write_event(m,n,staff,i,token,beams):
    pos=n,i
    dur=token[0]
    for j,p in enumerate(pitches(token[1:],n,pos,staff)):
        note=add(m,"note")
        if dur=="g":
            add(note,"grace",slash="yes")
        if j:
            add(note,"chord")
        if p is None:
            add(note,"rest",**({"measure":"yes"} if dur=="M" else {}))
        else:
            step,alt,octave,acc=p
            pitch=add(note,"pitch")
            add(pitch,"step",step)
            if alt or acc:
                add(pitch,"alter",alt)
            add(pitch,"octave",octave)
        if dur!="g":
            add(note,"duration",DURS[dur])
        tie = {134:"start",135:"stop"}.get(n) if p else None
        if tie:
            add(note,"tie",type=tie)
        add(note,"voice",staff)
        if dur!="M":
            add(note,"type",TYPES[dur])
        for _ in range({"Q":1,"d":1,"W":2}.get(dur,0)):
            add(note,"dot")
        # In the G7 figures the same B-natural is still in force.
        repeated_natural = staff==2 and n in (11,19,98,106) and i==3
        if p and acc and not repeated_natural:
            add(note,"accidental",SYMBOL[acc])
        if dur=="t":
            tm=add(note,"time-modification")
            add(tm,"actual-notes",3)
            add(tm,"normal-notes",2)
        if dur=="g":
            add(note,"stem","up")
        add(note,"staff",staff)
        if not j:
            for level,beam in enumerate(beams,1):
                add(note,"beam",beam,number=level)
        notation=ET.Element("notations")
        if tie:
            add(notation,"tied",type=tie)
        if not j and p:
            if staff==1:
                for a,b in SLURS:
                    if pos in (a,b):
                        add(notation,"slur",type="start" if pos==a else "stop",number=1)
                if dur=="t" and i in (3,5):
                    add(notation,"tuplet",type="start" if i==3 else "stop",bracket="no")
            marcato=pos in (MARCATO if staff==1 else BASS_MARCATO)
            staccato=staff==1 and pos in STACCATO
            if staccato or marcato:
                art=add(notation,"articulations")
                if marcato:
                    add(art,"strong-accent",type="up" if staff==1 else "down",
                        placement="above" if staff==1 else "below")
                if staccato:
                    add(art,"staccato")
        if len(notation):
            note.append(notation)


def make_score():
    data=bars()
    for spans in (OCTAVES,CRESC,DIM,SLURS):
        for a,b in spans:
            assert a<b
            for n,i in (a,b):
                assert i<len(data[n][0][0])+(spans is not SLURS), (n,i)
    starts={}
    n=1
    for page,systems in SYSTEMS.items():
        for j,count in enumerate(systems):
            starts[n]=(page,j+1)
            n+=count
    score=ET.Element("score-partwise",version="4.0")
    add(add(score,"work"),"work-title",TITLE)
    add(score,"movement-title",TITLE)
    ident=add(score,"identification")
    add(ident,"creator","Vienna Demorest",type="composer")
    add(ident,"source","William A. Pond & Co., New York, 1870. Plate 7959, pp. 2–5.")
    pl=add(score,"part-list")
    sp=add(pl,"score-part",id="P1")
    add(sp,"part-name","Piano")
    ins=add(sp,"score-instrument",id="P1-I1")
    add(ins,"instrument-name","Piano")
    midi=add(sp,"midi-instrument",id="P1-I1")
    add(midi,"midi-channel",1)
    add(midi,"midi-program",1)
    part=add(score,"part",id="P1")
    for n,hands in data.items():
        m=add(part,"measure",number=n)
        if n in starts and n!=1:
            page,system=starts[n]
            add(m,"print",**({"new_page":"yes"} if system==1 else {"new_system":"yes"}))
        barline(m,n,"left")
        if n in KEYS:
            attrs=add(m,"attributes")
            if n==1:
                add(attrs,"divisions",DIV)
            k=add(attrs,"key")
            if n==88:
                add(k,"cancel",-2)
            add(k,"fifths",KEYS[n])
            add(k,"mode","major")
            if n==1:
                time=add(attrs,"time")
                add(time,"beats",2)
                add(time,"beat-type",4)
                add(attrs,"staves",2)
                clef(attrs,1,"G")
                clef(attrs,2,"F")
        for staff,(events,beams) in enumerate(hands,1):
            if staff==2:
                add(add(m,"backup"),"duration",2*DIV)
            for i,token in enumerate(events):
                if staff==1:
                    directions(m,(n,i))
                elif n in (12,99) and i==2:
                    clef(add(m,"attributes"),2,"G")
                write_event(m,n,staff,i,token,beams[i])
            if staff==1:
                directions(m,(n,len(events)))
            elif n in (12,99):
                clef(add(m,"attributes"),2,"F")
        barline(m,n,"right")
    ET.indent(score,space="  ")
    head=('<?xml version="1.0" encoding="UTF-8"?>\n'
          '<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 4.0 Partwise//EN" '
          '"http://www.musicxml.org/dtds/partwise.dtd">\n')
    BASE.with_suffix(".musicxml").write_bytes(head.encode()+ET.tostring(score,encoding="utf-8")+b"\n")


def playback_order(measures):
    """Unroll the non-nested repeats in the exported XML, respecting voltas."""
    order=[]
    start=alternate=None
    for n,m in measures.items():
        if m.find("barline/repeat[@direction='forward']") is not None:
            assert start is None
            start=n
        if m.find("barline/ending[@type='start'][@number='1']") is not None:
            assert start is not None
            alternate=n
        order.append(n)
        if m.find("barline/repeat[@direction='backward']") is not None:
            assert start is not None
            if alternate is not None:
                assert measures[n+1].find("barline/ending[@type='start'][@number='2']") is not None
            order.extend(range(start,alternate or n+1))
            start=alternate=None
    assert start is None and len(order)==196
    # An independent statement of the intended traversal.
    ranges=[(1,20),(5,36),(21,34),(37,54),(39,53),(55,107),(92,135)]
    assert order==[i for a,b in ranges for i in range(a,b+1)]
    return order


def read_measure(m):
    """Read sounding pitches literally. MusicXML octave-shift controls display."""
    notes,changes=[],[]
    cursor=0
    ends={1:0,2:0}
    scale=PPQ//DIV
    for elem in m:
        if elem.tag=="backup":
            assert cursor==PPQ*2
            cursor-=int(elem.findtext("duration"))*scale
            assert cursor==0
        elif elem.tag=="direction":
            dyn=elem.find("direction-type/dynamics")
            wedge=elem.find("direction-type/wedge")
            if dyn is not None:
                changes.append((cursor,dyn[0].tag))
            if wedge is not None:
                changes.append((cursor,wedge.get("type")))
        elif elem.tag=="note":
            staff=int(elem.findtext("staff"))
            dur=int(elem.findtext("duration","0"))*scale
            if elem.find("chord") is None:
                start=cursor
                cursor+=dur
                ends[staff]=cursor
                stacc=elem.find(".//staccato") is not None
                emph=elem.find(".//strong-accent") is not None
            else:
                assert start+dur==cursor
            p=elem.find("pitch")
            if p is None:
                continue
            key=12*(int(p.findtext("octave"))+1)+SEMIS[p.findtext("step")]+int(p.findtext("alter","0"))
            tie=elem.find("tie")
            notes.append((staff,start,dur,key,stacc,emph,None if tie is None else tie.get("type")))
    assert ends=={1:2*PPQ,2:2*PPQ}
    return notes,changes


def performance(measures,order):
    """Convert XML beats to MIDI attacks and releases for the selected traversal."""
    chart={n:read_measure(m) for n,m in measures.items()}
    marks,raw=[],[]
    for index,n in enumerate(order):
        notes,changes=chart[n]
        off=index*2*PPQ
        marks.extend((off+t,what) for t,what in changes)
        raw.extend((off+t,staff,dur,key,stacc,emph,tie) for staff,t,dur,key,stacc,emph,tie in notes)
    levels={"p":56,"mf":78,"f":90,"ff":103}
    dynamics=[(0,80)]
    ramps=[]
    accents=set()
    ramp=None
    for t,what in marks:
        if what=="fz":
            accents.add(t)
        elif what in levels:
            dynamics.append((t,levels[what]))
        elif what=="stop":
            assert ramp and t>ramp[0]
            ramps.append((*ramp,t))
            ramp=None
        else:
            assert ramp is None and what in ("crescendo","diminuendo")
            ramp=(t,1 if what=="crescendo" else -1)
    assert ramp is None
    result={1:[],2:[]}
    grace=set()
    ties={}
    for t,staff,dur,key,stacc,emph,tie in sorted(raw):
        vel=next(v for time,v in reversed(dynamics) if time<=t)
        for a,sign,b in ramps:
            if a<=t<b:
                vel+=round(sign*14*(t-a)/(b-a))
        vel=min(124,vel-6*(staff==2)+10*emph+15*(t in accents))
        if not dur:
            grace.add((t,staff))
            end=t+PPQ//8
            vel-=10
        else:
            end=t+dur
            if stacc:
                end=t+dur*3//5
            if (t,staff) in grace:
                t+=PPQ//8
        if tie=="start":
            ties[staff,key]=(t,end,vel)
            continue
        if tie=="stop":
            first,join,vel=ties.pop((staff,key))
            assert join==t
            t=first
        assert 0<=t<end<=len(order)*2*PPQ and 21<=key<=108
        result[staff].append((t,end,key,vel))
    assert not ties
    return result


def vlq(value):
    assert value>=0
    out=[value & 127]
    while value>127:
        value>>=7
        out.append(128 | (value & 127))
    return bytes(reversed(out))


def meta(code,payload):
    return bytes([255,code])+vlq(len(payload))+payload


def track(name,events,length):
    data=bytearray(b"\x00"+meta(3,name.encode("ascii")))
    last=0
    for time,priority,msg in sorted(events):
        data+=vlq(time-last)+msg
        last=time
    data+=vlq(length-last)+meta(47,b"")
    return b"MTrk"+struct.pack(">I",len(data))+data


def make_midi(measures,order,path):
    length=len(order)*2*PPQ
    music=performance(measures,order)
    conductor=[(0,0,meta(81,round(60000000/TEMPO).to_bytes(3,"big"))),
               (0,1,meta(88,bytes([2,2,24,8])))]
    for index,n in enumerate(order):
        t=index*2*PPQ
        if n in KEYS:
            conductor.append((t,2,meta(89,struct.pack("bb",KEYS[n],0))))
        label={5:"GALOP.",39:"TRIO."}.get(n,"")
        conductor.append((t,3,meta(6,f"m{n} {label}".strip().encode("ascii"))))
    chunks=[track(TITLE,conductor,length)]
    for staff,events in music.items():
        ch=staff-1
        messages=[(0,0,bytes([192+ch,0]))]
        for start,end,key,vel in events:
            messages.extend([(start,2,bytes([144+ch,key,vel])), (end,1,bytes([128+ch,key,0]))])
        chunks.append(track("Piano RH" if staff==1 else "Piano LH",messages,length))
    path.write_bytes(b"MThd"+struct.pack(">IHHH",6,1,3,PPQ)+b"".join(chunks))
    print(f"{path.name}   {len(order)} measures   {length} ticks   {sum(map(len,music.values()))} attacks")
    return music


def check_midi(path,order,music):
    """Optional independent readback using the pinned mido package."""
    import mido
    midi=mido.MidiFile(path)
    assert midi.type==1 and midi.ticks_per_beat==PPQ and len(midi.tracks)==3
    markers=[]
    for staff,tr in enumerate(midi.tracks):
        t=0
        active={}
        actual=[]
        for message in tr:
            t+=message.time
            if message.type=="marker":
                markers.append((t,int(message.text.split()[0][1:])))
            if message.type=="note_on":
                assert message.channel==staff-1 and message.note not in active
                active[message.note]=t,message.velocity
            elif message.type=="note_off":
                assert message.channel==staff-1
                onset,vel=active.pop(message.note)
                actual.append((onset,t,message.note,vel))
        assert t==2*PPQ*len(order) and not active
        if staff:
            assert sorted(actual)==sorted(music[staff])
    assert markers==[(2*PPQ*i,n) for i,n in enumerate(order)]
    print("  MIDI readback passed")


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check",action="store_true",help="also re-read both MIDI files with mido")
    args=parser.parse_args()
    make_score()
    xml=BASE.with_suffix(".musicxml")
    measures={int(m.get("number")):m for m in ET.parse(xml).findall("./part/measure")}
    assert list(measures)==list(range(1,136))
    print(f"{xml.name}   {len(measures)} measures   2 staves")
    for suffix,order in [("-once", list(measures)),("-repeats", playback_order(measures))]:
        path=OUT/(BASE.name+suffix+".mid")
        events=make_midi(measures,order,path)
        if args.check:
            check_midi(path,order,events)


if __name__=="__main__":
    main()

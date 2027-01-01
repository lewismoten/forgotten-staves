#!/usr/bin/env python3
"""Build out/gramercy-park-polka-fixed.musicxml from a scan-verified note list.

Every measure below was read directly from scans/001.jpg and scans/002.jpg
(see out/README.md). Measure numbers are the real printed bar numbers
(49 bars), not the shipped file's 48-bar numbering.

Note tokens:
  "E5"    step+octave, accidental taken from the key signature (and any
          accidental shown earlier in the same measure on that step+octave)
  "F#4!"  explicit accidental (# b n), shown with an accidental sign
  "Bn4"   explicit alteration, no sign shown (carried from earlier in the bar)
  [..]    chord
  "R"     rest
Durations are in 16ths (1=16th, 2=8th, 3=dotted 8th, 4=quarter, 8=half).
("g", "G5") is a slashed grace note (acciaccatura).

Usage: python3 out/build_fixed.py  (writes next to this script)
"""
import os
from xml.sax.saxutils import escape

DIV = 4  # divisions per quarter -> 16th = 1
KEY_ALTERS = {
    -2: {"B": -1, "E": -1},
    -3: {"B": -1, "E": -1, "A": -1},
    -4: {"B": -1, "E": -1, "A": -1, "D": -1},
}
TYPES = {1: ("16th", 0), 2: ("eighth", 0), 3: ("eighth", 1), 4: ("quarter", 0),
         6: ("quarter", 1), 8: ("half", 0)}

# ---------------------------------------------------------------- content
T, B = {}, {}

# Page 1, Eb major --------------------------------------------------------
T[1] = [("F#4!", 1), ("G4", 1), ("B4", 1), ("E5", 1), (["B4", "G5"], 2), (["Bn4!", "G5"], 2)]
B[1] = [(["E2", "E3"], 2), (["G3", "B3", "E4"], 2), (["G3", "B3", "E4"], 2), ("R", 2)]
T[2] = [(["C5", "G5"], 2), ("F5", 2), (["A4", "C5"], 4)]
B[2] = [(["A2", "A3"], 2), (["A3", "C4", "F4"], 2), (["A3", "C4", "F4"], 2), ("R", 2)]
T[3] = [("A4", 1), ("B4", 1), ("D5", 1), ("F5", 1), (["A5", "C6"], 2), (["A5", "C6"], 2)]
B[3] = [("B2", 2), (["F3", "A3", "D4"], 2), (["F3", "A3", "D4"], 2), ("R", 2)]
T[4] = [(["A5", "C6"], 2), (["G5", "B5"], 2), ("G6", 1), ("E6", 1), ("B5", 1), ("G5", 1)]
B[4] = [(["E2", "E3"], 2), (["G3", "B3", "E4"], 2), (["G3", "B3", "E4"], 2), ("R", 2)]
T[5] = list(T[1])
B[5] = [(["E2", "E3"], 2), (["G3", "B3", "E4"], 2), (["G3", "B3", "E4"], 2), ("R", 2)]
T[6] = list(T[2])
B[6] = [("A2", 2), (["A3", "C4", "F4"], 2), (["A3", "C4", "F4"], 2), ("R", 2)]
T[7] = [(["A4", "E5"], 1), ("D5", 1), ("C#5!", 1), ("D5", 1), (["D5", "C6"], 3), ("B5", 1)]
B[7] = [("B2", 2), (["F3", "A3", "B3"], 2), (["F3", "A3", "B3"], 2), ("R", 2)]
T[8] = [(["G4", "E5"], 2), (["B4", "G5"], 2), (["G4", "E5"], 4)]
B[8] = [(["E2", "E3"], 2), (["E2", "E3"], 2), (["E2", "E3"], 4)]
# Bb major (printed key change with A-natural cancel at bar 9) -------------
T[9] = [(["A4", "F5"], 1), ("G5", 1), (["A4", "F5"], 2), (["E5", "C6"], 1), ("D6", 1), (["E5", "C6"], 2)]
B[9] = [("C3", 2), (["F3", "A3", "E4"], 2), ("F2", 2), (["F3", "A3", "E4"], 2)]
T[10] = [(["D5", "B5"], 1), ("C6", 1), (["D5", "B5"], 2), (["B4", "G5"], 2), ("F5", 2)]
B[10] = [("B2", 2), (["F3", "B3", "D4"], 2), ("F2", 2), (["F3", "B3", "D4"], 2)]
T[11] = [(["A4", "F5"], 1), ("G5", 1), (["A4", "F5"], 2), (["A4", "G5"], 2), ("F5", 2)]
B[11] = [("C3", 2), (["F3", "A3", "E4"], 2), ("F2", 2), (["F3", "A3", "E4"], 2)]
T[12] = [(["F4", "D5"], 1), ("E5", 1), (["F4", "D5"], 2), (["B4", "G5"], 2), ("F5", 2)]
B[12] = [("B2", 2), (["F3", "B3", "D4"], 2), ("F2", 2), (["F3", "B3", "D4"], 2)]
T[13] = list(T[9])
B[13] = list(B[9])
T[14] = list(T[10])
B[14] = list(B[10])
T[15] = [(["G4", "E5"], 1), ("F5", 1), (["G4", "E5"], 2), (["F4", "D5"], 3), (["E4", "C5"], 1)]
B[15] = [("E2", 2), (["G3", "C4", "E4"], 2), ("F2", 2), (["F3", "An3!"], 2)]
T[16] = [(["D4", "B4"], 2), (["F4", "D5"], 2), (["D4", "B4"], 4)]
B[16] = [(["B2", "F3", "B3"], 2), (["B2", "F3", "B3"], 2), (["B2", "F3", "B3"], 4)]
# Back to Eb (bar 17 = the measure the shipped file dropped) ---------------
T[17] = list(T[1])
B[17] = [(["E2", "E3"], 2), (["G3", "B3", "E4"], 2), (["G3", "B3", "E4"], 2), ("R", 2)]
T[18] = list(T[2])
B[18] = list(B[6])
T[19] = list(T[3])
B[19] = list(B[3])
T[20] = list(T[4])
B[20] = [("E2", 2), (["G3", "B3", "E4"], 2), (["G3", "B3", "E4"], 2), ("R", 2)]
T[21] = list(T[1])
B[21] = [("E2", 2), (["G3", "B3", "E4"], 2), (["G3", "B3", "E4"], 2), ("R", 2)]
T[22] = list(T[2])
B[22] = list(B[6])
T[23] = list(T[7])
B[23] = list(B[7])
T[24] = list(T[8])
B[24] = list(B[8])
# Page 2, Ab major (4 flats) ----------------------------------------------
T[25] = [("G4", 1), ("A4", 1), ("C5", 1), ("E5", 1), ("C6", 2), ("A5", 2)]
B[25] = [("A2", 2), (["E3", "A3", "C4"], 2), ("A2", 2), (["E3", "A3", "C4"], 2)]
T[26] = [(["B4", "D5", "G5"], 2), ("F5", 2), ("g", "G5"), ("F5", 1), ("En5!", 1), ("F5", 2)]
B[26] = [("D2", 2), (["F3", "B3", "D4"], 2), (["F3", "B3", "D4"], 2), ("R", 2)]
T[27] = [(["G4", "B4", "F5"], 2), ("E5", 2), ("g", "F5"), ("E5", 1), ("Dn5!", 1), ("E5", 2)]
B[27] = [("E2", 2), (["E3", "G3", "D4"], 2), (["E3", "G3", "D4"], 2), ("R", 2)]
T[28] = [(["A4", "C5", "F5"], 2), ("E5", 2), ("g", "F5"), ("E5", 1), ("Dn5!", 1), ("E5", 2)]
B[28] = [("A2", 2), (["E3", "A3", "C4"], 2), (["E3", "A3", "C4"], 2), ("R", 2)]
T[29] = list(T[25])
B[29] = list(B[25])
T[30] = list(T[26])
B[30] = list(B[26])
T[31] = [("G5", 3), ("F5", 1), ("Eb5!", 1), ("D5", 1), ("C5", 1), ("B4", 1)]
B[31] = [("E2", 2), (["E3", "G3", "D4"], 2), (["E3", "G3", "D4"], 2), ("R", 2)]
T[32] = [("A4", 2), ("C5", 2), ("A4", 4)]
B[32] = [("A2", 2), (["E3", "A3", "C4"], 2), (["E3", "A3", "C4"], 2), ("R", 2)]
T[33] = [(["C5", "C6"], 4), (["B4", "B5"], 4)]
B[33] = [(["En2!", "En3!"], 2), (["C3", "G3", "B3"], 2), (["C2", "C3"], 2), (["C3", "G3", "B3"], 2)]
T[34] = [(["A4", "A5"], 1), (["G4", "G5"], 1), (["F4", "F5"], 1), (["En4!", "En5!"], 1),
         (["F4", "F5"], 1), (["En4", "En5"], 1), (["F4", "F5"], 2)]
B[34] = [(["F2", "F3"], 2), (["C3", "F3", "A3"], 2), (["C3", "F3", "A3"], 2), ("R", 2)]
T[35] = [("F5", 1), ("Bn4!", 1), ("C5", 1), ("F5", 1), ("F5", 1), ("A5", 1), ("G5", 1), ("F5", 1)]
B[35] = [(["D2", "D3"], 2), (["D3", "F3", "Bn3!"], 2), (["D3", "F3", "Bn3"], 2), ("R", 2)]
T[36] = [("En5!", 1), ("G5", 1), ("C6", 1), ("Bn5!", 1), ("C6", 1), ("C5", 1), ("En5", 1), ("G5", 1)]
B[36] = [(["C2", "C3"], 2), (["C3", "En3!", "G3"], 2), (["C3", "En3", "G3"], 2), ("R", 2)]
T[37] = list(T[33])
B[37] = list(B[33])
T[38] = list(T[34])
B[38] = list(B[34])
T[39] = [(["Bn4!", "Bn5!"], 2), (["F5", "F6"], 1), (["F5", "F6"], 1), (["F5", "F6"], 2), (["Bn4", "Bn5"], 2)]
B[39] = [(["D2", "D3"], 2), (["D3", "F3", "A3", "Bn3!"], 1), (["D3", "F3", "A3", "Bn3"], 1),
         (["D3", "F3", "A3", "Bn3"], 2), (["D3", "F3", "A3", "Bn3"], 2)]
T[40] = [(["C5", "C6"], 4), ("Bn4!", 1), ("C5", 1), ("En5!", 1), ("G5", 1)]
B[40] = [(["C3", "En3!", "G3", "C4"], 4), ("R", 2), ("R", 2)]
T[41] = [(["C5", "C6"], 2), (["C5", "C6"], 1), (["C5", "C6"], 1), (["C5", "C6"], 2), (["C5", "C6"], 2)]
B[41] = [(["C3", "En3!", "G3", "C4"], 4), ("R", 2), ("R", 2)]
T[42] = list(T[25]); B[42] = list(B[25])
T[43] = list(T[26]); B[43] = list(B[26])
T[44] = list(T[27]); B[44] = list(B[27])
T[45] = list(T[28]); B[45] = list(B[28])
T[46] = list(T[25]); B[46] = list(B[25])
T[47] = list(T[26]); B[47] = list(B[26])
T[48] = [("G5", 3), ("F5", 1), ("E5", 1), ("D5", 1), ("C5", 1), ("B4", 1)]
B[48] = [("E2", 2), (["E3", "G3", "D4"], 2), ("E2", 2), (["E3", "G3", "D4"], 2)]
T[49] = [("A4", 2), (["E4", "C5"], 2), (["C4", "A4"], 4)]
B[49] = [(["A2", "E3", "A3"], 2), (["A2", "E3", "A3"], 2), (["A2", "E3", "A3"], 4)]

NMEAS = 49
KEY_AT = {1: -3, 9: -2, 17: -3, 25: -4}
SYSTEM_STARTS = {1, 6, 12, 18, 25, 30, 35, 40, 45}
PAGE_STARTS = {25}
DYN = {25: ("mf", 80), 33: ("ff", 110), 42: ("mf", 80)}  # treble part, start of bar
BARS = {  # measure -> dict(left=..., right=...)
    8: {"right": "backward"}, 9: {"left": "forward"},
    16: {"right": "backward"}, 17: {},
    24: {"right": "final"}, 25: {"left": "forward"},
    32: {"right": "backward"}, 33: {"left": "forward"},
    40: {"ending": "1", "right": "backward"}, 41: {"ending": "2"},
    49: {"right": "final"},
}

# ---------------------------------------------------------------- emit

def parse(tok, key, measure_alts):
    show = tok.endswith("!")
    tok = tok.rstrip("!")
    step, rest = tok[0], tok[1:]
    acc = None
    if rest[0] in "#bn":
        acc, rest = rest[0], rest[1:]
    octave = int(rest)
    if acc is not None:
        alter = {"#": 1, "b": -1, "n": 0}[acc]
        measure_alts[(step, octave)] = alter
    else:
        alter = measure_alts.get((step, octave), KEY_ALTERS[key].get(step, 0))
    accname = None
    if show:
        accname = {1: "sharp", -1: "flat", 0: "natural"}[alter]
    return step, alter, octave, accname


def beams_for(events):
    """Beat-wise beaming (beat = quarter = 4 sixteenths) for non-grace notes."""
    out = [None] * len(events)
    pos = 0
    groups = {}
    for i, ev in enumerate(events):
        if ev[0] == "g":
            continue
        d = ev[1]
        beat = pos // 4
        if d < 4 and ev[0] != "R":
            groups.setdefault(beat, []).append(i)
        pos += d
    for idxs in groups.values():
        if len(idxs) < 2:
            continue
        for j, i in enumerate(idxs):
            b1 = "begin" if j == 0 else ("end" if j == len(idxs) - 1 else "continue")
            bl = [(1, b1)]
            if events[i][1] == 1:
                prev16 = j > 0 and events[idxs[j - 1]][1] == 1
                next16 = j < len(idxs) - 1 and events[idxs[j + 1]][1] == 1
                if prev16 and next16:
                    bl.append((2, "continue"))
                elif next16:
                    bl.append((2, "begin"))
                elif prev16:
                    bl.append((2, "end"))
                else:
                    bl.append((2, "forward hook" if j == 0 else "backward hook"))
            out[i] = bl
    return out


def note_xml(pitch, dur, key, alts, chord=False, grace=False, beams=None, staff_clef="G"):
    x = ["      <note>"]
    if grace:
        x.append('        <grace slash="yes"/>')
    if chord:
        x.append("        <chord/>")
    if pitch == "R":
        x.append("        <rest/>")
    else:
        step, alter, octave, accname = parse(pitch, key, alts)
        x.append("        <pitch>")
        x.append(f"          <step>{step}</step>")
        if alter:
            x.append(f"          <alter>{alter}</alter>")
        x.append(f"          <octave>{octave}</octave>")
        x.append("        </pitch>")
    if not grace:
        x.append(f"        <duration>{dur}</duration>")
    x.append("        <voice>1</voice>")
    typ, dots = ("eighth", 0) if grace else TYPES[dur]
    x.append(f"        <type>{typ}</type>")
    for _ in range(dots):
        x.append("        <dot/>")
    if pitch != "R":
        if accname:
            x.append(f"        <accidental>{accname}</accidental>")
        if grace:
            x.append("        <stem>up</stem>")
    if beams and not chord:
        for n, v in beams:
            x.append(f'        <beam number="{n}">{v}</beam>')
    elif beams and chord:
        for n, v in beams:
            x.append(f'        <beam number="{n}">{v}</beam>')
    x.append("      </note>")
    return x


def barline(loc, kind, ending=None, ending_type=None):
    x = [f'      <barline location="{loc}">']
    if kind == "forward":
        x.append("        <bar-style>heavy-light</bar-style>")
    elif kind in ("backward", "final"):
        x.append("        <bar-style>light-heavy</bar-style>")
    elif kind == "regular":
        x.append("        <bar-style>regular</bar-style>")
    if ending:
        x.append(f'        <ending number="{ending}" type="{ending_type}">{ending}.</ending>'
                 if ending_type == "start" else f'        <ending number="{ending}" type="{ending_type}"/>')
    if kind == "forward":
        x.append('        <repeat direction="forward"/>')
    if kind == "backward":
        x.append('        <repeat direction="backward"/>')
    x.append("      </barline>")
    return x


def words(text, placement="below", sound=None):
    x = [f'      <direction placement="{placement}">', "        <direction-type>",
         f"          <words>{escape(text)}</words>", "        </direction-type>"]
    if sound:
        x.append(f"        <sound {sound}/>")
    x.append("      </direction>")
    return x


def part_xml(pid, content, clef):
    x = [f'  <part id="{pid}">']
    key = None
    for m in range(1, NMEAS + 1):
        x.append(f'    <measure number="{m}">')
        if m in SYSTEM_STARTS and m != 1:
            x.append('      <print new-page="yes"/>' if m in PAGE_STARTS else '      <print new-system="yes"/>')
        bl = BARS.get(m, {})
        if bl.get("left") == "forward":
            x += barline("left", "forward")
        if bl.get("ending"):
            x += barline("left", "regular", bl["ending"], "start")
        attrs = []
        if m == 1:
            attrs.append(f"        <divisions>{DIV}</divisions>")
        if m in KEY_AT:
            key = KEY_AT[m]
            attrs.append(f"        <key><fifths>{key}</fifths></key>")
        if m == 1:
            attrs.append("        <time><beats>2</beats><beat-type>4</beat-type></time>")
        if m == 1 or m in SYSTEM_STARTS:
            if clef == "G":
                attrs.append("        <clef><sign>G</sign><line>2</line></clef>")
            else:
                attrs.append("        <clef><sign>F</sign><line>4</line></clef>")
        if attrs:
            x.append("      <attributes>")
            x += attrs
            x.append("      </attributes>")
        if m == 1 and clef == "G":
            # Tempo is NOT printed on the scan; 112 bpm matches the shipped MIDI.
            x.append('      <sound tempo="112"/>')
        if m in DYN and clef == "G":
            d, v = DYN[m]
            x += ['      <direction placement="below">', "        <direction-type>",
                  f"          <dynamics><{d}/></dynamics>", "        </direction-type>",
                  f'        <sound dynamics="{v}"/>', "      </direction>"]
        alts = {}
        evs = content[m]
        bms = beams_for(evs)
        total = 0
        for ev, bm in zip(evs, bms):
            if ev[0] == "g":
                x += note_xml(ev[1], 0, key, alts, grace=True)
                continue
            p, d = ev
            total += d
            ps = p if isinstance(p, list) else [p]
            for k, pp in enumerate(ps):
                x += note_xml(pp, d, key, alts, chord=k > 0, beams=bm)
        assert total == 8, (pid, m, total)
        if m == 24 and clef == "G":
            x += words("Fine", sound='fine="yes"')
        if m == 49 and clef == "G":
            x += words("D.C. al fine", sound='dacapo="yes"')
        if bl.get("ending"):
            if bl.get("right") == "backward":
                x += barline("right", "backward", bl["ending"], "stop")
            else:
                x += barline("right", "regular", bl["ending"], "stop")
        elif bl.get("right"):
            x += barline("right", bl["right"])
        x.append("    </measure>")
    x.append("  </part>")
    return x


def main():
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 4.0 Partwise//EN" '
           '"http://www.musicxml.org/dtds/partwise.dtd">',
           '<score-partwise version="4.0">',
           "  <work><work-title>Gramercy Park Polka</work-title></work>",
           "  <identification>",
           '    <creator type="composer">Giovanni A. Sconcia</creator>',
           "    <rights>Public domain (1852). Transcription hand-corrected from scans/001.jpg, scans/002.jpg.</rights>",
           "  </identification>",
           "  <part-list>",
           '    <score-part id="Pb85a5af82b004968fbeb24a7b2a641db"><part-name>Piano (treble)</part-name></score-part>',
           '    <score-part id="P00630ba1183d982b0938347dadad4cad"><part-name>Piano (bass)</part-name></score-part>',
           "  </part-list>"]
    out += part_xml("Pb85a5af82b004968fbeb24a7b2a641db", T, "G")
    out += part_xml("P00630ba1183d982b0938347dadad4cad", B, "F")
    out.append("</score-partwise>")
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "gramercy-park-polka-fixed.musicxml")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    print("wrote", path)


if __name__ == "__main__":
    main()

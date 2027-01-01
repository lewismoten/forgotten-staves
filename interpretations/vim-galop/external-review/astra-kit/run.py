#!/usr/bin/env python3
"""Build the supplied four pages of Vim Galop. No image recognition or network I/O."""
from collections import defaultdict, namedtuple
from hashlib import sha256
from pathlib import Path
import json
import re
import struct
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent
XML = "vim-galop-combined.musicxml"
WRITTEN = "transcription.mid"
EXPANDED = "transcription-expanded.mid"
TITLE = "Vim Galop, Op. 75"
COMPOSER = "W. F. Sudds"
SOURCES = [
    "61d67faee113e37e7ac71b4a13142d0b89f118fea832900324993fb2e8039ae9",
    "26a48e16d5d65e28556a1d0d853022f7f2ed39cac5ad7c831c387d2103a7f211",
    "3328fd8229e12bf782f3df59bcccddb176103fb1543b176510053a1813c55649",
    "25fcfe3047494fef14b7e4e575e3f2526ca0eef70c8dc30047bcef389fffa6ae",
]
SYSTEMS = [[0,9,18,26,34], [42,49,56,62,69], [75,82,89,95,103], [111,118,125,131,137]]
KEYS = {0:0, 26:1, 75:0, 91:-1}
MODES = {0:"C", 1:"G", -1:"F"}
SHORT = {0:2, 8:6, 9:2, 127:2}
DOUBLE = {8,25,41,74,90,94,110}
OTTAVA = [((4,6),(8,6)), ((124,6),(126,8))]
PEDAL = [(44,45),(48,49)] + [(m,m) for m in (95,103,118,119,120,121,122,123,126,136)]
# All offsets below count sixteenths from the left barline.
DYNAMICS = {(0,0):"mf",(4,6):"pp",(9,0):"mp",(26,0):"mf",(42,0):"ff",
            (57,4):"mf",(74,6):"mf",(91,0):"f",(95,0):"p",(111,0):"mf",
            (127,0):"f",(136,0):"p"}
CRESC = {(22,0),(38,0),(67,4),(87,0),(106,6)}
SLURS = [((m,7),(m+1,0)) for m in (26,27,30,31,34,35,36,38,58,59,62,63,66,67,68)]
SLURS += [((66,0),(66,4))] + [((m,0),(m,1)) for m in (129,130,131,133,134)]
TIES = [((38,1,7),(39,1,0),"A4")]
for m in (100,141):
    TIES.extend([((m,4,4),(m+1,4,0),"C3"),((m+1,4,0),(m+2,4,0),"C3")])
TIES.append(((108,4,4),(109,4,0),"G3"))
ACCENTS = {(39,0),(44,0),(51,0),(56,0)}
ACCENTS.update((m,t) for m in (42,43,46,47,50,52) for t in (0,4))
ACCENTS.update((m,t) for m in (53,54,55) for t in (0,6))
STACCATO = {(51,t) for t in (2,3,4,6)} | {(53,t) for t in (2,3,4)}
TYPES = {0:"eighth",1:"16th",2:"eighth",3:"eighth",4:"quarter",6:"quarter",8:"half"}
PPQ = 480
UNIT = PPQ // 4
TEMPO = 160
Event = namedtuple("Event","m v t dur pitches")
STAFF = {1:1,2:1,3:2,4:2}
Pitch = namedtuple("Pitch","name step alter octave midi explicit")

def key(m):
    return KEYS[max(n for n in KEYS if n <= m)]

def pitch(name,m,v,t):
    s,acc,num = re.fullmatch(r'([A-G])([#bn]?)([1-7])',name).groups()
    default = {("F",1):1,("B",-1):-1}.get((s,key(m)),0)
    alt = {"#":1,"b":-1,"n":0,"":default}[acc]
    high = v in (1,2) and any(a <= (m,t) < b for a,b in OTTAVA)
    octave = int(num) + high
    note = 12*(octave+1) + dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)[s] + alt
    return Pitch(name,s,alt,octave,note,bool(acc))

def read_score():
    data = {}
    for line in (ROOT/"score.txt").read_text().splitlines():
        if not line or line.startswith(";"):
            continue
        num,*cols = line.split("|")
        m = int(num)
        assert m == len(data) and 2 <= len(cols) <= 4, line
        data[m] = {}
        for v,col in zip((1,3,2,4),cols):
            if not col.strip():
                continue
            events = data[m][v] = []
            t = 0
            for item in col.split():
                chord,_,dur = item.lstrip("^").partition("/")
                d = 0 if item.startswith("^") else int(dur or 2)
                notes = re.findall(r'[A-G][#bn]?[1-7]',chord)
                assert (chord == "r" and d) or "".join(notes) == chord, item
                ps = [pitch(n,m,v,t) for n in notes]
                assert d in TYPES and all(p.midi < q.midi for p,q in zip(ps,ps[1:])), item
                events.append(Event(m,v,t,d,ps))
                t += d
            assert t == SHORT.get(m,8), (m,v,t)
        assert {1,3} <= data[m].keys()
    assert len(data) == 144
    return data

def tie_types(e,p):
    here = (e.m,e.v,e.t)
    return [kind for kind,i in (("stop",1),("start",0)) for pair in TIES
            if pair[i] == here and pair[2] == p.name]

def marks(e):
    m,v,t,d,_ = e
    if v == 1:
        if (m,t) in ACCENTS:
            return "accent"
        if (m,t) in STACCATO:
            return "staccato"
    if v == 3 and (m,t) in {(107,4),(108,0)}:
        return "accent"

def rolled(e):
    return ((e.v == 1 and (111 <= e.m <= 116 or (e.m,e.t)==(117,0)))
            or (e.v==3 and e.m in (5,6,7)))

def add(parent,tag,value=None,**attrs):
    child = ET.SubElement(parent,tag,attrs)
    if value is not None:
        child.text = str(value)
    return child

def direction(parent,kind,staff=1,above=False,txt=None,**attrs):
    d = add(parent,"direction",placement="above" if above else "below")
    dt = add(d,"direction-type")
    if kind == "dynamics":
        add(add(dt,kind),txt)
    else:
        add(dt,kind,txt,**attrs)
    add(d,"staff",staff)
    return d

def directions(bar,m,t):
    if m in (0,9) and t == 0:
        d = direction(bar,"words",above=True,txt="Vivace." if m==0 else "GALOP.   Vivace.",
                      **{"font-weight":"bold"})
        add(d,"sound",tempo=str(TEMPO))
    if (m,t) in DYNAMICS:
        direction(bar,"dynamics",above=m in (95,136),txt=DYNAMICS[m,t])
    if (m,t) in CRESC:
        direction(bar,"words",txt="cresc.",**{"font-style":"italic"})
    for a,b in OTTAVA:
        if (m,t) in (a,b):
            direction(bar,"octave-shift",above=True,type="down" if (m,t)==a else "stop",size="8")

def clef(att,staff,sign):
    c = add(att,"clef",number=str(staff))
    add(c,"sign",sign)
    add(c,"line",2 if sign == "G" else 4)

def beams(events):
    # Retain the long single beams in the galop, and the separate B groups on p. 4.
    out = defaultdict(list)
    run = []
    def close():
        if len(run)>1:
            for j,i in enumerate(run):
                out[i].append("begin" if j==0 else "end" if j==len(run)-1 else "continue")
                if events[i].dur==1:
                    prev16 = j>0 and events[run[j-1]].dur==1
                    next16 = j<len(run)-1 and events[run[j+1]].dur==1
                    out[i].append(("continue" if prev16 else "begin") if next16 else
                                  ("end" if prev16 else "backward hook" if j else "forward hook"))
        run.clear()
    for i,e in enumerate(events):
        if e.v==1 and e.t==4 and e.m in (51,53,54,55,56):
            close()
        if (not e.pitches and e.v==1 and run and i+1<len(events)
                and ((e.t==6 and e.dur==1) or (136<=e.m<=140 and e.t==4))):
            # The outer beam crosses a printed rest.
            continue
        if e.pitches and 0 < e.dur <= 3:
            run.append(i)
        else:
            close()
    close()
    return out

def note_xml(bar,e,p,j,beam,extra,accidentals,graced):
    m,v,t,d,ps = e
    staff = STAFF[v]
    n = add(bar,"note")
    if not d:
        add(n,"grace",slash="yes" if m in (103,136) else "no")
    if j:
        add(n,"chord")
    if p:
        q = add(n,"pitch")
        add(q,"step",p.step)
        if p.alter:
            add(q,"alter",p.alter)
        add(q,"octave",p.octave)
    else:
        add(n,"rest",**({"measure":"yes"} if d==8 else {}))
    if d:
        add(n,"duration",d)
    ties = tie_types(e,p) if p else []
    for kind in ties:
        add(n,"tie",type=kind)
    add(n,"voice",v)
    if not (d==8 and not p):
        add(n,"type",TYPES[d])
    if d in (3,6):
        add(n,"dot")
    if p:
        pos = (staff,p.step,p.octave)
        if (p.explicit and pos not in accidentals) or (pos in accidentals and accidentals[pos]!=p.alter):
            add(n,"accidental",{-1:"flat",0:"natural",1:"sharp"}[p.alter])
        accidentals[pos] = p.alter
        if extra:
            add(n,"stem","up" if (v in (2,3)) else "down")
    add(n,"staff",staff)
    if not j:
        for k,b in enumerate(beam,1):
            add(n,"beam",b,number=str(k))
    slurs = []
    if not j and p:
        if not d or graced:
            slurs.append("stop" if d else "start")
        if v==1 and d:
            for a,b in SLURS:
                if (m,t)==b:
                    slurs.append("stop")
                if (m,t)==a:
                    slurs.append("start")
    art = marks(e) if not j else None
    if ties or slurs or art or rolled(e):
        nt = add(n,"notations")
        for k in ties:
            add(nt,"tied",type=k)
        for k in slurs:
            add(nt,"slur",number="1",type=k)
        if art:
            add(add(nt,"articulations"),art)
        if rolled(e):
            add(nt,"arpeggiate")

def build_xml(data):
    root = ET.Element("score-partwise",version="4.0")
    add(add(root,"work"),"work-title",TITLE)
    add(root,"movement-title",TITLE)
    ident = add(root,"identification")
    add(ident,"creator",COMPOSER,type="composer")
    add(ident,"rights","White, Smith & Co., 1881. Public-domain edition.")
    add(add(ident,"encoding"),"software","Vim Galop manual transcription")
    sp = add(add(root,"part-list"),"score-part",id="P1")
    add(sp,"part-name","Piano")
    add(add(sp,"score-instrument",id="P1-I1"),"instrument-name","Piano")
    inst = add(sp,"midi-instrument",id="P1-I1")
    add(inst,"midi-channel",1)
    add(inst,"midi-program",1)
    part = add(root,"part",id="P1")
    for m,voices in data.items():
        bar = add(part,"measure",number=str(m),**({"implicit":"yes"} if m in SHORT else {}))
        if m and any(m in page for page in SYSTEMS):
            add(bar,"print",**{"new-page" if any(m==p[0] for p in SYSTEMS) else "new-system":"yes"})
        if m in (42,127,73,74):
            left = add(bar,"barline",location="left")
            if m in (42,127):
                add(left,"bar-style","heavy-light")
                add(left,"repeat",direction="forward")
            else:
                add(left,"ending",number=str(m-72),type="start")
        if m in KEYS or m in (5,9):
            att = add(bar,"attributes")
            if m==0:
                add(att,"divisions",4)
            if m in KEYS:
                k = add(att,"key")
                if m==75:
                    add(k,"cancel",1)
                add(k,"fifths",key(m))
                add(k,"mode","major")
            if m in (0,9):
                time = add(att,"time")
                add(time,"beats",2)
                add(time,"beat-type",4)
            if not m:
                add(att,"staves",2)
                clef(att,1,"G")
            if m in (0,5,9):
                clef(att,2,"G" if m==5 else "F")
        seen = {}
        for vi,v in enumerate(sorted(voices)):
            if vi:
                add(add(bar,"backup"),"duration",SHORT.get(m,8))
            evs = voices[v]
            bm = beams(evs)
            for i,e in enumerate(evs):
                if v==1 and (not i or e.t!=evs[i-1].t):
                    directions(bar,m,e.t)
                if v==3:
                    if e.t==0 and not i:
                        if m in (95,136):
                            direction(bar,"dynamics",2,txt="mf")
                        if any(m==a for a,b in PEDAL):
                            direction(bar,"pedal",2,True,type="start",line="no",sign="yes")
                    if (m,e.t) in ((123,2),(126,4)):
                        clef(add(bar,"attributes"),2,"G" if m==123 else "F")
                for j,p in enumerate(e.pitches or [None]):
                    note_xml(bar,e,p,j,bm[i],(2 if v<3 else 4) in voices,seen,i>0 and not evs[i-1].dur)
            if v==1:
                directions(bar,m,SHORT.get(m,8))
            if v==3 and any(m==b for a,b in PEDAL):
                direction(bar,"pedal",2,True,type="stop",line="no",sign="yes")
        if m in DOUBLE or m==73 or m==143:
            right = add(bar,"barline",location="right")
            add(right,"bar-style","light-heavy" if m==73 else "regular" if m==143 else "light-light")
            if m in (73,74):
                add(right,"ending",number=str(m-72),type="stop" if m==73 else "discontinue")
            if m==73:
                add(right,"repeat",direction="backward",times="2")
    ET.indent(root)
    head = ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 4.0 Partwise//EN" '
            '"http://www.musicxml.org/dtds/partwise.dtd">\n')
    (ROOT/XML).write_bytes(head.encode()+ET.tostring(root,encoding="utf-8")+b"\n")

# MIDI type 1. Convert absolute event times to deltas only after merging unisons.
def vlq(n):
    assert n >= 0
    buf = [n & 127]
    while n >= 128:
        n >>= 7
        buf.insert(0,128 | (n & 127))
    return bytes(buf)

def meta(kind,data):
    return bytes([255,kind])+vlq(len(data))+data

def track(events,end):
    buf = bytearray()
    last = 0
    for t,priority,msg in sorted(events+[(end,100,meta(47,b""))]):
        assert t <= end
        buf.extend(vlq(t-last)+msg)
        last = t
    return b"MTrk"+struct.pack(">I",len(buf))+buf

def build_midi(data,order,filename):
    conductor = [(0,0,meta(3,TITLE.encode())),(0,1,meta(81,round(60_000_000/TEMPO).to_bytes(3,"big"))),
                 (0,2,meta(88,bytes([2,2,24,8])))]
    hands = [[(0,0,meta(3,part)),(0,1,bytes([192+ch,0]))]
             for ch,part in enumerate((b"Piano upper",b"Piano lower"))]
    opened = {}
    sounds = {}
    now = 0
    for m in order:
        conductor.append((now,4,meta(6,f"m.{m}".encode())))
        if m in KEYS:
            conductor.append((now,3,meta(89,bytes([key(m)&255,0]))))
        end = now + UNIT*SHORT.get(m,8)
        for ch,events in enumerate(hands):
            if any(m==a for a,b in PEDAL):
                events.append((now,3,bytes([176+ch,64,127])))
            if any(m==b for a,b in PEDAL):
                events.append((end-1,3,bytes([176+ch,64,0])))
        for v,voice in data[m].items():
            ch = STAFF[v]-1
            for i,e in enumerate(voice):
                start = now + UNIT*e.t
                finish = start + (UNIT*e.dur if e.dur else 54)
                if i and not voice[i-1].dur:
                    start += 54
                dyn = DYNAMICS[max(k for k in DYNAMICS if k <= (m,e.t))]
                vel = dict(pp=42,p=53,mp=63,mf=76,f=89,ff=102)[dyn] - ch*7
                if ch and (95<=m<=110 or m>=136):
                    vel = 72
                if not e.dur:
                    vel -= 9
                if marks(e)=="accent":
                    vel += 12
                if marks(e)=="staccato":
                    finish = start+(finish-start)//2
                for j,p in enumerate(e.pitches):
                    onset = start + (j*21 if rolled(e) else 0)
                    ties = tie_types(e,p)
                    key_id = v,p.midi
                    if "stop" in ties:
                        onset,vel0,until = opened.pop(key_id)
                        assert until == start
                    else:
                        vel0 = vel
                    if "start" in ties:
                        opened[key_id] = onset,vel0,finish
                        continue
                    # One piano key can have two written durations at the same onset.
                    k = ch,p.midi,onset
                    sounds[k] = max(sounds.get(k,(0,0)),(finish,vel0))
        now = end
    assert not opened
    last_end = {}
    for (ch,num,start),(finish,vel) in sorted(sounds.items()):
        assert last_end.get((ch,num),0) <= start < finish, (num,start)
        last_end[ch,num] = finish
        hands[ch].extend([(start,6,bytes([144+ch,num,vel])),(finish,2,bytes([128+ch,num,0]))])
    header = b"MThd" + struct.pack(">IHHH",6,1,3,PPQ)
    (ROOT/filename).write_bytes(header+b"".join(track(ev,now) for ev in [conductor]+hands))
    return {"measure_visits":len(order),"quarter_notes":now/PPQ,"attacks":len(sounds),
            "ticks":now,"duration_seconds":round(now*60/(PPQ*TEMPO),6)}

def check_xml(data):
    part = ET.parse(ROOT/XML).find("part")
    assert len(part)==144
    for m,bar in enumerate(part):
        assert int(bar.attrib["number"])==m
        t = 0
        found = defaultdict(list)
        for el in bar:
            if el.tag=="backup":
                assert t==SHORT.get(m,8)
                t -= int(el.findtext("duration"))
                assert t==0
            if el.tag!="note":
                continue
            v = int(el.findtext("voice"))
            assert int(el.findtext("staff")) == STAFF[v]
            d = int(el.findtext("duration","0"))
            if el.find("chord") is None:
                found[v].append((t,d,[]))
                t += d
            p = el.find("pitch")
            if p is not None:
                found[v][-1][2].append((p.findtext("step"),int(p.findtext("alter","0")),int(p.findtext("octave"))))
        assert t == SHORT.get(m,8)
        assert found == {v:[(e.t,e.dur,[(p.step,p.alter,p.octave) for p in e.pitches])
                            for e in voice] for v,voice in data[m].items()},m
    assert [(int(b.get("number")),r.get("direction")) for b in part for r in b.findall(".//repeat")] == [
        (42,"forward"),(73,"backward"),(127,"forward")]

def xml_attacks(order):
    """Read attack locations independently of the MIDI writer, in score ticks."""
    bars = ET.parse(ROOT/XML).findall("./part/measure")
    expected = set()
    base = 0
    for m in order:
        t = base
        after_grace = False
        for n in bars[m]:
            if n.tag == "backup":
                t -= int(n.findtext("duration"))*UNIT
                after_grace = False
            if n.tag != "note":
                continue
            if n.find("chord") is None:
                onset = t + (54 if after_grace else 0)
                after_grace = n.find("grace") is not None
                t += int(n.findtext("duration","0"))*UNIT
            elif n.find("notations/arpeggiate") is not None:
                onset += 21
            p = n.find("pitch")
            if p is not None and n.find("tie[@type='stop']") is None:
                midi = (int(p.findtext("octave"))+1)*12 + int(p.findtext("alter","0"))
                midi += (0,2,4,5,7,9,11)["CDEFGAB".index(p.findtext("step"))]
                expected.add((onset,int(n.findtext("staff"))-1,midi))
        base = t
    return expected

def verify_midi(file,order,info):
    import mido
    song = mido.MidiFile(ROOT/file)
    assert song.type==1 and song.ticks_per_beat==PPQ and len(song.tracks)==3
    assert abs(song.length-info["duration_seconds"]) < 1e-5
    markers = []
    attacks = set()
    for tr in song.tracks:
        t = 0
        keys = set()
        pedal = 0
        for msg in tr:
            t += msg.time
            if msg.type=="marker":
                markers.append((t,msg.text))
            if msg.type=="note_on":
                assert msg.note not in keys and msg.velocity
                keys.add(msg.note)
                attacks.add((t,msg.channel,msg.note))
            if msg.type=="note_off":
                keys.remove(msg.note)
            if msg.type=="control_change" and msg.control==64:
                pedal = msg.value
        assert t==info["ticks"] and not keys and not pedal
    expected = []
    t = 0
    for m in order:
        expected.append((t,f"m.{m}"))
        t += SHORT.get(m,8)*UNIT
    assert markers==expected and len(attacks)==info["attacks"]
    assert attacks == xml_attacks(order)

def digest(path):
    return sha256(path.read_bytes()).hexdigest()

def main():
    sources = []
    for i,h in enumerate(SOURCES,2):
        path = f"scans/{i:03}.jpg"
        local = ROOT.parent/path
        if local.exists() and digest(local)!=h:
            raise ValueError(f"Different source scan: {path}")
        sources.append({"file":path,"printed_page":i+1,"sha256":h,"system_starts":SYSTEMS[i-2]})
    data = read_score()
    build_xml(data)
    check_xml(data)
    order = {WRITTEN:list(range(144)),
             EXPANDED:[*range(74),*range(42,73),*range(74,144)]}
    stats = {file:build_midi(data,seq,file) for file,seq in order.items()}
    assert [stat["quarter_notes"] for stat in stats.values()]==[283,345]
    if "--verify" in sys.argv:
        for file,seq in order.items():
            verify_midi(file,seq,stats[file])
    provenance = {
        "title":TITLE,"composer":COMPOSER,"edition":"White, Smith & Co., Boston, 1881, plate 4378-5",
        "source_pages":sources,
        "method":"Independent manual visual reading of the four supplied scans by an AI assistant. "
                 "System and detail enlargements inspected. Both staves entered in score.txt. "
                 "No Audiveris notes or exports used. Deterministic MusicXML and MIDI generation.",
        "scope":"Printed pages 3–6 only. Last barline ordinary. No continuation supplied or reconstructed.",
        "measure_numbers":[0,143],"short_measures_in_sixteenths":SHORT,
        "meter":"2/4 throughout, restated at 9","fifths_by_measure":KEYS,
        "repeat":{"start":42,"first_ending":73,"second_ending":74,"unpaired_forward":127},
        "written_order":"0–143","expanded_order":"0–73, 42–72, 74–143",
        "tempo_quarter_bpm_editorial":TEMPO,"midi":stats,
        "manual_data_sha256":digest(ROOT/"score.txt"),"editorial_notes":"README.md",
        "outputs":{name:digest(ROOT/name) for name in [XML,WRITTEN,EXPANDED]}
    }
    (ROOT/"provenance.json").write_bytes((json.dumps(provenance,indent=2,ensure_ascii=False)+"\n").encode())
    files = ["run.py","requirements.txt","README.md","score.txt",XML,WRITTEN,EXPANDED,"provenance.json"]
    sums = "".join(f"{digest(ROOT/f)}  {f}\n" for f in sorted(files))
    (ROOT/"SHA256SUMS").write_bytes(sums.encode())
    print(json.dumps(stats,indent=2))

if __name__=="__main__":
    main()

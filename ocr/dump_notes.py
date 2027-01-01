import sys
from music21 import converter, note, chord, key, stream

def dump(path):
    s = converter.parse(path)
    parts = s.parts if s.parts else [s]
    out = []
    for pi, part in enumerate(parts):
        measures = part.getElementsByClass(stream.Measure)
        for m in measures:
            mnum = m.number
            events = []
            ks = m.getElementsByClass(key.KeySignature)
            ksinfo = f"KS={ks[0].sharps}" if ks else ""
            for el in m.notesAndRests:
                if isinstance(el, note.Rest):
                    events.append(f"R:{el.duration.quarterLength}")
                elif isinstance(el, chord.Chord):
                    pitches = "+".join(sorted([p.nameWithOctave for p in el.pitches]))
                    ties = el.tie.type if el.tie else ""
                    events.append(f"C:{pitches}:{el.duration.quarterLength}:{ties}")
                elif isinstance(el, note.Note):
                    tie = el.tie.type if el.tie else ""
                    events.append(f"N:{el.pitch.nameWithOctave}:{el.duration.quarterLength}:{tie}")
            slurs = m.getElementsByClass('Slur')
            out.append((pi, mnum, ksinfo, events))
    return out

if __name__ == "__main__":
    path = sys.argv[1]
    for pi, mnum, ksinfo, events in dump(path):
        print(f"part{pi} m{mnum} {ksinfo} :: " + " | ".join(events))

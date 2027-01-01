import sys
from music21 import converter, note, chord, key, stream

def dump(path):
    s = converter.parse(path)
    parts = s.parts if s.parts else [s]
    result = {}
    for pi, part in enumerate(parts):
        measures = part.getElementsByClass(stream.Measure)
        for m in measures:
            mnum = m.number
            events = []
            for el in m.notesAndRests:
                if isinstance(el, note.Rest):
                    events.append(("R", None, round(float(el.duration.quarterLength),3)))
                elif isinstance(el, chord.Chord):
                    pitches = tuple(sorted([p.nameWithOctave for p in el.pitches]))
                    events.append(("C", pitches, round(float(el.duration.quarterLength),3)))
                elif isinstance(el, note.Note):
                    events.append(("N", (el.pitch.nameWithOctave,), round(float(el.duration.quarterLength),3)))
            # drop zero-duration junk events
            events = [e for e in events if e[2] > 0.01]
            result[(pi, mnum)] = events
    return result

def pset(events):
    # flatten all pitch classes used in a measure regardless of order/grouping, weighted by duration bucket
    out = []
    for kind, pitches, dur in events:
        if pitches:
            for p in pitches:
                out.append(p)
    return out

if __name__ == "__main__":
    a_path, h_path = sys.argv[1], sys.argv[2]
    a = dump(a_path)
    h = dump(h_path)
    keys = sorted(set(a.keys()) | set(h.keys()))
    for k in keys:
        ae = a.get(k, [])
        he = h.get(k, [])
        ap = sorted(pset(ae))
        hp = sorted(pset(he))
        if ap != hp:
            print(f"DIFF part{k[0]} m{k[1]}:")
            print(f"  AUDIVERIS: {ae}")
            print(f"  HOMR:      {he}")

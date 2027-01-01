#!/usr/bin/env python3
"""Combine per-page Audiveris MusicXML exports for The Dragoons March
(Charles S. Hill, arr. Geo. Lowell Tracy, 1893) into one continuous score.

Pages (scan filename -> printed page number):
  0002.mxl -> p.3 (opening, "Tempo di Promenade", 6/8, 3 flats)
  0003.mxl -> p.4 ("Tempo di Marcia Allegro")
  0004.mxl -> p.5
  0005.mxl -> p.6 (1st/2nd-ending repeat near the end of this page)
  0006.mxl -> p.7
  0007.mxl -> p.8
  0008.mxl -> p.9 (ends "Fine")

Known Audiveris quirk on pages 0004 and 0005: it split each page's
multi-voice passages into a SEPARATE pair of dummy "Voice" parts
(treble/bass) alongside the normal P1-Staff1/P1-Staff2 parts. For every
measure, exactly one of (main staff, Voice part) carries real notes and
the other is an all-rest placeholder -- never both (confirmed by direct
inspection). Merge per measure by real-note presence, not by part id.
"""
import copy
import music21

PAGES = ["0002", "0003", "0004", "0005", "0006", "0007", "0008"]


def has_real_notes(measure):
    return any((n.isNote or n.isChord) for n in measure.notesAndRests)


def merge_page_parts(score):
    """Return (treble_part, bass_part) for a page, merging any dummy
    Voice-duplicate parts into the real main staff parts measure-by-measure."""
    parts = list(score.parts)
    if len(parts) == 2:
        return parts[0], parts[1]
    if len(parts) != 4:
        raise ValueError(f"Unexpected part count {len(parts)}")
    main_t, main_b, voice_t, voice_b = parts
    for main, voice in ((main_t, voice_t), (main_b, voice_b)):
        ms_main = list(main.getElementsByClass("Measure"))
        ms_voice = list(voice.getElementsByClass("Measure"))
        for mm, mv in zip(ms_main, ms_voice):
            if (not has_real_notes(mm)) and has_real_notes(mv):
                # Replace mm's content in place with mv's, keep mm's own
                # identity (and any attached spanners/repeat brackets).
                for el in list(mm.notesAndRests):
                    mm.remove(el)
                for el in mv.notesAndRests:
                    mm.insert(el.offset, copy.deepcopy(el))
    return main_t, main_b


def strip_rest_only_voice_substreams(part):
    """Drop a nested Voice sub-stream that is pure rests when a sibling
    voice in the same measure has real note content (bookkeeping
    placeholder voice whose own total duration can be wrong)."""
    for m in part.getElementsByClass("Measure"):
        voices = list(m.voices)
        if len(voices) <= 1:
            continue
        real_voices = [v for v in voices if any((n.isNote or n.isChord) for n in v.notesAndRests)]
        if not real_voices:
            continue
        for v in voices:
            if v not in real_voices:
                m.remove(v)


def main():
    treble_measures = []
    bass_measures = []
    treble_spanners = []
    bass_spanners = []

    for page in PAGES:
        score = music21.converter.parse(f"{page}.musicxml")
        treble, bass = merge_page_parts(score)
        strip_rest_only_voice_substreams(treble)
        strip_rest_only_voice_substreams(bass)
        treble_measures.extend(list(treble.getElementsByClass("Measure")))
        bass_measures.extend(list(bass.getElementsByClass("Measure")))
        treble_spanners.extend(list(score.recurse().getElementsByClass("RepeatBracket")))
        bass_spanners.extend([])  # bracket objects are shared across parts; add once below

    out = music21.stream.Score()
    out.insert(0, music21.metadata.Metadata())
    out.metadata.title = "The Dragoons March (Two Step)"
    out.metadata.composer = "Charles S. Hill (arr. Geo. Lowell Tracy)"

    treble_part = music21.stream.Part(id="Treble")
    bass_part = music21.stream.Part(id="Bass")

    treble_part.append(music21.clef.TrebleClef())
    bass_part.append(music21.clef.BassClef())
    ks = music21.key.KeySignature(-3)  # 3 flats, confirmed against scan p.3
    ts = music21.meter.TimeSignature("6/8")

    for i, m in enumerate(treble_measures):
        m.number = i + 1
        if i == 0:
            m.insert(0, copy.deepcopy(ks))
            m.insert(0, copy.deepcopy(ts))
        treble_part.append(m)
    for i, m in enumerate(bass_measures):
        m.number = i + 1
        if i == 0:
            m.insert(0, copy.deepcopy(ks))
            m.insert(0, copy.deepcopy(ts))
        bass_part.append(m)

    out.insert(0, treble_part)
    out.insert(0, bass_part)

    # Re-register the RepeatBracket spanners (voltas) on the score so
    # they survive re-export; de-duplicate (same bracket object appears
    # once per part it was collected from above).
    seen = set()
    for sp in treble_spanners:
        if id(sp) in seen:
            continue
        seen.add(id(sp))
        out.insert(0, sp)

    out.write("musicxml", fp="dragoons-march-combined.musicxml", makeNotation=False)
    print("Wrote dragoons-march-combined.musicxml:",
          len(treble_measures), "treble measures,", len(bass_measures), "bass measures")


if __name__ == "__main__":
    main()

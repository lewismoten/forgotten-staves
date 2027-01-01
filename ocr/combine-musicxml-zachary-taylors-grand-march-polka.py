#!/usr/bin/env python3
"""
Combine per-page Audiveris exports for "Gen. Zachary Taylor's Grand March
Polka" (Samuel Ackerman, 1848) into one continuous two-staff piano score.

Why this piece needs a custom merge (not a plain part-by-id concatenation):
Audiveris split each page into FOUR exported "parts" (two dummy/garbled
"Voice" parts plus "P3-Staff1"/"P3-Staff2"), and which of the four actually
carries the real note content for a given measure varies measure to measure
-- sometimes the real treble/bass pair is on the two "Voice" parts, sometimes
on the two "P3-Staff" parts, and the parts' own self-reported clefs are not
reliable (see forgotten-staves-omr-pipeline skill: "A part's own self-reported
clef can be wrong, not just its name"). This script does NOT trust part id or
clef label. For every measure index, it collects whichever of the 4 parts
actually has non-rest content, computes each candidate's average MIDI pitch,
and assigns the two real staves (treble = higher average pitch, bass = lower)
from whatever is present. A measure with only one real candidate keeps that
single line only (the other staff gets a plain rest for that measure) rather
than fabricating content -- see KNOWN_ISSUES below for where this applies.

Usage: python3 combine-musicxml-zachary-taylors-grand-march-polka.py
(run from interpretations/zachary-taylors-grand-march-polka/)
"""
import copy
import music21 as m21

PAGE_FILES = ["omr/001.mxl", "omr/002.mxl"]
OUT_COMBINED = "zachary-taylors-grand-march-polka-combined.musicxml"
OUT_MIDI = "zachary-taylors-grand-march-polka.mid"
OUT_MIDI_REPEATS = "zachary-taylors-grand-march-polka-repeats-expanded.mid"

KEY_SHARPS = 2  # D major, confirmed by vision check against scan (both pages)
TIME_NUM, TIME_DEN = 4, 4


def avg_midi_pitch(measure):
    pitches = []
    for n in measure.notesAndRests:
        if n.isRest:
            continue
        if n.isChord:
            pitches.extend(p.midi for p in n.pitches)
        else:
            pitches.append(n.pitch.midi)
    if not pitches:
        return None
    return sum(pitches) / len(pitches)


def real_content(measure):
    """True if measure has at least one real (non-rest) note/chord."""
    for n in measure.notesAndRests:
        if not n.isRest:
            return True
    return False


def load_page_measures(path):
    """Return list of music21 Part objects for a page, each with .measures
    accessible via .getElementsByClass('Measure')."""
    s = m21.converter.parse(path)
    return list(s.parts)


def build_combined():
    treble = m21.stream.Part(id="P1-Treble")
    bass = m21.stream.Part(id="P2-Bass")
    treble.partName = "Piano (treble)"
    bass.partName = "Piano (bass)"

    global_measure_no = 0
    known_issues = []

    for page_path in PAGE_FILES:
        parts = load_page_measures(page_path)
        n_measures = max(len(p.getElementsByClass("Measure")) for p in parts)
        for i in range(n_measures):
            global_measure_no += 1
            candidates = []  # (avg_pitch, measure_obj)
            for p in parts:
                meas_list = p.getElementsByClass("Measure")
                if i >= len(meas_list):
                    continue
                m = meas_list[i]
                if real_content(m):
                    ap = avg_midi_pitch(m)
                    if ap is not None:
                        candidates.append((ap, m))

            # Sort descending by average pitch: highest = treble, lowest = bass
            candidates.sort(key=lambda c: -c[0])

            new_treble_m = m21.stream.Measure(number=global_measure_no)
            new_bass_m = m21.stream.Measure(number=global_measure_no)

            if len(candidates) >= 2:
                treb_src = candidates[0][1]
                bass_src = candidates[-1][1]
            elif len(candidates) == 1:
                # Only one real staff found for this measure -- keep it on
                # whichever staff its pitch naturally belongs to, leave the
                # other staff a plain rest. Flag for the provenance record.
                ap, m = candidates[0]
                known_issues.append(
                    f"page {page_path}, page-local measure {i+1} "
                    f"(piece measure {global_measure_no}): only one real "
                    f"staff recovered from OMR (avg pitch {ap:.1f}); other "
                    f"hand filled with a rest -- needs a human/vision check."
                )
                if ap >= 60:
                    treb_src, bass_src = m, None
                else:
                    treb_src, bass_src = None, m
            else:
                treb_src, bass_src = None, None
                known_issues.append(
                    f"page {page_path}, page-local measure {i+1} "
                    f"(piece measure {global_measure_no}): NO real content "
                    f"recovered from OMR in any part -- filled with a whole "
                    f"rest in both staves. Needs a human/vision "
                    f"transcription of this measure."
                )

            for dest_m, src_m in ((new_treble_m, treb_src), (new_bass_m, bass_src)):
                if src_m is not None:
                    for el in src_m.notesAndRests:
                        dest_m.append(copy.deepcopy(el))
                else:
                    dest_m.append(m21.note.Rest(quarterLength=4.0))

            treble.append(new_treble_m)
            bass.append(new_bass_m)

    # --- Insert clef/key/time signature on measure 1 of BOTH parts ---
    first_treble = treble.getElementsByClass("Measure")[0]
    first_bass = bass.getElementsByClass("Measure")[0]

    first_treble.insert(0, m21.clef.TrebleClef())
    first_bass.insert(0, m21.clef.BassClef())
    for m in (first_treble, first_bass):
        m.insert(0, m21.key.KeySignature(KEY_SHARPS))
        m.insert(0, m21.meter.TimeSignature(f"{TIME_NUM}/{TIME_DEN}"))

    score = m21.stream.Score()
    score.insert(0, treble)
    score.insert(0, bass)
    score.metadata = m21.metadata.Metadata()
    score.metadata.title = "Gen. Zachary Taylor's Grand March Polka"
    score.metadata.composer = "Samuel Ackerman (arr. Asahel Abbot)"

    return score, known_issues


def main():
    score, known_issues = build_combined()
    score.write("musicxml", fp=OUT_COMBINED)
    print(f"Wrote {OUT_COMBINED}")

    # Written (straight-through) MIDI
    score.write("midi", fp=OUT_MIDI)
    print(f"Wrote {OUT_MIDI}")

    # Repeat-expanded MIDI (separate copy; visual MusicXML stays un-expanded)
    try:
        expanded = score.expandRepeats()
        expanded.write("midi", fp=OUT_MIDI_REPEATS)
        print(f"Wrote {OUT_MIDI_REPEATS}")
    except Exception as e:
        print(f"No expandable <repeat> structure found/expanded: {e}")

    print("\n--- known issues found during combine ---")
    for k in known_issues:
        print(" -", k)
    with open("combine-known-issues.txt", "w") as f:
        f.write("\n".join(known_issues) + "\n")


if __name__ == "__main__":
    main()

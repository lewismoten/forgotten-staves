#!/usr/bin/env python3
"""Reassembly for Signal Corps Schottische (Mason M. Bunow, 1863).

STATUS (2027-01-02): page 002 (the Schottische strain, printed mm.1-16) only.
Page 003 (the Trio, printed mm.17-40) is NOT yet transcribed -- Audiveris
logged blanket "No target duration" warnings on every one of its 6 systems
(24/24 measures), so OMR is unusable there per this project's own triage
rule (pipeline-guide.md Sec.5). A direct vision zoom on page 003 system 1
this session confirmed the passage is genuinely dense, fast-moving 16th-note
chordal writing at the edge of what's reliably readable from this scan's
resolution/contrast -- exactly the failure mode that sank two earlier hand-
transcription attempts on other pieces this same week (Western League March,
and an earlier discarded pass at this very page, see search-log.csv). Rather
than repeat that mistake under a tight time budget, this script ships ONLY
the solved, verified page-002 reassembly. See docs/research/search-log.csv's
Signal Corps Schottische rows for the full history and exact next-session
resume point.

Page 002's own problem (SOLVED here): Audiveris exported it as 4 parts
instead of 2 -- a "Voice"/"Voice" pair and a "P3-Staff1"/"P3-Staff2" pair.
For every one of the 16 measures, exactly ONE of the two pairs holds real
(non-rest) note content in at least one of its two staves; the other pair
is a fabricated all-rest placeholder Audiveris generated to keep both
candidate systems the same length. Confirmed by direct measure-by-measure
note-count inspection (2027-01-02): measures 1-4 and 9-16 come from the
P3-Staff1/P3-Staff2 pair, measures 5-8 come from the Voice/Voice pair, with
zero measures where both pairs (or neither pair) have content -- a clean,
unambiguous split. This is the same page-split OMR artifact already solved
for Argus Galop's Introduction and (attempted for) Western League March.
"""
import music21 as m21

OMR_002 = "interpretations/signal-corps-schottische/omr/002.musicxml"
OUT_PAGE002_ONLY = "interpretations/signal-corps-schottische/page002-only.musicxml"


def note_count(measure):
    return sum(1 for n in measure.notesAndRests if not n.isRest)


def reassemble_page_002():
    score = m21.converter.parse(OMR_002)
    parts = list(score.parts)
    assert len(parts) == 4, f"expected 4 parts from the page-split artifact, got {len(parts)}"
    # system A = parts[0:2] ("Voice"/"Voice"), system B = parts[2:4] ("P3-Staff1"/"P3-Staff2")
    sysA = parts[0:2]
    sysB = parts[2:4]

    treble_out = m21.stream.Part(id="Treble")
    bass_out = m21.stream.Part(id="Bass")

    measure_numbers = sorted(
        m.number for m in parts[0].getElementsByClass("Measure")
    )

    chosen_from = {}
    for mnum in measure_numbers:
        countA = sum(
            note_count([mm for mm in p.getElementsByClass("Measure") if mm.number == mnum][0])
            for p in sysA
        )
        countB = sum(
            note_count([mm for mm in p.getElementsByClass("Measure") if mm.number == mnum][0])
            for p in sysB
        )
        if countA > 0 and countB > 0:
            raise ValueError(f"measure {mnum}: BOTH candidate pairs have real content ({countA}, {countB}) -- split assumption broken")
        if countA == 0 and countB == 0:
            raise ValueError(f"measure {mnum}: NEITHER candidate pair has real content -- split assumption broken")
        chosen = sysA if countA > 0 else sysB
        chosen_from[mnum] = "Voice/Voice" if chosen is sysA else "P3-Staff1/P3-Staff2"
        treble_m = [mm for mm in chosen[0].getElementsByClass("Measure") if mm.number == mnum][0]
        bass_m = [mm for mm in chosen[1].getElementsByClass("Measure") if mm.number == mnum][0]
        treble_out.append(treble_m)
        bass_out.append(bass_m)

    print("Per-measure source (page 002):")
    for mnum in measure_numbers:
        print(f"  m{mnum}: {chosen_from[mnum]}")

    normalize_key_and_time(treble_out)
    normalize_key_and_time(bass_out)

    out = m21.stream.Score()
    out.insert(0, treble_out)
    out.insert(0, bass_out)
    out.write("musicxml", fp=OUT_PAGE002_ONLY, makeNotation=False)
    print(f"Wrote {OUT_PAGE002_ONLY}")


def normalize_key_and_time(part):
    """Force every measure's key/time to the real printed page-002 signature.

    Vision-confirmed twice directly against the scan (see search-log.csv,
    2027-01-02 rows): page 002's first system prints 3 flats (Eb major)
    and a 2/4 time signature, with no further signature changes anywhere
    on the page. Audiveris's raw per-part sub-streams carried bogus,
    inconsistent key/time objects (measure 1 read 4 flats/3-4 time;
    later measures spuriously jumped to 0 and -2 flats) left over from
    its own internal 4-way page split -- those were never a real scan
    reading, just artifacts of the split. Strip every existing KeySignature
    and TimeSignature from each measure, then insert the single correct
    pair only on measure 1 (so it's not visually repeated on every
    measure) while ensuring every measure still has something to inherit
    from in context.
    """
    measures = sorted(part.getElementsByClass("Measure"), key=lambda mm: mm.number)
    for mm in measures:
        for ks in list(mm.getElementsByClass(m21.key.KeySignature)):
            mm.remove(ks)
        for ts in list(mm.getElementsByClass(m21.meter.TimeSignature)):
            mm.remove(ts)
    if measures:
        measures[0].insert(0, m21.key.KeySignature(-3))
        measures[0].insert(0, m21.meter.TimeSignature("2/4"))


if __name__ == "__main__":
    reassemble_page_002()

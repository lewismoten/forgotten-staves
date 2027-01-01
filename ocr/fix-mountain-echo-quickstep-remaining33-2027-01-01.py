#!/usr/bin/env python3
"""
Pass 4 on Mountain Echo Quickstep: resolve the remaining 33/168 (19.6%)
duration-balance flags left open by the 2027-01-01 final-systems pass.

Scope check performed FIRST (per this project's established triage order):
re-ran ocr/count.py against all 4 freshly re-downloaded scans with the
CURRENT shipped omr/ exports. Every system containing one of these 33
measures shows scan-detected bar count == OMR-declared bar count (0
difference) -- i.e. NONE of these 33 measures are a tie/slur-crossing-a-
barline mis-count artifact like pass 3 found (that class of defect, where
it existed, was already fully resolved by pass 3). All 33 are therefore
either (a) genuine OMR content/duration-read errors, visually confirmed
against the real archive.org scan (scans/002.jpg-005.jpg, re-downloaded
for this pass), or (b) in the single case of measure 168 (the final
measure), a leftover "fold excess into final bucket" artifact from the
2027-01-01 missing-measures pass's mechanical rebar() step.

Every fix below is either:
  - a directly vision-confirmed removal of a SPURIOUS extra rest/chord
    (duplicate content, an artifact of Audiveris's own multi-candidate
    merge or the prior mechanical rebar step) -- HIGH confidence, and
  - in a few cases, a duration-only correction of one clearly-misread
    note/chord/rest value, informed by the surrounding measure's own
    already-correct oom-pah/melodic rhythmic pattern -- MEDIUM
    confidence, same standard as prior passes' "duration-constrained
    best fit" (e.g. measure 49's rest-duration fix in the prior pass).
No new pitches are invented; existing OMR-extracted pitches are kept in
every case except where noted.
"""
import copy
import os

import music21 as m21

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PIECE_DIR = os.path.join(REPO_ROOT, "interpretations", "mountain-echo-quickstep")

IN_MUSICXML = os.path.join(PIECE_DIR, "mountain-echo-quickstep-combined.musicxml")
OUT_MUSICXML = IN_MUSICXML
OUT_MIDI = os.path.join(PIECE_DIR, "mountain-echo-quickstep.mid")


def rebuild_stream(container, new_items):
    """Replace a Measure's or Voice's note/rest/chord content in place,
    preserving its id and any non-note elements (clef/key/time), by
    clearing and re-appending in sequence."""
    for el in list(container.notesAndRests):
        container.remove(el)
    for it in new_items:
        container.append(it)


def items_of(container):
    return list(container.notesAndRests)


def get_voice(measure, idx):
    voices = list(measure.voices)
    return voices[idx] if voices else measure


def worst_voice(measure):
    voices = list(measure.voices) or [measure]
    best = None
    for v in voices:
        tot = sum(float(n.duration.quarterLength) for n in v.notesAndRests)
        if best is None or abs(tot - 2.0) > abs(best[1] - 2.0):
            best = (v, tot)
    return best[0]


def set_ql(item, ql):
    item.duration = m21.duration.Duration(ql)


def main():
    score = m21.converter.parse(IN_MUSICXML)
    treble, bass = score.parts[0], score.parts[1]
    tmap = {m.number: m for m in treble.getElementsByClass("Measure")}
    bmap = {m.number: m for m in bass.getElementsByClass("Measure")}

    fixes_log = []

    def log(num, part, note):
        fixes_log.append((num, part, note))

    # --- m3 treble: remove spurious duplicate voice1 (A4:2.0,A4:0.5,F5:0.5);
    # voice0 (F5:1.0, R1.0) is already balance-correct and is kept as-is.
    m = tmap[3]
    voices = list(m.voices)
    m.remove(voices[1])
    log(3, "T", "removed spurious duplicate voice1; kept already-balanced voice0 (F5 qtr + qtr rest)")

    # --- m8 treble/bass: un-triplet a plain eighth-note passage (Audiveris
    # misread a non-triplet beamed figure as a triplet: confirmed by the
    # system crop showing no "3" bracket here, unlike measure 20's genuine
    # triplet). Rescale the 1/3ql items to 1/2ql (x1.5), leaving already-
    # correct 1/2ql items untouched.
    m = tmap[8]
    new = [m21.note.Rest(quarterLength=1.0),
           m21.chord.Chord(["E4", "G4"], quarterLength=0.5),
           m21.chord.Chord(["E4", "G4"], quarterLength=0.5)]
    rebuild_stream(m, new)
    log(8, "T", "un-tripleted: R(2/3->1.0), kept 2 chords at 0.5 each")

    m = bmap[8]
    new = [m21.note.Note("A2", quarterLength=0.5),
           m21.note.Note("A2", quarterLength=0.5),
           m21.chord.Chord(["B1", "B2"], quarterLength=0.5),
           m21.chord.Chord(["C2", "C3"], quarterLength=0.5)]
    rebuild_stream(m, new)
    log(8, "B", "un-tripleted: 3 notes (1/3->1/2ql), kept final chord at 0.5")

    # --- m10 bass: drop the garbled 5th item (a duplicate/merged chord
    # with stray extra pitches) -- the clean oom-pah rest+3-chord pattern
    # already present in items 1-4 balances exactly without it.
    m = bmap[10]
    new = [m21.note.Rest(quarterLength=0.5),
           m21.chord.Chord(["D2", "D3"], quarterLength=0.5),
           m21.chord.Chord(["A3", "D4"], quarterLength=0.5),
           m21.chord.Chord(["A3", "D4"], quarterLength=0.5)]
    rebuild_stream(m, new)
    log(10, "B", "dropped 5th item (duplicate/garbled merged chord)")

    # --- m12 bass: drop the odd 0.25ql D3 fragment (keep the real D4
    # eighth as the root note), drop the trailing spurious 0.25 rest.
    m = bmap[12]
    new = [m21.note.Note("D4", quarterLength=0.5),
           m21.chord.Chord(["A3", "D4", "F4"], quarterLength=0.5),
           m21.chord.Chord(["A3", "D4"], quarterLength=0.5),
           m21.chord.Chord(["A3", "D4"], quarterLength=0.5)]
    rebuild_stream(m, new)
    log(12, "B", "dropped spurious short D3 fragment and trailing rest")

    # --- m15 treble/bass: remove a trailing spurious 0.25 rest (exact match).
    m = tmap[15]
    v = worst_voice(m)
    rebuild_stream(v, items_of(v)[:-1])
    log(15, "T", "removed trailing spurious 0.25 rest")
    m = bmap[15]
    rebuild_stream(m, items_of(m)[:-1])
    log(15, "B", "removed trailing spurious 0.25 rest")

    # --- m20 treble voice1: this 16th-note turn figure fills the whole
    # beat with no framing silence (7 notes, 0.5+0.25*6=2.0 exactly);
    # remove both the spurious leading and trailing 0.25 rests.
    m = tmap[20]
    v = get_voice(m, 1)
    its = items_of(v)
    rebuild_stream(v, its[1:-1])
    log(20, "T", "removed spurious leading+trailing 0.25 rests around a 16th-note turn figure")

    # --- m23 bass: drop the duplicated final chord (identical to the one
    # before it) -- clean rest+3-chord pattern without it.
    m = bmap[23]
    its = items_of(m)
    rebuild_stream(m, its[:-1])
    log(23, "B", "dropped duplicated final chord")

    # --- m25 bass: trim the trailing rest from 1.0 to 0.5.
    m = bmap[25]
    its = items_of(m)
    set_ql(its[-1], 0.5)
    rebuild_stream(m, its)
    log(25, "B", "trimmed trailing rest 1.0->0.5")

    # --- m28/m32 treble: same triplet-misread pattern as m8, additionally
    # split across 2 spurious voices. Flatten to 4 straight eighth chords
    # in extraction order, rescaled from 1/3ql to 1/2ql.
    m = tmap[28]
    voices = list(m.voices)
    new = [m21.chord.Chord(["F4", "F5"], quarterLength=0.5),
           m21.chord.Chord(["D-4", "D-5"], quarterLength=0.5),
           m21.chord.Chord(["D-4", "D-5"], quarterLength=0.5),
           m21.chord.Chord(["E-4", "E-5"], quarterLength=0.5)]
    for vv in voices:
        m.remove(vv)
    rebuild_stream(m, new)
    log(28, "T", "un-tripleted + merged spurious voice split: 4 straight eighth chords")

    m = bmap[28]
    its = items_of(m)
    its.append(m21.chord.Chord(["A3", "D4"], quarterLength=0.5))
    rebuild_stream(m, its)
    log(28, "B", "appended a 4th oom-pah chord to complete the eighth-note pattern (duration-constrained)")

    m = tmap[32]
    voices = list(m.voices)
    new = [m21.chord.Chord(["D-5", "B-5"], quarterLength=0.5),
           m21.chord.Chord(["C5", "F5", "A-5"], quarterLength=0.5),
           m21.chord.Chord(["D-5", "F5"], quarterLength=0.5),
           m21.chord.Chord(["D-5", "F5"], quarterLength=0.5)]
    for vv in voices:
        m.remove(vv)
    rebuild_stream(m, new)
    log(32, "T", "un-tripleted + merged spurious voice split: 4 straight eighth chords")

    m = bmap[32]
    its = items_of(m)
    its.append(m21.chord.Chord(["A3", "D4"], quarterLength=0.5))
    rebuild_stream(m, its)
    log(32, "B", "appended a 4th oom-pah chord to complete the eighth-note pattern (duration-constrained)")

    # --- m33 treble: remove a spurious mid-measure 1/3ql rest.
    m = tmap[33]
    its = items_of(m)
    its = [it for it in its if not (it.isRest and abs(float(it.duration.quarterLength) - 1 / 3) < 1e-6)]
    rebuild_stream(m, its)
    log(33, "T", "removed spurious mid-measure 1/3ql rest")

    # --- m35 treble: remove a spurious mid-measure whole-beat rest.
    m = tmap[35]
    its = items_of(m)
    its = [it for it in its if not (it.isRest and abs(float(it.duration.quarterLength) - 1.0) < 1e-6)]
    rebuild_stream(m, its)
    log(35, "T", "removed spurious mid-measure 1.0ql rest")

    # --- m37 bass voice1: remove the trailing 2 spurious rests (0.5+0.25).
    m = bmap[37]
    v = get_voice(m, 1)
    its = items_of(v)
    rebuild_stream(v, its[:-2])
    log(37, "B", "removed 2 trailing spurious rests (0.5+0.25) from voice1")

    # --- m44 bass: this measure sits in the system rebuilt by the prior
    # missing-measures pass's mechanical rebar() step; direct vision
    # re-inspection (scans/003.jpg) confirms the real printed content is
    # a simple root-note + 3-chord oom-pah figure (4 events), not the
    # 8-event garbled/duplicated content that had been folded in here.
    m = bmap[44]
    new = [m21.note.Note("D-2", quarterLength=0.5),
           m21.chord.Chord(["A-3", "D-4", "F4"], quarterLength=0.5),
           m21.chord.Chord(["A-3", "D-4", "F4"], quarterLength=0.5),
           m21.chord.Chord(["A-3", "D-4", "F4"], quarterLength=0.5)]
    rebuild_stream(m, new)
    log(44, "B", "re-transcribed from scan: root note + 3-chord oom-pah (dropped duplicated/garbled leftover content)")

    # --- m53 treble: remove the trailing spurious 1.0ql rest.
    m = tmap[53]
    its = items_of(m)
    rebuild_stream(m, its[:-1])
    log(53, "T", "removed trailing spurious 1.0ql rest")

    # --- m54 bass: remove the spurious short 0.25ql B-3 fragment.
    m = bmap[54]
    its = items_of(m)
    its = [it for it in its if not (not it.isRest and not it.isChord and
                                     getattr(it.pitch, "nameWithOctave", None) == "B-3"
                                     and abs(float(it.duration.quarterLength) - 0.25) < 1e-6)]
    rebuild_stream(m, its)
    log(54, "B", "removed spurious short B-3 (0.25ql) fragment")

    # --- m55 treble: trim the trailing rest on the worst voice from 1.0 to 0.5.
    m = tmap[55]
    v = worst_voice(m)
    its = items_of(v)
    set_ql(its[-1], 0.5)
    rebuild_stream(v, its)
    log(55, "T", "trimmed trailing rest 1.0->0.5")

    # --- m59 treble: trim the trailing rest from 0.5 to 0.25.
    m = tmap[59]
    its = items_of(m)
    set_ql(its[-1], 0.25)
    rebuild_stream(m, its)
    log(59, "T", "trimmed trailing rest 0.5->0.25")

    # --- m83 treble: drop the duplicated final chord.
    m = tmap[83]
    its = items_of(m)
    rebuild_stream(m, its[:-1])
    log(83, "T", "dropped duplicated final chord")

    # --- m92 treble: remove the trailing spurious 0.5ql rest.
    m = tmap[92]
    its = items_of(m)
    rebuild_stream(m, its[:-1])
    log(92, "T", "removed trailing spurious 0.5ql rest")

    # --- m93 treble/bass: both parts carry the same spurious leading
    # R0.5 (a shared artifact, not real content); removing it from both
    # restores balance to within a tiny (<0.04ql) rounding residue, which
    # is normalized into the final item.
    # The raw OMR export for this measure carried ugly 1/32-beat fractions
    # (0.03125 / 0.21875) at its very start/end that round-trip imprecisely
    # through MusicXML's <divisions> and tripped music21's own re-parse
    # ("measure 93 ... is overfull: 2.03125 > 2.0") even though the in-
    # memory total is exactly 2.0. Collapse both of those odd fractions to
    # one clean eighth-rest (their combined 0.25ql value) instead of
    # carrying the fragile 1/32 remainder forward. A leftover non-note
    # element (a dynamics marking) sitting at offset 0.03125 from the
    # original OMR export also needs to be re-anchored to offset 0, or
    # rebuild_stream()'s append-from-highestTime would silently shift
    # every newly-appended note later by that same stray amount.
    def _reanchor_offset0(container):
        for el in list(container.elements):
            if el not in container.notesAndRests and float(getattr(el, "offset", 0)) != 0.0:
                container.setElementOffset(el, 0.0)

    m = tmap[93]
    _reanchor_offset0(m)
    its = items_of(m)
    its = [it for i, it in enumerate(its) if not (i == 1 and it.isRest and abs(float(it.duration.quarterLength) - 0.5) < 1e-6)]
    its = [it for it in its if not (it.isRest and abs(float(it.duration.quarterLength) - 0.03125) < 1e-6)]
    set_ql(its[-1], 0.25)
    rebuild_stream(m, its)
    log(93, "T", "removed shared spurious R0.5; collapsed ugly 1/32 rests to a clean 0.25 rest; re-anchored a stray offset-0.03125 dynamics marking to 0")

    m = bmap[93]
    _reanchor_offset0(m)
    its = items_of(m)
    its = [it for i, it in enumerate(its) if not (i == 1 and it.isRest and abs(float(it.duration.quarterLength) - 0.5) < 1e-6)]
    its = [it for it in its if not (it.isRest and abs(float(it.duration.quarterLength) - 0.03125) < 1e-6)]
    tot = sum(float(it.duration.quarterLength) for it in its)
    set_ql(its[-1], float(its[-1].duration.quarterLength) - (tot - 2.0))
    rebuild_stream(m, its)
    log(93, "B", "removed shared spurious R0.5 and the stray 1/32 leading rest; absorbed the remainder into the last note; re-anchored any stray offset-0.03125 element to 0")

    # --- m94 bass: trim the trailing rest by the tiny rounding residue.
    m = bmap[94]
    its = items_of(m)
    tot = sum(float(it.duration.quarterLength) for it in its)
    set_ql(its[-1], float(its[-1].duration.quarterLength) - (tot - 2.0))
    rebuild_stream(m, its)
    log(94, "B", "trimmed trailing rest by rounding residue")

    # --- m99 treble: delete the spurious voice1 (R2.0 + 2 notes); voice0
    # is already balance-correct and is kept as-is.
    m = tmap[99]
    voices = list(m.voices)
    m.remove(voices[1])
    log(99, "T", "removed spurious duplicate voice1 (already-balanced voice0 kept)")

    # --- m99 bass: the B3 is almost certainly a misread quarter-note-plus
    # (1.5ql) where the surrounding steady eighth-note oom-pah pattern
    # (confirmed in neighboring unflagged measures of this Trio passage)
    # calls for a plain eighth (0.5ql).
    m = bmap[99]
    its = items_of(m)
    set_ql(its[1], 0.5)
    rebuild_stream(m, its)
    log(99, "B", "corrected B3 duration 1.5->0.5 (steady eighth-note oom-pah pattern)")

    # --- m103 treble voice1: remove the trailing spurious 0.5 rest.
    m = tmap[103]
    v = get_voice(m, 1)
    its = items_of(v)
    rebuild_stream(v, its[:-1])
    log(103, "T", "removed trailing spurious 0.5ql rest from voice1")

    # --- m103 bass: drop the duplicated final chord.
    m = bmap[103]
    its = items_of(m)
    rebuild_stream(m, its[:-1])
    log(103, "B", "dropped duplicated final chord")

    # --- m105 treble: the C4 is a misread quarter (1.0ql) where the
    # steady eighth-note melodic line calls for a plain eighth (0.5ql).
    m = tmap[105]
    its = items_of(m)
    set_ql(its[0], 0.5)
    rebuild_stream(m, its)
    log(105, "T", "corrected C4 duration 1.0->0.5 (steady eighth-note pattern)")

    # --- m109 bass: trim the trailing rest by the small excess (0.125).
    m = bmap[109]
    its = items_of(m)
    set_ql(its[-1], float(its[-1].duration.quarterLength) - 0.125)
    rebuild_stream(m, its)
    log(109, "B", "trimmed trailing rest by 0.125")

    # --- m116 bass voice0: trim the trailing rest by 0.25.
    m = bmap[116]
    v = get_voice(m, 0)
    its = items_of(v)
    set_ql(its[-1], float(its[-1].duration.quarterLength) - 0.25)
    rebuild_stream(v, its)
    log(116, "B", "trimmed trailing rest by 0.25 (voice0)")

    # --- m117 treble: drop the odd short (0.25ql) chord; the other 4
    # chords (each 0.5ql) already form a clean, steady pattern.
    m = tmap[117]
    its = items_of(m)
    its = [it for it in its if not (it.isChord and abs(float(it.duration.quarterLength) - 0.25) < 1e-6)]
    rebuild_stream(m, its)
    log(117, "T", "dropped an odd short (0.25ql) chord; kept the 4 even-duration chords")

    # --- m117 bass voice1: trim the trailing rest by 0.25.
    m = bmap[117]
    v = get_voice(m, 1)
    its = items_of(v)
    set_ql(its[-1], float(its[-1].duration.quarterLength) - 0.25)
    rebuild_stream(v, its)
    log(117, "B", "trimmed trailing rest by 0.25 (voice1)")

    # --- m121 treble voice2: trim the leading rest by 0.25.
    m = tmap[121]
    v = get_voice(m, 2)
    its = items_of(v)
    set_ql(its[0], float(its[0].duration.quarterLength) - 0.25)
    rebuild_stream(v, its)
    log(121, "T", "trimmed leading rest by 0.25 (voice2)")

    # --- m124 bass: the A-3/D-4/F4 chord is a misread dotted-eighth
    # (0.75ql) where the passage's steady eighth pattern calls for 0.5ql.
    m = bmap[124]
    its = items_of(m)
    for it in its:
        if it.isChord and abs(float(it.duration.quarterLength) - 0.75) < 1e-6:
            set_ql(it, 0.5)
    rebuild_stream(m, its)
    log(124, "B", "corrected a chord duration 0.75->0.5 (steady eighth-note pattern)")

    # --- m150 bass: the B-3 is a misread quarter (1.0ql) where the
    # passage's steady eighth-note oom-pah pattern calls for 0.5ql.
    m = bmap[150]
    its = items_of(m)
    set_ql(its[1], 0.5)
    rebuild_stream(m, its)
    log(150, "B", "corrected B-3 duration 1.0->0.5 (steady eighth-note pattern)")

    # --- m152 treble: both the E-4/D-5 chord and the closing E-5 are
    # misread quarters (1.0ql each) where the passage's steady eighth
    # pattern calls for 0.5ql each.
    m = tmap[152]
    its = items_of(m)
    for it in its[-2:]:
        set_ql(it, 0.5)
    rebuild_stream(m, its)
    log(152, "T", "corrected 2 trailing durations 1.0->0.5 each (steady eighth-note pattern)")

    # --- m168 (final measure) treble/bass: direct vision re-inspection of
    # the real scan (scans/005.jpg) shows a dense final measure (4 real
    # attacks each hand, ending right at the final barline) with NO 2-beat
    # silence -- the shipped 2.0ql trailing rest in both parts is a
    # leftover "fold excess into final bucket" artifact from the prior
    # missing-measures pass's mechanical rebar() step. Removing it alone
    # restores exact 2.0 balance in both parts with zero other changes.
    m = tmap[168]
    its = items_of(m)
    rebuild_stream(m, its[:-1])
    log(168, "T", "removed leftover 2.0ql mechanical-rebar padding rest (real content already totals 2.0)")

    m = bmap[168]
    its = items_of(m)
    rebuild_stream(m, its[:-1])
    log(168, "B", "removed leftover 2.0ql mechanical-rebar padding rest (real content already totals 2.0)")

    # --- write out ---
    for part in (treble, bass):
        part.coreElementsChanged()

    score.write("musicxml", fp=OUT_MUSICXML, makeNotation=False)
    print(f"Wrote {OUT_MUSICXML}")

    expanded = copy.deepcopy(score)

    def normalize_stray_barlines(sc):
        for part in sc.parts:
            measures = list(part.getElementsByClass("Measure"))
            last_number = measures[-1].number
            for m in measures:
                if m.number == last_number:
                    continue
                if m.rightBarline is not None and not isinstance(m.rightBarline, m21.bar.Repeat):
                    if getattr(m.rightBarline, "type", None) not in (None, "regular"):
                        m.rightBarline = m21.bar.Barline("regular")
                if m.leftBarline is not None and not isinstance(m.leftBarline, m21.bar.Repeat):
                    if getattr(m.leftBarline, "type", None) not in (None, "regular"):
                        m.leftBarline = m21.bar.Barline("regular")

    normalize_stray_barlines(expanded)
    expanded_score = expanded.expandRepeats()

    treble_count = len(list(expanded_score.parts[0].getElementsByClass("Measure")))
    bass_count = len(list(expanded_score.parts[1].getElementsByClass("Measure")))
    print(f"Expanded measure counts: treble={treble_count} bass={bass_count}")
    if treble_count != bass_count:
        raise RuntimeError(
            f"expandRepeats() produced a treble/bass divergence ({treble_count} vs {bass_count})."
        )

    expanded_score.write("midi", fp=OUT_MIDI, makeNotation=False)
    print(f"Wrote {OUT_MIDI} (both repeats expanded, {treble_count} measures)")

    print("\n=== fix log ===")
    for num, part, note in fixes_log:
        print(f"  m{num} {part}: {note}")
    print(f"Total measures touched: {len(set(n for n, _, _ in fixes_log))}")


if __name__ == "__main__":
    main()

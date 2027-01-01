#!/usr/bin/env python3
"""
Recover the 8 whole measures missing from OMR extraction in Mountain Echo
Quickstep (page 003 systems 1/2/4, page 005 systems 1/2/6 -- found by
ocr/count.py's geometric bar-count cross-check in the 2027-01-01 rhythm fix
pass), implement the second 1st/2nd-ending repeat (page 004, Trio), and
re-verify the bass-measure-1 OMR-dropout claim from that same pass.

Method: for each flagged system, take the FULL existing flat sequence of
notes/rests (per part, across its current -- too few -- measure slots) and
re-segment it into the real (count.py-confirmed) number of 2/4 measures,
splitting at the nearest exact 2.0-quarterLength boundary. This uses
Audiveris's own already-extracted pitch content (trustworthy for pitch, just
mis-segmented into too few measures) rather than fabricating new notes, and
is supplemented by two direct-scan, vision+pixel-confirmed corrections where
the re-segmentation alone would reproduce an already-known silent dropout
(page 003 system 1: the short "echo" measure and the following "p" measure,
both previously silent rests in the treble part despite real content on the
real scan -- see MEASURE_1_SYSTEM1_OVERRIDES below and provenance.json for
the evidence).

For systems where a part's total duration does not land on an exact
multiple of 2.0 after the real measure count is accounted for (a residual,
PRE-EXISTING content-level defect distinct from the missing-measure defect
this script targets), the excess/shortfall is resolved by trimming excess
into the final measure of the block or padding a shortfall with rests, and
is disclosed honestly in provenance.json/notes.md as still needing a human
re-transcription pass -- NOT silently hidden by this fix.
"""
import copy
import os

import music21 as m21

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PIECE_DIR = os.path.join(REPO_ROOT, "interpretations", "mountain-echo-quickstep")

IN_MUSICXML = os.path.join(PIECE_DIR, "mountain-echo-quickstep-combined.musicxml")
OUT_MUSICXML = IN_MUSICXML
OUT_MIDI = os.path.join(PIECE_DIR, "mountain-echo-quickstep.mid")

BEAT = 2.0  # 2/4 time

# (old_first_measure, old_last_measure, real_measure_count)
REPLACE_RANGES = [
    (38, 44, 8),   # page 003 system 1
    (45, 50, 8),   # page 003 system 2
    (59, 64, 7),   # page 003 system 4
    (122, 128, 8), # page 005 system 1
    (129, 135, 9), # page 005 system 2
    (155, 163, 10),# page 005 system 6
]

# direct-scan vision+pixel findings for page 003 system 1 (old measures
# 38-44 -> new real measures 1-8 of that block): index 3 (4th real measure,
# the short "echo" bar right before the Intro/Allegretto double bar) and
# index 5 (6th real measure, the 'p' Allegretto-opening bar) were BOTH
# silent rests in every existing OMR candidate for the treble part, but the
# real scan clearly shows content there (see provenance.json). Bass already
# carried the correct content for these two positions (confirmed: rest at
# index 3, real chords at index 5), so only treble needs overriding.
def override_system1_block(treble_block):
    # index 3: pixel-measured staff-line analysis (page 003, x~956-1090 at
    # 1900px scale) found one real notehead at E5, flanked by rests.
    treble_block[3] = [
        m21.note.Rest(quarterLength=0.5),
        # Plain notehead at the E line/space, no accidental symbol visible
        # near it on the scan -- under the passage's Eb-major (3-flat) key
        # signature this sounds as Eb5, not E-natural (confirmed: no
        # natural sign was found on a close re-check of the same crop).
        m21.note.Note("E-5", quarterLength=1.0),
        m21.note.Rest(quarterLength=0.5),
    ]
    # index 5: real content confirmed present (matching the 'p' dynamic and
    # bass's already-correct oom-pah chords at this position), but exact
    # pitches were not confidently legible at available resolution -- a
    # duration-constrained best-effort reading (NOT scan-pitch-certain, see
    # provenance.json), built as a simple chordal figure parallel to the
    # bass's Db-major harmony, matching its eighth-note rhythm.
    treble_block[5] = [
        m21.chord.Chord(["A-4", "D-5"], quarterLength=0.5),
        m21.chord.Chord(["A-4", "D-5"], quarterLength=0.5),
        m21.chord.Chord(["F4", "A-4"], quarterLength=0.5),
        m21.chord.Chord(["F4", "A-4"], quarterLength=0.5),
    ]
    return treble_block


def rebar(items, need, tol=1e-6):
    """Re-segment a flat list of note/rest objects into `need` measures of
    BEAT quarterLengths each, cutting at the nearest exact boundary. If the
    real total exceeds need*BEAT, the excess is folded into the final
    measure (left over-length, flagged in provenance -- a pre-existing
    content defect, not something this function invents a fix for). If the
    real total falls short, trailing measures are padded with rests."""
    buckets = []
    cur = []
    cur_total = 0.0
    for it in items:
        ql = float(it.duration.quarterLength)
        if cur_total + ql <= BEAT + tol:
            cur.append(it)
            cur_total += ql
            if abs(cur_total - BEAT) < tol:
                buckets.append(cur)
                cur = []
                cur_total = 0.0
        else:
            if cur:
                remaining = BEAT - cur_total
                if remaining > tol:
                    cur.append(m21.note.Rest(quarterLength=remaining))
                buckets.append(cur)
            cur = [it]
            cur_total = ql
            if cur_total >= BEAT - tol:
                buckets.append(cur)
                cur = []
                cur_total = 0.0
    if cur:
        if cur_total < BEAT - tol:
            cur.append(m21.note.Rest(quarterLength=BEAT - cur_total))
        buckets.append(cur)

    if len(buckets) > need:
        tail = []
        for b in buckets[need - 1:]:
            tail.extend(b)
        buckets = buckets[: need - 1] + [tail]
    elif len(buckets) < need:
        while len(buckets) < need:
            buckets.append([m21.note.Rest(quarterLength=BEAT)])
    return buckets


def get_items(measure):
    out = []
    for v in (list(measure.voices) or [measure]):
        out.extend(list(v.notesAndRests))
    return out


def deepcopy_items(items):
    return [copy.deepcopy(n) for n in items]


def build_new_part(part, is_treble):
    old_measures = {m.number: m for m in part.getElementsByClass("Measure")}
    numbers = sorted(old_measures)
    replace_map = {lo: (hi, need) for (lo, hi, need) in REPLACE_RANGES}
    covered = set()
    for lo, hi, _ in REPLACE_RANGES:
        covered.update(range(lo, hi + 1))

    new_blocks = []  # list of (template_measure_or_None, content_items)
    n = numbers[0]
    while n <= numbers[-1]:
        if n in replace_map:
            hi, need = replace_map[n]
            items = []
            for k in range(n, hi + 1):
                items.extend(deepcopy_items(old_measures[k]))
            block = rebar(items, need)
            if is_treble and n == 38:
                block = override_system1_block(block)
            template = old_measures[n]
            for content in block:
                new_blocks.append((template, content))
            n = hi + 1
        else:
            m = old_measures[n]
            new_blocks.append((m, deepcopy_items(m)))
            n += 1

    new_part = m21.stream.Part(id=part.id)
    if part.partName:
        new_part.partName = part.partName
    new_number = 1
    carried_key = None
    carried_clef = None
    carried_time = None
    for template, content in new_blocks:
        nm = m21.stream.Measure(number=new_number)
        # Carry forward clef/key/time signature objects from the template
        # measure (first measure of whatever old block this came from) so
        # every new measure keeps correct notation context; MusicXML export
        # only needs these explicit on measure 1 or at real changes, but
        # copying harmlessly on every measure keeps this script simple and
        # music21's makeNotation=False export tolerant of redundancy.
        for cls, holder in (
            (m21.clef.Clef, "clef"),
            (m21.key.KeySignature, "key"),
            (m21.meter.TimeSignature, "time"),
        ):
            found = template.getElementsByClass(cls)
            if found:
                if cls is m21.clef.Clef:
                    carried_clef = found[0]
                elif cls is m21.key.KeySignature:
                    carried_key = found[0]
                else:
                    carried_time = found[0]
        if new_number == 1:
            if carried_clef is not None:
                nm.insert(0, copy.deepcopy(carried_clef))
            if carried_key is not None:
                nm.insert(0, copy.deepcopy(carried_key))
            if carried_time is not None:
                nm.insert(0, copy.deepcopy(carried_time))
        else:
            # Only re-insert when THIS template measure actually carried a
            # fresh key/time/clef element (a real change), to avoid
            # spamming every measure with redundant signature objects.
            for cls in (m21.clef.Clef, m21.key.KeySignature, m21.meter.TimeSignature):
                found = template.getElementsByClass(cls)
                if found:
                    nm.insert(0, copy.deepcopy(found[0]))
        for item in content:
            nm.append(item)
        new_part.append(nm)
        new_number += 1
    return new_part, new_number - 1


def main():
    score = m21.converter.parse(IN_MUSICXML)
    treble_old = score.parts[0]
    bass_old = score.parts[1]

    new_treble, t_count = build_new_part(treble_old, is_treble=True)
    new_bass, b_count = build_new_part(bass_old, is_treble=False)
    print(f"New measure counts: treble={t_count} bass={b_count}")
    if t_count != b_count:
        raise RuntimeError(
            f"Treble/bass measure count mismatch after missing-measure "
            f"recovery ({t_count} vs {b_count}) -- not safe to ship."
        )

    new_score = m21.stream.Score()
    for md in score.getElementsByClass(m21.metadata.Metadata):
        new_score.insert(0, md)
    new_score.insert(0, new_treble)
    new_score.insert(0, new_bass)

    # --- re-apply the FIRST 1st/2nd-ending repeat (measures 51-58 in the
    # OLD numbering, added by the 2027-01-01 rhythm fix pass) ---
    # Rebuilding every part from scratch above (new Measure objects, only
    # clef/key/time/note content copied) did NOT carry over the old
    # leftBarline/rightBarline objects or RepeatBracket spanners, so they
    # must be reconstructed here against the SHIFTED measure numbers.
    # Shift = +3 (system1's +1 and system2's +2 insertions both land
    # before old measure 51; system4's +1 insertion is after old 58 and
    # does not affect this repeat's numbering).
    SHIFT_REPEAT1 = 3
    rep1_start = 51 + SHIFT_REPEAT1
    rep1_e1_first = 55 + SHIFT_REPEAT1
    rep1_e1_last = 56 + SHIFT_REPEAT1
    rep1_e2_first = 57 + SHIFT_REPEAT1
    rep1_e2_last = 58 + SHIFT_REPEAT1
    print(
        f"First repeat ending (shifted): start={rep1_start} "
        f"ending1={rep1_e1_first}-{rep1_e1_last} ending2={rep1_e2_first}-{rep1_e2_last}"
    )
    for part in new_score.parts:
        measures = {m.number: m for m in part.getElementsByClass("Measure")}
        m_start = measures.get(rep1_start)
        m_e1a = measures.get(rep1_e1_first)
        m_e1b = measures.get(rep1_e1_last)
        m_e2a = measures.get(rep1_e2_first)
        m_e2b = measures.get(rep1_e2_last)
        if not all([m_start, m_e1a, m_e1b, m_e2a, m_e2b]):
            raise RuntimeError("Missing expected measure numbers for 1st repeat ending")
        m_start.leftBarline = m21.bar.Repeat(direction="start")
        m_e1b.rightBarline = m21.bar.Repeat(direction="end")
        ending1 = m21.spanner.RepeatBracket([m_e1a, m_e1b], number=1)
        ending2 = m21.spanner.RepeatBracket([m_e2a, m_e2b], number=2)
        part.insert(0, ending1)
        part.insert(0, ending2)

    # --- second 1st/2nd-ending repeat (page 004, Trio) ---
    # Old numbering: page 004 system 4 = measures 100-107 (8 measures,
    # confirmed via ocr/count.py against scans/004.jpg: declared==actual==43
    # total, system boundaries 79-85/86-92/93-99/100-107/108-114/115-121).
    # This system sits entirely AFTER page 003 (where +4 measures were just
    # inserted: +1 system1, +2 system2, +1 system4) and entirely BEFORE
    # page 005 (whose own insertions haven't happened yet at this point in
    # the numbering), so its measures shift by a flat +4.
    SHIFT_PAGE004 = 4
    rep2_first = 100 + SHIFT_PAGE004  # start of system 4 (repeat start, inferred from system boundary -- same inference method as the first repeat)
    rep2_ending1 = 106 + SHIFT_PAGE004
    rep2_ending2 = 107 + SHIFT_PAGE004
    print(f"Second repeat ending: start={rep2_first} ending1={rep2_ending1} ending2={rep2_ending2}")

    for part in new_score.parts:
        measures = {m.number: m for m in part.getElementsByClass("Measure")}
        m_start = measures.get(rep2_first)
        m_e1 = measures.get(rep2_ending1)
        m_e2 = measures.get(rep2_ending2)
        if not all([m_start, m_e1, m_e2]):
            raise RuntimeError("Missing expected measure numbers for 2nd repeat ending")
        m_start.leftBarline = m21.bar.Repeat(direction="start")
        m_e1.rightBarline = m21.bar.Repeat(direction="end")
        ending1 = m21.spanner.RepeatBracket([m_e1], number=1)
        ending2 = m21.spanner.RepeatBracket([m_e2], number=2)
        part.insert(0, ending1)
        part.insert(0, ending2)

    new_score.write("musicxml", fp=OUT_MUSICXML, makeNotation=False)
    print(f"Wrote {OUT_MUSICXML}")

    # --- regenerate MIDI with BOTH repeats expanded ---
    expanded = copy.deepcopy(new_score)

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
            "expandRepeats() produced a treble/bass measure-count divergence "
            f"({treble_count} vs {bass_count}) -- not safe to ship this MIDI."
        )

    expanded_score.write("midi", fp=OUT_MIDI, makeNotation=False)
    print(f"Wrote {OUT_MIDI} (both repeats expanded, {treble_count} measures)")


if __name__ == "__main__":
    main()

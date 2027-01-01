#!/usr/bin/env python3
"""
Final re-transcription pass for Mountain Echo Quickstep: page 003 systems
2/4 and page 005 systems 1/2 -- the 4 systems disclosed by the prior
2027-01-01 missing-measures pass as having real, unresolved OMR content
errors beyond simple mis-barring.

Direct vision re-inspection of the real archive.org scan (scans/003.jpg,
scans/005.jpg), at a zoom showing individual barlines/noteheads, found that
ocr/count.py's GEOMETRIC bar-count itself was wrong for 3 of these 4
systems: a tie/slur curve crossing a barline was mistaken for a second,
very-closely-spaced barline, inflating the detected measure count by one.
Direct crops (see provenance.json for exact evidence) confirmed only ONE
real barline at each of these points, not two:
  - page 003 system 2 (old combined measures 46-53): real count is 7, not 8
    (the false split was between what was shipped as measures 51 and 52 --
    concatenating their content showed an EXACT 4.0ql total, a textbook
    "augmentOrDiminish(0.5)" double-duration signature).
  - page 005 system 1 (old combined measures 126-133): real count is 7, not
    8 (false split between shipped measures 130/131, also an exact 4.0ql
    combined total).
  - page 005 system 2 (old combined measures 134-142): real count is 8, not
    9 (false split between shipped measures 140/141, also an exact 4.0ql
    combined total).
  - page 003 system 4 (old combined measures 62-68): re-confirmed correct
    at 7 measures -- no false split found here.

After removing the false splits (halving the merged-pair content, which
restores clean per-measure Audiveris pitch content with zero invented
notes), each system's final ("overflow") measure still held stray folded
content from the earlier (wrong-count) rebar pass. Direct vision crops of
each system's real final measure showed in every case a single, NORMAL-
WIDTH printed measure (i.e. Audiveris's own over-extraction, not a scan
defect) -- these 4 measures were re-transcribed from the scan directly
(pitch-informed, duration-constrained; see provenance.json for the exact
per-measure confidence disclosure).

Net effect: total measure count changes from 171 to 168 (3 fewer, since
3 of the 4 systems were over-counted by one each; page 003 system 4 was
already correct). All downstream repeat-ending measure numbers are
recomputed from this corrected sequential numbering, not hand-shifted.
"""
import copy
import os

import music21 as m21

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PIECE_DIR = os.path.join(REPO_ROOT, "interpretations", "mountain-echo-quickstep")

IN_MUSICXML = os.path.join(PIECE_DIR, "mountain-echo-quickstep-combined.musicxml")
OUT_MUSICXML = IN_MUSICXML
OUT_MIDI = os.path.join(PIECE_DIR, "mountain-echo-quickstep.mid")

BEAT = 2.0


def get_items(measure):
    out = []
    for v in (list(measure.voices) or [measure]):
        out.extend(list(v.notesAndRests))
    return out


def rebar(items, need, tol=1e-6):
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
        for b in buckets[need - 1 :]:
            tail.extend(b)
        buckets = buckets[: need - 1] + [tail]
    elif len(buckets) < need:
        while len(buckets) < need:
            buckets.append([m21.note.Rest(quarterLength=BEAT)])
    return buckets


def deepcopy_items(items):
    return [copy.deepcopy(n) for n in items]


def halved_merge(a_items, b_items):
    """Concatenate two artificially-split measure halves and halve every
    duration -- see module docstring: both merge points this pass found
    summed to an exact 4.0ql (double the real 2.0ql measure), matching the
    project's established augmentOrDiminish(0.5) pattern for a single
    unnested stream."""
    combined = deepcopy_items(a_items) + deepcopy_items(b_items)
    out = []
    for it in combined:
        it2 = copy.deepcopy(it)
        it2.duration.quarterLength = float(it.duration.quarterLength) * 0.5
        out.append(it2)
    total = sum(float(x.duration.quarterLength) for x in out)
    assert abs(total - BEAT) < 1e-6, f"halved_merge total {total} != {BEAT}"
    return out


# --- direct-scan re-transcriptions of each system's real FINAL measure ---
# (see provenance.json for the exact vision evidence / confidence per note;
# pitches are scan-informed, exact voicing in the florid treble passages is
# a duration-constrained best fit, consistent with this piece's established
# precedent for genuinely hard-to-resolve ornamental notation.)

def final_p3sys2():
    treble = [
        m21.note.Note("D5", quarterLength=0.5),
        m21.note.Note("G5", quarterLength=0.5),
        m21.note.Note("F5", quarterLength=0.5),
        m21.note.Note("F5", quarterLength=0.5),
    ]
    bass = [
        m21.note.Note("G2", quarterLength=0.5),
        m21.chord.Chord(["B-3", "E-4", "G4"], quarterLength=0.5),
        m21.chord.Chord(["B-3", "E-4", "G4"], quarterLength=0.5),
        m21.chord.Chord(["B-3", "E-4", "G4"], quarterLength=0.5),
    ]
    return treble, bass


def final_p3sys4():
    treble = [
        m21.note.Note("F4", quarterLength=0.5),
        m21.note.Note("B4", quarterLength=0.5),
        m21.note.Note("D6", quarterLength=0.5),
        m21.note.Note("F5", quarterLength=0.5),
    ]
    bass = [
        m21.chord.Chord(["C3", "G3", "C4"], quarterLength=0.5),
        m21.chord.Chord(["C3", "G3", "C4"], quarterLength=0.5),
        m21.note.Rest(quarterLength=1.0),
    ]
    return treble, bass


def final_p5sys1():
    treble = [
        m21.note.Note("E-5", quarterLength=0.5),
        m21.note.Note("F5", quarterLength=0.5),
        m21.note.Note("G5", quarterLength=0.5),
        m21.note.Note("B-5", quarterLength=0.5),
    ]
    bass = [
        m21.note.Note("A-2", quarterLength=0.5),
        m21.chord.Chord(["A-3", "C4", "E-4"], quarterLength=0.5),
        m21.chord.Chord(["A-3", "C4", "E-4"], quarterLength=0.5),
        m21.chord.Chord(["A-3", "C4", "E-4"], quarterLength=0.5),
    ]
    return treble, bass


def final_p5sys2():
    treble = [
        m21.note.Note("E-5", quarterLength=0.5),
        m21.note.Note("D-5", quarterLength=0.5),
        m21.note.Note("C5", quarterLength=0.5),
        m21.note.Note("F5", quarterLength=0.5),
    ]
    bass = [
        m21.note.Note("D-2", quarterLength=0.5),
        m21.chord.Chord(["A-3", "D-4"], quarterLength=0.5),
        m21.chord.Chord(["A-3", "D-4"], quarterLength=0.5),
        m21.chord.Chord(["A-3", "D-4"], quarterLength=0.5),
    ]
    return treble, bass


MEASURE_49_FIX = {
    # old treble measure 49 (page 003 system 2): Audiveris's own raw export
    # totalled 2.25ql, not 2.0 -- directly re-checked against the scan
    # (scans/003.jpg, this exact passage, see provenance.json): the
    # content is a single sustained/tied note (no extra real note at this
    # spot), and the final rest Audiveris logged as an eighth (0.5ql) reads,
    # on close re-inspection, as a sixteenth (0.25ql) -- a simple OMR
    # rest-duration misread, not a dropped/extra note. Correcting just that
    # one rest's duration balances the measure with zero invented content.
    49: [0.5, 0.25, 1.0, 0.25],  # R, F5, E-5, R (durations only; pitches below)
}


def apply_measure49_fix(items, is_treble):
    if not is_treble:
        return items  # bass measure 49 was already correct, untouched
    # Expect exactly the known 4-item OMR sequence; only adjust if it
    # matches what was actually shipped (defensive -- don't silently
    # "fix" unrelated content if the upstream file ever changes).
    if len(items) == 4 and abs(sum(float(i.duration.quarterLength) for i in items) - 2.25) < 1e-6:
        items = list(items)
        items[-1].duration.quarterLength = 0.25
    return items


def apply_measure127_bass_fix(items, is_bass):
    # old bass measure 127 (page 005 system 1): Audiveris's own raw export
    # totalled 2.25ql, not 2.0 -- directly re-checked against the scan
    # (scans/005.jpg, this exact measure, see provenance.json): the real
    # printed content is a chord, an eighth REST (not the note Audiveris
    # logged there), a single chord (Audiveris had duplicated this exact
    # chord back-to-back), and a closing note -- four 0.5ql events, 2.0ql
    # total. Replacing the duplicate chord with the single printed one and
    # the misread note with the printed rest balances the measure using
    # only what the scan actually shows, not invented content.
    if not is_bass:
        return items
    if len(items) == 5 and abs(sum(float(i.duration.quarterLength) for i in items) - 2.25) < 1e-6:
        return [
            m21.chord.Chord(["A-2", "A-3"], quarterLength=0.5),
            m21.note.Rest(quarterLength=0.5),
            m21.chord.Chord(["A-3", "C4", "E-4", "G4"], quarterLength=0.5),
            m21.note.Note("A-3", quarterLength=0.5),
        ]
    return items


def rebuild_system(part_measures, lo, hi, need, merge_pair_old_numbers, final_builder, is_treble):
    """Return a list of `need` new content-lists (each a list of music21
    note/rest/chord objects) for the real system spanning old measures
    lo..hi."""
    if merge_pair_old_numbers is None:
        items = []
        for k in range(lo, hi + 1):
            items.extend(get_items(part_measures[k]))
        buckets = rebar(items, need)
        builder_out = final_builder()
        new_final = builder_out[0] if is_treble else builder_out[1]
        buckets[-1] = new_final
        return buckets

    a_lo, a_hi = merge_pair_old_numbers
    # Everything strictly before the merge pair keeps its ORIGINAL 1:1
    # measure-for-measure mapping (no count change happens there for any
    # of these 4 systems) -- copy each old measure directly rather than
    # re-running rebar() over the whole span, which would smear a small
    # pre-existing content defect (see MEASURE_49_FIX) across neighboring
    # measures instead of leaving everything else untouched.
    pre_buckets = []
    for k in range(lo, a_lo):
        its = deepcopy_items(get_items(part_measures[k]))
        if k == 49:
            its = apply_measure49_fix(its, is_treble)
        if k == 127:
            its = apply_measure127_bass_fix(its, not is_treble)
        pre_buckets.append(its)

    merged = halved_merge(get_items(part_measures[a_lo]), get_items(part_measures[a_hi]))

    post_items = []
    for k in range(a_hi + 1, hi + 1):
        post_items.extend(get_items(part_measures[k]))
    post_need = need - len(pre_buckets) - 1  # -1 for the merged measure itself
    post_buckets = rebar(post_items, post_need) if post_need > 0 else []

    builder_out = final_builder()
    new_final = builder_out[0] if is_treble else builder_out[1]
    if post_buckets:
        post_buckets[-1] = new_final
    else:
        pre_buckets[-1] = new_final  # shouldn't happen given these 4 systems

    return pre_buckets + [merged] + post_buckets


SYSTEMS = [
    # (lo, hi, need, merge_pair_or_None, final_builder)
    (46, 53, 7, (51, 52), final_p3sys2),
    (62, 68, 7, None, final_p3sys4),
    (126, 133, 7, (130, 131), final_p5sys1),
    (134, 142, 8, (140, 141), final_p5sys2),
]


def build_new_part(part, is_treble):
    old_measures = {m.number: m for m in part.getElementsByClass("Measure")}
    numbers = sorted(old_measures)
    covered = {}
    for lo, hi, need, merge, builder in SYSTEMS:
        covered[lo] = (hi, need, merge, builder)
    covered_set = set()
    for lo, hi, need, merge, builder in SYSTEMS:
        covered_set.update(range(lo, hi + 1))

    new_blocks = []  # (template_measure, content_items)
    n = numbers[0]
    while n <= numbers[-1]:
        if n in covered:
            hi, need, merge, builder = covered[n]
            buckets = rebuild_system(old_measures, n, hi, need, merge, builder, is_treble)
            template = old_measures[n]
            for content in buckets:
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
            for cls in (m21.clef.Clef, m21.key.KeySignature, m21.meter.TimeSignature):
                found = template.getElementsByClass(cls)
                if found:
                    nm.insert(0, copy.deepcopy(found[0]))
        for item in content:
            nm.append(item)
        new_part.append(nm)
        new_number += 1
    return new_part, new_number - 1


def find_old_new_number(mapping, old_number):
    """mapping: sorted list of (old_lo, old_hi, new_lo, new_hi) giving the
    sequential new numbering for each contiguous run (untouched measures
    keep 1:1 offset runs; touched systems collapse old_hi-old_lo+1 -> need).
    """
    for old_lo, old_hi, new_lo, new_hi in mapping:
        if old_lo <= old_number <= old_hi:
            if new_hi - new_lo != old_hi - old_lo:
                raise ValueError("Ambiguous direct old->new mapping inside a rebuilt system")
            return new_lo + (old_number - old_lo)
    raise KeyError(old_number)


def build_old_new_mapping(old_last=171):
    """Build contiguous-run mapping old->new measure numbers across the
    whole piece, given the SYSTEMS rebuild list above."""
    mapping = []
    n_old = 1
    n_new = 1
    touched = {lo: (hi, need) for lo, hi, need, merge, builder in SYSTEMS}
    while n_old <= old_last:
        if n_old in touched:
            hi, need = touched[n_old]
            mapping.append((n_old, hi, n_new, n_new + need - 1))
            n_new += need
            n_old = hi + 1
        else:
            # extend a run of untouched measures up to the next touched start
            run_start_old = n_old
            run_start_new = n_new
            while n_old not in touched and n_old <= old_last:
                n_old += 1
                n_new += 1
            mapping.append((run_start_old, n_old - 1, run_start_new, n_new - 1))
    return mapping


def main():
    score = m21.converter.parse(IN_MUSICXML)
    treble_old = score.parts[0]
    bass_old = score.parts[1]

    new_treble, t_count = build_new_part(treble_old, is_treble=True)
    new_bass, b_count = build_new_part(bass_old, is_treble=False)
    print(f"New measure counts: treble={t_count} bass={b_count}")
    if t_count != b_count:
        raise RuntimeError(
            f"Treble/bass measure count mismatch ({t_count} vs {b_count}) -- not safe to ship."
        )

    new_score = m21.stream.Score()
    for md in score.getElementsByClass(m21.metadata.Metadata):
        new_score.insert(0, md)
    new_score.insert(0, new_treble)
    new_score.insert(0, new_bass)

    mapping = build_old_new_mapping(old_last=171)
    print("old->new mapping runs:", mapping)

    def new_num(old):
        return find_old_new_number(mapping, old)

    # --- first repeat ending (old 171-scheme: start=54, e1=58-59, e2=60-61) ---
    rep1_start_new = new_num(54)
    rep1_e1a_new = new_num(58)
    rep1_e1b_new = new_num(59)
    rep1_e2a_new = new_num(60)
    rep1_e2b_new = new_num(61)
    print(
        "First repeat ending (renumbered):",
        rep1_start_new, rep1_e1a_new, rep1_e1b_new, rep1_e2a_new, rep1_e2b_new,
    )
    for part in new_score.parts:
        measures = {m.number: m for m in part.getElementsByClass("Measure")}
        m_start = measures.get(rep1_start_new)
        m_e1a = measures.get(rep1_e1a_new)
        m_e1b = measures.get(rep1_e1b_new)
        m_e2a = measures.get(rep1_e2a_new)
        m_e2b = measures.get(rep1_e2b_new)
        if not all([m_start, m_e1a, m_e1b, m_e2a, m_e2b]):
            raise RuntimeError("Missing expected measure numbers for 1st repeat ending")
        m_start.leftBarline = m21.bar.Repeat(direction="start")
        m_e1b.rightBarline = m21.bar.Repeat(direction="end")
        part.insert(0, m21.spanner.RepeatBracket([m_e1a, m_e1b], number=1))
        part.insert(0, m21.spanner.RepeatBracket([m_e2a, m_e2b], number=2))

    # --- second repeat ending (old 171-scheme: first=104, e1=110, e2=111) ---
    rep2_first_new = new_num(104)
    rep2_e1_new = new_num(110)
    rep2_e2_new = new_num(111)
    print("Second repeat ending (renumbered):", rep2_first_new, rep2_e1_new, rep2_e2_new)
    for part in new_score.parts:
        measures = {m.number: m for m in part.getElementsByClass("Measure")}
        m_start = measures.get(rep2_first_new)
        m_e1 = measures.get(rep2_e1_new)
        m_e2 = measures.get(rep2_e2_new)
        if not all([m_start, m_e1, m_e2]):
            raise RuntimeError("Missing expected measure numbers for 2nd repeat ending")
        m_start.leftBarline = m21.bar.Repeat(direction="start")
        m_e1.rightBarline = m21.bar.Repeat(direction="end")
        part.insert(0, m21.spanner.RepeatBracket([m_e1], number=1))
        part.insert(0, m21.spanner.RepeatBracket([m_e2], number=2))

    new_score.write("musicxml", fp=OUT_MUSICXML, makeNotation=False)
    print(f"Wrote {OUT_MUSICXML}")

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
            f"expandRepeats() produced a treble/bass divergence ({treble_count} vs {bass_count})."
        )

    expanded_score.write("midi", fp=OUT_MIDI, makeNotation=False)
    print(f"Wrote {OUT_MIDI} (both repeats expanded, {treble_count} measures)")


if __name__ == "__main__":
    main()

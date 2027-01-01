#!/usr/bin/env python3
"""
Combine Gramercy Park Polka's 2 per-page Audiveris MusicXML exports
(interpretations/gramercy-park-polka/omr/001.musicxml,
interpretations/gramercy-park-polka/omr/002.musicxml) into one
continuous, two-part (treble/bass) piano score, and derive
gramercy-park-polka.mid (written, no repeats expanded) and
gramercy-park-polka-repeats-expanded.mid from it.

Structure (confirmed by direct vision inspection of both scan pages,
see provenance.json): page 1 is a single continuous section (23
measures) ending "Fine." Page 2 (25 measures) is a second section that
modulates through a simple repeat (Audiveris itself detected a
<repeat direction="forward"> near its own local measure 2 and a
<repeat direction="backward"> partway through, plus a genuine 1st/2nd
ending pair near its close -- all independently confirmed present on
the scan image), ending "D.C. al fine" -- i.e. the piece repeats from
the very top of page 1 through to the "Fine" marking at the end of
page 1 (which is the LAST measure of page 1, so the D.C. replays page
1 in its entirety).

Key signature: Eb major (3 flats, fifths=-3) on every system of both
pages, confirmed directly by vision inspection of the first system of
each page (see provenance.json). Audiveris's own per-page export
reported a few spurious single-measure glitches disagreeing with this
(page 1 measures 12-16 read fifths=-2; page 2 measure 1 read
fifths=-4) -- both staves of a page agree with each other on these
glitches (so it is not a treble/bass mixup), but they contradict every
neighboring measure and the direct vision check of the printed scan,
so they are corrected back to -3 uniformly, per the pipeline's
established "known glitch" pattern (see docs/pipeline-guide.md and
Climax Galop's history).

Time signature: 2/4 throughout (vision-confirmed on page 1's first
system; not reprinted on every page of period engravings, but nothing
on either page suggests a change).

This piece has only ONE Audiveris part id ("P1") per page, with two
staves (P1-Staff1 = treble, P1-Staff2 = bass) -- unlike some other
pieces in this project, there is no multi-"Voice"/dummy-part
ambiguity to resolve here, so measures are taken straight from each
staff in order.

Usage:
    python3 ocr/combine-musicxml-gramercy-park-polka.py
Reads from and writes to interpretations/gramercy-park-polka/ (paths below).
"""

import copy
import os

import music21 as m21

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PIECE_DIR = os.path.join(REPO_ROOT, "interpretations", "gramercy-park-polka")
OMR_DIR = os.path.join(PIECE_DIR, "omr")

OUT_MUSICXML = os.path.join(PIECE_DIR, "gramercy-park-polka-combined.musicxml")
OUT_MIDI = os.path.join(PIECE_DIR, "gramercy-park-polka.mid")
OUT_MIDI_REPEAT = os.path.join(PIECE_DIR, "gramercy-park-polka-repeats-expanded.mid")

TEMPO_BPM = 112  # not printed on the source scan; moderate polka tempo,
                   # same convention used throughout this project when no
                   # tempo marking is printed
CORRECT_FIFTHS = -3  # Eb major, 3 flats -- vision-confirmed on page 1
                      # systems 1 and 4, and on every system of page 2
                      # (measures 1-11, 17-23, and all of page 2).
TRIO_FIFTHS = -2  # Bb major, 2 flats -- vision-confirmed directly: the
                   # scan's page 1, system 3 (measures 12-16) genuinely
                   # prints only 2 flats, NOT 3. Audiveris's own raw OMR
                   # export already read this correctly (fifths=-2 for
                   # exactly these 5 measures); an earlier version of
                   # this script wrongly "corrected" it back to -3 as if
                   # it were one of Audiveris's known single-measure key
                   # glitches (see docs/pipeline-guide.md) -- it is not;
                   # it is a real, printed modulation. Caught during a
                   # local Astra (codex exec) independent review
                   # 2027-01-01 and confirmed directly against the scan
                   # (see provenance.json) before trusting it.
PAGES = ["001", "002"]


def load_page_staves(page):
    path = os.path.join(OMR_DIR, f"{page}.musicxml")
    s = m21.converter.parse(path)
    parts = list(s.parts)
    assert len(parts) == 2, f"expected 2 staves on page {page}, got {len(parts)}"
    treble, bass = parts[0], parts[1]
    return treble, bass


def clean_measure_inplace(measure, new_number, force_key=None, force_time=None):
    """Modify a measure object IN PLACE (no deepcopy here -- the caller
    already deep-copied the whole enclosing Part once, up front, which
    is what keeps any RepeatBracket spanner's reference to this exact
    measure object intact; deep-copying again per-measure would silently
    drop that spanner linkage, which is exactly the bug this function
    replaced -- see module history / provenance.json)."""
    measure.number = new_number
    for el in list(measure.getElementsByClass("PageLayout")) + list(
        measure.getElementsByClass("SystemLayout")
    ):
        measure.remove(el)
    # OSMD refuses to render the WHOLE page (a single uncaught JS error
    # replaces the entire notation area) if even one note anywhere has
    # both a Beam and a duration.type of quarter-or-longer -- checked by
    # duration.type string, NOT raw quarterLength >= 1.0 (a tuplet note
    # can correctly have quarterLength < 1.0 while Audiveris's export
    # still mislabels its duration.type as 'quarter'). Found directly on
    # this piece (bass, measure 32, a 2/3-quarterLength tuplet note with
    # a leftover start-beam and duration.type='quarter') via a live
    # browser check, not console errors -- OSMD renders this error as
    # page TEXT, not a JS exception, so always load the real player page
    # after combining, don't rely on an empty console-errors array alone.
    bad_types = {"quarter", "half", "whole", "breve", "longa", "complex"}
    for n in measure.recurse().notes:
        if n.beams and len(n.beams) > 0 and n.duration.type in bad_types:
            n.beams = m21.beam.Beams()
    # Normalize/strip key signatures -- correct any spurious OMR glitch
    # back to the vision-confirmed printed key (see module docstring).
    for el in list(measure.getElementsByClass("KeySignature")):
        measure.remove(el)
    if force_key is not None:
        measure.insert(0, m21.key.KeySignature(force_key))
    for el in list(measure.getElementsByClass("TimeSignature")):
        measure.remove(el)
    if force_time is not None:
        measure.insert(0, m21.meter.TimeSignature(force_time))
    return measure


def build_part(staves_by_page, clef):
    """Deep-copy each page's whole Part ONCE (preserving its internal
    RepeatBracket spanners, which reference specific Measure objects by
    identity), renumber/clean its measures in place, then append those
    same measure objects (and that page's spanners) into one combined
    Part -- never deep-copying a measure again afterward, so spanner
    references stay valid."""
    part = m21.stream.Part()
    part.insert(0, clef)
    new_number = 1
    for page_idx, page in enumerate(PAGES):
        staff_copy = copy.deepcopy(staves_by_page[page])
        measures = list(staff_copy.getElementsByClass("Measure"))
        for i, meas in enumerate(measures):
            force_key = None
            force_time = None
            if page_idx == 0 and i == 0:
                force_key, force_time = CORRECT_FIFTHS, "2/4"
            elif page_idx == 0 and i == 11:  # measure 12: Trio modulation
                force_key = TRIO_FIFTHS
            elif page_idx == 0 and i == 16:  # measure 17: back to Eb
                force_key = CORRECT_FIFTHS
            elif page_idx == 1 and i == 0:
                force_key = CORRECT_FIFTHS
            clean_measure_inplace(meas, new_number, force_key, force_time)
            part.append(meas)
            new_number += 1
        for sp in staff_copy.getElementsByClass(m21.spanner.RepeatBracket):
            part.insert(0, sp)

    # Audiveris's own export encodes the 1st-ending measure's CLOSING
    # double-bar as a plain (non-repeat-semantic) Barline -- the 1st/2nd
    # ending RepeatBracket spanners come through fine, but without an
    # actual backward <repeat> at the end of the 1st ending,
    # music21's expandRepeats() can't find the partner for the forward
    # repeat a few measures earlier and refuses the whole stream
    # ("badly formed repeats"). Fix: the measure carrying ending
    # bracket #1 (the "1st" ending) gets its right barline replaced
    # with an explicit backward Repeat -- this matches what the scan
    # actually shows (a 1st-ending close is always also the repeat
    # point back to the preceding forward repeat, a standard printed-
    # music convention, confirmed by vision inspection of this exact
    # system on the scan; see provenance.json).
    for sp in part.getElementsByClass(m21.spanner.RepeatBracket):
        if sp.number in ("1", 1):
            for m in sp.getSpannedElements():
                m.rightBarline = m21.bar.Repeat(direction="end")
    return part


def main():
    treble_pages, bass_pages = {}, {}
    for page in PAGES:
        treble, bass = load_page_staves(page)
        treble_pages[page] = treble
        bass_pages[page] = bass

    treble_part = build_part(treble_pages, m21.clef.TrebleClef())
    bass_part = build_part(bass_pages, m21.clef.BassClef())
    treble_part.id = "Treble"
    bass_part.id = "Bass"
    treble_part.partName = "Piano (treble)"
    bass_part.partName = "Piano (bass)"

    score = m21.stream.Score()
    score.insert(0, treble_part)
    score.insert(0, bass_part)

    # Written (display) score -- repeat barlines/endings render once,
    # normally, via OSMD in the player.
    score.write("musicxml", fp=OUT_MUSICXML)
    print(f"Wrote {OUT_MUSICXML}")

    # music21's own write("midi") calls expandRepeats() internally
    # (streamHierarchyToMidiTracks -> prepareStreamForMidi) -- for the
    # plain "written" MIDI we deliberately want it to just play straight
    # through ONCE (the repeat-expanded file below is where the real
    # repeat/D.C. structure gets played), so strip every repeat barline
    # and ending bracket from a throwaway copy before this write call.
    written = m21.converter.parse(OUT_MUSICXML)
    for p in written.parts:
        p.insert(0, m21.tempo.MetronomeMark(number=TEMPO_BPM))
        for m in p.getElementsByClass("Measure"):
            if isinstance(m.leftBarline, m21.bar.Repeat):
                m.leftBarline = None
            if isinstance(m.rightBarline, m21.bar.Repeat):
                m.rightBarline = None
        for sp in list(p.getElementsByClass(m21.spanner.RepeatBracket)):
            p.remove(sp)
    written.write("midi", fp=OUT_MIDI)
    print(f"Wrote {OUT_MIDI}")

    # Repeat-expanded score for audio only -- physically duplicates the
    # repeated measures so the MIDI actually plays the repeat and the
    # D.C. al fine, rather than silently stopping at the written Fine.
    # music21's expandRepeats() only expands simple <repeat> barlines
    # (the forward/backward pair Audiveris detected inside page 2's
    # own data, with its genuine 1st/2nd ending pair); it does NOT
    # understand a "D.C. al fine" TEXT direction (not a <repeat>
    # element), so the D.C. al fine is expanded manually below by
    # re-appending a fresh copy of page 1's measures after the
    # (already repeat-expanded) page 2 material.
    # Repeat-expanded score for audio only -- physically duplicates the
    # repeated measures so the MIDI actually plays the repeat and the
    # D.C. al fine, rather than silently stopping at the written Fine.
    # music21's expandRepeats() only expands simple <repeat> barlines
    # (the forward/backward pair Audiveris detected inside page 2's
    # own data, with its genuine 1st/2nd ending pair); it does NOT
    # understand a "D.C. al fine" TEXT direction (not a <repeat>
    # element), so the D.C. al fine is expanded manually below by
    # re-appending a fresh copy of page 1's measures after the
    # (already repeat-expanded) page 2 material.
    #
    # As in build_part() above: deep-copy each PAGE-SCOPED slice of the
    # part ONCE (so its spanners stay correctly linked to its own
    # measure objects), not measure-by-measure -- expandRepeats() needs
    # those RepeatBracket spanners intact to find the 1st/2nd endings.
    page1_len = 23
    expanded = m21.stream.Score()
    for part in score.parts:
        all_measures = list(part.getElementsByClass("Measure"))
        p1_measures = all_measures[:page1_len]
        p2_measures = all_measures[page1_len:]
        p2_brackets = list(part.getElementsByClass(m21.spanner.RepeatBracket))

        page1_stream = m21.stream.Part()
        page1_stream_src = copy.deepcopy(
            m21.stream.Part(p1_measures, keepOriginalOffsets=True)
        )
        for m in page1_stream_src.getElementsByClass("Measure"):
            page1_stream.append(m)

        page2_src = copy.deepcopy(
            m21.stream.Part(p2_measures + p2_brackets, keepOriginalOffsets=True)
        )
        page2_stream = m21.stream.Part()
        for m in page2_src.getElementsByClass("Measure"):
            page2_stream.append(m)
        for sp in page2_src.getElementsByClass(m21.spanner.RepeatBracket):
            page2_stream.insert(0, sp)
        page2_expanded = page2_stream.expandRepeats()

        new_part = m21.stream.Part()
        new_part.id = part.id
        new_part.partName = part.partName
        n = 1
        for m in page1_stream.getElementsByClass("Measure"):
            mm = copy.deepcopy(m)
            mm.number = n
            new_part.append(mm)
            n += 1
        for m in page2_expanded.getElementsByClass("Measure"):
            mm = copy.deepcopy(m)
            mm.number = n
            new_part.append(mm)
            n += 1
        # D.C. al fine: replay page 1 again, in full, to its own Fine
        # (the last measure of page 1).
        for m in page1_stream.getElementsByClass("Measure"):
            mm = copy.deepcopy(m)
            mm.number = n
            new_part.append(mm)
            n += 1
        expanded.insert(0, new_part)

    for p in expanded.parts:
        p.insert(0, m21.tempo.MetronomeMark(number=TEMPO_BPM))
        # This part is already manually, fully expanded (repeats AND
        # the D.C. al fine) -- strip any leftover repeat-type barlines
        # / ending brackets so music21's own write("midi") (which tries
        # its own automatic expandRepeats() internally, see the
        # `written` block above) doesn't re-attempt expansion on an
        # already-flattened stream and fail on the now-duplicated,
        # no-longer-paired repeat markings.
        for m in p.getElementsByClass("Measure"):
            if isinstance(m.leftBarline, m21.bar.Repeat):
                m.leftBarline = None
            if isinstance(m.rightBarline, m21.bar.Repeat):
                m.rightBarline = None
        for sp in list(p.getElementsByClass(m21.spanner.RepeatBracket)):
            p.remove(sp)
    expanded.write("midi", fp=OUT_MIDI_REPEAT)
    print(f"Wrote {OUT_MIDI_REPEAT}")


if __name__ == "__main__":
    main()

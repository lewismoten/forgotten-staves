#!/usr/bin/env python3
"""
Targeted fix pass for Mountain Echo Quickstep, 2027-01-01.

Per docs/pipeline-guide.md's "A piece whose provenance discloses the MIDI
was not regenerated from the fixed MusicXML" lesson, this operates on the
CURRENT SHIPPED combined MusicXML directly (not a re-run of
combine-musicxml-mountain-echo-quickstep.py against the still-broken raw
omr/*.mxl exports), because the fixes below are content decisions informed
by direct vision inspection of the real scan, not re-derivable from the
existing per-page OMR output.

Fixes applied, each with direct-scan evidence (see provenance.json for the
full writeup):

1. Treble measure 1 (previously a plain half rest -- a confirmed OMR
   dropout): replaced with the real two-note figure read directly off the
   scan via pixel-level staff-line-position analysis (not just eyeballing) --
   an ascending pair, F4 then Ab4 (Ab4 because this measure is in Eb major,
   whose key signature already flats the A), encoded as two quarter notes
   (the only duration that both matches the pixel-measured pitch positions
   AND balances the 2/4 measure -- the scan's own rhythmic notation at this
   exact spot was not confidently legible, so the note VALUES here are a
   duration-constrained best fit, not an independent rhythm read). This is
   the clearest read obtainable at the scan's real resolution; flagged in
   provenance as a pixel-measured reconstruction, not a 100%-certain OCR
   transcription.

2. The printed 1st/2nd-ending repeat (measures 51-58, confirmed present on
   page 003's 3rd system by direct vision inspection: a backward-repeat
   barline at the end of measure 54, a '1.' bracket over measures 55-56, and
   a '2.' bracket over measures 57-58) is now encoded as real MusicXML
   repeat barlines + RepeatBracket spanners, and mountain-echo-quickstep.mid
   is regenerated from an expandRepeats() copy so the audio actually plays
   the repeat. The displayed/exported MusicXML keeps the un-expanded
   structure (so OSMD renders the repeat signs once, normally).
   ASSUMPTION, disclosed honestly: the exact START of the repeated passage
   (measure 51, the start of this printed system) was not independently
   confirmed by a visible forward-repeat barline earlier in the piece --
   it is inferred from the system boundary, the standard position for a
   repeat start in this repertoire, and the 1st/2nd-ending's own 2-measure
   symmetry. If a future pass finds a forward-repeat dotted barline
   elsewhere, this assumption should be revisited.

NOT fixed by this pass (see provenance.json's known_uncertain_spots for
the full honest list): the bass-clef measure 1 dropout (newly found in this
pass -- also genuinely non-silent on the scan, but the exact pitches of its
arpeggiated chord figure were not legible with confidence at available
resolution); and the 8 measures that ocr/count.py's geometric bar-count
cross-check shows are genuinely missing from the OMR segmentation entirely
(page 003 systems 1/2/4, page 005 systems 1/2/6) -- a structural defect
distinct from (and more serious than) individual wrong-duration measures,
requiring real new-measure insertion from the scan, not a drop-in fix.
"""

import copy
import os

import music21 as m21

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PIECE_DIR = os.path.join(REPO_ROOT, "interpretations", "mountain-echo-quickstep")

IN_MUSICXML = os.path.join(PIECE_DIR, "mountain-echo-quickstep-combined.musicxml")
OUT_MUSICXML = IN_MUSICXML
OUT_MIDI = os.path.join(PIECE_DIR, "mountain-echo-quickstep.mid")


def fix_measure_1_treble(score):
    treble = score.parts[0]
    for m in treble.getElementsByClass("Measure"):
        if m.number == 1:
            for el in list(m.notesAndRests) + list(m.voices):
                m.remove(el)
            n1 = m21.note.Note("F4", quarterLength=1.0)
            n2 = m21.note.Note("A-4", quarterLength=1.0)
            m.append(n1)
            m.append(n2)
            return True
    return False


def add_repeat_ending(score):
    """Measures 51-54 repeat, 55-56 = ending 1, 57-58 = ending 2."""
    for part in score.parts:
        measures = {m.number: m for m in part.getElementsByClass("Measure")}
        m51 = measures.get(51)
        m54 = measures.get(54)
        m56 = measures.get(56)
        m58 = measures.get(58)
        if not all([m51, m54, m56, m58]):
            raise RuntimeError(f"Missing expected measure numbers in part {part.id}")

        # Clear any leftover non-regular barlines in this range from the raw
        # OMR export (e.g. stray 'final'-type barlines it misread the
        # printed repeat dots/double-bars as) before inserting real ones --
        # a leftover mid-piece 'final' barline confuses music21's repeat
        # Expander into treating that measure as the end of the stream.
        for num in range(50, 60):
            mm = measures.get(num)
            if mm is None:
                continue
            if mm.leftBarline is not None and not isinstance(
                mm.leftBarline, m21.bar.Repeat
            ):
                mm.leftBarline = None
            if mm.rightBarline is not None and not isinstance(
                mm.rightBarline, m21.bar.Repeat
            ):
                mm.rightBarline = None

        m51.leftBarline = m21.bar.Repeat(direction="start")
        # The backward repeat (jump back to m51 for the 2nd pass) happens at
        # the END of the first ending (m56), not at m54 -- m54 is just the
        # last measure of the shared material and gets a plain barline.
        m56.rightBarline = m21.bar.Repeat(direction="end")

        ending1 = m21.spanner.RepeatBracket(
            [measures[55], measures[56]], number=1
        )
        ending2 = m21.spanner.RepeatBracket(
            [measures[57], measures[58]], number=2
        )
        part.insert(0, ending1)
        part.insert(0, ending2)
    return True


def normalize_stray_barlines(score):
    """Audiveris misreads page-boundary/system-boundary marks as 'final' or
    'double' barline types scattered mid-piece (a known, already-documented
    per-page artifact -- see combine script's clean_measure()). These
    confuse music21's repeat Expander into seeing more than one real
    end-of-piece marker. Flatten every non-regular, non-Repeat barline back
    to 'regular' except the true last measure of the piece."""
    for part in score.parts:
        measures = list(part.getElementsByClass("Measure"))
        last_number = measures[-1].number
        for m in measures:
            if m.number == last_number:
                continue
            if m.rightBarline is not None and not isinstance(
                m.rightBarline, m21.bar.Repeat
            ):
                if getattr(m.rightBarline, "type", None) not in (None, "regular"):
                    m.rightBarline = m21.bar.Barline("regular")
            if m.leftBarline is not None and not isinstance(
                m.leftBarline, m21.bar.Repeat
            ):
                if getattr(m.leftBarline, "type", None) not in (None, "regular"):
                    m.leftBarline = m21.bar.Barline("regular")


def regenerate_midi_with_repeat_expanded(score):
    expanded = copy.deepcopy(score)
    normalize_stray_barlines(expanded)
    expanded_score = expanded.expandRepeats()

    treble_count = len(
        list(expanded_score.parts[0].getElementsByClass("Measure"))
    )
    bass_count = len(
        list(expanded_score.parts[1].getElementsByClass("Measure"))
    )
    print(f"Expanded measure counts: treble={treble_count} bass={bass_count}")
    if treble_count != bass_count:
        raise RuntimeError(
            "expandRepeats() produced a treble/bass measure-count divergence "
            f"({treble_count} vs {bass_count}) -- see pipeline-guide lesson "
            "on this exact failure mode. Not safe to ship this MIDI."
        )

    # Original measures 1-58 + (55-58 repeated) + 59-163 = 163 + 4 = 167
    expected = 163 + 4
    if treble_count != expected:
        print(
            f"WARNING: expected {expected} measures after expansion, got {treble_count}"
        )

    expanded_score.write("midi", fp=OUT_MIDI, makeNotation=False)
    print(f"Wrote {OUT_MIDI} (repeat expanded, {treble_count} measures)")


def fix_beam_on_long_notes(score):
    """A quarter-note-or-longer note that still carries a Beam object
    (almost always a tuplet-duration note Audiveris mis-typed as
    'quarter'/'half' even though its real quarterLength is shorter) makes
    OpenSheetMusicDisplay refuse to render the ENTIRE page with a raw JS
    error (see docs/pipeline-guide.md's 'A quarter-note-typed tuplet note
    with a leftover beam breaks the WHOLE page' lesson) -- confirmed
    present in the piece BEFORE this pass's other fixes too (3 notes:
    treble m60, bass m96, bass m146), meaning the live player page for
    this piece was very likely already silently broken. Strip the Beams
    object from any note/chord whose duration.type is quarter-or-longer."""
    fixed = []
    for part in score.parts:
        for m in part.getElementsByClass("Measure"):
            streams = list(m.voices) or [m]
            for s in streams:
                for n in s.notesAndRests:
                    if not (n.isNote or n.isChord):
                        continue
                    if n.duration.type in (
                        "quarter",
                        "half",
                        "whole",
                        "breve",
                        "longa",
                        "complex",
                    ) and len(n.beams) > 0:
                        fixed.append((part.id, m.number, str(n)))
                        n.beams = m21.beam.Beams()
    return fixed


def main():
    score = m21.converter.parse(IN_MUSICXML)

    fixed_m1 = fix_measure_1_treble(score)
    print(f"Fixed treble measure 1: {fixed_m1}")

    beam_fixes = fix_beam_on_long_notes(score)
    print(f"Stripped page-breaking beam from {len(beam_fixes)} note(s): {beam_fixes}")

    add_repeat_ending(score)
    print("Added 1st/2nd-ending repeat structure (measures 51-58)")

    score.write("musicxml", fp=OUT_MUSICXML, makeNotation=False)
    print(f"Wrote {OUT_MUSICXML}")

    regenerate_midi_with_repeat_expanded(score)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Combine Magic Polka's 4 sections into one continuous, two-part
(treble/bass) piano score, and derive transcription.mid from it.

Sections (all 2/4 throughout):
  1. Introduction -- omr/002.mvt1.mxl (5 measures, G major/1 sharp).
     Clean Audiveris export, used as-is.
  2. Polka        -- omr/002.mvt2.mxl (24 measures, G major/1 sharp,
     genuine repeat barlines mm.8-9 per the printed score). Clean
     Audiveris export, used as-is.
  3. Trio         -- astra-review/out/Trio.musicxml (24 measures,
     UNSIGNED / C major, 0 sharps -- vision-confirmed directly against
     the scan: no sharp/flat glyph appears next to either clef at the
     TRIO brace on page 003/printed-page-4, system 1). This replaces
     Audiveris's raw export (omr/003.mvt1.mxl), which serialized
     several systems' two simultaneous staves as consecutive 5-measure
     blocks in one part while leaving its sibling part's measures
     entirely empty -- a genuine ~59% note-dropout across the section,
     not a simple duration/rhythm-confidence issue. See
     astra-review/README.md and astra-review/out/FINDINGS.md for the
     full defect description and the independent re-transcription.
  4. Coda al Fine -- astra-review/out/Coda.musicxml (34 measures,
     G major/1 sharp, matching the Polka/Introduction). Replaces the
     same defect class found in omr/003.mvt2.mxl (4 measures) +
     omr/004.mxl (39 measures, ~51% dropout in measures 1-20) -- the
     real printed Coda is 34 measures (4 from page 003's last system +
     30 from page 004), not 4+39=43; Audiveris's raw measure count on
     004.mxl again came from serializing simultaneous staves as
     consecutive blocks. astra-review/out/concordance.csv maps every
     original Audiveris measure number to its real printed bar.

Escalation: Audiveris's OWN raw exports for the Trio and Coda showed a
recurring defect (NOT blanket low-rhythm-confidence -- individual
measures summed fine -- but a genuine missing-staff-content dropout
across ~50-60% of both sections) that this project's duration checkers
alone would not have caught (a measure whose own part is entirely empty
still "balances" by simply not being flagged, since check_measure_
durations.py and timing_check.py only examine measures that have SOME
content to sum). Per docs/pipeline-guide.md section 5, this was
escalated to the local `codex exec` CLI (model gpt-6.3-astra) for an
independent manual re-transcription of the Trio and Coda pages directly
from the scans (not OMR). The review was verified before being merged
here: (1) rebuilt the supplied run.py in a fresh venv and confirmed its
own --check byte-for-byte self-comparison, then independently re-ran
run.py in a SEPARATE fresh venv/directory and sha256-compared its
Trio.musicxml/Coda.musicxml/concordance.csv against the delivered copies
-- identical; (2) vision-spot-checked the single highest-value claim
(the Trio carries NO printed key signature) directly against scans/
003.jpg -- confirmed, no sharp/flat glyph appears at the TRIO clefs.
See astra-review/ for the full handoff package and verification trail.

Usage: python3 ocr/combine-musicxml-magic-polka.py
Writes interpretations/magic-polka/magic-polka-combined.musicxml and
interpretations/magic-polka/transcription.mid
"""
import copy
from pathlib import Path

import music21 as m21

ROOT = Path(__file__).resolve().parent.parent
PIECE_DIR = ROOT / "interpretations" / "magic-polka"
OMR_DIR = PIECE_DIR / "omr"
ASTRA_OUT = PIECE_DIR / "astra-review" / "out"

SECTIONS = [
    ("Introduction", OMR_DIR / "002.mvt1.mxl"),
    ("Polka", OMR_DIR / "002.mvt2.mxl"),
    ("Trio", ASTRA_OUT / "Trio.musicxml"),
    ("Coda al Fine", ASTRA_OUT / "Coda.musicxml"),
]


def load_section(path):
    s = m21.converter.parse(str(path))
    parts = list(s.parts)
    assert len(parts) == 2, f"{path} has {len(parts)} parts, expected 2"
    # classify by actual pitch register, not part id/name (per project
    # convention -- a part's self-reported clef/id is not trustworthy)
    avgs = []
    for p in parts:
        pitches = [n.pitch.midi if n.isNote else n.pitches[0].midi
                   for n in p.flatten().notes if (n.isNote or n.pitches)]
        avgs.append(sum(pitches) / len(pitches) if pitches else 0)
    if avgs[0] >= avgs[1]:
        treble, bass = parts[0], parts[1]
    else:
        treble, bass = parts[1], parts[0]
    return treble, bass


def main():
    combined = m21.stream.Score()
    treble_part = m21.stream.Part(id="P1-Treble")
    bass_part = m21.stream.Part(id="P2-Bass")
    treble_part.partName = "Piano (treble)"
    bass_part.partName = "Piano (bass)"

    for name, path in SECTIONS:
        treble, bass = load_section(path)
        t_measures = list(treble.getElementsByClass("Measure"))
        b_measures = list(bass.getElementsByClass("Measure"))
        assert len(t_measures) == len(b_measures), (
            f"{name}: treble/bass measure count mismatch "
            f"({len(t_measures)} vs {len(b_measures)})"
        )
        # Label the section's first measure with a RehearsalMark-style
        # TextExpression so the printed section names survive.
        if t_measures:
            te = m21.expressions.TextExpression(name)
            t_measures[0].insert(0, te)
        for m in t_measures:
            treble_part.append(copy.deepcopy(m))
        for m in b_measures:
            bass_part.append(copy.deepcopy(m))

    # Renumber measures sequentially across the whole combined score --
    # each section's source file numbers its own measures from 1, so
    # without this every section's "measure 1" collides in any later
    # per-measure report (duration check, provenance notes, etc.).
    for idx, m in enumerate(treble_part.getElementsByClass("Measure"), start=1):
        m.number = idx
    for idx, m in enumerate(bass_part.getElementsByClass("Measure"), start=1):
        m.number = idx

    combined.insert(0, treble_part)
    combined.insert(0, bass_part)
    combined.makeNotation(inPlace=True, cautionaryNotImmediateRepeat=False)

    out_xml = PIECE_DIR / "magic-polka-combined.musicxml"
    combined.write("musicxml", fp=str(out_xml))
    print(f"Wrote {out_xml}")

    # Straight-through (un-expanded) MIDI: music21 10.5.3's score.write("midi")
    # on THIS version auto-expands <repeat> barlines (confirmed directly,
    # see forgotten-staves-omr-pipeline skill) -- strip repeat barline
    # objects on a deep copy to get a genuine single-pass MIDI, matching
    # the un-expanded visual MusicXML above (repeat signs render once).
    straight = copy.deepcopy(combined)
    for p in straight.parts:
        for m in p.getElementsByClass("Measure"):
            if isinstance(m.leftBarline, m21.bar.Repeat):
                m.leftBarline = None
            if isinstance(m.rightBarline, m21.bar.Repeat):
                m.rightBarline = None

    out_mid = PIECE_DIR / "transcription.mid"
    straight.write("midi", fp=str(out_mid))
    print(f"Wrote {out_mid}")

    # Also a repeats-EXPANDED MIDI for comparison/sanity (not shipped as
    # the primary file -- see provenance.json for which one plays).
    expanded = combined.expandRepeats()
    out_mid_exp = PIECE_DIR / "transcription-repeats-expanded.mid"
    expanded.write("midi", fp=str(out_mid_exp))
    print(f"Wrote {out_mid_exp}")


if __name__ == "__main__":
    main()

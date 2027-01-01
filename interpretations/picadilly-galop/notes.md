# Picadilly Galop (1872)

**Composer/arranger:** John J. Braham
**Publisher:** White & Goullaud, Boston (plate 139), 1872
**Dedication:** "To Fred Foster"
**Source:** Library of Congress / Internet Archive,
[`loc-american-sheet-mus-2023816665-picadilly-galop`](https://archive.org/details/loc-american-sheet-mus-2023816665-picadilly-galop)

## Why this piece

John J. Braham is otherwise known for conducting the first American
production of Gilbert & Sullivan's *H.M.S. Pinafore* (Boston, 1878) and for
his later, long association with the D'Oyly Carte organization and Broadway.
This 1872 galop -- arranged/credited to him six years earlier, dedicated to
a "Fred Foster" who isn't otherwise identified -- has 0 recorded all-time
views on archive.org and no trace in any web search, recording, or modern
edition. A "known theatrical name, unknown early piece" case, in the same
vein as this project's other finds.

## Form

Introduction (A major, 2/4) leads into a Galop strain with a 1st/2nd-ending
repeat, a D major Trio, a printed "D.C." return mark, and a written-out Coda
running to a final "Fine." 108 written measures total. This transcription
plays the piece through in literal page order -- Introduction, Galop (with
its repeat), Trio, the written-out Coda material, Fine -- and does **not**
take the printed D.C. jump back to the top (see `provenance.json` for why).
The one genuine printed repeat barline inside the Galop section is expanded
for the MIDI audio only.

## Transcription notes

Audiveris's OMR read cleanly on pages 002 and 004, but logged blanket
"No target duration for measures" warnings across **every system** of pages
003 and 005 -- roughly half the piece by measure count. Per this project's
own triage rule, that's a signal to re-transcribe rather than patch, so this
piece was escalated to a full independent manual re-transcription (local
`codex exec`, model `gpt-6.3-astra`, "Astra") of all four pages. The
resulting kit was independently rebuilt from a fresh virtualenv and
confirmed byte-identical (sha256) to Astra's delivered output, and this
project's own `check_measure_durations.py` / `timing_check.py` /
`score_check.py` / `zero_note_scan.py` were all re-run against the final
file. Full details, including three disclosed-ambiguous pitch readings and
the exact measures still flagged by the automated duration check, are in
`provenance.json` and `external-review/astra-review-README.md`.

## Known issues (honest summary)

- 3 of 108 measures (53, 54, 91) fail the automated duration-balance check --
  all three are intentional complementary short-bar pairs at section
  boundaries (Galop/Trio page turn, repeat 2nd ending), not errors.
- Three specific pitch readings (measures 55, 63, 98) are disclosed as
  genuinely ambiguous in the scan and left literal rather than regularized.
- The D.C. return is not taken/expanded -- an explicit editorial choice for
  a linear, literal-page-order playback, not an oversight.
- Tempo (132 BPM) and dynamics-to-MIDI-velocity mapping are editorial, since
  the print carries no metronome marking.

---

**This is an automated/OMR-and-AI-assisted transcription and is known to
have errors.** It's a good first listen and a head start toward a correct,
hand-verified edition -- not a substitute for one.

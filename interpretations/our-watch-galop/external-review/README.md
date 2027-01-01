# "Our Watch" Galop (Roe Stephens, 1871) -- Astra review request

## Piece

- Title: "Our Watch" Galop, subtitled "Introducing Lingard's 'Par Excellence'"
- Composer: Roe Stephens
- Publisher/year: Whittemore, Swan & Stephens, Detroit, copyright 1871
  (printed notice confirmed on page 002 bottom margin: "Entered according
  to Act of Congress in the year 1871 by Whittemore, Swan & Stephens, in
  the Office of the Librarian of Congress at Washington.")
- Source: archive.org item
  `loc-american-sheet-mus-2023814941-our-watch-galop`
  (https://archive.org/details/loc-american-sheet-mus-2023814941-our-watch-galop)
- 5 scanned pages; page 001 is a cover/title page with no music (not
  included here). Pages 002-005 (in `scans/`) carry the music: piano
  solo, 2/4 time throughout, starting in C major (Introduction + Galop),
  modulating to Eb major (3 flats) partway through page 003 (the
  "Legato" section) through page 004, returning to C major before the
  closing "PAR EXCELLENCE" section on page 005.

## What's wrong

Audiveris (5.7.0) exported per-page MusicXML for all 4 music pages.
Two real, concrete problems, not just vague unease:

1. **Blanket low-rhythm-confidence warnings on EVERY system of EVERY
   page.** Audiveris's own log
   (`omr/003-*.log`, `omr/004-*.log`, `omr/005-*.log`) reports
   `MeasureFixer | SystemN No target duration for measures local IDs
   [...], please check time signatures` for every single system on
   every page (5 systems x 4 pages = 20 systems, all flagged), plus an
   explicit `Time inconsistency` warning on page 005 measure 25 and
   several `IllegalStateException: PartBarline with no proper
   StaffBarline` errors during Audiveris's own rhythm-reload step on
   page 005. This matches this project's own documented triage signal
   for "the underlying OMR read is unreliable for the whole piece, not
   a backlog of individually patchable measures" (see
   `docs/pipeline-guide.md` section 5).

2. **A genuinely high measure-duration-balance flagged fraction:
   37 of 101 combined measures (36.6%)** don't sum to their own 2/4
   time signature when checked honestly (this project's own
   `ocr/check_measure_durations.py`, run WITHOUT letting music21's
   `makeNotation` auto-balancing silently pad/trim content to force a
   false "clean" result -- see the module docstring in
   `ocr/combine-musicxml-our-watch-galop.py` for how that
   auto-balancing was caught and disabled). This is above this
   project's own 25%-ish escalation threshold.

Already tried, self-service, before escalating (see
`ocr/combine-musicxml-our-watch-galop.py` in the main repo for the
actual code):
- Per-measure treble/bass role assignment by mean pitch (not
  Audiveris's own part/clef labels), since pages 004-005 each exported
  2 extra "Voice"-id dummy parts alongside the 2 real Piano staves.
- Stripped genuinely-padding whole-measure rest voices that were
  corrupting duration totals.
- Renumbered/padded Audiveris's inconsistent per-measure Voice ids
  (ids like '5','6','7','8' that don't recur on neighboring measures)
  so MusicXML export doesn't crash.
- Found and corrected ONE measure (combined #95, page 005 local #22)
  where a whole voice's content was cleanly double the expected
  duration (4.0ql instead of 2.0ql, matching a systematic note-value
  misread) -- halving it measure-of-fact resolved that one case and is
  not attempted elsewhere because other over/under-duration measures
  do NOT reduce to a clean 2x/0.5x scale factor (tried and rejected on
  measure #74 specifically -- see the module docstring's
  `halve_doubled_measures` for exactly why it's restricted to
  single-voice measures only).
- Vision-confirmed: time signature is 2/4 throughout (not the 3/4
  Audiveris misread on page 002); key signature is Eb (3 flats)
  starting at page 003's "Legato" system and returning to C major
  somewhere in page 004's final system (exact return measure is an
  open question -- see below).

## Specific open questions for the reviewer

- The exact measure where the Eb -> C major key change happens within
  page 004's final system. The current combine script places it at
  page 004 local measure 22 (Audiveris's own key-signature detection,
  which also happens to be where Audiveris places a system break), but
  this is not independently confirmed beat-for-beat against the scan.
- Measure 74 (page 005 local measure 1, bass): raw OMR content has
  THREE separate Voice sub-streams on the bass staff summing to 4.0ql,
  1.0ql, and 1.0ql respectively in a nominal 2/4 measure -- almost
  certainly contains real printed content but the exact rhythm/voicing
  is not confidently reconstructible from the OMR export alone.
- Measures 85 and 95 area (page 005 locals 12 and 22): both came back
  with real (non-rest) content summing well over 2.0ql; 95 was
  corrected by halving (see above) but 85 (3.5ql) did not reduce
  cleanly and is still wrong.
- General: every measure in the attached flagged list (37 total, see
  `duration-check-before-escalation.json` for the exact per-staff
  numbers) should be treated as "look here first," not confirmed wrong
  -- a genuinely correct tuplet or an OMR-introduced rest that exactly
  cancels a dropped note can both produce a false positive on this
  check.

## What's being requested

The same treatment that has worked for this project before (see
`docs/pipeline-guide.md` section 5): a full independent manual
re-transcription against the real scans (not OMR), validated
programmatically, delivered as a rebuildable script kit (`run.py` +
`requirements.txt` + a README explaining every editorial choice made,
especially the two open questions above) so this project can
independently verify it (fresh venv, re-run the kit, `sha256sum` the
regenerated output against what's delivered, and do at least one
direct scan spot-check of the highest-value claim) before merging.

## Files in this package

- `scans/002.jpg` .. `scans/005.jpg` -- the real page scans (the cover
  page 001 has no music and is omitted).
- `our-watch-galop-combined.musicxml` -- this project's current
  OMR-combined attempt (the thing to improve on).
- `omr/` -- Audiveris's raw per-page MusicXML exports and logs.

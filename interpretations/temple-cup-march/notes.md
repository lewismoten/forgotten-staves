# Temple Cup March

**Composer:** M. Johnson · **Published:** 1896 · **Instrumentation:** piano solo

One of LOC's "Baseball Americana" collection pieces, commemorating the
Temple Cup -- an early (1894-1897) post-season baseball championship series
contested between the National League's regular-season champion and
runner-up, a short-lived predecessor to baseball's modern postseason that
was discontinued after 1897. The cover shows a period ballplayer mid-swing.

No biographical trace of composer M. Johnson beyond this piece's own
printed credit was found. No recording, transcription, or modern
performance of this piece exists as far as this project could determine;
archive.org records zero views on the scan.

## Transcription notes

Audiveris OMR handled page 0003 cleanly but logged blanket "no target
duration" warnings on every system of pages 0004 and 0005 -- this
project's standing triage rule for when to escalate rather than hand-patch.
A local AI reviewer (Astra, via `codex exec`) produced a full independent
transcription directly from the scans (no OMR involved). Its output was
verified before merging: rebuilt byte-for-byte identical in a fresh
virtual environment, and its single highest-value claim -- a key-signature
change from E-flat major (3 flats) to A-flat major (4 flats) at measure 54
-- was independently confirmed by zooming into the real scan image, where
system 2 of page 0004 onward visibly carries a 4th flat that system 1
doesn't. This modulation claim was also independently corroborated by
Audiveris's own raw OMR output, which separately flagged the same flat-count
drift on its own.

This project's own diagnostics (`check_measure_durations.py`,
`timing_check.py`, `score_check.py`, `zero_note_scan.py`, and the new
`midi_integrity_check.py`) were all run against the shipped files. Only 3
of 91 measures (3.3%) flag a duration imbalance, and all three are
documented, intentional short/pickup measures immediately preceding a
repeat sign, not errors. `midi_integrity_check.py` reports a clean MIDI
file with no stuck or runaway notes.

The piece plays its three repeated strains (with first/second endings) in
full; the final ~20 measures (m.72-91, which carry an unmatched forward
repeat sign with no printed closing repeat) play once, exactly as printed,
since no second repeat barline or D.C./Fine marking was found on the scan.

Full measure-by-measure editorial notes (slur/tie readings, one rhythmic
emendation at measure 43, ledger-line register checks) are in
`external-review/README.md`.

# Comrades Waltz (1891)

Felix McGlennon, arranged by L. Raymond. Published by Wm. A. Pond & Co.,
New York, copyright 1891. Piano solo, 112 measures, 3/4 time throughout
("Tempo di Valse"), Bb major (2 flats) with a brief internal excursion to
Eb major (3 flats) for measures 61-76 before returning.

Scanned from a Library of Congress historic sheet-music item mirrored to
archive.org, where it carries 0 all-time views. The scan's own page 001
is the shared "Instrumental Gems" anthology title/index page from the
same publisher (listing ~40 titles, including this one, "Comrades Waltz
... Mc Glennon 4") -- the real music begins on page 002 with the piece's
own title, "COMRADES. WALTZ.", composer, and arranger credit.

## Structure

A short 4-measure piano Introduction ("Tempo di Valse") leads into the
main continuous Waltz ("WALTZ."), which runs straight through without any
internal repeat signs, D.C./D.S., or Fine marking -- confirmed directly by
visual inspection of every system on every page. It is a single,
through-composed pass from measure 1 to 112.

## How this was transcribed

Audiveris 5.7.0 OMR'd each of the 4 music pages into per-page MusicXML.
Audiveris's own per-page log immediately flagged a problem: it logged "No
target duration for measures, please check time signatures" across EVERY
system of pages 003, 004, and 005 (3 of the 4 music pages) -- only page
002 came back clean. The resulting combined MusicXML, run through this
project's `ocr/check_measure_durations.py`, flagged 48 of 112 measures
(43%) as not summing to 3/4 -- a very high fraction, consistent with
Audiveris's own blanket warning.

Per this project's own triage rule (a piece with blanket Audiveris
rhythm-confidence failure across nearly every page is a signal the
underlying OMR read itself is unreliable, not just a backlog of
individually patchable measures), this piece was escalated for a full
independent review rather than fixed measure-by-measure. The review was
run locally via `codex exec` (model `gpt-6.3-astra`) -- not an external
paid service -- which read all 4 real scan pages directly (no OMR at all)
and cross-checked every measure, with particular attention to the 48
originally-flagged ones, plus every page's key signature and every tie/
slur.

The reviewer's corrected transcription passes `check_measure_durations.py`
and `ocr/timing_check.py` with zero flags (down from 48/112), restored 10
real sustain ties and 55 phrase slurs the raw OMR had dropped entirely,
and caught a genuine printed key-signature change on page 004 (2 flats ->
3 flats for about 16 measures, then back to 2 flats) that the raw OMR had
also completely missed. This project independently spot-checked that
specific 3-flat key-signature claim against a fresh zoomed crop of the
real scan before merging -- confirmed correct, not just plausible -- per
this project's standing rule to never merge an external review purely
because the file says so.

See `provenance.json`'s `external_review_2027_01_01` block for the full
verification record, including what was and wasn't independently
re-checked, and `out/README.md`/`out/changes.csv` for the reviewer's own
complete measure-by-measure notes.

## Known open questions

A handful of specific passages remain editorial judgment calls per the
reviewer's own disclosed uncertainty, not independently re-verified by
this project beyond the one key-signature spot-check above: the exact
point of the key-signature cancellation back to 2 flats at measure 77
(the printed page is itself internally inconsistent there); a high G5 at
measure 61; a small grace note at measure 43; lower-staff chord voicing at
measures 66 and 110 (both involve a printed mid-measure clef change on the
bass staff); and several slur endpoints. None of these affect the overall
bar count or beat totals -- they're flagged here, honestly, as the most
likely places a careful ear might still catch something worth a future
closer look.

Tempo (quarter = 144) is not printed on the scan (which only says "Tempo
di Valse") -- chosen as a reasonable period waltz tempo, not a measured or
sourced value.

# Circus Galop • Francis Mueller, 1878

Piano study edition for Forgotten Staves. This is a manual reading of both music pages, encoded as a small reproducible score. The diagnostics are reusable. They cannot infer missing music from a damaged export.

Open [the offline reading desk](out/Review.html) in a browser after unzipping. Select page 2, system 3 first. The scan is above the new engraving. The table compares the shipped XML with the new reading by hand. [All changes](out/changes.csv) also gives the complete reviewed pitch list. In `1@1/2=A5[1/2]`, staff 1 plays A5 half a quarter beat into the bar for half a quarter beat. A changed duration appears as a removal and an addition. Only pitched events and playback ties are compared.

## Rebuild

Run from this directory with Python 3.12 and the system Cairo library (on Ubuntu, libcairo2). A fresh virtual environment was tested. Keep Python assertions enabled.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python run.py
```

For a lightweight build without rendering, install mido, create out/, then run build.py followed by play.py. The ocr/ checks need only Python's standard library. No Audiveris, music21 or remote score download is needed. The full build checks the XML against the bundled MusicXML schema, renders two pages, and makes the comparison from the included scan crops. Engraving IDs and PDF metadata can vary between runs.

The initial warning about page 002 is intentional. The input remains faulty. Check after/issues.csv for the final result. The review folders and out/ are regenerated. Original scans and current/ stay untouched. HANDOFF.md is the supplied request. [Source record](https://archive.org/details/loc-american-sheet-mus-2023830879-circus-galop) from the Library of Congress via Internet Archive. Scan 001 is the cover.

## What went wrong

* Shipped positions 16–30, 32–33, 36, 40–49 and 51–54 reproduce the 32 flagged bars. There are 42 long part-measures and one short one across the two parts. The two hands disagree on length at 26 positions. Independent appending would start the last bar at 1417/12 versus 1119/8 quarter beats. That is a diagnostic prediction from the XML, not a measured delay in the supplied MIDI.
* Page 2 has six bars on each of five lines. The third line of 002.mxl has only five. Its last slot still has D5 B5 A5 G5, then the next line starts with the rest and ascending figure. The intervening accented G5 to F♯5 is absent. This is a missing bar, not a request to stretch bar 17. Old 1–17 correspond to new 1–17, old 18–55 to new 19–56. Page 3 has 5, 5, 5, 5, 6.
* Raw 002 records a staff-2 key at local 18 and an unnumbered key at local 24. These are new 19 and 25. The sharp at the double bar before 17 belongs to both staves. The apparent G♯3 is G3. The next two lines and page 3 start confirm the key. Raw 003 lacks that opening signature and the later cancellation. A missing key is unknown. It does not establish C major.
* Of 27 selected comparisons in preflight/parallels.csv, 8 agree, 18 differ and 1 is unmapped. The opening bar passes timing even with A5 missing. Recognition length alone cannot establish pitch accuracy. preflight/rhythm.csv is empty apart from its header because the raw encoded durations agree with their own type values where checked. Both can be wrong together.

## Reading notes

Numbers below are new written positions. The executable ledger at the top of build.py uses scientific pitch, adjacent pitches for chords, a dash for rest, a slash for simultaneous left-hand voices and durations in sixteenths. Default duration is two units, an eighth. Every line of each voice must total eight units.

| Bars | Scan reading and editorial choice |
|---|---|
| 1–6, 9–14, 33–38 | C major. E5 A5 G5, D5 A5 G5, E5 F5 D5, D5 E5 C5, then the first two patterns. Two eighths and a quarter each. LH alternates C4+E4 or B3+F4 with G3. The small crosses near digits are historical thumb marks. Fingering is omitted throughout. |
| 7–8, 15–16, 39–40 | G5 F5 E5 and D5 E5 D5, each beat an eighth and two sixteenths, resolving to C5 held two beats. The LH closes with a quarter chord. The C5 at 16 belongs upstairs. Fine follows 40. |
| 17–24 | G major. D5 B5 A5 G5 over G3, then two quarters G5 F♯5 over A3 with C4+D4 chords. Compare 25–26. Bar 19 starts with an eighth rest, then D5 E5 F♯5 over D3. Bar 20 rises to D6. Bar 22 has four sixteenths then a quarter. Bar 24 closes with G5 and a final LH quarter chord. |
| 25–32 | Repeat 17–23 through 31. At 32 the first note has a ledger line, A5. The second is F-natural on the top line. Both have fermatas over G3+B3. The natural here is local. The cancellation at 33 returns both staves to C. |
| 41–48 | Trio in F. C5+A5, then dotted quarter and eighth at 42. At 43 the upper F5 falls to E5 over C5. The lower note at 44 is B♭4 under E5. At 45–46 use B♭5 over C5, ending 46 on C5+E5. G5 resolves to F5 over C5 at 47–48. The LH chords over F3 are A3+C4, never C-flat. Over G3 they are B♭3+C4 and over C3 they are E3+G3. |
| 49–56 | Louder reprise. At 51 all four chords are C5+E5. At 52 the lower note stays C5, unlike 44. Bars 53–55 recall 45–47. The curved line from F3 into the last F3+A3+C4 is read as a bass tie. The two upper notes attack at 56. |

## Decisions worth checking by ear

* In 17–31 and 41–55 a hollow head with a second stem into a beam is interpreted as one sustained half-note bass. A hidden eighth rest aligns the offbeat chords in the other voice. The re-engraving splits the original shared stem convention. There is no doubled attack. The F3 tie at 55–56 is my reading of the low arc. If judged a slur, remove the paired tie in build.py and regenerate.
* The end has repeat dots and D.C. al Fine. The beginning of the Trio is inferred as the repeat start and made explicit at 41. There is no corresponding backward repeat at Fine. Written MIDI plays 1–56. Expanded MIDI plays 1–56, 41–56, 1–40, stopping at Fine. This is an editorial interpretation of the repeat scope. Use the expanded file for deterministic playback as reader support for jumps varies.
* Quarter = 120 follows the shipped file. The MIDI keeps strict time even at the fermatas. Dynamics use simple velocity changes, with a reduction at 32. Slur endpoints, accents and hairpin placement are normalized. The build does not attempt a facsimile or model rubato. The phrase checks are internal consistency tests. They cannot independently prove the manual reading.
* The XML contains a single piano part with two staves. Replace the old combined file as a unit in a staging branch. Do not apply the old key override, re-append the page exports or expand repeats again on the expanded MIDI. Keep the old provenance and record the new numbering, source and choices alongside it.

## Using the checks on another score

Copy ocr/ and start a new plan. Run these commands with the new paths.

```sh
python ocr/page_check.py raw --plan plan.json --out preflight
python ocr/review.py raw --plan plan.json --out preflight
python ocr/score_check.py combined.musicxml --out before
python ocr/score_check.py revised.musicxml --plan plan.json --out after --strict
```

1. Count the printed bars per system before reading pitch. In pages, keep filenames in page order. Use physical positions starting at 1, including pickup segments. In meter give quarter beats per bar as a string, and in partial give explicit exceptions such as {"1":"1/2"}. Set segments to the printed total. Set boundaries only for reviewed counts across the final XML.
2. Enter keys as fifth counts at reviewed changes starting with position 1. review.py treats that key as active until the next change. It keeps raw staff keys separate and resets raw knowledge on each new file. Consult key-map.csv before deciding to carry a key. A silent omission can be legitimate. The CSV shows end-of-bar state. Verify mid-bar changes manually.
3. On a count mismatch the review tool leaves the whole system unmapped by default. Resolve it against the scan. Under alignment, specify filename, one-based system, then one page-local XML position per printed bar, with null for missing bars. A fused bar needs manual separation before comparison. page_check.py still reports the original discrepancy. A missing layout break can imitate a missing bar.
4. In parallel list triples [first,second,length] only for passages expected to match. Compare events by onset, staff, sounding length, written pitch spelling and tie status. It ignores voice numbering, rest glyphs, ornaments, grace notes and layout. Check intentional variants before copying. The comparison targets one grand staff or two ordered single-staff piano parts with shared bar boundaries. It is not an orchestral aligner.
5. Review rhythm.csv for type, dot and tuplet ratio conflicts. Verify stems, beams, key cancellations, ledger lines and ties against the source. Avoid automatic padding, truncation, quantization and key voting. Use score_check on the merged file for cursor movement, voice spans and append drift. Its strict mode stops on errors. Review-level flags still need attention. review.py --strict also stops on unknown keys, unaligned slots and phrase differences.
6. For another piece replace the score-specific build.py ledger, dynamics, voices, repeat itinerary, MIDI assumptions and comparison crops. The current player is for this score, not a general MusicXML interpreter. Recheck the printed route and render before publishing.

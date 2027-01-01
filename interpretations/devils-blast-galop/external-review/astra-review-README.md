# Devil’s Blast Galop • H. B. Hart, 1880

Reviewed piano transcription for Forgotten Staves. [Source record](https://archive.org/details/loc-american-sheet-mus-2023836585-devil-s-blast-galop). The supplied scans are the authority. File 001 is the illustrated cover. File 005 is a Saalfield publisher's catalogue. Neither has score systems. File numbers and printed page numbers differ.

## Start with the count

Open [Count.html](counts/Count.html) offline and scroll to 004, system 2. Each teal line passes through both staves. Five boundaries enclose four written bars, 50–53. The heavy repeat boundary between 52 and 53 is one divider. Count the spaces between the lines. The notes after the dots are a new bar on the same system.

| Scan | Written bars per system | Total | Audiveris |
|---|---|---:|---:|
| 002 | 5, 5, 5, 5 | 20 | 20 |
| 003 | 4, 5, 5, 5, 5 | 24 | 24 |
| 004 | 5, **4**, 5, 5, 5 | 24 | 23 |
| Total | 14 systems | **68** | **67** |

The old combined slot 52 has four quarter beats upstairs and five downstairs. It contains material from both bars. Splitting every voice after two beats would still leave an excess beat. I transcribed both bars afresh. Old positions 1–51 retain their numbers. Old 53–67 become 54–68. In plan.json both sides of the fusion are null for one-to-one comparisons. The old notes remain in current/. In the scan reader, the two orange suggestions on scan 002 are aligned stems inside bars 7 and 12. Leave them unselected.

Open [Review.html](out/Review.html) with the extracted directory intact for scan and re-engraving comparisons. [changes.csv](out/changes.csv) lists every pitched event by hand. For example, 1@1/2=A5[1/2] means staff 1, onset half a quarter beat from the bar start, A5 for half a quarter beat. Pitches sound as recorded, including octave shifts. Changed lengths count as removal and addition. Grace notes are separate. For 52 and 53 the comparison has no single corresponding old bar.

## Rebuild

Tested with Python 3.12 and system Cairo (libcairo2 on Ubuntu). Extract first. From this directory run

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python run.py
```

The initial warnings reproduce the input problems. See before/ and preflight/. The later checks require 68 bars, the correct system layout, two beats per bar, key boundaries, a clean after/report.json, schema validation and the two MIDI routes. PDF metadata and SVG IDs can vary. The underlying pitch and MIDI data are reproducible. No internet access is needed after installation.

- out/Devils-Blast-Galop.musicxml is one piano part with two staves. Replace the faulty combined score as a unit in a staging branch. The score has repeat signs.
- The written MIDI plays 1–68 once. The expanded MIDI plays 1–52, 37–52, 53–68. Do not expand it again. No D.C. or Trio appears. The reference tempo of 120 quarters per minute comes from the supplied XML. The print says Tempo di Galop without a metronome mark.
- build.py is the full hand-entered ledger. Adjacent pitches form a chord. A space separates attacks. A dash is a rest. Durations after a colon count twelfths of a quarter, default six. The helper hold creates a half-note sustain and three offbeat chords in another voice. A hidden eighth rest prevents a duplicated root attack. play.py reads back the XML and checks the ledger. It is specific to this piece.
- The supplied handoff is HANDOFF.md. All five scans, diagnostics and current/ are unaltered. No repository files were changed.

## Editorial readings and listening checks

| Measures | Decision |
|---|---|
| 1–4 | G major, 2/4. The long 8 line starts over the opening RH octaves. The opening LH stack is read A3 C4 F♯4 A4. The last LH interval in 4 appears A2–G3, an unusual seventh retained as seen. Check this against the scan if an alternate copy turns up. |
| 5–14 | Hollow bass roots share a beam with the accompanying chords. They sustain independently. At 9 the two RH attacks alternate with eighth rests. At 11 both octave notes take the sharp on the last A. The repeated D octaves at 5 and 13 match. |
| 15–20 | The opening octave line ends after 17. Bars 18–20 sound at the marked pitch. The final repeated F♯ in 19 is dotted eighth then sixteenth. At 20 the LH stems are faint or absent. I used two quarters, B3+D4 followed by B2, matching the beat positions. D is natural under the outgoing signature. D♯ is a possible harmonic alternative if the print omitted the accidental. |
| 21–32 | Four sharps, F C G D, courtesy at the end of 20 and repeated at each new system. The XML uses E major for the signature. The B dominant and E tonic accompaniment supports that choice. It is especially important to keep D♯ in the LH. The root in 22 is D♯3, whereas 30 starts F♯3. The x marks at 24 and 27 raise F to F double sharp. Bar 25 has A♯ then A natural. At 24 the triplet occupies half a beat. At 26 and 28 each triplet fills one beat. The extra beam at 28 would leave a missing eighth if interpreted literally. I normalized it by analogy with 26. |
| 33–36 | G natural in 33, G♯ restored in 34. Keep the four-sharp signature through 36, including D♯ octaves at 35. The cancellation appears after the cadence, inside the system. |
| 37–48 | One sharp resumes with repeat dots at 37. The natural signs cancel the other three sharps. Compare 37 with 45 and 41 with 42. The second note of the LH figure at 38 is D4. The first bass in 46 changes to B3. At 43–44 the naturals on the high A and E follow lower chromatic sharps. |
| 49–52 | The first RH triplet in 49 fills a beat, ending the bar on G5+C♯6. In 51 the three sixteenths occupy half a beat. At 52 the RH has D5 then a quarter rest. The LH has a D4+F♯4 eighth, two D4 sixteenths and two D4 eighths. Close the repeat here. Retain the project's one-sharp override throughout scan 004. The apparent cancellation at local 6 has no support in the scan. |
| 53–62 | A slashed E5 grace precedes D5 at 53, 57 and 61. Each takes 48 ticks from the principal note in MIDI and zero written beats. The sustained F♯ octaves at 56 follow the attack in 55. The upper pitch after D5 at 57 is C6. Bars 61–62 reprise 53–54. |
| 63–68 | Apply the second RH octave line to 63–64 only. Bars 65 and 66 use short slurs and detached last notes. The closing dotted eighth and sixteenth in 67 lead into the final octave and rest. |

Dynamics, attack length, stems and beam grouping are editorial approximations. The two pitches in a widely spread chord can be hard to read on these scans. Checks establish consistency and timing, not pitch certainty. Preserve the uncertainties when publishing.

## For the next score

Read [the counting workflow](COUNTING.md). The generic tools are in ocr/. The ledger, route, comparison layout and acceptance criteria are piece-specific. Never apply this score's limits or key map to another piece.

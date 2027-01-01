# Climax Galop · Gaylord B. White, 1881

This working edition comes from a visual reading of the four printed music pages. The uploaded JP2s are the authority. The included PNG files are smaller working crops for the offline viewer. The original combined XML and four raw Audiveris files are snapshots of [Forgotten Staves](https://github.com/lewismoten/forgotten-staves/tree/main/interpretations/climax-galop). No files in the live repository were changed.

Open **out/Reading-desk.html** first. Select a system, zoom and scroll. Each scan appears above the corresponding typeset system. The table aligns bars by hand. Old numbers are approximate in damaged systems. New bars use consecutive positions including both endings and the pickup. Reports never overwrite the input.

## What changed

The original pair of parts contains 119 measures apiece. Of 238 part rows, 61 run long and 3 run short. These are endpoints in quarter notes, counting chords once and respecting backups. 45 distinct bar numbers run long in at least one part. 41 pairs have unequal endpoints. Part lengths and offsets can diverge if each part is appended independently. The drift column in the report simulates this particular strategy. It does not measure a specific player's output.

The raw XML has no time element on these pages. The opening establishes 2/4. The plan supplies two quarter beats as a fallback and records the assumption. Raw page counts below were taken from the declared system breaks on the first part. The printed counts include the short segments.

| Printed page | Audiveris counts by system | Scan counts by system |
|---|---|---|
| 2 | 4 6 6 6 | 4 6 6 5 |
| 3 | 6 6 5 7 7 | 6 7 6 7 7 |
| 4 | 7 7 6 7 8 | 8 7 7 7 8 |
| 5 | 7 7 6 5 6 | 7 7 6 5 6 |

The net difference of three hides four missing boundaries and one extra segment. Counts localize trouble but cannot distinguish omitted notes from merged measures. Page 5 has the right counts and still has pitch problems.

- In the first bar the printed treble starts D4–F4. The bass has A-flat and B-flat under the three-flat signature. The combined file gives C4–F4 and natural A3 and B3. Both parts have correct durations. Key warnings prompt a visual check since MusicXML allows implicit display of cancellations.
- Inspect page 3 system 2 for held bass tones and moving notes above them. The reading uses extra voices in 30–31. The unison at the beginning is represented by a held note and a silent spacer. Review the accidentals and upper ledger notes of 30–36 carefully. The chromatic passage and dense bass chords are less certain.
- The short close at 54 and Trio pickup at 55 total 1¾ + ¼ quarter beats, or two beats together. This is a reading of the printed rests. Do not add a full bar of silence to either. The initial F-major figure at the end of page 4 system 3 belongs to its own measure. The old treble 74 runs to 8.5 quarter beats. New 76, 78, 84 and 86 separate sustained notes from the moving figure.
- Page 4 ends with a centered bass rest. The previous silence is retained. The original numbered 117 and 118 each double E-flat 5 in the chord. In the new 120–122 the high chord drops to G3, B-flat 3, E-flat 4 and the low chord ties into the final attack. I realized the two bass tremolo strokes as alternating sixteenths, simplifying their final ties. Review this realization, the small ornamental chord, the Coda chromatic bass and the very low B-flat at 111 by ear.
- The score is a piano grand staff. The repository's comparison file splits the piano into two parts. Check your player accepts a single part with staff numbers before replacing anything. Articulation, slurs, rolled chords, dynamics and beam groupings are simplified. A clean audit cannot verify pitch, performance or fingering.

## Listening

**out/Climax-Galop-written.mid** runs through 122 segments in order at the repository's 120 bpm, including alternate endings in sequence. **out/Climax-Galop.mid** takes this editorial path, with measure markers and one track per hand.

    1–20, 5–19, 21–37, 22–36, 38–91, 60–87, 92–111,
    96–111, 5–19, 21–36, 38–53, 112–122

The repeat after 111 has no clear matching forward dots at the marcato double bar. I supplied a repeat start at 96. I read D.C. Galop al Coda as returning to the main strain at 5, skipping the introduction and repeats and jumping before the chord marked at 54. The Coda supplies that chord. Edit the last lines of play.py for other readings. The XML includes printed navigation text. Use the expanded MIDI for this exact itinerary.

## Drop-in checks for Forgotten Staves

Copy the three Python files in ocr/ into the project's ocr/ directory and put plan.json beside the Climax interpretation as review-plan.json. They use only Python's standard library. They complement the existing timing_check.py and do not replace it. From the repo root run

```sh
piece=interpretations/climax-galop
python3 ocr/test_score_check.py
python3 ocr/page_check.py "$piece/omr" --plan "$piece/review-plan.json" --out check-pages
python3 ocr/score_check.py "$piece/climax-galop-combined.musicxml" --out check-combined --strict
```

The final command should fail against the supplied original. Use page_check before the combine step and score_check on a staging MusicXML before committing MIDI. With --strict, errors exit 1 and advisory findings remain in the reports. The page checker also fails strict mode for mismatched system counts. To use another piece, omit the score plan for general timing checks. For page checks give the new piece its own JSON pages mapping from filenames to printed counts by system. Derive these counts from the scan, independently of recognition. The meter fallback is measured in quarter notes. The optional partial and keys entries are keyed by 1-based positions. Only apply a full-score plan after aligning the bars.

- before/ and after/ contain exact endpoint tables, diagnostic CSVs and JSON. preflight/ contains counts and per-page diagnostics. Page-level checks may see ties or repeats crossing file boundaries. Confirm those in the combined score.
- The checker reads partwise XML or compressed MXL. It handles grace notes, simultaneous chord members, tuplets via encoded durations, backups, forwards and changing divisions. It checks voice spans, duplicate pitches, key cancellations, tie continuity, empty staves and navigation counts. Use key and tie warnings as leads. Cross-staff ties, independent meters, octave shifts, alternative endings and changes of voice can need human judgment. The key heuristic follows XML order within a bar. It never respells notes.
- To avoid spillover in combine-climax-galop.py, check the raw pages before normalizing voices. Keep partial bars in the plan and insert both hands on a shared time grid only after resolving overflow. Avoid automatic padding, trimming or copying the last chord over a dropout. Keep the original exports under version control.

## Rebuild the edition

Use Python 3.12 and system Cairo. From the extracted directory run

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python run.py
```

The runner regenerates the reports, score, MIDI, PDF, SVG pages and HTML offline. It expects diagnostics on the originals and enforces strict checking of the rebuilt score. Use normal Python with assertions enabled. The MusicXML 4.0 schemas come from https://github.com/w3c/musicxml/tree/v4.0/schema with local imports.

The reusable checks are in ocr/. The rest of this build is specific to Climax. The file notes contains manually entered pitches. One line is one segment. Slashes divide voices, spaces divide attacks, adjacent pitches form chords, a caret marks grace notes and a dash marks a rest. A duration suffix counts twelfths of a quarter, default 6. A standalone integer refers to the same voice in that earlier bar. Edit the notes, signature map and navigation together when altering bar counts. The HTML comparison uses approximate source correspondence, while the audit tables use exact fractions. The original note dump rounds displayed durations to the nearest twelfth.

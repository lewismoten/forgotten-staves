# Company B. Galop.

Jno. P. Dougherty · piano solo · Chester, Pennsylvania · 1881

This is a manual reading edition of the three music pages. I read the original JPEGs at page, system and detail scale. I did not use the cover, the Audiveris exports, or any other transcription. The date and place come from the supplied description.

**Page 5 needs comparison with a clearer copy.** The least secure measures are 67–72, 74–75, 83–84 and 87–88. In particular, several inner pitches, the tremolo notation and the final chord voicings are conjectural. All of these measures have playable readings. The checks below establish consistency between files, but cannot establish which pitches were printed under a blur.

## Files and reference numbers

| File | Contents |
| --- | --- |
| [transcription.musicxml](transcription.musicxml) | MusicXML 4.0, one piano part with two staves, 88 numbered bars, original page and system breaks requested |
| [transcription.mid](transcription.mid) | Written order, 88 bars, about 1 min 26 s |
| [transcription-repeats-expanded.mid](transcription-repeats-expanded.mid) | Three local repeats with alternate endings, 125 bars, about 1 min 55 s |
| [confidence.csv](confidence.csv) | One row per written bar with its scan, printed page, system, position, confidence and reading |
| [score.py](score.py) | Hand-entered notes, rhythms, rests, voices and ties |
| [run.py](run.py) and [requirements.txt](requirements.txt) | Build, repeat expansion, MIDI rendering and tests |

Numbering begins at the first Adagio bar. There is no pickup. Each bar under either ending has its own number. The key change announced at the end of page 3 adds no bar. The first bar on page 5 completes the ascent from page 4.

| Source | Printed page | Measures by system, from top to bottom |
| --- | --- | --- |
| [002.jpg](../scans/002.jpg) | 3 | 1–14 · 15–20 · 21–26 · 27–33 |
| [003.jpg](../scans/003.jpg) | 4 | 34–38 · 39–44 · 45–50 · 51–56 · 57–62 |
| [004.jpg](../scans/004.jpg) | 5 | 63–67 · 68–72 · 73–77 · 78–82 · 83–88 |

In the CSV, **high** means the scan supports the reading directly, **medium** means some detail requires judgment, and **low** means a materially different musical reading remains plausible. The rating concerns the least secure detail in that bar. A note number in the CSV uses scientific pitch notation, with C4 as middle C. For passages under an octave line, the descriptions refer to the positions on the staff. There is no usable earlier edition to diff.

## Key, meter and staves

The supplied description gives four flats. At the opening of 002 and again at the Vivace, both clefs show **three** flats, B♭, E♭ and A♭. The D position is empty. The right margin of the last system adds D♭, and the first system of 003 confirms four flats. I followed the visible changes. The fifth flat on 004 is less distinct. The low flat at the ends of the subsequent bass signatures, the octave ascent and the D♭ cadence support G♭.

| Written measures | Signature | Tonal reading |
| --- | --- | --- |
| 1–33 | 3 flats | E♭ major |
| 34–63 | 4 flats | A♭ major |
| 64–88 | 5 flats | D♭ major, provisional |

The key and 2/4 apply to both staves from the first measure. The upper clef is treble. The lower clef is bass through 77, treble in 78–82, then bass again. The MusicXML has a shared key and meter for the whole piano part. On import, both music21 staff streams have their own initial key, meter and clef. A courtesy change at a system break may display differently by application.

## Repeats and the D.S.

| Common music | First ending | Second ending | Evidence |
| --- | --- | --- | --- |
| 15–27 | 28–30 | 31–33 | Brackets and backward dots in the last system of 002 |
| 34–49 | 50 | 51 | First ending at the end of system 3 of 003, second at the head of system 4 |
| 64–71 | 72–75 | 76–79 | Brackets across systems 2–4 of 004. The heavy rule at 75 is clearer than its dots |

The print does not supply equally clear opening dots. I made the inferred starts at 15, 34 and 64 explicit with forward repeat barlines. These begin at the Vivace, the marked four-flat strain and the five-flat strain. This keeps the introduction out of the Vivace repeat. The third pair of endings is less certain than the first two.

The sign above the first bar of 003 is a **crossed circle**. A matching sign follows **D.S.** by the dotted heavy rule in 79. **CODA.** begins at 80. I read the first sign as the return target. The XML uses a conventional segno at 34, the words and crosshair at 79, backward dots at 79, and the Coda heading at 80. The playback attributes link `segno="S"` to `dalsegno="S"` and `tocoda="C"` to `coda="C"`. I interpret the return as proceeding to the same boundary at 79 and then into 80. **No separate earlier “To Coda” instruction is securely legible.** I supplied no such words or earlier jump. The return route is an editorial interpretation. Applications may differ when interpreting the dots and D.S. at the same boundary.

Neither MIDI performs the D.S. Both reach the Coda once. The straight file plays 1–88, including the contents of both endings in sequence. For the other file, the builder runs `expandRepeats()` on a deep copy of the reimported score with its barlines and brackets intact. In the pinned music21 version the combined D.S. and crosshair text does not cause a further navigation pass. The builder checks the actual measure order on each staff against this sequence.

```text
1–30   15–27   31–50   34–49   51–75   64–71   76–88
```

## Notation and performance decisions

- **Introduction, 1–14.** The tied written B♭4 sounds as B♭5. The trill and octave line reach the quarter in 14. I return to the written register for the isolated eighth after the rest. The lower staff begins with a half rest and has a full-measure rest at 14. The compact bass ties at 4–5, 8–9 and 12–13 sustain the entire repeated chord. In MIDI the trill alternates B♭5 and C6 eight times per quarter in total, then settles on B♭5 for the quarter in 14.
- **Vivace, 15–33.** I retained the different bass octaves and chord members in similar phrases and the two distinct cadences. The marks over the bass in 22 and 26–31 are accents. I omitted the isolated specks at the end of 15. No detached articulation is inferred from a damaged notehead.
- **Two treble lines, 34–49.** Separate voices carry sustained tones through the moving notes, including the D♮ tied across the system break at 38–39. I retain the repeated natural and the return to D♭. I split some shared stems to keep ties with the correct voice. The words “Alto marcato.” and “Soprano marcato.” remain at the changes of emphasis.
- **Octaves, 51–63.** I read the flagged figures in 53, 55 and 57 as quarter, dotted eighth and sixteenth. The octave accidentals apply in each printed register. The spaced syllables across 59–63 are joined as “crescendo” at the start of the instruction.
- **Five-flat section, 64–79.** The upper staff sounds an octave above the printed position in 64–71 and again in 78–81. The repeated G♭ in 64–65 and the restoration of A♭ in 69 are included as explicit flats. The blurred words at 65 and 72 are read as “sempre” and “trem.” I interpret the bass in 72–75 as a two-note tremolo between A♭2 and a C3–E♭3–G♭3 chord. Each member has a half-note face and occupies one quarter of metric time. The three-stroke reading yields 16 alternating attacks per bar in MIDI.
- **Coda, 80–88.** Six eighths in two groups per 2/4 bar are read as triplets through 86. In 80–84 I assign each first attack to the left hand and the following pair to the right, following the apparent hand labels, stems and descending octave pattern. I include short slurs where the figure stays on one staff. The figures crossing staves in 83–84 are split at their actual sounding offsets with invisible rests on the inactive staff. Cross-staff beams and slurs are simplified. Blank lower staves in 80–82 also use hidden rests. The two closing attacks in the bass clef are written on the lower staff for both hands to share. The final caption follows the supplied reading “Fin de Galop”. The footer itself is too blurred to verify its wording independently.
- **Playback.** Adagio and Vivace are printed words. Quarter-note speeds of 62 and 152 are editorial. The two MIDI tracks use separate channels for the staves, both acoustic grand piano. Velocities distinguish the two staves, accents, the marcato strain and the crescendo. There is no added pedal, swing, count-in or rubato. MIDI markers refer to written measures. The XML stores sounding pitches with octave-shift directions so the register is applied only once.
- **Scope.** The score preserves musical text and structure. The print's advertisements, plate text, page numerals, exact horizontal spacing, broken stems and ink damage are omitted. Extra stems, beaming, hand-label placement and automatic rest positioning may differ from the engraving. See the CSV for local decisions and alternatives.

## Rebuild and verify

Use Python 3.11 or newer. The supplied files were built with Python 3.14, music21 10.5.3 and mido 1.3.3. From this directory run the following commands in a POSIX shell.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python run.py
```

The script writes beside itself and overwrites only the XML and the two MIDI files. The hand-entered source and CSV are inputs. No image software, scans, OMR, synthesizer or network connection is needed after installation.

In `score.py`, adjoining pitches form a chord. A space starts another event and a vertical bar separates voices. Bare pitch letters inherit the key, `n` forces natural and `b` forces flat. Repeat a changed pitch with its suffix for subsequent attacks in the same bar. `~` ties forward, `R` is a rest and `X` is a hidden rest. Rhythm letters `h q e d s t` mean half, quarter, eighth, dotted eighth, sixteenth and triplet eighth. Octave lines, accents, jumps and text are in `run.py`. Update the relevant CSV row when correcting a reading.

The builder checks the full bar sequence, the CSV locations, signature changes, repeats, navigation links, clefs, octave lines and tremolos. It reparses the XML, checks every voice for gaps and overlaps, and compares every onset, duration, rest, spelled pitch and tie with the entered events. It repeats the comparison after expansion and verifies that the original score still has 88 bars. Finally it reads both MIDI files back and checks track lengths, note starts, releases and velocities. Run without Python optimization so all assertions execute.

The delivered XML also passed a separate validation against the MusicXML 4.0 XSD. The external schema is not required by the rebuild script.

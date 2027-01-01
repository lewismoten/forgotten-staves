# The Night Spirit Polka

Mast. Jos. E. Winner · Piano solo · Philadelphia, S. Winner, 1852  
Dedicated to Miss Fanny A. Perry

**This is a straight-through reading of the 40 printed measures.** Both files proceed from m. 1 through m. 40 once. The two printed **D.C.** directions appear at the final eighth rests in mm. 16 and 40. Neither triggers a jump. The MIDI lasts 40 seconds at the editorial tempo of 120 quarter notes per minute.

I read the two JPEGs directly, enlarging portions of both staves and comparing recurring figures. Neither Audiveris export was used. The numbered pairs in `BARS` in `run.py` are the full transcription. The first string in each pair gives the treble staff and the second gives the bass. Each line can be checked or corrected independently, including the written return in mm. 25–32.

## Rebuild

Use Python 3.11 or newer. From this directory, in a Python environment with pip, run

```sh
python -m pip install -r requirements.txt
python run.py
```

The script writes `night-spirit-polka-combined.musicxml` and `transcription.mid` beside itself. It needs only the standard library and music21. The scans and this README are unnecessary for regeneration. The build was tested with Python 3.14 and music21 10.5.3.

The script checks every staff measure for two quarter-note beats, reads both exports back with music21 and compares the results with the transcription. It checks the MusicXML pitches, rests, grace status, durations and offsets, and the MIDI note starts, releases, velocities and track lengths. The supplied files have 80 quarter-note beats per staff and 469 individual MIDI note attacks, counting chord members and graces. These checks verify the encoding. The uncertain readings below still require visual judgment.

## Finding a measure

Numbering starts at the first full bar under *Animato.* There is no pickup. System numbers restart on the second scan. Dynamics apply from the beginning of the indicated measure to both hands.

| Scan | System | Measures | Signature and markings |
| --- | --- | --- | --- |
| 001 | 1 | 1–5 | G major, 2/4, *Animato.*, **p** at 1 |
| 001 | 2 | 6–10 | D major and **f** at 9 |
| 002 | 1 | 11–16 | D major, **D.C.** at 16 |
| 002 | 2 | 17–22 | D major, **ff** at 17 |
| 002 | 3 | 23–28 | G major and **p** at 25 |
| 002 | 4 | 29–34 | **f** at 29, *Trio.*, C major and **pp** at 33 |
| 002 | 5 | 35–40 | C major, **D.C.** at 40 |

The source has repeat dots on both sides of the boundary after m. 8, closing dots after mm. 16 and 24, opening dots before m. 33 and closing dots after m. 40. For linear playback I used ordinary double bars at the four internal boundaries and a final bar at the end. XML comments record the original dot directions. The D.C. instructions are printed words in MusicXML and markers in MIDI. No return destination, stopping point or extra pass has been inferred.

## Notation and interpretation

- The MusicXML has one piano part with a brace, treble and bass clefs, and one rhythmic voice on each staff. Simultaneous heads on a stem form a chord. The seven system starts and the page break before m. 11 are encoded. A reader may reflow them. The title, attribution, dedication and source are metadata. The ornamental cover, handwritten annotations, plate footer and exact engraving distances are omitted.
- The second sharp at m. 9 adds C♯. At m. 25 the natural cancels C♯ and F♯ remains. The natural at the Trio cancels F♯. The natural at the start of the last system restates that cancellation. F5 in mm. 35 and 39 is natural. I kept the printed chromatic spellings, including E♯5 between two F♯5s in m. 20 and D♯5 leading to E5 in m. 36.
- The dotted figures are dotted eighth plus sixteenth. The five repeated F♯5s in mm. 9 and 13 are three eighths and two sixteenths. The quarter in mm. 17 and 21 and the accented middle quarter in mm. 33 and 37 start on the second eighth of the bar. The paired eighth rests ending mm. 8, 16, 24, 32 and 40 occupy the last half beat on both staves.
- The eight small slashed notes are unmeasured grace eighths. C5 leads to B4 in mm. 2, 4, 6, 26, 28 and 30. A5 leads to B5 in m. 10. D5 leads to C5 in m. 40. There is no corresponding grace in m. 14. I kept the changes in beam and stem direction between the first strain and its return. The beamed bass pairs with arcs in mm. 9–14 and the Trio are slurred. Repeated pitches are reattacked.
- In mm. 3 and 27 the treble ends on E5, while mm. 7 and 31 end on D5. The last bass dyad in m. 7 is F♯3–C4. In m. 31 the lower head stays on A3, giving A3–C4. The opening bass of m. 8 is G3–B3, while m. 32 has a lone G3. I retained these differences.
- The print gives no metronome number. I chose quarter = 120 for *Animato.* and kept that number out of the visible tempo text. MIDI uses a conductor track and two hand tracks on the same acoustic grand piano, at 480 ticks per quarter. Velocities for **pp**, **p**, **f** and **ff** are 42, 56, 88 and 104. Accents add 12. A grace plays 8 velocity units softer and takes 60 ticks (a thirty-second note) from the end of the preceding treble note. The principal note stays on the beat. The short strokes in mm. 9 and 13 halve the sounding lengths. Other notes take their full written time. Slurs are notated without added overlap, pedal, rubato or an extra release delay.

## Readings to review

Pitch names use scientific pitch notation with C4 as middle C. The main uncertainties concern the ends of short arcs and a few crowded bass chords. I found no incomplete bars that required filling in missing beats.

| Measures | Reading and reason |
| --- | --- |
| 2, 4, 6, 26, 28, 30, 40 | The tiny curve at each grace nearly touches a staff line. I read a grace-to-principal slur followed by a separate slur over the two sixteenths. The longer curve is below in the first three bars listed and above in the others. Its exact endpoint is less clear than the pitches. |
| 9, 13 | All five tapered vertical marks per bar are encoded as staccatissimo. The distinction between a short stroke and an emphatic staccato dot is interpretive. The print gives no exact release time. |
| 11, 15 | The heads on either side of the bass stem nearly merge with the top line. I read G3 and A3 sounding together. The alternating single notes are E3 in m. 11 and A2 in m. 15. |
| 12, 14, 15 | The ends of the upper arcs fall between stems. I slurred notes 2–3 in mm. 12 and 14 (through G♯5), and notes 4–6 in m. 15 (B4–C♯5–A4). Extending the first two arcs to the next A5 is a plausible alternative. |
| 17–24 | The ledger lines cross thick bass heads. I read D3–D4 followed by A3–D4–F♯4 chords in mm. 17, 18, 20, 21 and 22. In mm. 19 and 23 I read A2–A3 followed by C♯4–E4–G4. M. 24 has D3–D4 followed by two F♯3–A3–D4 chords. The corresponding ledger positions in the repeated figures support these readings. |
| 18, 22 | The rising slur in m. 18 tails off near the third note. I took it through the fourth sixteenth, F♯5, as in m. 22. The blot by the first F♯4 in m. 22 lacks a distinct stem or flag, so I did not count it as another note. |
| 23 | The dotted third head sits high above the staff. I read G5 because there is no ledger line through it. The first B5 has a clear ledger line below it for comparison. |
| 35, 39 | The lower head in the high bass dyad touches the first ledger line, especially on the second chord in m. 39. I read B3–F4 on each beat in both bars, with G3 on each offbeat. The B3 is clearest in m. 35. |

For editing, `|` breaks a beam group, commas join chord tones, and `r` is a rest. An unsuffixed event is an eighth. The suffixes `s`, `.`, `q` and `g` indicate a sixteenth, dotted eighth, quarter and slashed grace respectively. Slur and accent positions count events from one within each staff measure, including graces and counting each chord once.

# El Dorado Polka

**John H. Hewitt · 1852 · G. Willig · plate 2465**  
Forgotten Staves · independent transcription for solo piano

The score runs straight through **68 measures in 2/4**. I read the three supplied scans, counting each pair of staves as one system. I used no notes, durations, part assignments or bar numbers from the Audiveris exports. The main editorial intervention is the extra rest sign in **m. 28**.

## Files and rebuild

- [el-dorado-polka.musicxml](el-dorado-polka.musicxml) is a MusicXML 4.0 partwise score with one piano part, braced treble and bass staves, one voice per staff and continuous measure numbers.
- [el-dorado-polka.mid](el-dorado-polka.mid) is a Standard MIDI File, format 1, with a conductor track and separate right and left hand tracks on acoustic grand piano. Playing time is about 1 minute 16 seconds, including the final rest.
- [run.py](run.py) contains the complete hand entry and both writers. [requirements.txt](requirements.txt) has no package dependencies.

Use Python 3.10 or newer. From this directory, run

```sh
python3 run.py
```

The script writes both named outputs beside itself, replacing prior builds of those two files. It works offline, without the JPGs, OMR exports, a notation editor or a soundfont. Keep the JPGs for proofreading.

## Reading the scans

Numbers below are global. Within each scan, systems are counted from the top. Times indicate the start of each system in the supplied MIDI, rounded to 0.1 second.

| Scan | System | Measures | Start | Signature and landmarks |
|---|---:|---:|---:|---|
| [002](002.jpg) | 1 | 1–4 | 0:00.0 | Two flats. POLKA. at the brace, Moderato. above, *f* |
| 002 | 2 | 5–8 | 0:04.4 | Two flats |
| 002 | 3 | 9–12 | 0:08.9 | Two flats, *f* |
| 002 | 4 | 13–16 | 0:13.3 | Two flats, double bar |
| [003](003.jpg) | 1 | 17–21 | 0:17.8 | Two flats, *p*, chromatic grace notes |
| 003 | 2 | 22–26 | 0:23.3 | Two flats, crescendo in m. 24 |
| 003 | 3 | 27–32 | 0:28.9 | Two flats, double bar |
| 003 | 4 | 33–37 | 0:35.6 | Three flats, Dolce Legato. |
| 003 | 5 | 38–42 | 0:41.1 | Three flats |
| [004](004.jpg) | 1 | 43–47 | 0:46.7 | Three flats |
| 004 | 2 | 48–52 | 0:52.2 | Three flats for m. 48, double bar, two flats from m. 49 |
| 004 | 3 | 53–57 | 0:57.8 | Two flats, 8va begins in m. 57 |
| 004 | 4 | 58–62 | 1:03.3 | Two flats, Ben marcato. and then loco. |
| 004 | 5 | 63–68 | 1:08.9 | Two flats, *ff* entry, tied close and double bar |

The scans contain **16 + 26 + 26 measures** in **4 + 5 + 5 systems**. The first time signature applies to both staves throughout. I interpret the two-flat passage as B♭ major and the three-flat passage as E♭ major. The added A♭ is visible in both clefs at m. 33. At m. 49 the two retained flats are followed by an A♮ cancelling the third flat. The XML records the cancellation on the right of the new signature. Individual editors may typeset the cancellation differently.

Both strokes are heavy at the ends of mm. **16, 32, 48 and 68**. The narrow white gap is especially small at the final bar. Each is encoded as `heavy-heavy`. I found no repeat dots, numbered endings, D.C., D.S., Fine, Trio or other navigation text. All returns are written out. The new section at m. 33 bears only the instruction *Dolce Legato.* The score includes page and system breaks, with spacing and font choices left to the reader's notation software. I normalized title and composer capitalization, retained the opening POLKA. as the part display label and kept the imprint as source metadata. I omitted the original page numerals, plate footers and legal notice from the printed layout.

## Editorial readings and spot checks

Pitch names use scientific pitch notation with C4 as middle C. **RH** means treble staff and **LH** bass staff. The following list distinguishes questionable marks from readings that are clear but easy to misplay.

| Measures | Reading and confidence |
|---|---|
| **28** · 003, system 3, bar 2 | **Highest priority.** The RH has A4–B♭4–G4–A4 in sixteenths, an unflagged F4 and a further reversed rest sign. Taken literally, that would overfill 2/4. I kept F4 as a quarter and omitted the extra sign. The LH fills two beats and mm. 4, 12 and 52 all support the sustained F. A shorter F followed by silence is possible, but the flag and rest shape needed for an eighth plus eighth rest are absent. |
| 2, 6, 10, 14, 26, 30, 50, 54 | The small slashed C5 leads to B♭4. The long arc covers the four sixteenths. Its exact endpoints are less certain than the pitches. I retained the separate short grace slur where visible, omitting it at 10 and 50. |
| 3, 11, 27, 51 and 4, 12, 28, 52 | In the first group, the last LH chord has crowded adjacent heads. I read G3–B♭3–C4, with the B♭ displaced to the left of the stem. In the following bars the second LH chord is C3–E♮3–G3–C4. The upper E♭4 in the run has an explicit flat, as does the E♭4 in m. 24. Check the crowded voicing first if the harmony sounds unexpected. |
| 11, 31 | I treated the isolated speck above the m. 11 accent as scan noise. M. 31 has an accent on the dotted A5 absent at 7, 15 and 55. I did not propagate it to the other statements. |
| 17, 19, 21–23 | RH grace B♮4 leads to C5 at 17, 19 and 21. In 19 the second grace is F5, followed by E♮5–D♯5–E♮5. The short upper arcs in 17, 19 and 21 are read over the two sixteenths. Their endpoints are approximate. The LH changes B♭2 to B♮2 in 22. E♮ carries within the bar in 19 and 23. |
| 24, 68 | The reversed rest shape is a quarter rest. The first beat is a quarter F5 at 24 and the end of the tied chord at 68. These rhythmically complete examples inform the decision at 28. |
| 33–48 | I read the small beam hooks and dots as dotted sixteenth plus thirty-second pairs. In 34, 38, 42 and 46 the grace is C6 and the printed natural is A♮5. In 39 and 47 the first two notes of beat two both sit on B♭4. The dots and hooks there are crowded, so these are useful rhythm checks. |
| 33, 37, 40, 41, 45, 48 | The carets over B♭5 in 33, 37 and 41 are strong accents. I see no matching caret in 45. I kept the lower grace slur in 40 and 48, and the upper four-note slur only in 48. The difference may reflect uneven engraving. |
| 57–62 | The dotted 8va line starts over the first RH note of 57, continues over the system break and descends just before *loco.* in 62. I applied it through all of 61. XML pitch values and MIDI use sounding octaves. The XML shift displays these an octave lower. The repeated octaves sound B♭5–B♭6, rising to D6–D7 in 60. The LH stays at pitch. |
| 63–68 | Check the high ledger lines at the *ff* pickup within m. 63 and the LH register drop in 65. I read the high chord as F5–B♭5–D6–F6, and the low octave from the last sixteenth of beat one in m. 65 as B♭1–B♭2. The narrow penultimate bar is a complete half note. All five pitches tie through beat one of 68 and release together for the final quarter rest. |

I preserved the beam groups, stem directions, visible articulations and slashed graces. Short slurs are attached to noteheads, with no attempt to reproduce the exact curvature. The crescendos span m. 24, m. 36, m. 44 and mm. 60–62. Their printed endpoints fall in open space, so I placed the stops at bar ends. Dynamics are *f* at 1 and 9, *p* at 17, 37 and 45, and *ff* on the last sixteenth of 63. The text markings and dynamics belong to the piano as a whole.

## Playback choices

The source gives **Moderato.** without a metronome number. I set the XML playback tempo and MIDI to **quarter note = 108** throughout. No visible metronome mark, pedal, swing, repeats or tempo changes were added. The MIDI uses 480 ticks per quarter. Each of the 20 slashed graces takes the first 30 ticks of the ensuing note, keeping its release and the other hand on the original grid. This timing is editorial. The XML preserves unmeasured graces. The final tied chord has a single attack and lasts three quarter notes.

MIDI velocities are interpretive. The RH starts at 88 for *f*, 56 for *p* and 108 for *ff*. The returns at 25 and 49 use 84 and 80, the opening of *Dolce Legato* uses 64, *Ben marcato* uses 86 and the downbeat of 63 uses 104. Crescendos increase the baseline linearly by up to 28, 16, 16 and 18 respectively. The LH is eight units lighter, graces are twelve units lighter, and ordinary and strong accents add ten and fourteen. These adjustments are confined to the MIDI. Notes otherwise last their full written durations.

## Maintenance and verification

Edit the pitch strings and rhythm groups in `transcription()`. Pitches are written at staff position, including flats and sharps. An unaltered letter means natural. A plus joins simultaneous pitches. Rhythm letters are defined beside `VALUES`. Shared figures affect every use, so make a local override when correcting only one measure. The score list starts at index 0 for measure 1. Breaks, signatures, dynamics and slurs use the printed sequence numbered from 1.

Every rebuild checks the duration of each hand, chord ties at the close, serialized staff totals and backups, piano range and overlapping MIDI notes. For this edition I also checked the XML against the MusicXML 4.0 schema using local declarations for the unused XML and XLink attributes, then imported the score with music21 and read the MIDI with Mido. Both staves have 68 full measures and 136 quarter-note beats. The 441 RH and 472 LH individual pitch attacks agree across the two formats in pitch, onset and release after applying the grace timing and ties. All MIDI tracks end at tick 65,280. These checks establish consistency between the files. The scan readings above remain open to human review.

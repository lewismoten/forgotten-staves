# Over the Fence Is Out — Waltz

Horace R. Basler, 1896 · Forgotten Staves · Independent piano transcription

The source is the printed music in `../scans/0003.jpg`, `0004.jpg` and `0005.jpg`, in that order. I read the staves from the scans and entered the notes by hand. The per-page OMR exports, combined score and earlier MIDI supplied no musical data. The cover, unrelated pages and advertisements in the footers are excluded.

## Rebuild

From the piece directory, run `python3 external-review/run.py` with Python 3.10 or later. From this folder, run `python3 run.py`. The script uses the standard library alone, requires no network or input files, and overwrites only these two files beside itself.

- `over-the-fence-is-out-waltz-combined.musicxml` contains one MusicXML 4.0 piano part, treble and bass, with 95 written measures.
- `over-the-fence-is-out-waltz.mid` is a format 1 MIDI with a conductor track and one piano track per hand. Both repeats are played, giving 122 measures and approximately 2 min 32.5 s.

The editable source is in `run.py`. Each pair of strings gives the upper and lower staff of a bar. Spaces separate attacks and commas stack pitches. All pitches include their sounding accidentals and octaves, with C4 as middle C. A bare event lasts a quarter. A slash gives the duration in eighths, with zero reserved for a grace note. The shared `theme` supplies mm. 11–25, 44–58 and 80–94. The endings and the m. 83 bass variant are entered separately.

## Reading the print

**The signature changes four times.** I read both clefs at each system opening and checked the internal double bars. The major-key names are inferred from the signatures, harmonies and cadences. Measure numbers below count each written bar once, including all numbered endings. There is no pickup bar. The pages contain 35, 30 and 30 measures.

| Scan | System | Measures | Printed signature on both staves |
|---|---:|---:|---|
| 0003 | 1 | 1–7 | 2 flats, B♭ major |
| 0003 | 2 | 8–15 | 2 flats |
| 0003 | 3 | 16–22 | 2 flats |
| 0003 | 4 | 23–28 | 2 flats through 27. At 28, B♭ and an E♮ cancellation give F major. |
| 0003 | 5 | 29–35 | 1 flat |
| 0004 | 1 | 36–41 | 1 flat |
| 0004 | 2 | 42–47 | 1 flat through 43. The E♭s in 43 are local accidentals. Two flats return at 44. |
| 0004 | 3 | 48–53 | 2 flats |
| 0004 | 4 | 54–59 | 2 flats, ending with a double bar |
| 0004 | 5 | 60–65 | 3 flats, E♭ major, from the system opening |
| 0005 | 1 | 66–71 | 3 flats |
| 0005 | 2 | 72–77 | 3 flats |
| 0005 | 3 | 78–83 | 3 flats through 79. At 80, B♭ and E♭ with an A♮ cancellation restore B♭ major. |
| 0005 | 4 | 84–89 | 2 flats |
| 0005 | 5 | 90–95 | 2 flats |

The **3/4** appears on both staves at m. 1 only. Neither later page restates or changes it. The heading “WALTZ.” names the dance. I found no separate verbal tempo instruction or metronome mark. The MusicXML has no supplied tempo.

### Repeats and endings

- The first forward dots come **after m. 10**. Its treble F4 on beat three leads into the repeated strain. Play mm. 11–25, take ending 1 at 26, return to 11, then take ending 2 at 27. The fresh key in m. 28 falls outside the bracket.
- On 0005, the first bracket covers **72–75**, with backward dots at the end of 75. The second covers **76–79**, continuing over the system break and closing before the change in m. 80.
- **Editorial return point, medium confidence.** I see a plain double bar after 59 and no matching forward dots at 60. The new three-flat signature, fresh motif, 12 common bars and two four-bar endings support a return to 60. I kept the double bar and supplied a forward repeat at 60 in the XML, flagged with a comment. Readers may display these additional dots. MIDI uses the same return. The printed backward repeat and bracket limits are clear.
- The last bar, 95, ends with a heavy final barline without dots. I found no D.C., D.S., Fine, segno, coda or subsequent repeat instruction.

The complete playback order is **1–26 → 11–25 → 27–75 → 60–71 → 76–95**. The returns to the B♭ theme at 44 and 80 are written out in the print.

## Editorial readings and places to check

These are the main sources of uncertainty and the details most likely to change the sound. I found no whole measure that required filling by conjecture.

| Measures | Reading and confidence |
|---|---|
| 5–6 | **Medium for the ties.** Both treble stacks read G4–B♭4–C♯5–G5. Three long curves are clear for four noteheads. I treated them as a whole-chord tie, holding all four pitches for six beats. The print does not settle the inner tie allocation. I retained the sharp at 6. The bass moves in octaves from E♮ through G and B♭ to C♯, B♭ and G. |
| 8–10 | **High.** The displaced F4 in 8 belongs to the dotted-half E♭4–F4–A4–C5 chord. The rests in 9 and 10 are real. The left hand continues playing. |
| 12, 20, 45, 53, 81, 89 | **High.** The treble half-note B♭4 moves to quarter-note B♮4 under a slur. These have separate attacks. |
| 17, 50, 86 | **High.** The final treble dyad has C♯5 below E♮5. The following bar restores the signature. |
| 27, 31, 35 | **High for notes, medium for slur endpoints.** Each small slashed D5 leads to beamed C5 and B♮4 eighths. I read the lower curve as D–C and the upper one as C–B. The grace has no metrical duration in the XML. |
| 28–41 | **High for the close-spaced chords.** The displaced B♭3 beside C4 in the dominant accompaniment belongs to G3–B♭3–C4–E4. I preserved the extra E♮ on beat two of 28. The contrasting chord is A3–C4–F4. At 30 and 38 the final eighth is B♮4–G♯5. |
| 34, 57, 64 | **Lower confidence for isolated ink spots.** I omitted a speck beside the last bass chord in 34, a small mark above the middle treble stem in 57 and a faint speck near the first treble chord in 64. I see no consistent augmentation or articulation pattern there. |
| 60–71 | The repeat target is the principal structural uncertainty, discussed above. I retained the clear accents and staccatos, including the change from single notes in 60–63 to octaves in 68–71. In 64–67 the wide three-note treble chords share one stem per chord. I kept the single treble voice. |
| 73, 75–77 | **Medium to high.** In 73 the natural applies to A3 in the bass and carries through beat three. The dotted-half bass in 75 has four notes, F3–A♭3–B♭3–D4. The offset A♭3s in 76–77 belong to the accompaniment chords. I read beat two of 76 as a single treble A♭5 between octaves. |
| 83 | **High for the printed pitch, uncertain intent.** The first bass head is on the F3 line. In 14 and 47 it is in the E♭3 space. I kept the printed F3 even though the treble phrase repeats. |

### Notation and playback choices

- System and page breaks follow the scans. The title and genre share a normalized heading. The composer and original copyright line are retained as metadata. Line spacing, fonts, stem lengths, beam angles, exact mark positions and the historical four-dot repeat glyphs are left to the reader. Software may add courtesy key signatures or move cancellation signs.
- The score retains opening **f**, the crescendo in 5, and **p** at 9. The hairpin is anchored to the boundaries of 5. I read the short wedges in 4, 43, 59–63, 66, 69, 71 and 95 as accents on individual events. The two hands have separate accents at 43 and 59. The final accent in 95 is in the treble alone.
- MIDI uses an editorial **quarter note = 144** at 480 ticks per quarter. To change the speed, edit `BPM` and rebuild. The grace takes 60 ticks from the ensuing C5. Staccatos sound for half their written lengths. Other notes retain their values, with the tied chord sustained. No pedal, rubato or added notes.
- MIDI velocities are 86 at forte and 58 at piano, with the bass eight units softer. Accents add 12. The bass rises by six units per beat through 5 and keeps that increase in 6. These values are playback choices. No new dynamic is printed at the later key changes.

## Verification

The builder checks both input lines and serialized staff durations, nonempty staves, paired slurs, repeat order and MIDI bar timing. Each of the 190 staff measures totals six eighths. Stacked notes and grace notes add no extra beats.

During review I also ran the repository's `check_measure_durations.py`, `zero_note_scan.py`, `score_check.py --strict` and `timing_check.py`. There were no duration mismatches, empty staves or preflight issues. With music21 10.5.3 I independently expanded the XML to 366 quarter beats. With mido 1.3.3 I compared pitches and attack counts by hand and played measure, including the grace notes and suppressing tied reattacks. All 486 treble and 760 bass attacks matched. These tools are optional for review and are not rebuild dependencies.

A secondary conversion with musicxml2ly 2.24.4 warned about repeat markers. Both sets of endings appeared, but the LilyPond preview omitted the supplied forward dots at 60. For playback in software that handles that boundary differently, the included MIDI has the repeats written out.

The checks establish timing and agreement between outputs. They cannot establish that every pitch, tie or faint mark was read correctly.

# Comrades Waltz — scan review

F. McGlennon, arranged by L. Raymond. Wm. A. Pond & Co., 1891. Compared the four supplied JPGs directly with `comrades-waltz-combined.musicxml`. I omitted the cover. Measure numbers start at the first complete bar of the introduction and follow the original combined file.

**The 112 bars and 3/4 meter hold up. The two-flat signature changes on scan 004.** The original has 48 overfull bars, with additional wrong rhythms, omitted attacks and missing ties in bars that balance. The accompanying MusicXML is a corrected working transcription. Confidence is high for bar counts, beat patterns and sustained ties, lower for several individual pitches and phrase endpoints.

## Printed systems and signatures

I counted the spaces bounded by printed barlines on each grand staff. A double bar closes one measure. I then compared the resulting starts with the XML print elements. The empty print elements mark the same groups but do not explicitly force those breaks.

| Scan | Bars per system | Measures from left to right, system by system | Flagged bars |
| --- | --- | --- | ---: |
| 002 | 4, 6, 6, 6 | 1–4, 5–10, 11–16, 17–22 | 1 |
| 003 | 6, 6, 6, 6, 6 | 23–28, 29–34, 35–40, 41–46, 47–52 | 14 |
| 004 | 6, 6, 6, 6, 6 | 53–58, 59–64, 65–70, 71–76, 77–82 | 21 |
| 005 | 6, 6, 6, 6, 6 | 83–88, 89–94, 95–100, 101–106, 107–112 | 12 |

All 19 systems align. Double bars follow 4, 36, 60 and 76, with a final heavy bar after 112. Both original parts declare 3/4 and −2 fifths in every measure. Scan 002 opens with 3/4 on both staves and there is no subsequent meter change.

- **002 and 003** show B♭ and E♭ on both staves throughout. **005** also has two flats on all five systems.
- **004, systems 1–2** start with two flats. Immediately after the double bar at 60, three flat signs appear on each staff before the first notes of 61. The third is A♭. Systems 3 and 4 repeat all three. The A naturals in both hands at 67 reinforce the reading. The corrected key is −3 for 61–76. This is high confidence.
- **004, end of system 4** shows two flats and an A natural after 76 on both staves. **System 5 nevertheless prints three flats again.** The discrepancy is in the engraving. I used the explicit cancellation to restore −2 at 77, matching the return of the opening waltz and scan 005. This boundary is an editorial choice of moderate confidence. There is no A in 77–82 to alter playback. For inspection in original 004.jpg pixel coordinates, compare the region around x 1450, y 1460 with x 2790, y 2700 and x 740, y 3300.

## Rhythm audit

I used music21 to parse the original and called the repository checker’s `check_part` on each part. It sums the durations of note, chord and rest events and takes the longest voice in polyphony. All 71 part-level discrepancies are overfull. There are 46 in treble and 25 in bass, with 23 shared bars, giving **48 distinct bars out of 112**. The original totals appear in the CSV reasons. Forward moves, hidden rests and notes assigned to the wrong voice can make the sum misleading.

**None of the 48 can be cleared solely by allowing tuplets.** Music21 already applies the time modifications. Only 14 flagged bars contain any such element in either part (27, 28, 30, 51, 52, 55, 62, 66, 67, 70, 83, 84, 99, 100). Some contain stray tied fragments from another bar. In the print, each group marked 3 is three eighths in the time of two. The 19 groups are all in treble, at 4, 9, 11, 27, 30, 51, 54, 62–64, 66, 68, 70–72, 81, 83, 99 and 102.

### What the flagged bars show

Each group below identifies the printed rhythm that resolves the mismatch. The CSV distinguishes the hands and gives pitches and durations for each changed event group.

- **18, 29, 101.** At 18 the bass has C and two quarter chords. Remove the extra tied B♭ carried from 17. At 29 and 101 restore the downbeat C6 and place the low dotted half under a separate quarter rest and two quarter dyads. The original gives five beats in both hands at each of these two bars.
- **27–28, 51–52, 83–84, 99–100.** A half or half-note octave takes two beats. F–G–F takes one triplet beat. High F then takes one quarter followed by two quarter rests. The original gives 3⅔ and 3⅓ beats in each pair and introduces a false G tie across the barline. Compare 11–12.
- **30, 55, 102–103.** The triplet in 30, 54 and 102 precedes two quarters. At 55 and 103 the melody is three plain quarters. The lower staff has two voices here. The D♭ in the upper chords of 30, 54 and 102 resolves to D natural in the following bar. At 54 the total passes despite the damage to both voices and ties into 55.
- **33, 57, 105.** Two beamed eighths, a detached quarter and two more eighths. Bass octave and two quarter chords. The last two melody notes in 105 are B natural and C, unlike F♯ and G in 33 and 57.
- **34, 37–38, 41, 58, 61, 65, 67, 69.** A dotted quarter and three beamed eighths occupy exactly three beats. The bass in 34 and 58 sustains F beneath a rest and two dyads. Where the bass is also flagged in 41, 61, 67 and 69, it has three quarter attacks.
- **35, 59–60.** At 35 and 59 a quarter, two eighths and a quarter sound above a tied dotted dyad. The repeated treble notes are F5 in 35 and B♭4 in 59. At 60 the treble plays one quarter and four rising eighths, while the bass releases after beat one. Compare the different three-quarter melody in 36.
- **43–44, 91–92.** At 43 a quarter precedes four eighths with a small grace note. All six in 44 are eighths, including the register drop. At 91 an eighth and an eighth rest precede four eighths. The six in 92 are a single ascending line. Compare 19–20.
- **62, 70.** First-beat triplet, dotted quarter, eighth. **63, 71** have a triplet then two quarters. **64, 68, 72** have a half note or chord then a triplet. **66** has a triplet, quarter and eighth pair. The lower staff changes to treble clef after beat one of 66 and back to bass for 67. The chords on beats two and three are simultaneous stacks. No bass triplet is printed.
- **74–76.** At 74 two quarter octaves lead to two low eighths. At 75 the treble dotted quarter precedes three eighths and the lower B♭ lasts all bar under a separate rest and two dyads. At 76 a quarter, eighth rest and three eighths sound above a dyad, a low quarter and a quarter rest.
- **81.** D–E♭–D is a triplet before two detached quarters. The bass has a low note and two repeated chords. Compare 9.
- **107–108.** At 107 the right hand has one quarter chord and four beamed eighth chords. The left hand has three quarter dyads. At 108 the bass descends in quarter octaves B♭, F, D. The apparent extra rest in the XML has no printed beat.

### Checks outside the flagged set

The opening two bars have a beamed pair on beat one, and the last attack is an octave. The first bass dyad is dotted. At 4 the triplet leads to E natural and E♭. At 9 the original doubled the triplet durations and lost the last quarter. At 11 it collapsed the triplet into a single octave. The beamed run at 20 was reduced to three attacks. In 25 the two hands lose or displace a repeated attack. The original treble in 47 consists entirely of a hidden rest where the scan shows a D octave. Bass chords disappear behind hidden rests in 78, 89 and 97–98. At 109 the lower clef sign was read as a note, and the G clef governing 110 was missed. The lower staff returns to F clef for 111. The sustained closing chords originally reattack in 112.

## Ties and slurs

The original contains 37 sounding tie starts and 37 stops, but no slur elements. Matching counts do not establish musical continuity. There are no printed sustain ties at the original start locations. For example, the G in 27 is followed by the last F of the triplet before the next downbeat. The repeated notes following the opening bass C in 18 are new attacks.

The revised score has ten pitch ties. Both notes of the bass B♭3–D4 dyad tie across 35–36 and again across 59–60. They last four quarter beats each time. Four treble notes and two bass notes tie from 111 through the half note in 112, lasting five beats before the final rests. The paired arcs in 23–24, 47–48 and 95–96 join different octaves, D to B♭, so they are slurs. Other examples include the bass opening through 3, the treble line across 10–11 and 82–83, the long phrases in 13–16 and 85–88, and the short leaps into 28, 52, 84 and 100. The small curved marks around triplet numerals indicate grouping.

## Confidence and verification

The reconstruction preserves the two-part layout and original quarter-note tempo of 144. The scan specifies Tempo di Valse without a numerical speed. I rebuilt note events, voice timing, rests, beams, major articulations, phrase marks and breaks from the scans. Page geometry and engraving details may differ. The MIDI uses short grace attacks, shortened staccatos and editorial velocities. The written diminuendo is a text direction.

**Review by ear or at full resolution** the high unledgered note in 61 (G5 by comparison with 65 and 69), the small grace in 43, the spacing of the lower chords in 66 and 110, the close notes at 68 and 106–107, and the faint spots after the half in 72. I read 72 as a plain half plus the marked triplet, matching 64. Some slur endpoints, particularly at 34–35, 39–40, 58–60 and 74–76, are editorial. I did not force the faint curve at 90–91 to match 18–19. These uncertainties do not affect the bar count or beat totals.

Reparsing the corrected XML gives 112 measures and 336 quarter beats in each part, zero checker flags and exactly three beats in every individual voice. The 55 slurs and ten pitch ties have paired endpoints. A separate check compared all 433 treble and 718 bass MIDI attacks and their releases with the XML, including tied durations and grace timing. All three MIDI tracks end at tick 161280 at 480 ticks per quarter, about 140 seconds. These tests verify time and encoding. They cannot establish every pitch or phrase endpoint from the print.

## Reading changes.csv

Each event row compares a whole bar in one hand. Key and clef changes have separate rows. The file omits unchanged events and routine reformatting such as divisions, spacing, repeated attributes and layout. Pitches use scientific octave numbers. A plus sign stacks chord members. R means rest, hidden-R means an invisible rest, and backup or forward moves the cursor by the indicated number of quarter beats. Duration suffixes q, e and h mean quarter, eighth and half. A dot extends the value, t means triplet eighth, gr means grace and fractions are in quarter beats. A tilde starts a tie, an equals sign ends it and numbered parentheses mark slur endpoints. An exclamation mark introduces an articulation. Brackets enclose directions.

# The Light Fantastic Galop

Vienna Demorest · Piano solo · William A. Pond & Co., New York, 1870 · Plate 7959

A visual transcription for Forgotten Staves from the four supplied music pages, `../scans/002.jpg` through `005.jpg`. I read the original JPEGs at page and system scale, using magnified crops for close intervals, dots and barlines. I used no OMR, prior transcription or external score. Page 2 is very soft even at native resolution. The later written-out return supplies useful internal comparisons. The decision table identifies places where those comparisons influenced the reading.

**135 written measures · 21 systems · 196 measures with repeats.** The main points for review are the blurred signs and incomplete notehead detail on page 2 and the conflicting rhythm at measure 63. Measure numbers below count both printed alternatives and never reset.

## Files and reproduction

| File | Contents |
|---|---|
| [light-fantastic-galop.musicxml](light-fantastic-galop.musicxml) | MusicXML 4.0, one piano part with two staves, written repeats and endings, system and page breaks |
| [light-fantastic-galop-once.mid](light-fantastic-galop-once.mid) | All 135 bars in ink order, including both alternatives consecutively, 1,538 note attacks |
| [light-fantastic-galop-repeats.mid](light-fantastic-galop-repeats.mid) | 196 bars following the repeats and selecting endings by pass, 2,253 note attacks |
| [run.py](run.py) | Hand-entered score, notation writer and MIDI renderer |
| [requirements.txt](requirements.txt) | Exact pins for optional MIDI readback |
| [changes.csv](changes.csv) | Individual readings and reasons, keyed to written measures |

Run `python3 run.py` with Python 3.10 or newer. Generation uses the standard library and writes all three music files beside the script. It needs neither the scans nor any existing output. The numbered rows in `SCORE` give the treble and bass events on either side of a vertical bar. The comments above `GROUPS` explain durations, accidental spelling and octave pairs. The MIDI writer parses the newly saved XML. Run without Python's optimization flag to retain the assertions.

For the optional independent MIDI readback, run these commands in this directory.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python run.py --check
```

The program checks bar durations, the written traversal, pitch bounds and tie joins. The extra check reads each MIDI through mido, compares every attack, release, velocity and measure marker, and checks all three track lengths. An additional import during preparation with music21 10.5.3 gave two staves of 135 complete bars and 196 after expansion. I compared the imported pitches and onsets to both MIDIs, accounting for grace timing and ties. These tests check file consistency. They cannot resolve uncertain ink.

## Reading the print

The page heading reads **LIGHT FANTASTIC GALOP.** The title in the files follows the project title. The first four measures are an unlabeled introduction. **GALOP.** is above the entrance at 5. **TRIO.** appears at 39. The two staves begin in treble and bass clefs, with brief treble clefs on the lower staff at 12 and 99.

| Written measures | Signature and section |
|---|---|
| 1–4 | One flat, B♭. Opening in F major. The opening meter reads as 2/4, with the digits blurred. |
| 5–20 | GALOP. First repeated strain in F major. |
| 21–38 | Second repeated strain in F major, with two endings. |
| 39–55 | TRIO. Two flats, B♭ and E♭, in B♭ major. The new signature is anticipated after 38. |
| 56–87 | Still two flats. The passage marked *brill:* leads to *marcato* and a varied return of the Trio melody. |
| 88–91 | One flat again. An E natural cancels the second flat. The introduction is written out. |
| 92–107 | Return of the first Galop strain, written out with its own repeat signs. |
| 108–135 | Written-out continuation and close in F major. The final double bar follows a quarter rest. |

The meter stays **2/4**. I see no later time signature, pickup, D.C., D.S., Fine, segno or coda instruction. There is no second printed GALOP. heading at the return. I have used section descriptions in the table only. No extra navigation text was added to the score.

## Barline audit

I counted each measure-ending rule through the grand staff, including the right edge. Double rules and repeats count once. The left brace, initial forward repeats and courtesy flats after 38 do not add measures. For visual checking, the last column gives the approximate horizontal positions of the terminating rules, read left to right from full-page views scaled proportionally to **1,150 pixels wide**, including the scan margins. Slant and blur can move a position a few pixels. To locate a rule at native resolution, multiply by the original width divided by 1,150.

| Page | System | Measures | Count | Approximate x positions |
|---:|---:|---:|---:|---|
| 2 | 1 | 1–7 | 7 | 371, 450, 540, 662, 787, 878, 974 |
| 2 | 2 | 8–13 | 6 | 347, 473, 599, 711, 826, 973 |
| 2 | 3 | 14–20 | 7 | 340, 466, 575, 677, 775, 882, 969 |
| 2 | 4 | 21–26 | 6 | 369, 494, 622, 745, 851, 965 |
| **2** | **4 systems** | **1–26** | **26** | |
| 3 | 1 | 27–32 | 6 | 345, 461, 588, 714, 842, 958 |
| 3 | 2 | 33–38 | 6 | 342, 453, 565, 688, 819, 929 |
| 3 | 3 | 39–44 | 6 | 383, 491, 612, 734, 842, 951 |
| 3 | 4 | 45–49 | 5 | 373, 505, 652, 799, 945 |
| 3 | 5 | 50–55 | 6 | 338, 464, 586, 713, 818, 941 |
| **3** | **5 systems** | **27–55** | **29** | |
| 4 | 1 | 56–62 | 7 | 359, 456, 555, 652, 766, 861, 960 |
| 4 | 2 | 63–69 | 7 | 339, 443, 543, 647, 751, 856, 959 |
| 4 | 3 | 70–76 | 7 | 313, 393, 507, 623, 740, 857, 957 |
| 4 | 4 | 77–83 | 7 | 335, 438, 539, 642, 746, 850, 954 |
| 4 | 5 | 84–91 | 8 | 331, 425, 519, 592, 670, 744, 839, 952 |
| 4 | 6 | 92–97 | 6 | 362, 474, 588, 697, 823, 950 |
| **4** | **6 systems** | **56–97** | **42** | |
| 5 | 1 | 98–103 | 6 | 335, 445, 572, 686, 837, 955 |
| 5 | 2 | 104–109 | 6 | 339, 459, 576, 674, 815, 956 |
| 5 | 3 | 110–115 | 6 | 355, 490, 606, 721, 837, 959 |
| 5 | 4 | 116–121 | 6 | 356, 489, 622, 735, 856, 959 |
| 5 | 5 | 122–127 | 6 | 340, 460, 577, 713, 833, 958 |
| 5 | 6 | 128–135 | 8 | 330, 452, 534, 622, 721, 828, 882, 954 |
| **5** | **6 systems** | **98–135** | **38** | |

## Repeats and endings

| Signs | First pass | Second pass | Added bars |
|---|---|---|---:|
| Forward at 5, backward after 20 | 5–20 | 5–20 | 16 |
| Forward at 21, backward after 36 | 21–34, then **1.** 35–36 | 21–34, then **2.** 37–38 | 14 |
| Forward at 39, backward after 54 | 39–53, then **1.** 54 | 39–53, then **2.** 55 | 15 |
| Forward at 92, backward after 107 | 92–107 | 92–107 | 16 |

The expanded file traverses **1–20 → 5–36 → 21–34 → 37–54 → 39–53 → 55–107 → 92–135**. The 61 extra bars give 196 in all. The first repeat pair is less distinct than the others. The straight file lets a reviewer hear every printed bar once without committing to the return signs.

## Notation and playback choices

The XML uses sounding pitches and octave-shift directions for the printed 8 lines. The two wavy numbered brackets on page 3 indicate endings. The lower staff uses voice 2 with a full-measure backup. System breaks preserve scan references, while individual stem positions, spacing, ornament shapes and the print's older rest forms follow modern notation conventions. Slurs and hairpin endpoints are placed at nearby note or beat boundaries. The dots on detached notes and the wedge-shaped accents are separate articulations. The score has no added pedal.

Both type-1 MIDIs have a conductor track with written measure markers and two piano tracks on separate channels at 480 ticks per quarter. Playback uses an editorial 132 quarter notes per minute. Dynamics set velocity, hairpins shade the attacks under them, and explicit staccato dots shorten notes. Slurs and italic words remain visual directions. Each grace takes a thirty-second note from its principal note. The tie into 135 sounds continuously for three quarters, followed by the printed rest. The files end at 129,600 and 188,160 ticks respectively.

## Measure-by-measure decisions

Pitch names use scientific notation with C4 as middle C. RH and LH refer to the upper and lower staves. The same entries are in [changes.csv](changes.csv), with a separate category for filtering.

| Measure | Staff | Reading and evidence |
|---|---|---|
| 1 | both | One flat and 2/4. The meter digits have bled together on both staves. Two quarters in the opening and the sustained four-eighth bass pattern confirm the duration. The flat is much clearer on page 3. |
| 1 | both | Set the MIDI quarter to 132 throughout. There is no legible metronome figure. This is an adjustable listening tempo, absent from the notation. |
| 1–4 | both | Read C–G, D–C, B♭–G–E–D in octaves, then C and the dominant chords. The stems, ledger lines and intervening rests are diffuse. The same four-bar outline is especially clear at 88–91. The last treble C5 of 4 is a sixteenth after a sixteenth rest. |
| 1, 3–4 | both | Read ff at 1 and diminuendo across 3 into 4. The opening dynamic is smudged. The comparable ff at 88 supports it. This wedge starts in the descending run, later in the phrase than the wedge at 89. |
| 5–20 | both | Repeat measures 5–20 from the heavy line beneath the Galop heading. The side dots are blurred into the bars, especially at the right edge of system 3. The right-side marks at 5 and left-side marks at 20 match the much clearer signs at 92 and 107. This is the least secure repeat pair. |
| 5, 7, 13, 15 | RH | Take the small upper notes as slashed G5 graces to F5. Each beat has an eighth, a sixteenth rest and a sixteenth. Small flags, rests, dots and beam hooks merge. The head heights and the clearer figures at 92, 94, 100 and 102 support E5 and A5 as the short notes. Short slurs and detached F attacks follow those figures. |
| 5 | RH | Read f and stacc: below the opening figure. The trailing letters are indistinct. The same direction is clear at 92. |
| 6, 8, 14 | RH | Dotted C6, sixteenth rest, then C5 in 6 and 14 or C6 in 8. The flags merge with the downward stems. The last head in 8 is high on the ledger line. The isolated speck below its first C does not resolve into another head. Compare 93, 95 and 101. |
| 9–10 | RH | B♭5–F♯5–G5–B♭5 and A5–E5–F♮5–A5. Sharps, natural and rests touch in the scan. The clearer 96–97 show the accidental placement. The corresponding small articulation dots here are too indistinct to reproduce individually. |
| 11 | RH | Single dotted eighth G5, then F, E and D octaves. A flag and a dark patch touch the first stem. No separate G4 head can be distinguished at its expected height. Measure 98 clearly doubles its G. The short F begins the rising-stem beam here. |
| 11, 19 | LH | Read B♮3 in the G harmony and F3–G3–B♮3 in the packed chord. The adjacent heads fuse. The staggered F and G and natural by B are clearer at 98 and 106. Carry the natural through its measure. |
| 12 | both | C octave, two C5 sixteenths, eighth rest, C5 eighth. Bass changes to treble for G4–B♭4 then back. The little clefs and flat are nearly lost. Their outlines and the distinct change in 99 support this reading. The small mass before the last C5 is a rest. |
| 16 | RH | Dotted C6 alone, sixteenth rest, B♭4–B♭5 sixteenth. The start lacks a distinct lower C head or matching dot. Both are clear in 103, where the opening octave is retained. |
| 17–19 | both | Keep the B naturals in 17 and 19, the dotted E octave in 18 and three LH attacks in 18. The tiny signs and the second beam hook at 18 are weak. The note positions match 104–106. In 18 the LH chord on beat two has a quarter stem. |
| 20–21 | both | Close one repeat and open another at the system break. Read fz at 20 beat two and ff at 21. The faint marks face opposite ways on successive lines. The new strain returns after 36. The dynamics resemble 107–108, where only a backward repeat is printed. |
| 21–24 | RH | Read dotted-eighth and sixteenth pairs in 21–23, C♯ octaves at the end of 22, then dotted quarter G octaves, rest and C octaves in 24. The short beams, sharps and dots are faint. Compare 108–111. The mf appears under the last attack of 24, slightly earlier than the one at 112. |
| 23 | LH | Use B♭3–C4 on the two upbeats. The first cluster has two visible heads. The second is less distinct. A separate low G3 like those in 24–26 or 110 cannot be established here. |
| 25–26 | RH | E5–E6 twice in 25, once in 26. Raise only the last three eighths of 26 to C7–B♭6–G6. A dark broken horizontal mark with a right hook begins above the second attack. The figure and 8 line at 113 clarify the extent. |
| 28, 115 | RH | D7–C7–A6 after the F octave. The small 8 begins after the first flagged eighth and ends at the bar. Speckling above 28 obscures parts of the line. |
| 31–38 | RH | Start 8va at beat two of 31 and finish after the first F of 38. The repeated 8 at the system break continues the line. Its vertical hook falls over the rest in 38. The separate wavy line below is the ending bracket. |
| 33 | LH | Use B♭3–C4 and then G3–C4. The offset heads on the first upbeat and the wider interval on the second are distinct. Both differ from the three-note responses in 34 and 120. |
| 35–38 | both | First ending 35–36, second 37–38, return to 21 after 36. The left hook starts before 35 although the numeral is nearer 36. The bass has a whole-measure rest in 36. The paired sharps on its final RH octave belong to C. |
| 37 | RH | F octave, two eighth rests, then three sixteenths in the time of two. The small 3 and double beam identify the triplet in the last eighth. Sounding notes are C6–D6–E6. |
| 38–39 | both | Start the two-flat signature and the Trio repeat at 39. The flats after the double rule at the end of 38 anticipate the new system. The F4 at the end of 38 remains outside the repeat. A small isolated fleck high over beat two is not used as an articulation. |
| 40, 42, 48, 50 | RH | Keep the distinct approaches to the sharps. 40 ends with an eighth after an eighth rest. 42 has two dots on G4 and a final G♯ sixteenth. 48 has a dotted eighth rest before F♯. 50 has two quarters, G and G♯. |
| 45, 78 | RH | Read E♭5–G5, D5–F5, F5–D6 and E♭5–C6. The last two pairs are sixths. Their ledger heads and offset dotted rhythm can look like the neighboring octave figures. |
| 50 | LH | Use G3–C4 for the second eighth. There is no additional E♭3 head below that interval as there is at 42. |
| 52–54, 85–87 | both | Read the resolving dyad E♭4–A4, then D4–B♭4 and C5–E♭5–F5–A5. Keep opposed accents. The close E♭ and F heads sit on opposite sides of the stem. The V shapes below the bass mirror the upper carets. I transcribed the older zigzag rest signs as quarter rests. |
| 54–55 | both | First ending 54 returns to 39. Second ending 55 continues to 56. The second bracket ends at the double line on page 3. I treated the tiny blot beside “1.” as stray ink. |
| 56, 58 | LH | Read F♯3, A3–C4–D4, D3, A3–C4–D4. The top of page 4 is streaked. Both measures show a sharp before the first bass and a displaced D beside C above each A. I read the direction under 56 as “brill:”. |
| 59–62 | both | Use B♭ then B♮ octaves in 59, E♮3 at 60 and 62 and F♯ octaves in 62. Stains cross the staff. The signs immediately to the left of the affected heads are distinguishable. The first upbeat at 62 has B♭3–C4, the second adds G3. |
| 63 | both | Shorten the initial dotted quarters to quarters. Retain the dotted eighth rests and final sixteenths. The literal dots in both hands give ten sixteenths in a bar of eight. The matching quarter, dotted rest and sixteenth at 65 and 67 support removing the opening dots. Both F naturals and the marcato entry are retained. |
| 69–71 | both | Read the high A octaves in both hands, descending to F at 71. Place p on the last F4 of 71. Wide ledger spacing can suggest an extra step. The bass heads are paired in octaves. The dynamic is aligned with the lead-in to 72. |
| 73, 75, 79, 81, 83 | RH | Use dotted quarter, sixteenth rest and sixteenth. The rest hooks are small, especially in 75. The two attacks fit two beats. This return differs from 40, 42, 46, 48 and 50. The opening bass octave in 73 is retained. |
| 76–77, 80–81 | RH | Join the arcs across the line break at 76–77 and stop the next long phrase on the first F of 81. The arcs reach the system edges. The irregular fleck below the opening A in 76 is disregarded. A dotted A plus two eighths would overfill the bar. |
| 88–91 | both | Restore one flat at 88 and transcribe the four bars again. The natural cancels E♭ beside the surviving B♭. There is no printed D.C. instruction. A thin diagonal mark by the last octave of 90 has no separate head. |
| 92–107 | both | Repeat these sixteen bars once. Continue forward at 108. The dots face right at 92 and left at 107. There are no dots opening a further repeat at 108. |
| 92, 94, 100, 102 | RH | Use a slashed G5 eighth grace before the main F5. The small oblique stroke crosses the flag. Preserve its short slur. The MIDI grace takes 60 of 480 ticks per quarter from the F, with the LH on the beat. |
| 98–99 | LH | Keep B♮3 on the fourth eighth of 98. At 99 beat two change to treble for G4–B♭4 and restore bass before 100. The natural remains in force within 98. The small flat at the treble change restates the signature. The curved F clef and dots before the barline are not a repeat. |
| 101, 103 | both | No added bass attack at the end of 101. Keep C5–C6 in 103. A thin diagonal tail on the last A3 lacks a separate head. At 103 both C heads have augmentation dots. |
| 113, 118–124 | RH | Raise the last three eighths of 113. Start the long 8va on beat two of 118 and stop after beat one of 124. The 8 over 122 continues the previous system. Its final hook lies between the C octave and single C5. Neither 114 nor the beginning of 118 is under a line. |
| 125, 129 | both | B♮4–D5 to B♭4–E5 above C3, G♯3–B♮3, C3, G♮3–B♭3. The paired signs are staggered. The lower natural in the last dyad cancels G♯ and the upper flat restores B♭. |
| 130–131 | RH | Use B♭4–C5–E5 at 130 beat two and B♭3–C4–E4 at 131 beat two. The inner seconds straddle the stems. The second chord is written one octave lower on the following bar. |
| 132–133 | both | Apply 8va only to the two high RH attacks at the barline. The short line starts above the final sixteenth of 132 and stops above the rests of 133. The low RH chord is A3–C4–F4 on two ledger lines. The high LH octave is F3–F4. |
| 134–135 | both | Tie all five pitches from the half notes to the quarters. End with a quarter rest. The vertical stroke between the two chords spans both staves. Each curved line connects equal pitches. The last heavy rule has no repeat dots or return instruction. |

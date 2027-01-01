# Bijou Waltz-Quadrille

Frank V. Beggs · solo piano · F. E. Stevens, Brooklyn, N.Y., 1892

[MusicXML](bijou.musicxml) · [Straight-through MIDI](bijou.mid) · [Measure-by-measure comparison](changes.csv) · [Source and generator](run.py)

I transcribed the two staves of the 29 systems in the supplied Library of Congress images `scans/0002.jpg` through `0006.jpg`, printed pp. 3–7. The archive identifier is `loc-historic-sheet-mus-2023788284-bijou-waltz-quadrille`. The cover spells the composer's name “Frank”. The byline on printed p. 3 has “FRNAK”. I used the cover spelling.

I entered the pitches, rhythms and chords from enlarged systems before examining the MXL contents. I then compared the readings, checked note positions against the staff lines, and enlarged individual passages again, especially crowded chords and ledger lines. The hand entry is the `SCORE` string in `run.py`, with a line for each bar and a divider between staves. No OMR file is an input to the generator. System and page breaks follow the print. Stem direction, spacing and some beaming are left to the renderer or regularized.

## How to find a measure

Numbering runs from 1 to 201 without resetting at page turns or new figures. It includes each separately barred pickup and the editorial division between 67 and 68. Numbers refer to the XML `measure number` attribute. Some readers suppress the numbers of partial bars.

| Scan | Printed page | Measures | First measure of each system, top to bottom |
|---|---|---|---|
| 0002 | 3 | 1–34 | 1, 9, 14, 19, 27 |
| 0003 | 4 | 35–78 | 35, 43, 52, 61, 69, 74 |
| 0004 | 5 | 79–118 | 79, 84, 93, 102, 110, 114 |
| 0005 | 6 | 119–161 | 119, 127, 135, 141, 146, 154 |
| 0006 | 7 | 162–201 | 162, 167, 173, 178, 186, 194 |

## Form and playback

There are **three numbered figures**, followed by **FINALE** and an eight-bar **CODA**. Each return has both the text “D.S.” and a second segno over the closing barline. I take the earlier sign in the same section as the return point. These are the eight visible segnos.

| Heading and extent | First segno | D.S. text and terminal segno |
|---|---|---|
| 1. · 1–60 | p. 3, system 2, over the barline after the C5 pickup in 9, entering 10 | p. 4, system 3, end of 60 |
| 2. · 61–101 | p. 4, system 5, start of 69 | p. 5, system 3, end of 101 |
| 3. · 102–134 | p. 5, system 5, start of 110 | p. 6, system 2, end of 134 |
| FINALE · 135–193 | p. 6, system 3, double bar after the fermata in 135, entering pickup 136 | p. 7, system 5, end of 193 |
| CODA · 194–201 | No segno | Final fermata and double bar in 201 |

The **crossed circle** at the double bar between 159 and 160 on p. 6 matches the one above the start of 194 on p. 7. I read it as the likely departure point to the CODA on a return through the Finale. The separate FINALE heading is already present at 135. The print gives no detailed instructions about how many passes to dance or exactly when to take the coda.

**The MIDI plays 1 through 201 once in page order.** It includes both 160–193 and the CODA. This makes the entire print audible in sequence and avoids imposing a return itinerary. The XML stores the signs and words as visual directions with no jump commands. MIDI timing is a listening reference at an editorial 120 quarters per minute throughout, with no extra fermata delays, pedal or rubato. The two hands use separate piano channels. Ties sustain across their written spans. The small notes at 69, 73 and 77 take a thirty-second from the following attack. See 135 below for the separate opening gesture.

## Signatures read from the plates

Both staves have the same signature state. Zero flats, one flat and two flats correspond here to C, F and B♭ major. The XML specifies the actual fifths counts 0, −1 and −2. A single flat is B♭, two are B♭ and E♭. The table includes restatements, including when the key changes under the same meter. A courtesy at the end of a system announces the **next** measure and consumes no time.

| Effective measures | Printed page | Key signature | Meter | Evidence |
|---|---|---|---|---|
| 1–8 | 3 | none | 3/4 | Figure 1 opening, clear 3 over 4 after the clefs |
| 9–16 | 3 | B♭ | 6/8 | Announced after 8 and repeated at 9 |
| 17–18 | 3 | B♭ | 3/4 | Meter alone changes after the heavy double bar |
| 19–34 | 3 | B♭ E♭ | 3/4 | Announced after 18 and repeated at 19 |
| 35–42 | 4 | B♭ | 6/8 | E♮ cancels the second flat after 34, confirmed at 35 |
| 43–44 | 4 | B♭ | 3/4 | Announced after 42 and repeated at 43 |
| 45–60 | 4 | B♭ E♭ | 3/4 | Both signatures printed mid-system after 44 |
| 61–68 | 4 | B♭ E♭ | 3/4 | Both restated at Figure 2 |
| 69–83 | 4–5 | B♭ | 2/4 | E♮ and 2/4 after 68, repeated as one flat and 2/4 at 69. The page turn at 79 continues this meter |
| 84–85 | 5 | B♭ | 3/4 | Announced after 83 and repeated at 84 |
| 86–101 | 5 | B♭ E♭ | 3/4 | Both printed mid-system after 85 |
| 102–109 | 5 | none | 3/4 | Figure 3 starts with bare clefs and 3/4 |
| 110–116 | 5 | B♭ | 6/8 | Announced after 109 and repeated at 110 |
| 117–118 | 5 | B♭ | 3/4 | Meter alone changes within the last system |
| 119–134 | 6 | B♭ E♭ | 3/4 | Printed after 118 and again at 119 |
| 135 | 6 | B♭ | 2/4 | FINALE opening |
| 136–143 | 6 | B♭ | 2/4 | Both restated immediately after the fermata and double bar |
| 144–145 | 6 | B♭ | 3/4 | New meter before the high F in 144 |
| 146–161 | 6 | B♭ E♭ | 3/4 | Announced after 145 and repeated at 146 |
| 162–175 | 7 | B♭ | 2/4 | E♮ and 2/4 after 161, confirmed at the page opening |
| 176–177 | 7 | B♭ | 3/4 | Meter changes within system 3 |
| 178–193 | 7 | B♭ E♭ | 3/4 | Announced after 177 and repeated at 178 |
| 194–201 | 7 | B♭ E♭ | 3/4 | Both restated at CODA |

The remaining system starts reprint only the key. One flat appears at 14, 74, 79, 114, 141, 167 and 173. Two flats appear at 27, 52, 93, 127, 154 and 186. The new system at 79 is especially easy to misread in isolation. The 2/4 printed at 69 governs it until 84. The apparent disagreement at 34–35 is resolved by the end-of-line cancellation on p. 3, which anticipates exactly the p. 4 opening.

## Editorial decisions and remaining uncertainty

* **9, 34–35, 60, 68, 136, 193.** Bars 9, 35 and 136 each contain one eighth. Bars 34, 60, 68 and 193 contain five eighths each. The latter all have a quarter attack, a quarter rest or bass note, and an eighth rest. I preserved the durations as printed with `implicit="yes"`, including 68 before a new 2/4 passage. There is no invented rest to fill the bar. I would not assume every fragment pairs with its immediate neighbor.
* **10–16.** The tops of the high bass chords sit close to the extra lines. I read A3–C4–F4 in 10–11 and 14, but A3–C4–G4 twice in 13, where the third ledger is visible. In 16 the last two bass chords have only B♭3–C4. Short ledger strokes and ink spread make these voicings worth checking.
* **17–18.** I retain the wide F1–A2 on beat two of 17. The lower head is on the fourth ledger below the bass staff. In 18 the crowded upper chord reads A4–C5–E♭5–F5. The displaced head immediately left of F5 takes the flat.
* **38.** The last E5 looks like an unflagged quarter. I supplied an eighth, matching its bass attack and the corresponding figure in 42. A quarter would give the treble seven eighths in 6/8.
* **56 and 95.** I read the displaced sharp as C♯4 and the natural as E♮3. In 56 the accented bass chord E♮3–G3–B♭3–C♯4 looks like an undotted half with no following rest. I sustain it for the full bar as a dotted half. A half followed by a quarter rest is another possible repair. In 95 the E♮ bass is separate from the two G–B♭–C♯ chords.
* **66–68.** The low head of the last treble chord in 66 appears below the C ledger, giving B♭3–F4–C5. The plate shows no dividing stroke between the dotted-half chord in 67 and its tied quarter in 68. I inserted the barline after the three bass beats, following the analogous cadence in 7–8. This affects all subsequent measure numbers.
* **69, 73, 77 and 82–83.** I read each small B♮4 before C5 as an unslashed grace eighth with a short slur. In 82 the crowded accidentals give G♯3–B♮3–D4–F4 on beat two. I retain the explicit B♭3 in the final bass chord of 83. The flats and naturals are very close to the adjacent heads.
* **108–109, 128–129.** The tied octave at the end of the third introduction is C5–C6, with two ledger lines at the top. In 128 the bass sharp is crowded between two heads. I read F♯3–A3–D4 on both weak beats. In 129 the upper line is D6 quarter, E♭6 dotted quarter, B♮5 eighth.
* **135.** A full-size double-flagged chord in both hands precedes a half chord with fermatas. Counting both literally gives nine sixteenths in 2/4. I encoded the first attack as an unslashed grace sixteenth and let it use the first sixteenth of the held chord in MIDI. A separately timed prefatory stroke is plausible. This is the largest rhythmic interpretation in the Finale.
* **138, 142–144.** I read the descending pairs at the ends of 138 and 142 as A5–F5 and B♭5–A5 respectively. Ledger spacing widens in 143. I count the rising line G5–F♯5–G5–A5–B♭5–C6–D6–E6, reaching F6 on the downbeat of 144.
* **159–161.** I read the last third of 159 as F5–A5, then F5–B♭5 at 160. One arch spans the repeated dyad into 161. I sustain both pitches under that arch.
* **195–196.** Three curved strokes connect two different bass chords, F3–A3–E♭4 and F3–B♭3–D4. I tied only the common F3 and used a slur for the change of harmony. In 200–201 all three upper pitches match, so all three are tied.

These are readings of the supplied impression. A bar that passes a duration check can still contain a mistaken pitch or accidental.

## Audit of the Audiveris exports

I read the nine exports in filename order, with mvt1 before mvt2. The log messages about unreliable rhythm occur across all five music pages. The export numbers restart, and even within a page a logged stack number can differ from the exported measure number. The local numbers below are the **MusicXML numbers in the MXL files**. All other measure references are to this edition.

### Missing or late signature states

| Export | Edition measures | What a sequential read of that export gives |
|---|---|---|
| 0002 | 1–8, 17–18 | Neither opening signature is encoded. No flats is the ordinary default, but 3/4 is missing. It keeps 6/8 through the two 3/4 bars at 17–18 and ends in two flats, 3/4, omitting the announced change for 35. |
| 0003.mvt1 | 43–44, 45–51 | Opens correctly at 35. It delays 3/4 to 45 and the second flat to 52. |
| 0003.mvt2 | 69–78 | Changes to one flat but retains 3/4 where 2/4 is printed. |
| 0004.mvt1 | 79–83, 86–92 | Starts without meter, so carrying the preceding OMR state would give the wrong beat count. The second flat arrives at 93 instead of 86. |
| 0004.mvt2 | 102–109, 117–118 | Omits the explicit reset to zero flats needed when joining the files. It keeps 6/8 through 117–118 and misses the announcement for 119. |
| 0005.mvt1 and mvt2 | 119–161 | The active signatures agree within these movements. The end of 161 omits the announced return to one flat and 2/4. |
| 0006.mvt1 | 162–177 | One flat but no meter at 162. The 2/4 passage and the 3/4 at 176 are both untagged. The first time declaration is at 178. |
| 0006.mvt2 | 194–201 | Correct two flats and 3/4. The coda sign and heading are missing. |

The comparison starts each file with an unspecified state until it declares one. An absent key in a standalone C-major file need not sound wrong. It matters when the previous file ends with two flats. None of the nine exports encodes the printed segnos, coda symbols or D.S. words as such.

### Bar alignment

Eight local measures occupy the space of a courtesy signature or cancellation. Their spurious notes or rests are excluded.

| Export | Extra local numbers | After edition measures, respectively |
|---|---|---|
| 0002 | 9, 36 | 8, 34 |
| 0003.mvt2 | 8 | 68 |
| 0004.mvt1 | 6 | 83 |
| 0004.mvt2 | 9, 19 | 109, 118 |
| 0005.mvt2 | 12, 28 | 145, 161 |

Three local spans require special alignment. Local 20 of 0003.mvt1 covers 55–56 and loses the accented bass chord. Local 7 of 0003.mvt2 covers the unbarred cadence at 67–68 discussed above. Local 18 of 0005.mvt2 covers 151–152 and puts the held D6 into the preceding bar. Only the middle case requires supplying a division missing in the print itself.

### Note, rhythm and marking differences

This index lists the other bars with at least one event or marking difference. The separately aligned spans and signature-only differences are covered above. [changes.csv](changes.csv) gives the corresponding local numbers and the actual readings on both sides, including plausible alternatives at uncertain spots. The differences include omissions, additions, wrong durations and offsets, accidentals, ties and selected expressive marks. A single timing error can displace many subsequent events in one bar.

| Export | Edition measures with differences | Example from the plate |
|---|---|---|
| 0002 | 1–2, 10–18, 20, 22–25, 28–29, 31, 33–34 | In 1 the treble dotted half starts on beat one. In 14 all six treble notes are ordinary eighths, despite the export's opening triplet durations. In 29 the chromatic run includes F♯5 and A5. |
| 0003.mvt1 | 36–46, 49–52, 57–60 | 37 has four lower-staff chord attacks. The export drops the whole staff there. In 59–60 the B♭ octave is tied across the bar. |
| 0003.mvt2 | 61, 64, 66, 69–70, 72–74, 77–78 | 64 ends on F♯5. The small natural notes in the 2/4 strain are ornaments. |
| 0004.mvt1 | 79–83, 85–86, 88–89, 92–96, 98, 101 | In 82 the treble sharp belongs to C5. The dotted half in 92 lasts three quarters, while the export gives it three and a half. In 98 the three quarters are F5–A5–G5. |
| 0004.mvt2 | 102–118 | The opening waltz has three bass beats in 102. I see no printed fp in 104. In 117 a single F5 is followed by two eighth octaves and a quarter octave. |
| 0005.mvt1 | 119–132, 134 | The dots in the opening dyads fill 3/4. The octave attacks in 125 follow two beamed eighths. The final treble attack in 134 is B♭5. |
| 0005.mvt2 | 135–144, 146, 148–149, 153–161 | In 136 the C5 pickup is an eighth against an eighth rest. The export loses the high F6 in 144 and the opening half note D6 in 158. |
| 0006.mvt1 | 162–165, 167–175, 177–178, 181–184, 187, 189–193 | 162 begins with two quarter octaves C–D. Both heads of the second octave in 167 have sharps. The held octaves in 182–183 occupy full bars. |
| 0006.mvt2 | 194–201 | The first B♭5 in 196 is present. In 199 the alternating low notes are B♭1 and B♭2. The final tied chord in 201 has three heads and is followed by two quarter rests. |

For ordinary note rows the CSV lists only the events left over after matching by staff, written pitch with alteration, onset, duration and tie state. For example, `F#5@1/2+1/2q` means F♯5 starting half a quarter into the measure and lasting half a quarter. Zero duration denotes grace notation. A trailing `~` starts a tie and `<` ends one. Markings use staff number and offset where available. A question mark denotes an undeclared signature. A vertical stroke separates complete bars in a merged span or the two staves of an extra slice. The audit ignores layout coordinates, voice identifiers, beam styling and stem directions.

## Reproduction and checks

Run from this directory with Python 3.10 or later, without optimization so the assertions run. The generator needs only the standard library. It overwrites the two music files beside the script and prints their SHA-256 digests.

```sh
python run.py
sha256sum bijou.musicxml bijou.mid
```

I repeated generation in an empty directory containing only `run.py` and `requirements.txt`, using isolated Python 3.14.9. Both files matched byte for byte.

```text
4db68bd03abf85a6760119853676cb5b975d6ea63d60db8c7160a7fcd6c3d4cd  bijou.musicxml
91c6596facef30a5c4176dc4f0507c9cb76dda50295db998383c97a726adaac2  bijou.mid
```

* `run.py` checks each hand against its meter or the explicit list of short bars, writes a single two-staff piano part, then reads the serialized XML to build the MIDI. It checks the backup distances, chord lengths, pitch range, tie continuity and total duration.
* I also ran [verify.py](verify.py) with music21 10.5.3 and Mido 1.3.3. Both staves parsed as 201 measures, with 194 full and seven short bars each, totaling 556½ quarters per hand. All 2,155 MIDI attacks and releases matched the independently parsed notation after ties and grace timing. The 480-tick-per-quarter MIDI ends at tick 267,120, or 4 minutes 38.25 seconds. These optional checks can be repeated with the commands below.
* [compare.py](compare.py) reads the original sibling `../omr/` directory and the generated XML to regenerate the 335 comparison rows. It is separate from score generation.

```sh
python -m pip install music21==10.5.3 mido==1.3.3
python verify.py
python compare.py
```

# Magic Polka · Trio and Coda al Fine

Henry G. Thunder · Baltimore, Henry McCaffrey, 1852 · Library of Congress 2023805450

**The Trio is unsigned.** Both clefs lead directly to 2/4 on printed page 4. There is no sharp or flat beside either clef on any of its five systems. I set zero fifths explicitly. C major is an editorial description supported by the opening C harmony and the cadences at T08 and T24. The Coda begins on the last system of the same page with **one sharp and 2/4 on both staves**. It continues in G major through Fine.

## Files and rebuild

Run these commands from the directory containing the original README.

```sh
python3 out/run.py
python3 out/run.py --check
```

Python 3.9 or newer suffices. There are no dependencies to install. The first command writes `Trio.musicxml`, `Coda.musicxml` and `concordance.csv` beside the script. The second validates a fresh build in memory and compares all three files byte for byte. The kit also works on its own, with `python3 run.py` from inside the kit directory.

I read the pages and enlarged details of the scans by eye, including the portions where the exports already had two parts. The two lists at the top of `run.py` contain the complete written pitches, chords, rests, rhythms, beam groups and most articulation and slur markings. `HOLDS` gives the second stems in the bass and `MARKS` gives directions. The program needs neither the scans nor the exports to rebuild. It performs no image analysis or recognition.

## Why the measure counts change

There are **24 printed Trio bars and 34 printed Coda bars** before expanding repeats. The scans have no printed measure numbers. The IDs below are the MusicXML measure IDs. Each file numbers its own bars consecutively from 1. The Coda includes its four bars on 003 and all 30 bars on 004.

At the defects the export has serialized two simultaneous staves as consecutive five-bar blocks in P2. The matching widths and system starts in the XML corroborate the printed barlines. For example, 003.mvt1 mm. 5 and 10 are 220 and 230 units wide, and mm. 6 and 11 are 172 and 173. In 004, mm. 1 and 6 are 250 and 258, and mm. 2 and 7 are both 154. The two blocks describe the same horizontal span with different clef assignments. Counting each as a separate span would play one hand five bars late and require inventing another staff for each block.

| Image and physical system | Score IDs | Export | Upper measure numbers | Lower measure numbers |
|---|---|---|---|---|
| 003 · 1 | T01–04 | 003.mvt1 | 1–4, P3 staff 1 | 1–4, P3 staff 2 |
| 003 · 2 | T05–09 | 003.mvt1 | 5–9 | 10–14 |
| 003 · 3 | T10–14 | 003.mvt1 | 15–19 | 15–19 |
| 003 · 4 | T15–19 | 003.mvt1 | 20–24 | 25–29 |
| 003 · 5 | T20–24 | 003.mvt1 | 30–34 | 30–34 |
| 003 · 6 | C01–04 | 003.mvt2 | 1–4 | 1–4 |
| 004 · 1 | C05–09 | 004 | 1–5 | 6–10 |
| 004 · 2 | C10–14 | 004 | 11–15 | 16–20 |
| 004 · 3 | C15–19 | 004 | 21–25 | 21–25 |
| 004 · 4 | C20–24 | 004 | 26–30 | 26–30 |
| 004 · 5 | C25–29 | 004 | 31–35 | 31–35 |
| 004 · 6 | C30–34 | 004 | 36, 37, 38a, 38b, 39 | 36, 37, 38a, 38b, 39 |

**One missed barline offsets the Coda count in the opposite direction.** On the last system of 004 the upper barline lines up with the return to bass clef below. Export m. 38 contains the detached B and rests, then another entire half-note chord. C32 ends with the rests. C33 holds the chord for two beats. C34 receives the tied eighths, the rests and Fine. The lower staff's extra cluster at the very end of export m. 39 has no counterpart in the print. The Coda count is 4 + 39 − 10 + 1 = 34.

`concordance.csv` gives the individual crosswalk for every export number. The script checks coverage of 003.mvt1 1–34, 003.mvt2 1–4 and 004 1–39. The two uses of export 38 identify its first and second portions.

## Signature and clef checks

* Printed page 3 (002) shows a sharp and 2/4 at both the Introduction and the Polka. Both parts at the opening of each 002 export agree. The isolated zero-fifths and treble-clef reading in 002.mvt2 P2 m. 19 conflicts with the printed lower staff. The Polka closes in G.
* Printed page 4 (003) restates the meter at the Trio and at the Coda. The Trio export omits meter and key declarations, including in the better separated mm. 15–19 and 30–34. Those systems have no printed signature change. F naturals in the Trio are intentional, with a local F sharp at T15. The Coda export on 003 supplies 2/4 but omits the visible key.
* Printed page 5 (004) repeats the sharp at each system. The export opens with one fifth in both parts and no new meter. At mm. 21, 26 and 31 it changes key or clef in individual parts. The scan still shows one sharp on both staves, including at the `Staccato.` passage. I retained 2/4 and one sharp throughout. The lower staff really does switch to treble at the end of C29, effective in C30–32, and back to bass for C33–34. The upper staff stays in treble.

## Reading and notation decisions

Each file is a MusicXML 4.0 piano part with two braced staves. Voice 1 is upper, voice 2 lower. Common-stem chords use one onset. A backup separates simultaneous lines. The layout requests system breaks at the original boundaries. Font, spacing, page turns and the vertical positions of marks are left to the reader. The section names serve as titles. I did not supply a tempo, fingering, realization of the graces, or a repeat expansion.

**Rhythm and shared stems.** The quarter is 12 divisions. An eighth is 6, a sixteenth 3, and a triplet sixteenth 2. A small two-flag note is an unslashed grace with no metrical duration. The two-hook rests before short pickups are sixteenth rests. I read the old oppositely facing single-hook rest signs by their context, particularly the eighth rest followed by a quarter rest in T16, C32 and C34.

* At T04, T10, T20 and C08 the bass head has an extra upward stem and a dot. I read a dotted quarter held over the three beamed eighths. This is the least certain rhythmic detail. The first offbeat chord aligns with the upper eighth subdivision and has no second beam. The held voice skips the final eighth where the moving voice has its printed rest.
* At T13–15, C18–20, C23 and C25 the extra plain stems give two held quarters against four moving eighths. Voice 3 shares the same pitch and onset as the beamed note. This preserves both stem values. A reader may display separate unison heads or double their playback. Count the common attack once. The little dots alongside the upward stems in C18–19 are read as articulations in the surrounding staccato passage.
* The numbered groups at C01, C03, C05, C07 and C08 are 3-in-2 sixteenths. In C08 the group follows the first eighth. Short arcs centered on a numeral are represented by the tuplet, with the longer C03 phrase slur retained. I follow the printed beam groups, including groups crossing the beat. No silent bars or balancing notes were added.

### Trio

* **T01–04 and T17–20.** The small notes at T01 and T17 sit at different heights. I read G5 and E5 respectively, with some uncertainty at T01 because the head touches the top line. Both lead to E5–E6. T03 and T19 rise G5, B5, C6, D6, E6, F6. The second head is above its ledger line. T04 ends D5 while T20 repeats E5. The latter's final head is in the same space as the preceding one.
* **T05–09 and T21–24.** T05 and T21 begin with small A5s. The offbeat chords in T05 are A3–D4–F4. The corresponding chords in T21 sit lower at F3–A3–D4. T06 and T22 return to the higher position. I treated a small dash beside the third T06 octave as a stray mark. T07 and T23 ascend stepwise from G5 through E6, with the extra dots in T07 retained. The lower final chord there contains the adjacent F3 and G3 plus B3. T08 fills the second beat with two sixteenths and an eighth. T24 sustains C5 for a quarter. The backward repeats after T08 and T24 and the forward repeat at T09 preserve the two strains. The first starts at the beginning by implication.
* **T09–12.** The small C5 after the repeat leads to C octaves, then B-flat and A-flat octaves. The bass starts F2–F3. I join the broken slur from the last C6 to T10's G5 across the system. T11 has E-flat octaves over A-flat bass, T12 B-flat and E-flat over E-flat bass. I kept the repeated flats on the final E6 of T11 and E5 of T12. All local alterations are applied to their own staff, octave and bar.
* **T13–16.** I kept the explicit B natural in the T13 bass, the G and A-flat octaves above it and the F3–G3 seconds on the offbeats. T14 has C3 under E-flat3–G3. T15 has A-flat2 under D3–F3, then D3–F-sharp3. The B natural at the start of T16 is explicit. The G2–G3 attack below is a single eighth followed by rests. The crescendo hairpin in T15 leads to the printed forte in T16.

### Coda al Fine

* **C01–08.** The opening resembles the Polka on 002. I followed the Coda's own notes, including the small E5 before D5 in C04. The first bar of 004 pairs two C5–D5–C5 triplets and low D4s with alternating F-sharp2–F-sharp3 octaves and D3–A3–C4 chords. C06 has a fourth-slot bass rest. At the end of C07 the close lower notes are G3 and A3 under C-sharp4. The heavy double bar at C08 has no complete pair of repeat dots on either staff. I treated the isolated spot to its right as ink.
* **C09–16.** C09 and C13 have D2–D3 followed by three D3–A3–C4 chords. C10 and C14 answer with G octaves and D3–G3–B3. In C11 I read the touching upper heads as C5–D5 and the offbeat bass chords as A3–C4–D4. C12 starts B4–D5. I kept the different dots in C10 and C14. The chromatic neighbor in C15 is spelled E sharp. C16 descends in sixths and ends on a single D5 above a held D chord.
* **C17–24.** I kept the upper octave pairs and the single high notes where the lower heads disappear. C20 has a local C sharp in the bass. C23 has E-flat3 followed by G3–B-flat3–C-sharp4. The printed 8va applies to all of C23, then again from the final D5 of C24 through C26. The last 8va begins at beat two of C30 and includes the detached B in C32, with loco over the rests. Only the upper staff shifts. The tables store the printed pitches, and the XML stores sounding pitches with downward display shifts of one octave.
* **C25–32.** In C25 and C27 the initial D sharp also governs the returning D in that bar. The chromatic runs keep E sharp, G sharp and A sharp as spelled. I treated the arcs between different lower chords in C29–30 as slurs. The rising upper phrase continues across the system break. The short vertical strokes on the isolated Bs in C32 are staccatissimo marks.
* **C33–34.** I interpreted the outer curves as tying the full unchanged chord, including inner D4. The upper chord is B3–D4–G4 and the lower octave G2–G3. All five pitches carry both playback and notation ties. The final release, rests, Fine and terminal barline close the score.

**Expression.** I retained the visible dynamics, text, wedges, principal slurs, accents, dots and pedal signs. Carets are strong accents. Small indistinct specks were omitted. Slur ends and hairpin positions are editorial where the ink falls between attacks. The short swell at C20 spans the first two eighths. The diminuendos in C29–30 run to the printed piano marks. Pedal starts are placed at the opening attacks of T09, T11, T12, C09, C10, C13 and C14, with the stars at the ends of those bars. No extra pedal is inferred from similar figures.

## Verification

The builder reads back each XML stream and checks bar count, cursor movement, note values, chord durations, the two populated staves, shared bass attacks, and paired beams, slurs, tuplets, ties, pedals, octave shifts and wedges. The 24 Trio and 34 Coda bars each occupy exactly two quarter beats per staff.

I also loaded both scores with ProxyMusic 4.0.3 and checked them against its MusicXML 4.0 XSD. For the offline schema check I supplied local declarations for unused XML and XLink attributes because the bundled schema lacks those two imports. These independent checks are separate from the dependency-free build. They check file structure. The pitch and expressive readings remain subject to the visual judgments described above.

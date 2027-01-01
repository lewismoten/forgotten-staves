# Gramercy Park Polka — scan review

**49 printed measures.** Page 1 has 24 and page 2 has 25. The shipped transcription skips the E♭ return at the far right of page 1, system 3. All 15 duration flags identify errors in the transcription. Both staves of the corrected score now fill every 2/4 bar.

The [corrected MusicXML](gramercy-park-polka-fixed.musicxml) uses the printed order. **Old** numbers refer to the shipped XML and duration report throughout this review. Old 1–16 keep their numbers, the insertion is **new 17**, and old 17–48 become new 18–49. The scans have no printed bar numbers.

[changes.csv](changes.csv) uses old numbers and `16+1` for the insertion. Each changed rhythm or set of pitches is shown as a full staff-measure in XML order, including any replaced voices. The corrected XML carries the printed beam groups. In the event lists, `+` joins chord members, `b` and `#` alter a pitch, and a bare letter is natural. `@1`, `@2`, `@3` and `@4` mean a sixteenth, eighth, dotted eighth and quarter. Fractions after `@` also count sixteenths. `R` is a rest, `v` marks a voice, and `backup` and `forward` move the XML time cursor. `@grace` adds no metrical time. Tie and articulation rows count original XML note elements from 1, including rests and chord members.

## 1. Printed measures by system

I decoded [001.jpg](../scans/001.jpg) and [002.jpg](../scans/002.jpg), inspected both full pages, then read enlarged regions of the original pixels. I followed the barlines across the space between staves and checked the rhythms on each side. Each x value below is an approximate **right boundary** in original pixels from the left. Paired strokes at a repeat or final bar count once. I excluded the signature space before a line-opening repeat.

| Page / system | Bars | New numbers | Old numbers | Right boundaries, x in pixels |
|---|---:|---|---|---|
| 1 / 1 | 5 | 1–5 | 1–5 | 2202, 2820, 3443, 4078, 4721 |
| 1 / 2 | 6 | 6–11 | 6–11 | 1865, 2471, 2980, 3689, 4160, 4730 |
| 1 / 3 | 6 | 12–17 | 12–16, then gap | 1826, 2386, 2964, 3500, 4006, 4740 |
| 1 / 4 | 7 | 18–24 | 17–23 | 1810, 2330, 2825, 3341, 3823, 4327, 4710 |
| 2 / 1 | 5 | 25–29 | 24–28 | 2076, 2729, 3345, 3991, 4621 |
| 2 / 2 | 5 | 30–34 | 29–33 | 1947, 2615, 3206, 3946, 4623 |
| 2 / 3 | 5 | 35–39 | 34–38 | 1960, 2628, 3285, 3941, 4623 |
| 2 / 4 | 5 | 40–44 | 39–43 | 2007, 2614, 3290, 3952, 4620 |
| 2 / 5 | 5 | 45–49 | 44–48 | 1974, 2625, 3298, 3967, 4590 |

The geometric count is right on page 1. On page 2, system 1 opens with four flats and a forward repeat at x ≈ 1315 before any notes. System 3 has a distinct fifth bar of B♮ and F octaves beyond x ≈ 3941. System 4 has two separately bracketed full measures and three more bars, starting with the run marked *mf*. Its final bar lies beyond x ≈ 3952. The supplied page-2 vector 6 + 5 + 4 + 4 + 5 actually totals 24. The visible five groups of five give 25.

## 2. The missing bar and the signatures

The [scan detail and onset table](missing-measure.md) identify **new m. 17**. The backward repeat closes old m. 16. Three flats then precede four rising sixteenths F♯4–G4–B♭4–E♭5 and two eighth dyads B♭4 + G5 and B♮4 + G5. The bass has an E♭2 + E♭3 octave, two G3 + B♭3 + E♭4 chords and a rest, all eighths. Old m. 17 already contains the beginning of the next system, C5 + G5 followed by F5. Its separate duration error is covered below.

The scans show two differences from the key changes in the supplied description.

* **Old 1–8** have three flats. Just after the double repeat in system 2, at x ≈ 3000–3140, both staves show B♭, E♭ and an A cancellation. **Old 9–16** are in B♭ major. The two flats at the start of system 3 continue that key. The natural in the lower signature cancels A♭, leaving the first bass C3 unaltered.
* **New 17–24** return to three flats. **New 25–49** have four flats, including D♭, at every system opening on page 2. The A♭ bass figure and closing A♭ chord agree with the signature.

I restored the repeat after old 16, *Fine* at old 23 and *D.C. al fine* at old 48. The backward repeat at old 8 returns to the beginning. The numbered alternatives are old 39 and 40, now 40 and 41. In those two bars the lower staff shows one quarter chord and a single short hooked rest sign against a full upper second beat. I assigned the whole remaining beat to silence in each. The precise rest glyph is less clear than the rhythm.

## 3. The 15 flagged measures

The span columns count **sixteenths** in the shipped file, with 8 expected. They show the furthest time reached on each staff, accounting for chords, backup and forward instructions. A span of 8 can still hide an omitted note, extra voice or spacer. All 15 are genuine transcription errors. None is a pickup, tie allowance or shortened ending.

| Old | New | RH / LH span | Verdict and scan evidence |
|---:|---:|---:|---|
| 4 | 4 | 12 / 8 | Error. Only two eighth dyads precede G6–E♭6–B♭5–G5 in sixteenths. The XML duplicates a dyad and lengthens a run note. |
| 7 | 7 | 7 / 7 | Error. D5 precedes C♯5, the D5 + C6 dyad is dotted, and three bass eighths leave an eighth rest. |
| 12 | 12 | 8 / 10 | Error. The bass has four eighths. An extra tied F3 + A♭3 + E♭4 was inserted between B♭2 and its answering chord. |
| 16 | 16 | 8 / 9 | Error. Three B♭2 + F3 + B♭3 attacks, eighth–eighth–quarter, fill the cadence. No extra F3 + A3 sixteenth precedes the second attack. |
| 17 | 18 | 6 / 6 | Error. System 4 opens with two eighths and a full A♭4 + C5 quarter. The bass ends with an eighth rest after three attacks. |
| 19 | 20 | 9 / 8 | Error. Two eighth dyads precede four high sixteenths, including B♭5. The XML overlaps voices and loses the first two bass attacks. |
| 20 | 21 | 7 / 7 | Error. G4 is visible between F♯4 and B♭4. Three beamed bass attacks and a rest replace the XML spacers. |
| 22 | 23 | 7 / 7 | Error. The two dots on D5 + C6 give a dotted eighth before B♭5. The last bass rest is an eighth. |
| 28 | 29 | 8½ / 8 | Error. The opening beam joins G4–A♭4–C5–E♭5. There is no tied E♭5 thirty-second after G4. |
| 34 | 35 | 9 / 8 | Error. The two groups of four are F5–B♮4–B♮4–F5 and F5–A♭5–G5–F5. The extra E♭5 has no head. |
| 37 | 38 | 12 / 9 | Error. Six parallel octave sixteenths and an eighth occupy one line. The bass has an F octave, two chords and a rest. |
| 38 | 39 | 10 / 8 | Error. Both hands attack together in an eighth, two sixteenths and two eighths. The inserted E♭ octave is absent. The first ending starts next bar. |
| 44 | 45 | 7⅓ / 4 | Error. Slashed F5 is a grace note. The lower beam covers three ordinary eighths followed by an eighth rest, with no triplet sign. |
| 45 | 46 | 20 / 20 | Error. Four rising sixteenths and two eighths sit over two bass–chord pairs. The XML has false quarters and a full-bar forward skip. |
| 46 | 47 | 8 / 16 | Error. A hidden half rest doubles the lower span. D♭2, two chords and a rest are four eighths. The small upper G5 is a grace note. |

In the fixed file I also repaired omissions that left the total unchanged, including the final bass octave in old 8, the second-beat dyad in old 21, C5 in the descent in old 30, and the last quarter in old 48. Small slashed notes appear in old 25–27, 29, 42–44 and 46. I retained the clearly printed dynamics *mf*, *ff*, *mf* at old 24, 32 and 41 and omitted OMR articulation marks without a clear printed counterpart. The CSV gives the individual readings.

**Validation.** Both parts loaded in music21 10.5.3. I checked all 98 staff-measures against the XML for onset, pitch, duration and total length. Each has 20,160 divisions, or two quarter beats. The score passed a local MusicXML 4.0 schema check using the installed ProxyMusic schema with local declarations for unused XML and XLink attributes.

**Playback caveat.** The written score keeps both ending brackets and the D.C. With the D.C. handled separately, music21 expands the barline repeats to 80 measures per part and correctly skips new 40 on the second pass. Returning through new 1–24 without internal repeats then gives 104. In a single automatic `expandRepeats()` call, music21 10.5.3 played new 40 twice before 41, giving 105 on both staves. The written order and the two ending brackets are correct. The supplied MIDI is unchanged.

## 4. Clefs at all nine system starts

The upper G curl surrounds the second line from the bottom. The lower F dots straddle the fourth line. No octave numeral is printed. In the table, G2 and F4 identify each clef by its **staff line**. The fixed file sets these clefs at the start and carries them forward.

| Page / system | Old start | New start | Upper | Lower | Comparison with shipped XML |
|---|---:|---:|---|---|---|
| 1 / 1 | 1 | 1 | G2 | F4 | Both correct |
| 1 / 2 | 6 | 6 | G2 | F4 | Both correct |
| 1 / 3 | 12 | 12 | G2 | F4 | Both correct |
| 1 / 4 | 17 | 18 | G2 | F4 | Both correct |
| 2 / 1 | 24 | 25 | G2 | F4 | Lower XML F on line 5 is wrong through old 28 |
| 2 / 2 | 29 | 30 | G2 | F4 | Both correct, ordinary bass continues |
| 2 / 3 | 34 | 35 | G2 | F4 | Both correct |
| 2 / 4 | 39 | 40 | G2 | F4 | Upper XML octave change −1 is unsupported through old 43 |
| 2 / 5 | 44 | 45 | G2 | F4 | Upper XML F on line 3 is wrong through old 48 |

I reread the heads against the printed clefs. In particular, the first ending opens on C5 + C6 and the final system opens on A♭4 + C5 + F5. The bass at old 24 already sounded A♭2 despite its misplaced clef, so changing the clef there does not imply a blanket transposition.

## 5. Tie audit

**No orphaned cross-bar pitch in the shipped XML.** Each of its 14 cross-bar starts has a same-pitch stop somewhere in the following measure. Two other pairs are internal. The playback and engraving tags describe the same 16 pairs. This test alone misses false stops added after the downbeat. I found no printed connecting arc for any of the pairs.

| Old boundary | XML staff and pitches | What survives comparison with the scan |
|---|---|---|
| 3 → 4 | RH A♭5, C6 | Same pitches on the downbeat, freshly struck. The XML stops are on a duplicated second dyad. |
| 11 → 12 | LH F3, A♭3, E♭4 | B♭2 opens 12. F3 occurs later, A♭3 and E♭4 never occur there. The originating middle pitch is actually A♮3. |
| 15 → 16 | LH F3, A3 | F3 is in the new downbeat chord. A3 is absent throughout 16. The tied sixteenth is spurious. |
| 27 → 28 | RH E♭5 | G4 opens 28. E♭5 arrives on the fourth sixteenth. The XML adds an earlier tied fragment. |
| 33 → 34 | RH E♭5 | Old 33 ends on F octaves and 34 has no E♭5. |
| 36 → 37 | LH C3, G3, B♭3 | Old 37 opens on F2 + F3. C3 recurs later, G3 and B♭3 do not occur. |
| 37 → 38 | RH E♭4, E♭5 | Old 37 ends on F octaves and 38 contains only B♮ and F octaves. Both E♭ heads are extraneous. |

Thus **eight** claimed continuations have no matching pitch anywhere in the following *printed* staff-measure. Three more appear only later and three match a newly struck downbeat. The within-bar LH E♭3 in old 23 and RH C4 in old 40 also have separate attacks with no arc. The latter is actually C5 under the printed treble clef. I removed all 16 pairs, including both sound and notation tags.

## 6. Tempo

I found no metronome number or explicit speed word by the title, opening staves or later systems. *Polka* names the dance. *mf* and *ff* indicate dynamics, and *Fine* and *D.C. al fine* govern the route through the music.

The supplied MIDI has a tempo event of 535,714 microseconds per quarter, approximately **112 quarter beats per minute**. That gives about 1.07 seconds per 2/4 bar, a reasonable dancing pulse for the alternating bass and short sixteenth-note runs. It is a playback choice. The corrected MusicXML has no tempo direction or sound tempo attribute.

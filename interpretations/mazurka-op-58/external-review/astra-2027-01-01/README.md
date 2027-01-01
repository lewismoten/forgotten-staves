# Franz Wald · Mazurka, Op. 58 (Poland)

Piano solo, No. 4 of *Dances of the Nations*. The John Church Co., Cincinnati, 1891. Forgotten Staves first transcription.

I read the printed music on pages 3 through 11 directly from `../scans/0003.jpg` through `../scans/0011.jpg`, enlarging individual systems and comparing parallel passages. I used no OMR output. The first bar of the Introduction is measure 1. All 178 bars appear once in printed order.

## Files and rebuild

Run `python3 run.py` from this directory with Python 3.9 or later. The script needs only the standard library and `score.txt`. It reads and writes next to itself, so it can also run from another directory. The scans are useful for proofreading and are unnecessary for a rebuild. There is no download or installation step.

| File | Contents |
| --- | --- |
| `mazurka.musicxml` | One MusicXML 4.0 piano part, two staves, with source breaks, clefs, voices, directions and barlines |
| `mazurka.mid` | Straight-through format 1 MIDI with conductor, right hand and left hand tracks, about 4 min 23 s |
| `measures.csv` | Fully expanded notes, rhythms, source page, system, bar, key, meter, confidence and review notes for every measure |
| `validation.txt` | Checks, counts and a map of all 43 systems |
| `score.txt` | Editable manual transcription, one line per bar |
| `run.py` | Reader, score writer, MIDI renderer, checks and review annotations |
| `requirements.txt` | Dependency information |

The four generated files are replaced on each run. Edit the source and rerun to keep a correction. No changes log is needed for a first reading.

## Signatures and form

| Starts at | Printed location | Signature | Meter | Direction |
| --- | --- | --- | --- | --- |
| 1 | p. 3, system 1 | Two sharps, F♯ C♯ | Common time (4/4) | Introduction. Maestoso. |
| 9 | p. 3, system 3 | Same | 3/4 | Tempo di Mazurka |
| 57 | p. 5, system 5, third bar | Five sharps, F♯ C♯ G♯ D♯ A♯ | 3/4 | Grazioso |
| 89 | p. 7, system 3 | Four flats, B♭ E♭ A♭ D♭ | 3/4 | a tempo |
| 125 | p. 9, system 2 | Two sharps, F♯ C♯ | 3/4 | Tempo di Mazurka |

The changes at 89 and 125 are announced after the double lines at the ends of the preceding systems. Their measure numbers refer to the first music under the new signature. There is no new signature at the Maestoso in m. 121 or at the Presto in m. 169. The mazurka theme is in B minor and the final cadence is in D major, both under two sharps. MusicXML specifies the printed fifths without imposing a single mode over each span.

Other directions include *a tempo* at 29, 49 and 145, *poco più animato* at 105, *Maestoso* and *marcato* at 121, and *rit.* at 124. The return at 125 is written out. The double lines after 8, 56, 88 and 124 separate sections. **There are no forward or backward repeat barlines, numbered endings, D.C., D.S., segno, coda or Fine instructions.** There is one MIDI. The last system has five measures. The ff landing at 176 is followed by two f chords in 177 and 178. The final quarter rests bear fermatas before the heavy final double bar.

## Source map

Each cell gives the inclusive measure numbers on that printed system.

| Page | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| 3 | 1–4 | 5–8 | 9–12 | 13–16 | |
| 4 | 17–20 | 21–24 | 25–28 | 29–33 | 34–38 |
| 5 | 39–42 | 43–46 | 47–50 | 51–54 | 55–58 |
| 6 | 59–63 | 64–68 | 69–72 | 73–76 | 77–80 |
| 7 | 81–84 | 85–88 | 89–92 | 93–96 | 97–100 |
| 8 | 101–104 | 105–108 | 109–112 | 113–116 | 117–120 |
| 9 | 121–124 | 125–128 | 129–132 | 133–136 | 137–140 |
| 10 | 141–144 | 145–148 | 149–152 | 153–156 | |
| 11 | 157–160 | 161–164 | 165–169 | 170–173 | 174–178 |

## Editorial practice

- The opening octave runs and replies in mm. 1–4 share the bass staff. The two stem directions are separate voices assigned to the two hands. The shared rests are counted for both voices. In mm. 5–6 the voices occupy separate staves. The short bar at 6 is marked implicit and has its printed number in the file. Some applications may renumber implicit bars or pad the missing beat. Use the CSV and supplied MIDI for the intended count.
- Left-hand accompaniment in mm. 17–20 and 23–26 has two independent layers. Ties carry D4 over the barlines after mm. 17, 18, 19, 23, 24 and 25. Elsewhere I read curved lines between different pitches as slurs. Grace pairs are small sixteenths and single slashed graces are eighths. The small octave in m. 8 uses a quarter-shaped grace.
- The RH octave-up spans are m. 7 beat 4, m. 77 through beat 1 of 80, mm. 113–120, and the last sixteenth of 175 through beat 1 of 176. Pitches in the source, XML pitch fields, CSV and MIDI include the octave displacement. MusicXML also specifies the display brackets. The lower staff changes to treble at m. 173 beat 2 and back to bass for m. 177.
- A printed 6 in mm. 111, 119, 159 and 164 means six sixteenths in one quarter beat. The opening tuplet decisions are listed below. Dotted rhythms remain literal. Full-bar rests use measure rests in XML. Accidentals are scoped to the written octave and measure, with the m. 124 exception below. Courtesy signs and repeated accidentals are normalized.
- The score preserves the main slurs, accents, staccatos, fermatas, dynamics and tempo words. Spacing, beam grouping, stem choices, repeated courtesy signs, nested slurs and precise positions of expressive markings have been regularized. Some fine phrasing marks may differ from the plate. Long syllabified crescendos are abbreviated. The unusual printed *pf* is kept as text. Source page and system breaks are requests that a reader may reflow.
- Measures that recur are entered by reference when their musical content matches. This includes the written-out reprise. Differences such as the bass at 125, the last beat at 144 and the absence of the earlier fermata at 152 are retained or discussed below.

## Playback choices

There are no metronome numbers in the print. The editorial quarter-note rates are 72 at m. 1, 132 at 9, 29 and 49, 120 at 57 and 89, 144 at 105, 80 at 121, 64 at 124, 132 at 125 and 145, and 184 at 169. The ritardando is represented by a single tempo reduction. Fermatas are engraved but have no added beats. MIDI signature events use the minor flag at 1 and 125 and major at 57 and 89. MIDI software may display bar numbers differently from the score after the short sixth measure.

The MIDI uses acoustic grand piano on two channels. Ties sustain through the barline. Grace attacks borrow up to one twelfth of a quarter each from the start of the main note. The m. 80 arpeggio rolls upwards by one twenty-fourth of a quarter per note. Staccatos halve sounding length. Dynamics, accent weight, hand balance and crescendos use approximate velocities. No pedal, swing, random timing or additional repeats are applied.

## Reading the data

In `measures.csv`, spaces separate successive events, `+` joins chord tones, and `||` separates simultaneous voices. C4 is middle C. All accidentals are resolved, including the signature. An unmarked pitch is natural, `b` is flat, `bb` double flat, `#` sharp and `x` double sharp. The denominator after the slash gives the note value. A dot lengthens it by half, `gr` denotes grace, and `~` ties forward. Brackets give played count over normal count. For example, `A#2/32[10/8]` is one member of a ten-in-eight group.

In `score.txt`, `@page.system` starts a system. Each numbered line has RH and LH separated by `|`, with simultaneous voices separated by `/`. Lowercase pitches take the signature by default. Every alteration away from the signature is explicit on every affected token, with `n` for natural. Concatenated pitches make a chord and `r` denotes a rest. Duration prefixes count sixteenths, defaulting to four. Zero denotes grace. Q, T, U and S stand for the five-, ten-, eleven- and six-note groups respectively. Parentheses mark slurs. The suffixes `>`, `.`, `^`, `~` and `*` mark accent, staccato, fermata, tie and arpeggiation. A reference such as `=37` copies that hand from m. 37, `+12` raises it an octave and `down` copies the other hand an octave lower. References expand before validation. Section settings and special marks are in `run.py`.

## Validation and measures for review

The build checks the system counts, duration of every active voice and the serialized MusicXML pitches, onsets, note values, dots, tuplets, ties and bar lengths. It reads the XML back to make the MIDI, then decodes the MIDI and compares every attack, release, channel and velocity. The expected duration is 541 quarter beats. The local checks cover structural and playback consistency. They do not certify the visual readings, full MusicXML schema conformance or a particular application's engraving.

The confidence column uses **high** when I found no specific unresolved reading and **review** for the passages below. These are proofreading priorities, without numerical probabilities.

| Measure | Reading and reason for review |
| --- | --- |
| 1 | Five descending sixteenths without a numeral on beat 3. Read as 5 in 4. Printed 10 on beat 4 read as 10 in 8. |
| 3 | Printed 11 above the last run. Read both hands as 11 thirty-seconds in the time of 8. |
| 5 | As in m. 1, infer 5 in 4 on beat 3 and 10 in 8 on beat 4. Both hands are one octave higher than m. 1. |
| 6 | Quarter note and two quarter rests on each staff. Retain three beats under common time. No fourth beat supplied. |
| 8 | Small unflagged bass octave before the whole notes interpreted as a grace octave. Its performance length is unspecified. |
| 24 | Carry the upper LH D4 over the system break into m. 25 as a tie. |
| 25 | Opening LH D4 continues the curved line from m. 24. Read as a tie by analogy with mm. 17–20. |
| 28 | Last RH beat read as eighth, sixteenth rest, low F-sharp sixteenth. LH top notes F-sharp4 then E4. |
| 48 | Last RH dotted eighth and sixteenth rest retained. Compare the different stem in m. 144. |
| 63 | Natural on bass G3, sharp on upper E4 of the close LH chord. Last RH interval F-sharp4 and B4. |
| 68 | Spot to right of high D-sharp6 could be a dot. Read half note after the first beat, matching LH and m. 100. |
| 74 | High ledger lines read as E6 with G-sharp6, then D-sharp6 with F-sharp6. |
| 80 | 8va ends after the arpeggiated quarter. The accented half is D-sharp5 at ordinary pitch. |
| 83 | Retain the B-sharp4 and the final B5 to B-sharp5, with both low Fs double sharp. |
| 85 | Densely spaced high ledger lines read as F-double-sharp6 with A-sharp6 after each A-sharp5 grace. |
| 87 | Read the double sharp in both octaves. The second A-sharp5 with F-double-sharp6 repeats the first. |
| 95 | Read natural on D4 of the LH A-flat3, C4, D4 chord. Last RH interval is E-flat4 with A-flat4. |
| 109 | The second-beat LH chord has G3 in the middle, unlike the B-flat3 in m. 117. |
| 117 | Retain B-flat3 as middle note of the second-beat LH chord. The octave sign continues over the RH. |
| 123 | Read the crowded RH flats as G-flat4, C-flat5, E-double-flat5. Last bass G octave has no flat and is natural. |
| 124 | Supply G-flat5 by octave doubling in the RH half chord. Only the lower G has an explicit flat. Retain E-double-flat in the bass. |
| 125 | Low octave at the signature change has two explicit flats. Preserve C-flat1 and C-flat2, sounding B0 and B1. |
| 144 | The last RH quarter plus a sixteenth rest overfills the bar. Read dotted eighth and sixteenth rest as in m. 48. LH starts on single F-sharp3. |
| 154 | High ledger lines read G6 with B6, then F-sharp6 with A6. |
| 175 | The 8va starts over the last sixteenth chord and continues to beat 1 of m. 176. |
| 176 | Read the 8va through the first chord only. Lower staff is still treble here and returns to bass for m. 177. |

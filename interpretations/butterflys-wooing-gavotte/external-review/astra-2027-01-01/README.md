# Butterfly’s Wooing Gavotte

H. C. Verner · 1893 · piano solo

This is a hand transcription of the music on printed pages 3–7, read from the supplied scans 0002.jpg through 0006.jpg. The title on page 3 is “Butterfly’s Wooing.” with “Gavotte.” underneath. I used the scans for the pitches, rhythms, barlines and markings. The Audiveris exports are not inputs to the edition or build.

## Score and playback

- `butterflys-wooing-gavotte-combined.musicxml` contains one piano part, treble and bass staves, 111 written measures and the printed page and system breaks. It uses MusicXML 4.0.
- `transcription.mid` plays mm. 1–111 once, with 444 quarter beats and 1,534 note attacks.
- `transcription-repeats-expanded.mid` plays mm. 1–12, 13–20, 13–20, 21–111, with 119 measures, 476 quarter beats and 1,687 attacks. The second pass begins forte. The later explicit dynamics still apply.
- `changes.csv` has one row per written measure. It identifies the scan, page, system, fifths, expected and observed durations, silent time added for alignment, note attacks, check result and editorial observations. Empty voice columns mean the voice is absent. Hidden rest totals are summed across voices on that staff.

The first complete Moderato bar is m. 1. There is no pickup. The opening meter is printed as 4/4 and continues throughout. The printed repeat begins immediately before m. 13 and closes after m. 20. “2nd time f” is a dynamic instruction. There are no numbered endings, D.C., D.S., segno or coda signs visible. The later returns are written out. The last bar has pp, tied half chords and a final double bar.

## Scan map

Each range in the last column is one system, in reading order. Numbering counts the printed music once.

| Scan | Printed page | Measures | Systems |
|---|---:|---:|---|
| 0002.jpg | 3 | 1–20 | 1–4, 5–9, 10–15, 16–20 |
| 0003.jpg | 4 | 21–44 | 21–25, 26–30, 31–35, 36–40, 41–44 |
| 0004.jpg | 5 | 45–64 | 45–48, 49–52, 53–56, 57–60, 61–64 |
| 0005.jpg | 6 | 65–85 | 65–69, 70–73, 74–77, 78–81, 82–85 |
| 0006.jpg | 7 | 86–111 | 86–90, 91–95, 96–100, 101–105, 106–111 |

## Signatures and form

**The opening has four flats on each staff.** In [the opening crop](opening.png) the fourth sign has its own vertical stroke and loop immediately before 4/4. Its loop crosses the fourth line from the bottom in treble and the middle line in bass, both D. In the original 3270 × 4235 pixel `0002.jpg`, the four treble stems are near x = 803, 829, 852 and 876 pixels from the left. The bass stems are near x = 802, 830, 852 and 879. The three-flat groups at the far right of the last system on that page come **after** the repeat barline at m. 20.

![Opening clefs with four flats apiece before 4/4](opening.png)

**Comparison with the first pass.** The recount confirms all seven ranges and all six change points. I kept `@3.1 -4` and the pitches it governs. I made every system's count explicit in `score.txt`, added the staff counts and boundary observations to `changes.csv`, and documented the unusual position of the fifth bass flat at m. 86. The rebuilt MusicXML and both MIDI files match the previous files byte for byte. The major-key names below are the conventional names for the signatures and the modes used in the exports.

| Written mm. | Flats | Signature | Evidence and landmarks |
|---|---:|---|---|
| 1–20 | 4 | A♭ major | B♭, E♭, A♭, D♭ ahead of 4/4. Moderato at 1, rit. at 9, dim. at 11, pp and fermatas at 12. Tempo di Gavotte at 13. |
| 21–36 | 3 | E♭ major | B♭, E♭, A♭ at page 4, system 1. The melody marked “melodia marcato” is on the lower staff. Cresc. at 25, rit. at 28, a tempo at 29, rit. at 35. |
| 37–44 | 4 | A♭ major | Immediately after the double bar within page 4, system 4. A tempo at 37, rit. at 44. The five flats at the far right anticipate page 5. |
| 45–81 | 5 | D♭ major | G♭ joins the four earlier flats. Animato at 45. Rit. and a tempo in 52. “Con -” at 60 continues as “Spirito.” at 61. Dim. at 65, fermatas at 68–69, a tempo within 69. |
| 82–85 | 4 | A♭ major | Page 6, last system. Both clefs visibly have four flats after the double bar. See the editorial note below. |
| 86–97 | 5 | D♭ major | Page 7 resumes five flats on both staves. Rit. at 88, a tempo at 89, cresc. at 93 and dim. at 95. |
| 98–111 | 4 | A♭ major | Within page 7, system 3, the double bar is followed by four flats and a cancelling G-natural. The final return has diminishing hairpins, dim. at 108 and pp at 111. |

The initial 8va bracket ends before m. 2. Later 8va lines cross the system breaks in mm. 15–16, 39–40 and 100–101. The source text gives staff positions. The XML carries sounding pitches plus octave-shift directions, and the MIDI applies the octave once.

### Direct counts on all 24 systems

The [scan excerpts](signature-audit.pdf) show the opening and the two changes within systems on the first sheet. The next five sheets give both clefs and both right margins for every system. I enlarged each staff separately, counted the signs between the clef and the meter or music, then inspected the barlines and the two right margins. I counted each written bar once, including both sides of internal double bars. Neither preview adds a bar.

The two staff columns count **flats after the clef**. All 48 groups have **zero naturals and zero sharps**. Three flats read B♭ E♭ A♭, four add D♭, and five add G♭, with the bass placement exception at m. 86 described below. The right-margin column gives **treble / bass** counts beyond the last barline. Every margin has zero naturals and zero sharps. Accidentals attached to individual notes are excluded.

| Printed page.system | Written mm. | Treble ♭ | Bass ♭ | Right margin ♭ | Inside the system or at the break |
|---|---:|---:|---:|---:|---|
| 3.1 | 1–4 | 4 | 4 | 0 / 0 | Both D♭ signs precede 4/4. |
| 3.2 | 5–9 | 4 | 4 | 0 / 0 | Four throughout. |
| 3.3 | 10–15 | 4 | 4 | 0 / 0 | The repeat before m. 13 has no new signature. |
| 3.4 | 16–20 | 4 | 4 | 3 / 3 | After the closing repeat, both groups preview m. 21. |
| 4.1 | 21–25 | 3 | 3 | 0 / 0 | Both groups match the preview after m. 20. |
| 4.2 | 26–30 | 3 | 3 | 0 / 0 | Three throughout. |
| 4.3 | 31–35 | 3 | 3 | 0 / 0 | No preview before m. 36. |
| 4.4 | 36–40 | 3 | 3 | 0 / 0 | After one bar, both staves change to four at m. 37. |
| 4.5 | 41–44 | 4 | 4 | 5 / 5 | After the double bar, both groups preview m. 45. |
| 5.1 | 45–48 | 5 | 5 | 0 / 0 | Both groups match the preview after m. 44. |
| 5.2 | 49–52 | 5 | 5 | 0 / 0 | Five throughout. |
| 5.3 | 53–56 | 5 | 5 | 0 / 0 | Five throughout. |
| 5.4 | 57–60 | 5 | 5 | 0 / 0 | Double bar after m. 60 without a preview. |
| 5.5 | 61–64 | 5 | 5 | 0 / 0 | Five at “Spirito.” and through the page turn. |
| 6.1 | 65–69 | 5 | 5 | 0 / 0 | Five throughout. |
| 6.2 | 70–73 | 5 | 5 | 0 / 0 | Five throughout. |
| 6.3 | 74–77 | 5 | 5 | 0 / 0 | Five throughout. |
| 6.4 | 78–81 | 5 | 5 | 0 / 0 | The two eighths end m. 81 before the double bar. No preview. |
| 6.5 | 82–85 | 4 | 4 | 0 / 0 | Four at m. 82 without a natural. A single barline ends m. 85. |
| 7.1 | 86–90 | 5 | 5 | 0 / 0 | Five at m. 86 without a preview. Fifth bass sign high. |
| 7.2 | 91–95 | 5 | 5 | 0 / 0 | Fifth bass sign on the bottom line. |
| 7.3 | 96–100 | 5 | 5 | 0 / 0 | After two bars, both staves change to four plus G♮ at m. 98. |
| 7.4 | 101–105 | 4 | 4 | 0 / 0 | Four throughout. No further cancellation. |
| 7.5 | 106–111 | 4 | 4 | 0 / 0 | Four through the final double bar. |

**Within systems.** On 4.4 the rests end m. 36. Immediately beyond the double bar each staff shows **4♭, 0♮, 0♯** before the first notes of m. 37. On 7.3 the first two bars are mm. 96–97. The rests and double bar end m. 97. Each staff then shows **4♭, 1♮, 0♯** before the first notes of m. 98. The natural follows the flats in the G position. Both changes take effect on the same line as the printed signs.

**At system breaks.** The only previews are the three flats after m. 20 and the five after m. 44. Each agrees with both clefs on the following page. The changes at mm. 82 and 86 first appear at the new clefs. There is no preview after m. 81 or m. 85. I retained the four-flat reading for the entire intervening system.

**Bass at m. 86.** Five separate flat signs are visible. The last loop lies on the B line, level with the first flat, one line above the usual G position. The treble clearly places its fifth flat on G. I read the displaced bass sign as G♭ in the shared piano signature. The count is direct and the pitch assignment is editorial.

## Readings to review

**Duration result — 0 failing measures out of 111.** Every encoded voice occupies four quarter beats per measure, including explicit silent intervals. Balance cannot settle the following questions of interpretation.

| Measures | Reading and uncertainty |
|---|---|
| 1–2, 5 | The ledger lines and closely spaced upper notes merge in places. I read the two principal written chords as A♭5–C6–E♭6 and G5–D♭6–E♭6, using the lower-register motif and the repeated figure at 5 as checks. |
| 4 | A dot at the right of the final upper chord could suggest augmentation. The two preceding quarters, half-note bass and parallel m. 20 support an undotted half. The separate staccato dot above is retained. |
| 9–10, 12 | I read the second treble eighth in 10 as E♭5, one step below the F5 in 9. The pedal text near the end of 10 has no exact anchor. I placed it on beat 3 and the release at the end of 12. The low A♭1 halves in 12 are separately struck. |
| 21–23, 25–27, 29–31, 33–35 | The upper voice on the bass staff shows a dotted half and three ordinary eighths, which would total 4½ beats in sequence. The isolated flagged eighth falls after the beat-3 chord, before the final beamed pair. I give the initial tone 2½ beats as a half tied to an eighth, then place the three attacks on the second half of beat 3 and both halves of beat 4. A literal overlap is possible. The choice is editorial in all 12 bars. |
| 28, 52, 89 | Curves joining like pitches can indicate holds or phrasing. I hold F4 in 28. I read the arc above the E♭4 notes in 52 as a slur with a new attack, and the lower arc in 89 as a tie. The small lower-staff rest under the beat-2 A♭3 in 52 has its own rhythmic layer. |
| 46, 54, 83, 91 | I read the two adjacent flat signs on the last bass-staff eighth as a double flat, giving B♭3 followed by B𝄫3. The symbols crowd the notes and fingering. |
| 67–69 | In 67 the rolled chords have tightly packed seconds. I read D♭4–E♭4–G♮4–B♭4. In 69 I continue the half chord into the flagged eighth beneath the fermata. |
| 82–85 | The four-flat count is clear. Its intent is uncertain because this system closely parallels five-flat music and the next page reinstates G♭. I kept the printed signature, including G-natural in 83–84. |
| 98–101 | I read the naturals in 98 as cancellation of G♭ on both staves. The dashed high-octave line continues through 101. Its terminal hook is faint. |

Where the hands exchange staves, a staff can be blank for part of a bar. Hidden rests preserve those positions. The printed L.H. and R.H. directions indicate hand assignments. Slur endpoints over line breaks, hairpin endpoints, finger placement and pedalling are approximate where the engraving leaves space between a sign and its note. The standalone Ped. signs in mm. 21–36, 45–60 and 82–97 have no individual release stars. Playback renews the pedal by measure.

## Playback conventions

The edition retains tempo words. The scan gives no metronome numbers. The MIDI and XML playback rates are editorial, starting at quarter = 92, moving to 104 for the gavotte and 120 at Animato, with 128 in the spirited passage. The `bpm` lines give all timing changes, including slower values at ritardandos and fermatas. No extra beats are inserted. Dynamics, hairpins, staccato lengths and rolled-chord delays are performance choices.

Both MIDIs use 480 ticks per quarter, one conductor track with written measure markers and one acoustic piano track. In mm. 45, 49, 53, 66, 82, 86 and 90 the hands share a key during beat 3. MIDI releases the earlier note at rearticulation so that its eventual note-off cannot cut off the second strike. MusicXML retains each staff’s full written duration.

## Rebuild and audit

Python 3.10 or newer is sufficient. There are no external dependencies. Copy `build.py`, `check.py`, `score.txt` and `requirements.txt` into one directory. The scripts locate files relative to themselves. A fresh virtual environment can run the following commands directly.

```sh
python build.py
python check.py
```

The build writes the score and both MIDIs and invokes the checker, which regenerates `changes.csv`. The checker reads the exported XML independently. It counts each chord once for duration, checks each staff and voice, backups, printed note values, ties, slurs, key changes and repeat boundaries, and compares MIDI pitch counts per written measure, playback order and total ticks. It checks the shared MusicXML key against the 24 opening counts and seven signature events, including the cancellation at m. 98. It verifies the signed fifths, major mode and exact tick of all seven MIDI key events in each file. In expanded playback these fall at bars 1, 29, 45, 53, 90, 94 and 106. It exits unsuccessfully on a mismatch. A clean Python 3.11 rebuild matched the Python 3.14 outputs byte for byte. The delivered XML also passed a separate MusicXML 4.0 schema check.

### Source notation

- `@3.1 -4` starts printed page 3, system 1 with four flats. Each system now records its own count even when unchanged. A separate `key` line changes signature within a system. Courtesy groups appear in comments only.
- Each numbered line is one bar. A vertical bar separates staves. Semicolons separate simultaneous voices within the bass staff. The upper staff is voice 1. Lower-staff voices start at 2.
- `w h q e` mean whole, half, quarter and eighth. A dot immediately after the length augments it. `r` is a visible rest and `_` is a hidden rest. Pitches use scientific octaves, with middle C as `c4`. Adjacent pitches make a chord. Unmarked steps follow the signature and local accidentals. `n`, `b`, `bb` and `#` specify natural, flat, double flat and sharp.
- Parentheses mark slurs, `~` ties each common tone into the next event, an apostrophe marks staccato, `^` an accent, `*` an arpeggio, `!` a fermata and `/5` a fingering.
- The remaining lines define barlines, octave shifts, pedals, written directions and playback rates. In a position such as `52:3`, the second number is a zero-based offset in quarter beats, here the start of beat 4.


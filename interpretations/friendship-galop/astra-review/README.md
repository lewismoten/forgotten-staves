# Friendship Galop

R. L. Apgar · 1877 · plate 0356 · piano solo

This is a manual reading of the two staves in `scans/002.jpg`, `003.jpg` and
`004.jpg`, in that order. I read all 15 systems from the scans, using enlarged
details for ledger lines, accidentals, rhythm and navigation. I did not use
the Audiveris files to supply or correct notes. The title, composer and
copyright line come from printed page 3. The music starts there.

**The MIDI takes all three local repeats and stops at “D.C. 𝄋”. It does
not jump back to the Introduction or the Galop.** At the editorial tempo of
132 quarter notes per minute it runs about 2 minutes 22 seconds.

## Rebuild

From the project directory, run

```sh
python3 astra-review/run.py
```

Python 3.10 or newer is sufficient. No installation, network, OMR, scans or
other input files are needed to rebuild. The script replaces the following
two files beside itself.

- [friendship-galop.musicxml](friendship-galop.musicxml) is a single MusicXML
  4.0 piano part with treble and bass staves, written repeats and endings.
- [friendship-galop.mid](friendship-galop.mid) is a type 1 MIDI with a tempo
  and marker track plus separate right and left hand piano tracks. Markers
  refer to the source measure numbers below.

To edit the transcription, change the numbered calls near the top of
[run.py](run.py) and rebuild. The pitch letters there use the current key.
For example, `B4` in the opening key sounds B♭4. A chord is written from low
to high in a single token. The comment above `bars` explains durations.
`repeat_bar` copies a verified parallel bar into another **written** measure,
with overrides for differences in the print. The MIDI itinerary is separate.

## System map

The numbering is editorial and counts each delimited fragment, pickup and
alternative ending separately. Use the XML measure numbers or MIDI markers
if a notation program renumbers implicit measures. I checked both key
signatures on each system. The flats are B, E, A, then D for the fourth.
The major key names reflect the cadences. The meter stays in 2/4, printed
at both the Introduction and the Galop.

| Scan | Printed page | System | Measures | Signature | Reading |
|---|---|---|---|---|---|
| 002 | 3 | 1 | 1–6 | 3 flats · E♭ | INTRODUCTION. Allegro. |
| 002 | 3 | 2 | 7–12 | 3 flats · E♭ | Rolled chords, short close |
| 002 | 3 | 3 | 13–18 | 3 flats · E♭ | GALOP. Segno over upbeat |
| 002 | 3 | 4 | 19–24 | 3 flats · E♭ | Chromatic thirds |
| 002 | 3 | 5 | 25–30 | 3 flats · E♭ | Endings 29 and 30, then four flats announced |
| 003 | 4 | 1 | 31–39 | 4 flats · A♭ | Accented octaves |
| 003 | 4 | 2 | 40–47 | 4 flats · A♭ | Endings 46 and 47, D♭ cancelled at the turn |
| 003 | 4 | 3 | 48–55 | 3 flats · E♭ | First written return of Galop material |
| 003 | 4 | 4 | 56–63 | 3 flats · E♭ | Short close, then four flats announced |
| 003 | 4 | 5 | 64–72 | 4 flats · A♭ | Upbeat, then 8va over 67–68 |
| 004 | 5 | 1 | 73–80 | 4 flats · A♭ | 8va over 75–78, D♭ cancelled at the turn |
| 004 | 5 | 2 | 81–88 | 3 flats · E♭ | Second written return |
| 004 | 5 | 3 | 89–96 | 3 flats · E♭ | Four flats announced after 96 |
| 004 | 5 | 4 | 97–104 | 4 flats · A♭ | Repeat dots, “2nd Time 8va”, “dolce.” |
| 004 | 5 | 5 | 105–113 | 4 flats · A♭ | Endings 112 and 113, D.C. and sign |

The second pair of endings is on **system 2 of printed page 4**. The last
system of that page has an octave line. The key reminders after double bars
belong to the following music. The XML states each change once, on its first
sounding measure. The reader controls courtesy signatures and cancellation
glyphs. Page and system breaks are encoded as layout requests. The section
names are above the staff in place of the print's labels beside the brace.

## Jumps, endings and short bars

The last direction, between the staves in the second ending of printed
page 5, reads **D.C. 𝄋**. The last glyph is a crossed S shaped like the
sign directly over the B♭4 eighth-note pickup at **m. 13**, printed page 3,
system 3. The repeat dots are on the preceding barline at the end of m. 112.
There is no sign at m. 1. I read the combined instruction as returning to
the head of the **Galop**, including its pickup. This is an interpretation
of the paired signs. The literal letters are D.C., and the print supplies
neither “al Segno” nor “al Fine” in words. The fermata over the repeat
barline after m. 29 is a plausible stopping point on a return. I found no
explicit Fine, so I retained the fermata without assigning it a playback
stop. The XML identifies the m. 13 segno and keeps the final instruction as
display text, with no automatic global jump.

| Start | First ending | Second ending | Basis for the local return |
|---|---|---|---|
| 13 | 29 | 30 | Segno and pickup at the start of the Galop. Forward repeat added editorially. |
| 31 | 46 | 47 | New four-flat strain following the double bar. Forward repeat added editorially. |
| 97 | 112 | 113 | Printed opening dots on both staves and the second-time instruction. |

The MIDI plays **1–29 → 13–28 → 30–46 → 31–45 → 47–112 → 97–111 → 113**.
The first two start points are inferred because I see no corresponding
opening dots there. The closing repeats and all six single-bar brackets
are visible. Both written-out returns in E♭ remain in the score.

The two staves agree on all six short measures. I used actual durations
and marked them implicit in MusicXML, without padding or changing the meter.

- **12 and 13** give three eighths plus one eighth across the section break.
  This join is why the two labels belong to one continuous score.
- **29** has three eighths under the fermata barline and leads back to the
  single eighth of 13. Ending 30 has its own final upbeat.
- **63 and 64** give three eighths plus one eighth across a double bar,
  key change and system break.
- **113** has a quarter and an eighth rest in each hand. A jump to 13 would
  supply the remaining eighth. The MIDI ends after that printed rest.

## Performance and editorial treatment

- The Introduction has **f, p, f, p, f** at 1, 3, 5, 7 and 9. The three
  wavy signs in 11–12 are right-hand arpeggios. Carets in 31–43 are
  strong accents on the indicated attacks. I omitted stray specks where
  the print does not establish a consistent articulation.
- The two dashed **8va** lines raise only the right hand, in 67–68 and
  75–78. The script stores the positions on the page. MusicXML stores the
  sounding pitches with downward octave shifts for display. MIDI applies
  the octave once. In both passages the hook falls by the closing rest.
- **2nd Time 8va** at 97 has no dashed line or explicit end. I kept it as
  text in the XML. For the MIDI I raise the right hand throughout the
  second traversal of 97–111 and its ending 113. The pickup at the end
  of 112 remains in the original register. This scope is editorial.
- No metronome number is printed. I used 132 throughout, with no pedal,
  rubato or extra time at the fermata. MIDI right-hand velocities are 88
  for forte, 53 for piano, 76 from the Galop and 62 from dolce. The left hand
  is 13 lower. Accents add 11. Notes sound for roughly 94% of their value
  in the Introduction and dolce and 86% elsewhere. The rolls rise by
  successive 22-tick offsets at 480 ticks per quarter. These choices affect
  playback only. The XML carries the tempo as a sound setting.

## Spot checks and uncertainty

These are the places I would check first against the scans. Octave numbers
use C4 for middle C. Pitch lists here include the signature. The principal
uncertainties are the direction of the final jump, the scope of the
conditional octave instruction and the interior notes of dense chords.

| Measures | Reading and reason to check |
|---|---|
| 3–4, 7–8 | Closely spaced bass-clef ledger lines. I read B♭3–F4–A♭4 then B♭3–E♭4–G4 in 3 and B♭3–D4–F4 in 4. In 7–8 the high pairs descend B♭3–G4, A♭3–F4, G3–E♭4. |
| 9–12 | Inner noteheads touch the stems. I read the RH chord in 10 as F4–A♭4–B♭4–D5, resolving to E♭4–G4–B♭4–E♭5. |
| 14–15, 18–19, 48–49, 52–53, 81–82, 85–86, 89 | The offset heads in the LH dominant chord are crowded. My reading is F3–A♭3–B♭3–D4 over the preceding B♭ bass octave. |
| 20, 24, 54, 58, 87, 91 | I read the third RH dyad as F♯4–A♮4. The rising LH line in 24, 58 and 91 also has A♮3. |
| 23, 25, 57, 59, 90, 92 | The parallels differ. In 23 I see a dotted quarter before the two sixteenths. In 57 and 90 there is a quarter and eighth rest. In 25 I read two dots and a sixteenth flag, compared with a dotted quarter and eighth in 59 and 92. The LH also differs in all three. |
| 29–31, 46–47 | The opening repeat positions described above are inferred. I read the arch with a dot at 29 as a barline fermata. |
| 34, 42–45 | The accented D♭ octaves in 34 and 42 have different lengths. In 42 the middle octave is a quarter with no following rest. In 45 I read the LH chord on the second eighth with an extra low E♭3, absent on the fourth. |
| 65–68, 73–76 | I read the wide RH chords in 65–66 and 73–74 as C5–A♭5–C6. In 67 and 75 the paired naturals raise B♭ and D♭ on the third eighth. |
| 77–79 | I read the last LH chord in 77 as A♭3–C4–E♭4. The RH octaves in 79 are back at staff pitch, with lower notes E♭4, G4, D♭5, G4. |
| 89, 92, 94 | I retained the bass octave and chords at 89, the alternating LH at 92 and the short B♭ octave followed by a rest at 94. They differ from earlier versions of the phrase. |
| 97–113 | The paired naturals in 97, 103 and 105 and the explicit D♭ reminders in 98 and 106 are retained. Check the unbracketed octave instruction and final direction as discussed above. |

## Checks performed

The builder checks the rhythm of each hand, the XML durations after
serialization, repeat counts and the MIDI timeline. I separately validated
the file against the MusicXML 4.0 schema and opened it in music21. Both
staves contain 113 measures and 221 quarter-note units before repeats.
Independent repeat expansion produced 159 measure visits and 311½
quarter-note units. I read the MIDI with Mido and compared its 877
right-hand and 1,230 left-hand note attacks with the expanded XML, allowing
for the rolled onsets and conditional octave. All matched, with no hanging
notes. Those tests check file consistency. A mistaken reading of the print
could still be present in both files.

# Madge’s Polka · piano accompaniment

This is a manual transcription of all 40 measures on printed page 3 of the 1883 score. The source is `004.jpg` from the Library of Congress *Music for the Nation* collection, Internet Archive item `loc-american-sheet-mus-2023850520-key-west-march-and-madge-s-polka`. The page credits “Arr. by SEP. WINNER.” I used the arranger field and kept the accompaniment heading in the metadata. Only the printed piano part is present.

**The return at the end is editorial.** The handoff specifies a da capo, and the scan clearly prints *Fine* at m. 24. I see a final double bar at m. 40 without legible D.C. lettering. The score therefore shows **[D.C. al Fine]** in brackets. No new measures were composed for the return.

## Files and reproduction

| File | Contents |
| --- | --- |
| `transcription.musicxml` | MusicXML 4.0, one part for two hands, 40 written bars with repeats and jump directions |
| `transcription.mid` | Type 1 MIDI rendered from those XML bytes, 80 played bars, about 1 minute 29 seconds |
| `changes.csv` | One row per written bar, comparing both hands with Audiveris 5.7.0 |
| `run.py` | Hand-entered reading, XML writer, validation, MIDI renderer and comparison |
| `requirements.txt` | Pinned MIDI dependency |

Keep the two original files, `004.jpg` and `004.mxl`, beside the script. Use Python 3.10 or newer. The tested environment used Python 3.14.9 and mido 1.3.3.

```sh
python3 -m pip install -r requirements.txt
python3 run.py --check
python3 run.py
python3 run.py --check
```

The first check verifies the supplied files without writing. The plain run rebuilds the three outputs. Both modes verify the input hashes, rebuild in memory, validate the result and compare its SHA-256 values with the references in the script. A check also compares all three files on disk byte for byte. Paths are relative to the script. For an intentional revision, review the differences and update the corresponding reference hashes in `EXPECTED` and here.

```text
e4f699221ef6ba5f2abe0804c04a88e1d21cce1fa26521816594a2c1cb404cbe  transcription.musicxml
7689d8953567a88c300ec2127a3aa70092a768987703220b40a4f8029c516ada  transcription.mid
fcd188160bd54430b0584b3666ba92eb0d41ed4b9acb3f832db78e532d3feb0f  changes.csv
```

## How to audit the reading

I read the six systems visually at enlarged scale, following clefs, staff positions, ledger lines, flags, beams, rests and markings in both hands. The system starts are mm. 1, 8, 15, 22, 28 and 34. The `READING` table in `run.py` has one line per bar with the right hand first. Its abbreviations expand to pitches in `SHAPES`. The script uses the JPEG only for source identification. The raw export supplies the comparison columns only. No recognition, duration filling or pitch inference runs during a rebuild.

The CSV pairs the raw and transcribed event sequences on each staff. For example, `0.5@v1 C4+D4+F#4/0.5` means a simultaneous C4, D4 and F♯4 in voice 1 on the second eighth, lasting one eighth. The two numbers are onset from the start of the bar and length, both in quarters. Middle C is C4. A plus joins chord members, `r` is a rest, and vertical bars separate events in XML order. Raw offsets include the effects of `forward` and `backup`, so they can repeat, skip time or exceed the bar. The review column covers markings and interpretation beyond the pitch and duration data.

**Why the error counts differ.** The supplied project checker reports the two piano staves separately with the same “Piano” label. Running it on `004.mxl` gave 18 failures on the upper staff and 26 on the lower. Fourteen measures fail on both, so **30 of 40** fail on at least one staff. The handoff’s 26 of 40 matches the lower staff. The CSV reproduces the checker’s per-staff maximum of the individual voice totals. It counts each chord once, includes rests and excludes cursor moves. A total of 2 can still conceal a bad clef, displaced event or missing pitch. For example, the raw m. 23 bass half-note dyad balances but obscures two separate D3 attacks.

## Editorial decisions

### Meter, layout and rhythm

- The meter stays in 2/4, without pickup. Both staves keep their initial treble and bass clefs. The scan shows a treble clef at the start of system 3 and a bass clef throughout system 5. The false clef changes in the export explain much of the register displacement.
- Each staff has one rhythmic line, voices 1 and 5 respectively. Chord tones share a stem and duration. Four XML divisions equal a quarter. Each hand fills eight divisions using written notes and rests. One full-bar backup separates the hands. System breaks and the principal stem directions are retained. Spacing, margins, the vertical instrument label, page number, footer and historical type are left to modern engraving.
- I read single flags and single beams as eighths throughout. There is no convincing second flag or beam, including on the last chord of m. 5. The recurring right-hand patterns alternate rests with offbeat chords or enclose two beamed eighths between rests. The three-note beams in mm. 11, 12, 15 and 32 span consecutive eighths. The quarter rests opposite the sustained bass notes have a compact historical shape.
- The G-major opening has F♯ in both staves. The natural at the start of the Trio cancels that sharp for both hands at m. 25, giving C major. The new system at m. 28 continues that key.

### Pitches and marks needing particular attention

| Measures | Reading and evidence |
| --- | --- |
| 1–8, 11–12, 15–24 | In the close C4–D4–F♯4 chord the adjacent lower heads sit on opposite sides of one stem. The other common chord is B3–D4–G4. The moving top voice distinguishes C4–E4–A4 in m. 6 from C4–E4–G4 in m. 22. The initial bass in m. 17 is low G2 then high G3, unlike the octave in m. 1. |
| 8 | The arcs over and under the identical G octave tie both pitches from quarter to eighth. Both sound and notation ties are encoded. There is one attack and a final eighth rest. |
| 9–10, 13–14 | Paired dots on the eighths are staccatos. The larger V and inverted V signs on the quarters are read as strong accents, with the point away from the staff. They appear in both hands in mm. 9–10 and only the right in mm. 13–14. The heavy lower marks in mm. 9–10 are less distinct. Their alignment with the upper signs supports the paired reading. |
| 13–14 | The bass begins each bar on D3. In m. 13 the short ledger lines above the bass staff carry C4 over F♯3 on the second eighth and the quarter. In m. 14 the corresponding dyad is G3–B3. |
| 23–24 | At the pale patch in m. 23, the remaining RH rest hook, stems and separated noteheads agree with m. 7. I read two offbeat C4–D4–F♯4 eighths against two D3 eighths on the beats. The final RH chord in m. 24 is a quarter. The printed *Fine* applies after that chord. |
| 25–30, 33–36 | The low ledger lines distinguish the C2–C3 and D2–D3 octaves. The C octaves in mm. 26, 28, 30, 34 and 36 are dotted quarters followed by an eighth rest. Both B3–F4 dyads in mm. 27 and 35 use F natural. |
| 31–32 | *cresc.* sits under the first offbeat chord of m. 31. The sharp belongs to F4 on the last chord. The next bar opens with a separately flagged B3–D4–G4 eighth. The explicit cautionary F natural, E and D are singly beamed, each with a dot, under one slur. I retained both the dots and slur. The LH G octave is followed by an eighth rest and a quarter rest. |
| 37–40 | The thick first offbeat in m. 37 reads as C4–E4. The second adds B♭3 beside the ledger-line C4. I read A3–C4–F4 over a dotted F3 in m. 38. The explicit B natural in m. 39 is retained even though the flat has expired. The last RH voicing is G3–C4–E4, a quarter then an eighth, matching the rhythm of the single C3 below. |

The printed dynamics are *p* at m. 1, *f* at m. 9 and *p* at m. 25, with *cresc.* in m. 31. I place them between the staves for the whole piano. I omitted isolated specks that lack the placement or repeated shape of the clear articulation groups. These include the fleck under the m. 2 bass stem, the ink bead touching the first m. 23 bass stem and the high, offset dot near the first m. 31 chord. The last two are less certain. I found no convincing breath mark, tenuto, ornament or additional dynamic at the locations listed in the CSV.

### Form and playback

The backward repeat after m. 8 returns to the beginning. There is no forward sign at m. 1. The other side of the same boundary starts the repeat of mm. 9–16. I preserved the thinner double line with dots at m. 16. The heavy bar after m. 24 separates *Fine* from *TRIO.* The XML uses repeat elements, words, a key cancellation and sound attributes for Fine and da capo. I chose to skip the repeats on the return and encoded that with `after-jump="no"`. Playback support for jumps varies by reader. The MIDI fixes the route explicitly.

```text
1–8 | 1–8 | 9–16 | 9–16 | 17–24 | 25–40 | 1–24, stop at Fine
```

*Moderato* has no printed metronome number. I chose quarter = 108, with straight eighths, no pedal and no added tempo changes. The renderer parses the serialized MusicXML, follows its navigation, and writes a conductor track with measure markers plus separate grand-piano tracks for the hands at 480 ticks per quarter. The two channels allow independent inspection. MIDI velocities start at 54 for piano and 90 for forte. Strong accents add 12. The crescendo rises by 22 from the first offbeat of m. 31 to the downbeat of m. 32 and holds until the opening *p* returns. The endpoint is editorial. Ordinary notes sound for 90% of their slots, strong accents for 78% and staccatos for 48%. The slurred dots in m. 32 retain their short releases. A tie sustains through its first segment without a new attack. These playback choices leave written values and attack times intact.

## Verification

The kit checks the number and order of bars, hand-by-hand events and cursor positions, meter, durations, key changes, ties, articulation counts, accidentals and performance route. It reopens the MIDI to check markers, track lengths, overlaps and releases. The score contains 321 pitched noteheads and 119 rests. All 80 written staff measures balance.

I also validated the file against the MusicXML 4.0 XSD and ran the repository checks below. The duration checker passed both staves. The strict score check had no errors and one review item, `implicit_repeat_start` at m. 8, consistent with the opening described above. In a separate music21 10.5.3 import, all 486 RH and 185 LH MIDI attacks matched the expected pitches and onset ticks along the stated route. These independent checks are outside the minimal rebuild dependencies.

```sh
python3 ../../ocr/check_measure_durations.py transcription.musicxml
python3 ../../ocr/score_check.py transcription.musicxml --strict --out /tmp/madge-score-check
```

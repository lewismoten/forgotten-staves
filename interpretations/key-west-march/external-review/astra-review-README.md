# Key West March · Sep. Winner · 1883

This is the complete **piano accompaniment** on printed page 2, read by eye from `002.jpg`. The source is the Library of Congress *Music for the Nation* scan in Internet Archive item `loc-american-sheet-mus-2023850520-key-west-march-and-madge-s-polka`. The heading mentions violin, flute and small orchestra. Only the two piano staves appear on this page.

I read all six systems at full size and in enlarged views, then compared a fresh engraving with the scan. I used no optical music recognition. The two Audiveris 5.7.0 exports serve only as the old side of the comparison. The notes in `run.py` are entered independently and the score and MIDI are built before the program opens either MXL.

## Files and playback

- `transcription.musicxml` holds one piano part with a treble and a bass staff, the six original system starts and the printed navigation. It has 303 pitched noteheads.
- `transcription.mid` plays **A A B B · Trio · A B** in about 2 min 17 s. It includes the opening quarter of silence and stops at Fine. Use this file to hear the full route if a score reader ignores jumps.
- `changes.csv` compares 35 written bar spaces × 2 hands with the two raw exports. The table below also covers rests, notation and form that the pitch comparison cannot show.
- `run.py` contains the manual reading, MusicXML writer, XML-to-MIDI renderer, checks and comparison. `requirements.txt` lists its dependencies.

## How to follow the scan

Bar numbers here, in the XML and in the CSV count every space between barlines, including each isolated quarter rest. They identify positions on the page, not elapsed full measures. The scan has no printed bar numbers.

| System | Bars | Landmarks |
|---|---|---|
| 1 | 1–6 | Marziale, common time, no sharps or flats |
| 2 | 7–12 | Close of A, repeat in both directions, pickup to B |
| 3 | 13–18 | B continues, Fine over the closing repeat |
| 4 | 19–24 | Trio, one flat, common time restated |
| 5 | 25–29 | Rising eighth notes and three quarter-note dyads |
| 6 | 30–35 | Trio cadence, D.C. |

I joined the two exports' subjects at the Trio in a single movement. C major and F major are editorial names for the signatures and cadences. The one flat after Fine anticipates the Trio signature on the next line. Both hands change key together at 19. Neither clef changes. The shared time signature is 4/4 with the common-time symbol throughout.

Bars **1, 10 and 19** are quarter rests on both staves. Bars **9, 18 and 35** each have three beats. These six spaces carry `implicit="yes"` and pair as 1+9, 10+18 and 19+35. Each pair fills four beats, so A and B each span 32 quarters and the Trio spans 64. No extra silence fills out a short bar. The first bass attack is C3 at quarter offset 1, and the right hand enters at offset 2.

The first repeat returns from 9 to the opening rest. The print has no opening dots, so a hidden `sound forward-repeat="yes"` gives the start. The backward repeat at 9 and forward repeat at 10 represent the two faces of the same printed barline. The next backward repeat takes 18 back to 10. Both backward repeats have `times="2"`. At 35 the visible D.C. and `sound dacapo="yes"` return to bar 1. The visible Fine and `sound fine="yes"` at 18 end the return. The labels sit over the cadences with a visual offset that leaves the commands at the ends of the bars.

**Return convention.** The print does not say whether to take the internal repeats again after D.C. I chose one pass through A and B on the return and set `after-jump="no"` on both backward repeats. The MIDI follows the [MusicXML repeat attributes](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/repeat/) and [sound directions](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/sound/) in the serialized score.

| Elapsed quarters | MIDI tick | Event |
|---:|---:|---|
| 0 | 0 | A |
| 32 | 15,360 | A again |
| 64 | 30,720 | B |
| 96 | 46,080 | B again |
| 128 | 61,440 | Trio in F |
| 192 | 92,160 | D.C. to A in C |
| 224 | 107,520 | B |
| 256 | 122,880 | Fine |

## Reading notes and uncertainties

C4 is middle C. Plus signs join simultaneous pitches. Each staff has one rhythmic line. I treated touching or horizontally displaced noteheads on a common stem as chords. Dots following stacked notes lengthen the whole chord. Beams, stems, slurs and staccatos follow the print. The title and accompaniment credit retain the wording with normalized spacing. I used modern horizontal type for the piano label, reflowable spacing and an A4 page layout. I omitted the scan borders, page numeral, plate/date line, stray marks and perforations.

| Bar | What I read and why |
|---|---|
| 1 | The large C on each staff is the meter. The following glyph is a quarter rest. Audiveris assigned A4 and dotted whole C3 here and omitted the meter. |
| 2 | Piano at the first bass C3, a dotted half. After a quarter rest, C4+E4+G4 sounds as dotted eighth, sixteenth, quarter, then a rest. The bass dot extends duration. I see no separate staccato. |
| 3 | B3 to D4 in the same dotted figure, then B3+D4+G4. The bass slur connects G3 half to G2 quarter. Both hands rest on beat 4. |
| 4 | The staggered F4 and G4 share each stem with B3. I kept the second in all three chords over a dotted half G3. |
| 5 | C4 to E4, then the C-major triad. Three separate bass C3 quarters precede a rest. |
| 6 | Beat 2 has C4+E4+G4. Beat 4 has only C4+G4. Bass C3 and E3 alternate with rests. |
| 7 | A3 dotted eighth on beat 2, D4 sixteenth, then A3+D4+F4. Bass F3 half then F3 quarter. The open first head and the short second beam distinguish the values. |
| 8 | The upper chords are G3+D4+F4. The middle head sits above the C ledger. The bass drops from G3 to G2. |
| 9 | Two G3+C4+E4 quarters after the rest, with C3 on beats 1 and 3. Both E4s and the second bass attack disappear in the export. |
| 10 | The printed quarter rests and forte fall just inside the new repeat. The raw measure contains a repeat but no notes or rests. |
| 11 | Four B3+D4+G4 attacks, quarter, dotted eighth, sixteenth, quarter, then a rest. Bass G2 slurs to the first G3. Each of the two G3 quarters has a staccato dot. |
| 12 | Same rhythm on C4+E4+G4 over three C3 quarters. The dots and ledger line on the sixteenth give no evidence for the exported inverted mordent. |
| 13 | **Crowded chord.** Against D3 on beats 1 and 3 I read B3+D4+G4, then C4+D4+F♯4. The final two lower heads touch and the sharp's uprights are faint. The ledger, displaced D and the following resolution to G support this reading. |
| 14 | B3+D4+G4, dotted B3 to sixteenth D4, then four beamed eighths G4–F♮4–E4–D4. I preserved the cautionary natural after the previous bar's sharp. **Uncertain articulation.** The broken V under the G2 half looks like a downward strong accent. I kept the full half-note duration. A short wedge is another possible reading. |
| 15 | G3+C4+E4 on both offbeats against C3. The speck above the third-beat rest is detached from the notes. |
| 16 | G3+B3+F4 on both offbeats against G2. The inner note is in the space between the two ledger lines. |
| 17 | The first offbeat uses the chord from 15, the second the chord from 16. The bass changes from G3 to G2. |
| 18 | After the first rest, three G3+C4+E4 chords use the dotted figure. Bass C3, rest, C3. Fine closes this three-beat bar on the return. |
| 19 | The Trio heading, flat and common time precede another isolated quarter rest in both hands. Piano starts at the following downbeat. |
| 20–21, 23–25, 28–29, 31–33 | Twice per bar, an eighth rest leads to C4, A3+F4, C4 in eighths. The lower head lies on the second ledger line. Bass F3 alternates with quarter rests. I read the arcs as slurs over all three attacks. Both outer Cs sound. |
| 22, 30, 34 | The middle dyad changes to B♭3+E4. Its lower head is between ledger lines. The signature supplies the flat. Bass G3 then C3 in 22 and 30, C3 twice in 34. |
| 25 | **Supplied rest.** After the second stemmed F3 quarter the bass staff is blank. I inserted the beat-4 quarter rest by analogy with 20–21 and 23–24. The upper line fills all four beats. This is the only supplied beat. |
| 26 | G3–C4–E4 and G3–B♮3–F4 each follow an eighth rest. The natural cancels the flat. The curves start slightly to the right of the low Gs. I took each to span the three beamed notes as elsewhere in the Trio. Bass G3 eighth, eighth rest, quarter rest, G2 half. |
| 27 | Quarter rest, G4+B♭4, F4+A4, C4+G4 over C3 half and a half rest. I preserved the explicit flat despite the signature. **Faint marks.** Irregular dots below the staff, a blot above it and broken stems make articulation uncertain. I see three quarter stems and no convincing additional notes, beam or articulation. |
| 35 | One slurred tonic group, then A3+C4+F4 quarter. Bass F3 half descends an octave to F2 quarter. D.C. comes after that chord and the double bar has no repeat dots. |

**Playback choices.** Marziale has no metronome number. I chose 112 quarters per minute throughout, with no added ritardando, pedal, swing or count-in. The type-1 MIDI has a conductor track and separate right- and left-hand tracks at 480 ticks per quarter, sharing GM acoustic grand on channel 1. I used velocities 54 for piano and 90 for forte on both hands. The strong accent adds 10. The two staccatos release halfway through their notes. All other keys release at their written endpoints, with releases before simultaneous reattacks. Slurs leave the notes connected without tying pitches together.

## Reading the comparison

The original handoff reported blanket missing-duration warnings on the first three systems, with rhythm conflicts at 4, 7, 8, 9, 12, 13, 14 and 16. The first export actually contains 17 measures and the second contains 16. The second retains common time but omits the one-flat signature. I used the exported measure positions for `old_bar` because the warning log's numbering diverges from the files.

| Reviewed bars | Raw positions | Alignment |
|---|---|---|
| 1–12 | mvt1.1–12 | Direct match, including empty mvt1.10 |
| 13 | blank | No separate recovered attacks for the first bar of system 3 |
| 14–18 | mvt1.13–17 | The export changes the upper clef to bass. Its wide measure 13 spans two printed bars. The first attack is at x=232 of 390, and the dotted rhythm and G3 bass match the second bar. I assigned all its events to 14. |
| 19 | blank | No separately recovered pickup at the start of the Trio |
| 20–35 | mvt2.1–16 | The first exported attacks are already in the first full bar |

The six columns follow the project's staff-aware reviews. `bar` is the new position, `old_bar` includes the movement to avoid duplicate numbers and `hand` is 1 for upper or 2 for lower. `old_only` and `new_only` are multiset differences. `reviewed` lists all final pitched events on that staff. For example, `1@7/4=D4[1/4]` is a right-hand D4 sixteenth beginning 1¾ quarters after the bar starts. A suffix such as `~start` records a raw tie. The calculation respects each export's actual cursor, backups, staff numbers and chord flags. It preserves even impossible offsets.

Of 190 raw noteheads, 63 match by hand, onset, spelling, length and tie status. There are 127 old-only and 240 new-only entries. A moved note contributes to both columns. Empty pitch cells can still represent changed rests, signatures, slurs, dynamics or repeats. In particular, bars 10 and 19 now have real rests.

## Rebuild and verify

Run from this directory with Python 3.10 or later. I used CPython 3.14.9. Keep the two raw MXL files beside the script for the comparison. The scan is the visual reference and is never read by the program.

```sh
python -m pip install -r requirements.txt
python run.py --check
python run.py --out rebuilt
sha256sum rebuilt/transcription.musicxml rebuilt/transcription.mid rebuilt/changes.csv
```

With no options, `python run.py` writes the three outputs beside the script. `--check` regenerates them in memory, decodes the MIDI, and compares all three byte-for-byte with disk. To repeat the additional XSD check in this repository, run the following command. The schema uses local copies of `xml.xsd` and `xlink.xsd` in the same folder.

```sh
python run.py --check --schema ../../interpretations/circus-galop/external-review/source-scripts/musicxml.xsd
```

### SHA-256

```text
885c6880aa48ac117d75d000838e13a7f4d83ae6e6150175521f2bc55cae8c28  transcription.musicxml
5cb4c560ffe2eca1179bd407153da5695c8d4bf64edb185c971807f1e4e957db  transcription.mid
188a49c7d09c550c46d1ce32b65693c785f24e90530562b19db1e03a99419a75  changes.csv
a6010ace19d9eb44509f7187dd24a717df10ce97a6268e1519f471309569c850  002.jpg
cc701b65ab06f8016adcd0ed0859b9dce9003119aae90538b241f85f62baf40b  002.mvt1.mxl
07c0ed37c95d1dde66d861633f62e22213765b5cc95868604c77b2e776915478  002.mvt2.mxl
```

### Checks performed

- The score passes the MusicXML 4.0 schema. I compared the six rendered systems in Verovio 6.5.0 with the original, including the staggered seconds, inner ledger notes, accidentals, repeat positions, phrase arcs and closing bass octave.
- The project's `ocr/timing_check.py` finds 29 full bars and six implicit short bars. Both hands have identical endpoints everywhere. `ocr/check_measure_durations.py` reports those same six partials in each hand and exits nonzero because it tests against four beats even at pickups. With the six partial lengths specified, `ocr/score_check.py` leaves only the three rest-only notices and the review notice for the implied opening repeat. No measures have an unknown meter.
- I checked the CSV against the project's `ocr/review.py` event reader and formatter. All 70 hand rows match. The comparison preserves the raw false ties in the Trio.
- I separately read the saved score with music21 10.5.3, expanded the route by bar ranges and compared the two hands to MIDI events decoded with Mido. All **601** note attacks matched in staff, onset, pitch and sounding length. The first attack is at tick 480 and all three tracks end at tick 122,880. The checks verify the encoding and playback. The uncertain marks above remain editorial judgments.

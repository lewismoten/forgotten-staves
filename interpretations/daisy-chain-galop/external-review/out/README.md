# Daisy Chain Galop

J. M. Lander · Piano solo · Wm. A. Pond & Co., New York, 1870 · Plate 7976

I read the notes, rests, beams, accidentals, chords and directions from the four supplied scans, using enlarged and deskewed views of each system. I did not use the Audiveris files. The source identifier supplied with the scans is `loc-american-sheet-mus-2023813876-daisy-chain-galop`.

## Files and rebuild

- [transcription.musicxml](transcription.musicxml) contains the combined written score in MusicXML 4.0, with one piano part and two staves.
- [transcription.mid](transcription.mid) plays the repeat, both endings and the return to the Galop. It runs about 2 minutes 40 seconds.
- [run.py](run.py) contains the complete hand-entered score, MusicXML writer, checks and MIDI renderer.
- [requirements.txt](requirements.txt) records that Python 3.9 or newer is sufficient. The rebuild uses only the standard library.

Run `python3 run.py` from this directory. The script overwrites both music files beside itself. It needs neither the scans nor network access. To make a lasting correction, edit the corresponding numbered row of `SCORE` in the script. The script writes the XML first, then reopens it to derive the MIDI.

Each row gives the measure number, upper staff, a vertical bar and lower staff. Within each staff the first string gives the lengths of successive events in sixteenths. For example, `431` means quarter, dotted eighth, sixteenth. Zero denotes a grace note. Adjacent pitches in one token form a chord. C4 is middle C. The key signature applies unless a printed accidental overrides it for that pitch and octave within the bar. Thus `B3` is normally B♭3 and `Bn3` is B♮3. A following unmarked B3 in that bar stays natural. The symbols `+` and `-` start and receive ties. The symbol `>` marks an accent. Blank lines separate printed systems.

## Concordance

Measure numbers count every printed compartment once, including both short bars and both endings. New system and page instructions preserve the source grouping where the reader supports them.

| Scan | Printed page | Measures by system |
|---|---:|---|
| 002.jpg | 3 | 1–5 · 6–11 · 12–18 · 19–25 · 26–32 |
| 003.jpg | 4 | 33–38 · 39–44 · 45–51 · 52–57 · 58–64 |
| 004.jpg | 5 | 65–69 · 70–74 · 75–79 · 80–84 · 85–89 |
| 005.jpg | 6 | 90–94 · 95–99 · 100–104 · 105–109 · 110–114 |

The meter is **2/4 throughout**, stated on both systems that begin sections. The printed signatures are one flat in mm. 1–64 and two flats in mm. 65–114. The key names in the request's source summary are a flat too far around the circle of fifths. The actual signatures and cadences support **F major and B♭ major**. The XML records the flat counts directly. The MIDI key events use those major keys.

**Measures 64 and 65 together fill one 2/4 bar.** Measure 64 has just a quarter-note F5 over F3–A3–C4 before the double bar. Measure 65 has a dotted eighth and sixteenth on F4 over a quarter rest. They remain separate one-quarter measures with `implicit="yes"`, with the key change at 65. I added no silence or extra attacks to fill them. The other 112 measures each last two quarters on both staves. Measure 114 includes the printed quarter rests.

## Trio repeat and D.C.

The forward repeat is **after** the pickup. On p. 5, system 4, the first bracket starts at the barline after the sustained B♭ in m. 80. Its right hook is at the backward repeat. The open-ended second bracket extends to the next barline, where the piano dynamic and new phrase start.

| Measures | Use |
|---|---|
| 65 | Pickup, once only |
| **66–80** | **Common to both passes** |
| **81** | **First ending only**. B♭4 then F4 over B♭3–D4 then a B♭ octave. Return to 66. |
| **82** | **Second ending only**. B♭4 then dotted eighth and sixteenth C4 over B♭3–D4 then a rest. |
| 83–114 | Continuation after the second ending, once only |

The tie from the B♭4 half note in m. 80 is visible into m. 81. I continued it into the identical first quarter of m. 82 on pass two. That second destination is editorial. There is no separately drawn incoming arc there. The XML has one tie start and a stop in each alternative. A reader ignoring the repeat may show an apparent unmatched stop at 82.

The last measure retains **Galop D.C.** as printed text. The MIDI plays **1–81 → 66–80 → 82–114 → 1–64**. I stopped the return at the Galop double bar, with no added Fine, final rest or new Trio. This gives 193 performed measure occurrences and 383 quarter beats. The XML leaves D.C. navigation to the performer, so software following only the repeat bars may stop after m. 114.

## Editorial readings and uncertainties

- **Throughout.** I used a single rhythmic voice on each staff, keeping simultaneous heads together, including the offset seconds in the bass. I retained written registers, clefs, note values, rests, dots and the long beams across intervening rests. I modernized spacing, stem and beam geometry, title placement and the positioning of directions. The page furniture, publication line, stray ink and handwritten page numbers are omitted. No fingering, pedal, swing or extra articulation was supplied.
- **Mm. 1–32 and 95.** In the recurring broken rhythm, the small marks between the beamed attacks are sixteenth rests. A full bar of that figure reads eighth, sixteenth rest, sixteenth, twice. I let the chromatic signs carry to repeated pitches in the same bar. The last note in m. 95 is G4 after F♯4. The short wedges over the second beat in mm. 2, 4, 10, 12, 18, 20, 26 and 28 are accents.
- **Mm. 5–8, 21–24.** The closely printed left-hand seconds read G3–B♭3–C4. The last chord in mm. 5 and 21 is F♯3–A3–C4. In mm. 7 and 23 the last chord is the thinner A3–C4. The displaced heads belong to the same stem.
- **Mm. 15–16 and 31–32.** Both chromatic ascents end on B♮4. The high bass chords in mm. 15 and 31 read B♮3–D4–F4. In m. 16 I read the small slashed note on the second ledger line as C6, slurred to the second C5 quarter. The left hand moves from C4–E4 to C3–C4. Measure 32 instead has C5 followed by two D5s and a bass rest on beat two.
- **M. 25.** A faint, partly broken arc above the bass appears to join the second and fourth attacks. I included a slur there only. This is the least certain articulation on p. 3.
- **Mm. 33, 41, 49, 57.** I read the left hand as C4, E4–G4, B♭3, C4–E4–G4. The empty lower ledger line under the first dyad is thick, particularly in m. 49. The lowest head in the final chord of 49 is poorly inked. The clearer parallel bars support including that C4 only on the final chord.
- **Mm. 35, 43, 51, 59.** The second bass attack is B♭3–C4–E4. The two sharps apply to C3 and C4 respectively. The final chord includes E3 beneath G3–C♯4 in 35 and 51. Only G3–C♯4 is visible in 43 and 59. I preserved this difference. The bass in mm. 37 and 53 changes from B♭2 to B♮2 on beat two.
- **Mm. 46–47 and 62–63.** The final short attacks follow actual sixteenth rests. I distinguished these from the dotted-eighth figures elsewhere on p. 4.
- **M. 65.** The caption reads “I’D CHOOSE TO BE A DAISY.” I kept “8va ad lib.” as text. The print gives no clear endpoint for that optional octave. Both files use the written register.
- **Mm. 66–80 and 99–112.** I read the wide B♭ bass as B♭2–B♭3 and the frequent upper accompanying chord as F3–B♭3–D4. In mm. 68–69 the top of the chord is E♭4. The close chord over the F octaves in mm. 70–71 and 101–104 reads E♭3–F3–A3. In mm. 75 and 108 I read B♮2 followed by D3–F3–G3. The overlapping heads in those last chords warrant a second look.
- **Mm. 83–98.** I kept the E naturals in the lower staff at 83, 92, 95 and 96 and the upper staff at 84 and 91. The explicit flats on E4 in 87 and the upper note of the left-hand C4–E♭4 in 97 are reminders of the key signature. The F♯3s in 87–88 and F♯4 in 88 are separate accidentals. The broken arc across the page turn joins G4 in 89–90.
- **Mm. 98–114.** I treated the separated pairs as two sixteenths and an eighth rest. In 102 the last sixteenth appears to be B♭5 alone. I read the highest dyads in 108, 109 and 112 as F5–D6, with the upper head above the second ledger line. Both pitches of E♭5–C6 are tied across the system break at 109–110. In 111 the first bass attack is an F octave, and the second includes F3 below C4–E♭4. The fourth has only the latter two notes. The small stroke under the first octave is unclear and omitted. The first right-hand chord of 113 has D5 and B♭5. F5 joins them on beat two and remains in 114.
- **Ties and expression.** Other sustained right-hand notes cross 68–69, 72–73, 76–77, 85–86, 93–94 and 97–98. I tied both heads across 101–102 and 105–106. I joined hairpins broken by system changes at 51–52, 84–85 and 94–95. Hairpin endpoints are approximate, rounded to sixteenth positions. I placed the late *mf* in 98 at the final eighth rest. The exact offsets and dynamics are in `WEDGES`, `DYNAMICS` and `marks()`.

## MIDI and checks

The MIDI is type 1 with 480 ticks per quarter, a conductor track and separate acoustic piano channels for the two hands. I chose **quarter = 144** for playback because the print gives no metronome value. Dynamics use starting velocities 58, 78 and 94 for piano, mezzo forte and forte. The lower staff is 10 quieter, accents add 9, and hairpins interpolate a change of 14, limited to 46–112. The grace note takes a thirty-second from the preceding quarter. Other notes keep their full values, with ties merged and repeated notes released before reattack. There is no pedal or timing randomization.

The rebuild checks each hand's durations, XML cursor movements, chord synchronization, meter, keys, brackets, repeat signs, D.C. text, ties, note overlaps and total lengths. The written score lasts **226 quarters** on each staff.

I also validated the delivered XML against the MusicXML 4.0 XSD and opened it with music21 10.5.3. Its repeat expansion gave 129 measures and 256 quarters before the D.C. I compared the expanded pitches, onsets and releases, including the return and grace-note timing, against the saved MIDI read by Mido 1.3.3. All **600 right-hand and 1,455 left-hand note spans** matched. Those independent checks used external tools only during review. They establish timing and file agreement. The readings identified above remain matters of visual interpretation.

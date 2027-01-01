# Fifth Avenue Galop

Piano solo by **Musicus** (pseudonym). New York, Wm. A. Pond & Co., 1873. The music is on printed pages 3–7, numbered 0171 at the foot. The heading on page 3 reads “By MUSICUS.” The copyright line names R. T. Musicus. The composer field follows the heading.

This edition contains **163 measures** in one two-staff piano part. The MusicXML preserves the written order. The MIDI plays that order once. The score has several double bars, **no dotted repeat barlines, no alternate endings and no return instruction**. The repeated music is engraved in full, sometimes with changes. The final bar contains the accented E-flat harmony over low E-flat octaves, a fermata and a quarter rest.

## Files and reproduction

- `fifth-avenue-galop-combined.musicxml` is the uncompressed MusicXML 4.0 partwise score.
- `transcription.mid` is a type 1 Standard MIDI File with a conductor track and two piano tracks.
- `score.txt` contains the entered notes and durations. `run.py` contains the accompaniment patterns, signatures, notation, performance choices, writers and checks.
- `changes.csv` identifies readings for further proofing by continuous measure number, scan, system and staff. The two most consequential are the conflicting accidentals in m. 45 and the bass chord in m. 86.
- `requirements.txt` records that there are no third-party dependencies. `SHA256SUMS` records the two release files.

From this directory, run the following with Python 3.11 or later.

```sh
python3 run.py
sha256sum -c SHA256SUMS
```

The second command is an optional check against the delivered edition. Running the script from another directory also writes beside the script. The build uses only the source text and Python's standard library. It needs no OMR files, images, network access, clock, random seed or external synthesizer. The same bytes were produced under CPython 3.11, 3.12 and 3.14. To revise a reading, edit the source and regenerate. The old checksums will then identify any changed outputs.

The script reads the serialized XML back before making the MIDI. It checks numbering, signatures, active voices, bar durations, ties, piano range and the final length. It then decodes the MIDI and checks all 2,012 sounded notes, including pitch, channel, velocity, attack and release, as well as pedal balance and track endings. These checks establish consistency between the files. They cannot settle an unclear mark in the print.

## Scan concordance

I read the images in `../scans/` at page and enlarged system scale, comparing the two staves at the barlines. I used the Audiveris exports as a secondary check on note positions. The entries in `score.txt` and the signature map come from the print. Each range below includes both endpoints. The XML requests the same system and page starts. An importing program may reflow them.

| Scan | Printed page | System 1 | System 2 | System 3 | System 4 | System 5 |
|---|---:|---|---|---|---|---|
| 002.jpg | 3 | 1–7 | 8–14 | 15–21 | 22–29 | |
| 003.jpg | 4 | 30–35 | 36–41 | 42–47 | 48–54 | 55–60 |
| 004.jpg | 5 | 61–67 | 68–74 | 75–81 | 82–87 | 88–94 |
| 005.jpg | 6 | 95–101 | 102–108 | 109–115 | 116–122 | 123–129 |
| 006.jpg | 7 | 130–136 | 137–143 | 144–149 | 150–156 | 157–163 |

## Meter and key signatures

At the left of scan 002, system 1, the introduction marked **Brillante** has a stacked 2 over 4 after the three flats on **each** staff. Measure 1 has a quarter rest followed by two eighths in both hands. There is no pickup and no later printed change of meter. The XML gives each staff one numbered 2/4 declaration in m. 1. Each active voice fills eight sixteenth units throughout. A single unnumbered key element at each change applies to both staves.

| Measures | Signature and reading | Visual evidence on both staves |
|---|---|---|
| 1–46 | Three flats, E-flat major | 002 system 1 shows B-flat, E-flat and A-flat. The same group recurs at the left margins through 003 system 3. The double bars after the introduction and m. 29 have no change of signature. |
| 47–60 | Four flats, A-flat major | 003 system 3 adds D-flat after the double bar, **before** the rest and rit. in the last bar. The treble D-natural and D-flat octaves are local signs. System 4 begins a tempo with four flats, repeated in system 5. |
| 61–86 | Three flats, E-flat major | The three-flat group after the closing double bar on 003 system 5 anticipates 004 system 1. That first bar contains the two short lead-in chords. The cautionary signature occupies no extra bar. |
| 87–103 | Two flats, B-flat major | 004 system 4 ends with a double bar, B-flat and E-flat plus an A cancellation, then the rolled chords under dolce et brill. System 5 and the opening of 005 both show the two flats alone. |
| 104–131 | Four flats, A-flat major | 005 system 2 shows four flats after the fermata on the descending octaves and the double bar. Systems 3–5 and the first two bars of 006 retain them. The double bar before dolce et ben legato in m. 117 leaves the signature intact. |
| 132–163 | Three flats, E-flat major | 006 system 1 cancels D-flat after the A-flat fermata and keeps the other three flats. The new signature precedes the rests and short chords, one measure before con brio. Systems 2–5 confirm the three flats through the cadence. |

The major-mode descriptions reflect the surrounding chords and cadences. The changes of signature are placed by the engraved signs. Naturals later in the presto passage apply within their measures. The final chord is E-flat, G, B-flat, E-flat in the upper hand over E-flat1 and E-flat2.

## Editorial practice

- The score keeps the two hands on separate staves. The lower staff begins in bass clef, changes to treble after the initial rest, and returns to bass at the end of m. 3. A treble clef at the end of m. 101 applies to m. 102, with bass restored for m. 103. The upper staff stays in treble. In m. 3 the upper quarters and lower moving eighths have independent voices.
- The introduction occupies mm. 1–4. The Galop heading belongs to m. 5, including the rests before the two sixteenths. Similar lead-ins occur in mm. 61 and 132. Full lower-staff rests in mm. 5, 47, 61 and 132 fill one 2/4 bar each.
- Paired curves on equal octaves connect the end of m. 32 to the first eighth of m. 33 and the two quarters in m. 35. Both pitches are tied. Single curves over repeated figures such as mm. 9, 13 and 39 are phrasing slurs, with fresh attacks. A slash through the little note in m. 117 indicates a short grace note.
- The upper staff sounds an octave higher on the attack in m. 4, from the second eighth of m. 89 through m. 94, from the first chord of m. 97 through m. 100, from the first sixteenth of m. 132 through the dotted quarter of m. 144, and from the second eighth of m. 157 through the chord of m. 163. Reprinted 8va headings on successive systems continue one shift. MusicXML stores sounding pitches and uses a downward display shift of size 8. The MIDI uses each pitch once without further transposition.
- The written returns are compared bar by bar. For example, m. 67 starts with G5 over G4 and B-flat4 where m. 11 has E-flat5. The first offbeat in m. 72 includes G3, absent in mm. 16 and 143. Measure 144 has a bass B-flat on beat two where mm. 17 and 73 repeat the full chord. Measures 60 and 116 have different high bass notes. At m. 160 the three beamed octaves are written higher than in m. 157.
- The edition keeps the printed pitches even where an engraver's error seems possible. The CSV gives alternatives and the evidence for uncertain choices. Accidentals are restated as needed by modern bar and octave conventions. The printed cancellation naturals at mm. 87 and 132 are represented by key cancellations. A modern reader may arrange cancellation signs differently.
- Text, dynamics, hairpins, pedal marks, accents, staccato dots, fermatas and rolls are attached to musical events. The source's wording is retained with ordinary type in place of engraved lettering. Wedge ends and pedal releases between attacks are assigned to nearby rhythmic boundaries. The release after m. 100 is supplied. A clear pedal star at a bar's right edge is assigned to the bar end. Accented carets use strong accents. Beaming follows the visible groups. Except for the opposed voices in m. 3, stem direction, collisions, spacing, brace and page geometry are left to the engraving program. Page furniture, plate marks and nonmusical stray strokes are omitted from the music.

## Performance choices

The printed speed words give no metronome number. The MIDI uses quarter notes at 136 per minute for the introduction, 116 at m. 4 and 144 for the Galop. The ritardando in m. 47 steps through 128, 112 and 96, returning to 144 at m. 48. Presto begins on the second beat of m. 155 at 172. The fermatas in mm. 29, 103, 131 and 163 use local slowdowns to 90, 60, 84 and 66 respectively, restoring the pulse on the following attack or rest. These values are editorial and appear only in playback.

The MIDI has 480 ticks per quarter and 156,480 ticks per track. Channels 1 and 2 both use acoustic grand piano. The lower hand is voiced 11 velocity units below the upper. Dynamics, hairpins and accents vary attack strength. Ordinary notes use 94% of their available length, detached notes 50% and fermatas 100%. The bass staccato direction carries through mm. 6–16 and 62–72. Ties suppress reattacks. Rolls proceed bottom to top in 24-tick steps. The short grace begins 54 ticks before m. 117 and lasts 44 ticks. Sustain uses controller 64 on both channels, clearing 16 ticks before a release boundary. There is no added introduction, swing, repeat expansion or random timing.

## Reading the source

`@003.4` means scan 003, fourth system. One line per printed bar gives its number and the upper and lower parts separated by `|`. The slash in m. 3 separates the moving line from the higher quarters. A complete reference such as `61 =5` reuses the earlier notes and rhythms. Directions, octave shifts and performance marks are indexed separately in `run.py`. A single capital letter in a staff field expands to a pattern in `PATTERNS`.

A pitch token begins with the written octave of its lowest note. Letters ascend through the chord, moving up an octave when a letter repeats or wraps past B. Thus `4gbg` in three flats gives G4, B-flat4 and G5. A prefixed `=` forces a natural, and `-` forces a flat. Unmarked letters use the active signature. Alterations that persist within a bar are specified on every affected source token. The writer suppresses duplicate symbols. The token `r` is a rest.

An optional leading string of digits gives successive durations in sixteenth units. For example, `611` gives a dotted quarter and two sixteenths. The defaults for one through five events are `8`, `44`, `422`, `2222` and `21122`. In the Python tables, positions are measured from zero within each bar. Offset 4 is the second beat and 8 is the right barline.

# Vim Galop, Op. 75 — W. F. Sudds

Piano solo. White, Smith & Co., Boston, 1881. Plate 4378–5. This is a manual reading of both staves of the four supplied music scans. I inspected each system and enlarged individual passages, then entered the notes in `score.txt`. I used no Audiveris output as musical input.

**The supplied music stops at an ordinary barline.** The last image is printed page 6. Its final line ends after m. 143, with no final double bar, Fine, return instruction or closing repeat. The forward repeat at m. 127 remains open. This kit covers all the music visible in the four images. Neither MIDI adds a conjectural conclusion.

## Rebuild and verify

Run in this directory with Python 3.10 or later. The basic build uses only the standard library. The pinned packages enable the additional MIDI check.

```sh
python run.py
python -m pip install -r requirements.txt
python run.py --verify
sha256sum -c SHA256SUMS
```

The first command regenerates the MusicXML, both MIDI files, provenance and checksums. The next two install the optional reader and rebuild with MIDI read-back enabled. No network or OMR software is needed for generation. The script resolves paths from its own directory. If the original scans are present in `../scans`, their hashes must match the sources recorded in the script. The kit can also be rebuilt separately from the images.

Keep `run.py`, `score.txt`, `requirements.txt` and this README as the editable sources. The manifest covers these four files and every generated score, MIDI and metadata file. It excludes itself. To check a received copy against its original manifest, run the checksum command **before** rebuilding.

| File | Contents |
| --- | --- |
| `vim-galop-combined.musicxml` | MusicXML 4.0, one piano part, two staves, written order, original page and system breaks requested |
| `transcription.mid` | Every bar once, including both endings in succession. 144 visits, 283 quarter notes, 106.125 seconds |
| `transcription-expanded.mid` | Closed repeat performed with alternate endings. 175 visits, 345 quarter notes, 129.375 seconds |
| `provenance.json` | Source hashes, system starts, method, structure, playback statistics and output hashes |

## Finding a measure

The print has no continuous bar numbers. Each separate bar space gets an integer, including pickups and both alternatives. The first pickup is **0** and the first complete measure is **1**. Use these identifiers throughout, including the MIDI markers. Readers that renumber incomplete bars may display different numbers.

| Scan | Printed page | System 1 | System 2 | System 3 | System 4 | System 5 |
| --- | --- | --- | --- | --- | --- | --- |
| 002.jpg | 3 | 0–8 | 9–17 | 18–25 | 26–33 | 34–41 |
| 003.jpg | 4 | 42–48 | 49–55 | 56–61 | 62–68 | 69–74 |
| 004.jpg | 5 | 75–81 | 82–88 | 89–94 | 95–102 | 103–110 |
| 005.jpg | 6 | 111–117 | 118–124 | 125–130 | 131–136 | 137–143 |

**Meter remains 2/4 throughout.** It appears at m. 0 and is printed again at the Galop pickup, m. 9. The opening G and the Galop G each occupy one eighth. M. 8 has three eighths, a note and two rests in each hand. Its double bar separates it from m. 9. M. 127 has two sixteenths against an eighth rest. These four short measures have their actual durations and no padding. All other measures, including both endings, have two quarter beats.

| Starts at | Signature in effect | Evidence |
| --- | --- | --- |
| m. 0 | No sharps or flats, C major | Scan 002 systems 1–3 open without a key accidental. The first sharp at the far right of system 3 follows the double bar. |
| m. 26 | One sharp, G major | Confirmed on 002 systems 4–5 and all five systems on 003. |
| m. 75 | No sharps or flats, C major | Cancellation naturals after m. 74 on 003. Scan 004 systems 1–2 and the first two bars of system 3 have no signature accidental. |
| m. 91 | One flat, F major | B-flat in both staves immediately after the double bar within 004 system 3. It continues on systems 4–5 and all five systems of 005. |

The major-mode names are harmonic interpretations. The accidental counts come from the staves. The courtesy changes after mm. 25 and 74 are encoded at the following measure. Local accidentals, including those in mm. 15–16, 51–57, 80–81 and 117–124, do not change the signature.

## Repeats

The numbered brackets are on **scan 003, printed page 4, system 5**. Scan 004 is the following page. The repeat begins before m. 42. Play mm. 42–72, take first ending **73**, return to 42, then skip 73 and take second ending **74**. Its last eighth is the pickup into 75. The second bracket is open at its right edge. The double rules elsewhere carry no repeat dots except for the new forward repeat before m. 127 on 005 system 3.

- Written order is **0–143**.
- Expanded order is **0–73, 42–72, 74–143**.

Both files play mm. 127–143 once. The XML preserves the unmatched sign, which some automatic repeat readers may interpret differently. The expanded MIDI follows the explicit order above.

## Editorial record and review points

The following are the readings most worth checking against a cleaner impression. Pitch names use middle C = C4. Confidence is highest in the meter, system boundaries, signatures and closed repeat. The note checks below describe visual judgments, not confirmed corrections to the publisher's text.

| Measures | Reading and reason for review |
| --- | --- |
| 1–8 | I read the two thick lower-staff sonorities as G–B–D–F and G–A♯–C♯–E. The adjacent lowest heads and sharp signs touch. The second presentation is an octave higher. The upright broken strokes in the lower staff of 5–7 are rolls. The first upper note in 4 sits slightly high on the D line. I read D5, matching 8 before its octave shift. |
| 10–25, 75–90 | The closely printed F–G–B left-hand clusters and the lighter C-chord offbeats can obscure inner notes. I retained the thinner accompaniment where visible, particularly 13–14, 17 and 21, and read the return separately. The third melody eighth in 18 is G4, while 83 shows E4. In 82 the two middle upper heads sit near the G line and are read as G4 over E4 as in 17. |
| 26–41, 58–68 | The small symbols before the last sixteenth are rests. M. 32 has an eighth, rest and sixteenth on beat two, while 64 has a dotted eighth and sixteenth. At 38–39 I read the lower curve as an A4 tie and the upper one as a slur to the octave. I read the short curve within 66 as a slur. Some slur endpoints and detached dots are faint. |
| 42–57 | The smudged high chord in 42–44 is D5–F♯5–A5–C6. I read the altered repeated chords of 51 and 53–56 as B4–D♯5–F♯5, and the final dyad of 57 as A♯4–C♯5. The bass of 57 is a full-measure rest. The dots over the repeated B figures are clearest in 51 and 53. |
| 67–74 | I read the bass natural in 67 as F♮3, then E♭3 in 69 and C♯3 in 70. In 70 the crowded offbeats look like G3–A3 and G3–A♯3. The high ledger lines in 70–73 are closely spaced. The first ending's upper leap lands on G5–B5–G6. |
| 95–103, 136–143 | The small bass approaches in 95, 103 and 136 are F2, and those in 99 and 140 are C3. The grace strokes vary in clarity. **In 100 and 141 the final D4 lacks a clear flag.** I gave it an eighth after the dotted quarter E4, using the rhythm in 108 and the two-beat bass voice as guides. The C3 is tied across 100–102 and 141–143, then struck again on the second beat of 102 and 143. |
| 101 and 142 | **Lowest-confidence accidental.** The sharp beside the final closely spaced F4 and G4 sits higher in 101 than in 142. I entered F4–G♯4–D5 in 101 and F♯4–G4–D5 in 142. These may have been intended to agree. Both have B♮3 below. |
| 107–110 | The ink is broken across the inner notes. I read the last upper chords of 107 and 109 as B♮4–D5–F5 and F4–G4–B♮4. The G3 tie links 108 to 109. In 110 both lower voices start on C4, with a half note above a quarter, then the lower voice drops to C2–C3 and rests. |
| 111–126 | The interior notes of the rolled chords and the high octave ledger lines deserve review, particularly 113 and 116–122. I read B♮4–G♯5–B♮5 in 117 resolving to B♭4–G♮5–B♭5 in 118, and B♮3–F4–G♯4 in the repeated left-hand chord in 122. The second octave line begins on the last eighth of 124. |
| 127–135 | The small mark beneath the second pickup note is indistinct. I left it unarticulated. The touching open and filled heads in 128 and 132 indicate sustained A4 and G4 respectively, doubled at the onset of the moving voice. These are separate XML voices. |
| 143 | The lower-staff flat is blotted. I read B♭3, supported by the signature and parallel m. 102. The source ends here. |

## Notation and performance conventions

- The upper staff stays in treble. The lower staff starts in bass, changes to treble for 5–8, resumes bass at 9, changes to treble after the first eighth in 123 and returns to bass on beat two in 126. The small anticipatory treble clef at the end of 4 is applied at 5.
- Upper-staff octave lines start on the last eighth of 4 and 124 and run through 8 and 126 respectively. MusicXML contains sounding pitches with octave-shift directions. The source text uses staff positions before the shift. Both MIDI files apply each shift once.
- I retained Vivace, the Galop heading, dynamics, crescendos, readable accents and staccatos, grace notes, rolls, slurs, ties and pedal signs. Pedal spans cover 44–45, 48–49 and individual bars 95, 103, 118–123, 126 and 136. I placed releases at the ends of those bars. The exact position of some stars, dynamic changes and slurs is approximate. Ambiguous ink specks are omitted. Beams, stem directions, spacing, courtesy accidentals and text placement may differ in a new engraving.
- Playback uses an editorial **quarter = 160** for Vivace. No metronome number is printed. MIDI type 1 has a conductor track with measure markers and a piano track per hand, at 480 ticks per quarter. Each grace takes 54 ticks from the following note. Rolls ascend at 21 ticks per pitch. Ties sustain, simultaneous unisons in one hand share the longer duration, and staccatos use half length. Pedal uses controller 64 on both channels, released one tick before the boundary.
- MIDI velocities for pp, p, mp, mf, f and ff are 42, 53, 63, 76, 89 and 102. The lower staff is seven units lighter except for the separately marked melody in 95–110 and 136–143, set to 72. Accents add 12 and graces subtract 9. Crescendo text and slurs remain in the notation without an additional MIDI swell or timing change.

## Editing and checks

In `score.txt` the columns are measure, upper staff, lower staff, optional additional upper voice and optional additional lower voice. A space advances to the next event. Joined pitch names form one chord. Bare pitches use the prevailing key. The signs `#`, `b` and `n` specify sharp, flat and natural for that pitch. An alteration is repeated in the source for every affected event. The writer suppresses duplicate signs within the bar. `r` is a rest, `^` introduces a grace note, and `/N` gives the length in sixteenths, default 2. For example, `B4D5/4 G4B4 r/1 G5/1` fills two beats. The constants and direction functions in `run.py` contain the other markings.

The builder checks consecutive measure IDs, pitch order, voice lengths, ties, XML pitch and duration read-back, repeat signs and both playback lengths. With `--verify`, Mido reads the actual files and checks every attack against the XML, all measure-marker times, matching releases, pedal state and track lengths. A separate import with music21 10.5.3 during preparation also checked both staves against the entries. These checks establish consistency between files. They cannot settle uncertain readings of the print.

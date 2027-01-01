# Belles of the Kitchen Galop (Brilliant)

**J. S. Knight · Piano solo · Forgotten Staves**

New York, C. H. Ditson & Co., 1876, plate 29259. The cover dedicates the piece to the Vokes Family. The title follows the cover and the project title. The first music page omits “Brilliant.”

I read the four music pages in `../scans/002.jpg` through `005.jpg` directly, inspected enlarged systems and checked parallel passages against each other. The cover is `001.jpg`. The staff readings are entered by hand in `run.py`. No Audiveris note data, durations, bar lines or routing were imported.

**Playback runs once through measures 1–121 in printed order.** Both endings sound in succession. The MIDI lasts about 1 minute 41 seconds. This reading copy is intended for comparison with the pages.

## Files and rebuild

Run from the directory containing `out/` with Python 3.9 or newer.

```sh
python3 out/run.py
```

From inside `out/`, run `python3 run.py`. No installation, network access, scans or OMR files are needed for a rebuild. The script resolves paths relative to itself and overwrites three generated files.

| File | Contents |
|---|---|
| `belles-of-the-kitchen-galop-combined.musicxml` | MusicXML 4.0, one piano part, treble and bass staves, one voice per hand |
| `transcription.mid` | Type 1 MIDI derived from the saved XML, with a conductor track and two acoustic grand piano tracks |
| `validation.csv` | One row per measure and staff, with page, system, key, duration totals and grace counts |

The other files are the source `run.py`, the dependency statement `requirements.txt`, this guide and the manual review log `changes-or-notes.csv`. That log gives pitches and confidence by passage. Rebuilding preserves it.

## Finding the music

Measure numbers start at the first octave attack. System breaks and page turns are requested in the XML. Engravers may reflow them.

| Scan | System 1 | System 2 | System 3 | System 4 | System 5 |
|---|---|---|---|---|---|
| 002 | 1–5 | 6–10 | 11–15 | 16–20 | 21–26 |
| 003 | 27–32 | 33–38 | 39–44 | 45–50 | 51–56 |
| 004 | 57–63 | 64–70 | 71–77 | 78–84 | 85–90 |
| 005 | 91–95 | 96–101 | 102–107 | 108–114 | 115–121 |

### Repeats and the starred route

- **Galop, mm. 1–56.** The forward repeat at m. 21 and backward repeat after m. 36 delimit the grandioso passage. The asterisks above and below the bar line after m. 34 refer to “go to Coda.” I placed the cue at the start of m. 35. This pass continues into m. 35. The return in mm. 37–50 is fully printed and included, with its own piano marking.
- **Trio, mm. 57–114.** Double bars follow mm. 72 and 88. The first ending covers mm. 111–112 and ends with a backward repeat. The second covers mm. 113–114. I found no clear printed D.C. instruction at the end of the second ending, so I left the precise return point unresolved. M. 114 is a full bar of silence in both hands.
- **Coda, mm. 115–121.** The matching star identifies m. 115 as the destination of the cue after m. 34 on a return through the Galop. Here the Coda follows m. 114 directly. There is no return to the beginning, skip or second traversal.

Repeat signs are represented by text and bar styles. The ending labels “1st” and “2d” use ordinary visual brackets. The starred directions are text. The XML has no executable repeats, volta filters or jump instructions. The MIDI has the same sequence and includes the cues as markers. Only one MIDI is supplied because there is no expansion.

### Meter, keys and registers

The meter is 2/4 throughout. M. 56 has a quarter, an eighth and an eighth rest in **each** hand. M. 57 has a dotted quarter plus an eighth over four eighths. Both measures are complete. There is no pickup, padding or duration repair. Whole-rest symbols in the bass in mm. 36 and 112 and in both hands in m. 114 mean a full 2/4 measure.

The Galop has one sharp, G major. Natural signs at the end of page 3 and the beginning of page 4 cancel F♯. The Trio uses C major with local accidentals. The XML encodes the cancellation once at m. 57.

**Editorial Coda key.** The last system has no new printed signature. I restored G major at m. 115 because the starred departure follows m. 34 in G, the opening sonority echoes m. 35, and the Coda closes on G. This supplies F♯ at the end of mm. 116 and 118 in both hands. A literal reading of the blank signature would give F natural there. The script isolates this decision in `fifths()`.

The 8va lines in mm. 18 and 56 apply to the treble for eight sixteenths and two chords respectively. XML pitches are sounding pitches with octave-shift directions for display. The Coda instruction appears as “in 8ves.” I wrote a second treble pitch an octave **above** each printed single note through m. 119, approaching the high G chord in m. 120. There is no additional shift to apply. The left hand already has written intervals. Its m. 115 downbeat is G3–B3 and its m. 117 downbeat is G3–G4.

## Editorial review

**Overall confidence is moderately high.** I have high confidence in the measure count, staff alignment, rhythms and principal melodic lines. Confidence is moderate for the following readings. The CSV lists details for comparison with the scan.

| Measures | Points to check |
|---|---|
| 17–20, 23–24 | Closely spaced bass seconds, high ledger lines, the end of the 8va line and natural signs in 20 |
| 25–28, 33–36 | Tiny grace heads, wide leaps, bass voicings and the placement of the star at 34/35 |
| 51–56 | High octaves, the doubled D♯ in 53 and the compressed bass chord in 54 |
| 58, 66–67, 74, 81–83, 98, 106 | Local G♯ signs differ between Trio statements. I retained the sharp in both 81 and 82 and left G natural in 106. The third bass attack in 67 and 83 contains F3 and G♯3 together. |
| 88–95, 112 | Grace pitches and their accidentals, the slur across the page turn and rests within beams. In 112 the first D♯ applies to all three graces. |
| 107–108 | Heavy ink and displaced ledger heads in the bass, especially the final G♯ in 107 |
| 115–119 | Extent and direction of octave doubling, implied signature and bass register as discussed above |

Arcs joining matching pitches across bar lines are ties in 60–61, 62–63, 71–72, 76–77, 78–79, 87–88, 100–101 and 102–103. Arcs between different pitches are slurs. In 69 and 85 the two augmentation dots and closing sixteenth are deliberate. Measures 70 and 86 have one dot and a closing eighth. I retained courtesy naturals in 20, 92 and 95. Within a bar, accidentals carry through repetitions in the same register. Small slashed notes are unmeasured graces.

Dynamics, accents, staccato dots, slurs, wedges, expression text and final fermatas are included. Beaming, slur placement, text positions and repeat typography are normalized for legibility. Some small marks are faint and their exact placement is less certain than the rhythms. The score does not reproduce plate spacing or decorative lettering.

## Playback and verification

“Allegro vivace” has no printed metronome number. The chosen quarter-note tempo is 144. The Coda acceleration uses 148, 154, 160 and 166 at mm. 117–120, then 96 for the fermata in m. 121. The slower last bar keeps the written two beats. Dynamics set attack velocity, with the bass reduced by 8 and accents raised by 12. Staccato halves the sounding time. Each grace takes 60 of the following note's ticks at 480 ticks per quarter and sounds 9 velocity units softer. Ties sustain one attack. Slurs and hairpins remain visual. No pedal, randomized timing or continuous dynamic ramps are added.

The rebuild saves the XML and parses it in score order, checking notation values, dots, chord membership, staff and voice, cursor movements, tie continuity, paired slurs and piano range. A chord advances time once, a grace advances it zero times, and the backup returns to the start of the bass staff. The validation table uses sixteenths. Each staff must total eight in every measure. The script raises an error on a failed check. Finally it reads the MIDI bytes back and compares each attack, release, staff, pitch and velocity with the XML-derived events.

**All 242 staff totals passed.** The 121 measures contain 242 quarter notes per hand and 116,160 ticks per track. There are 573 treble and 952 bass attacks. As a separate check, I imported the XML with music21 and the MIDI with Mido. The imports agreed on all 1,525 pitches and attack times after accounting for ties and the documented grace timing. Those packages are unnecessary for the rebuild. These checks cannot certify the pitches against the engraving.

### Editing the transcription

Change the staff strings in `run.py` before rebuilding. A token such as `4d5f5a5` means a quarter-note chord, with F governed by the current signature. The prefix counts sixteenths and defaults to two. A slash marks a grace, `r` a rest and `|` a beam break. Use `#`, `b` or `n` on individual pitches and repeat chromatic spellings on later tokens. The writer suppresses redundant printed accidentals. The source header describes the other marks. A `same()` call copies a visually checked earlier reading, so review later uses when changing a shared figure.


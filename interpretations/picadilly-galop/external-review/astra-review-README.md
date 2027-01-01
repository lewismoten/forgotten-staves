# Picadilly Galop

John J. Braham · Boston, White & Goullaud, 1872 · plate 139 · piano solo

The cover credits John J. Braham. Page 002 names John Braham as arranger.
Both credits are in the MusicXML. This is a new manual reading of the supplied
public-domain edition. The two files to play or open are
`picadilly-galop-combined.musicxml` and `transcription.mid`.

## Reading order

The MusicXML has **108 written measures** in one piano part with two staves.
The MIDI plays **1–36, 21–35, 37–108**. That is 123 measures, 243 quarter
beats and about 1 minute 50.45 seconds. Measure numbers throughout refer to
the unexpanded XML, counting the short bars. The score stays in 2/4.

| Scan | System ranges, top to bottom | Landmarks |
| --- | --- | --- |
| 002 | 1–4, 5–9, 10–15, 16–20 | Introduction in A major, Galop upbeat at the end of 4 |
| 003 | 21–26, 27–31, 32–37, 38–42, 43–47, 48–53 | Four sharps in the repeated strain, then the written A-major reprise |
| 004 | 54–59, 60–65, 66–71, 72–76, 77–81 | D-major Trio, D.C. at 74, written continuation from 75 |
| 005 | 82–86, 87–92, 93–97, 98–102, 103–108 | Ending figures at 90–91, printed CODA at 92, Fine at 108 |

**The D.C. at m. 74 is not taken.** The next music heard is m. 75 on the
same system. The continuation through m. 91 and the passage actually headed
CODA in mm. 92–108 each sound once. A return to the beginning or a jump
between signs would require a separate interpretation of the form.

## Rebuild and verify

From this directory with Python 3.14 (the version used for verification) run

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python run.py
```

The complete note source is the numbered DATA block in `run.py`. Pitches
there are **written** pitches. The key signature supplies unmarked alterations.
A local accidental is spelled out at each affected occurrence in the data
and printed once per bar and octave as needed. The rhythm codes are defined
above the block. Chords are read bottom to top. The script writes the XML,
reads it back with music21, checks both hands, expands a copy for playback,
writes MIDI with mido and verifies the saved attacks and releases. It also
rewrites this file and `changes.csv`. Editing the score requires editing
the source data in the script.

The build uses the entered data alone. I read all 20 systems
from scans 002–005, including the two pages with blanket Audiveris duration
failures. No notes were imported from OMR. The page 002 and 004 exports served
only as a cross-check. The CSV gives selected discrepancies with those exports
as read by music21, in concert pitch where applicable, plus the exclusion
records for 003 and 005. Spaces separate events,
plus signs join chord tones, and R denotes a rest.

Inside this repository the build also invokes both original checkers and
saves `duration-check.json` and `timing-check.csv`. To reproduce separately
from this directory run

```sh
python ../../../ocr/check_measure_durations.py picadilly-galop-combined.musicxml --json-out duration-check.json
python ../../../ocr/timing_check.py picadilly-galop-combined.musicxml > timing-check.csv
```

The first command returns exit code 1 for the three documented short bars. The build
requires exactly that set. Outside the repository only the external checker
step is skipped.

## Validation results

| Test | Result |
| --- | --- |
| Project duration check | **3 distinct measures flagged out of 108** on both staves, mm. 53, 54 and 91. Each contains 1 quarter instead of 2. |
| Project timing check | 105 full, 3 implicit short (53, 54, 91), 0 other short, 0 over, 0 unknown meter. Both voice endpoints agree in every bar. |
| music21 readback | Both staves have 2/4 at 1 and 54. Major keys have 3, 4, 3 and 2 sharps at 1, 21, 38 and 54. Each staff spans 213 written quarter beats. |
| Pitches and durations | RH 566 noteheads, MIDI 57–98. LH 865 noteheads, MIDI 33–71. All spelled pitches, onset offsets and durations round-trip. No duplicate pitches within a chord, no hand span above 14 semitones, no pitches outside the 88-key keyboard. |
| MIDI readback | Both hands follow the same 123-measure sequence. 1,684 note attacks, no stuck or overlapping same-channel notes. All three tracks end at tick 116,640. |

The delivered file also passed the repository’s MusicXML 4.0 schema via
libxml2. The project tie audit reported all 12 tie endpoints paired. These
extra checks were run separately.

The duration checks cannot identify a wrong pitch or two offsetting rhythm
errors. The following readings are the main places to compare against the scans.

## Editorial record

### Boundaries, keys and navigation

- **4, 37, 58.** Keep the printed internal double bars. The first three
  eighths of 4 and the last eighth (the Galop E5 pickup with LH rest) fill
  one bar. The same split applies to the three eighths' worth of second
  ending and the new E5 pickup in 37. The quarter rest and the two melody
  eighths around the segno in 58 also form one bar. This keeps the beat
  continuous. The two system-start upbeats sit with their preceding measures
  in the XML. Some readers reposition mid-measure barlines.
- **20–21, 37–38.** The courtesy signature at the foot of 002 and the
  next three systems have four sharps, including D♯. The return to three
  sharps is printed at the E pickup after the second ending. The XML makes
  it effective at 38. E is identical in both keys. The A-major reprise is
  printed in full and is entered separately.
- **21–37.** The only executable pair of repeat signs starts at 21 and
  turns back at 36. Ending 1 is 36, ending 2 is 37. Their brackets remain
  in the score. Playback uses music21 `expandRepeats()` on a deep copy.
  An assertion checks every original measure number in both expanded staves.
- **53–54.** The Galop ends with a single quarter chord, and the Trio
  opens with two eighths after the page turn and new two-sharp signature.
  These complementary halves together make one 2/4 bar. Both are marked
  implicit, with no added silence.
- **58, 74, 89–92, 108.** The segni, D.C., coda signs, numbered endings
  and Fine are retained as reading cues. At 90 the RH numeral over a rest
  means one bar of rest against a moving bass. The printed backward dots
  are visual text at a heavy barline here. Ending 2 at 91 is a single
  quarter chord bounded by heavy lines. Its beat complements the second
  beat at the earlier segno in 58 if that return were taken. In the
  requested linear reading it stands alone as an implicit short measure.
  The chord is struck again at 92 as printed. No rest is inserted between
  the chords. The playback copy drops navigation expressions and the
  90–91 brackets before expansion. The fermatas at 74 and 108 are visual.

### Notes, rhythms and marks

- **1–3.** The small 3s group the last beat of 1 and first beat of 2
  into eighth-note triplets on both staves. The paired accidentals change
  both octave notes. At 3 the two shared LH pitches G♯3 and B3 are tied.
  The lowest curve connects E3 to F♮3, so it is a slur. The second chord
  carries the accent. Open flecks within otherwise filled heads throughout
  the scans are treated as ink loss when flags, beams and context agree.
- **7, 11–12, 15, 43–48.** Preserve the differences between the two
  appearances of the tune. The descending scale in 12 and 45 cancels A♯
  to A♮. The two accents in the bass of 12 are not repeated in 45.
  In 43–44 the bass alternates instead of repeating three chords as in
  10–11. The right hand in 44 and 47 has dotted pairs where 11 and 14
  have even eighths. The clipped second beams at 7 and 15 also read as
  dotted pairs.
- **16–20, 49–53, 54–55, 85–89.** The 8va lines affect only the
  treble, from the last eighth of 16 and 49, the start of 54 through
  the first chord of 55, and all five bars from 85. MusicXML stores
  sounding octaves with octave-shift directions. The continuation 8
  on 005 is part of the same line. The second treble chord of 20 is
  C♯5–A5 before the shift. At 52 the bass returns to E3 on beat two,
  unlike 19.
- **21–24, 29–32.** Small beamed pairs are trill terminations, F𝄪–G♯
  or E♯–F♯. The opening dot in 22 is faint or absent. Its following
  sixteenth, final quarter and clear parallel in 30 support a dotted
  eighth. Beat two in 23 is two even eighths, unlike the dotted figure
  in 31.
- **25–35.** Keep the chromatic motion against repeated notes. In 28
  the bass chord G♮–B♭–E changes to G♯–B♮–E. In 33 the lower voice
  ends on F𝄪5. In 35 the first sharp is on the upper B of the crowded
  A5–B♯5 pair. The final D♯ is explicit even though already in the key.
- **55, 63, 98.** Three conspicuous readings are left literal. At the
  end of 55 the lower head appears to stay on A4 under B5, despite
  the LH B octave. B4 would make parallel octaves. At the end of 63
  only the upper B has a sharp, giving B4 with B♯5 before C♯ octaves.
  Applying the sharp to both would regularize the passage. In 98 the
  low A♯2 is marked, the A3 in the answering chords is not. Matching
  the A♯3 of 97 is another plausible reading. No extra accidentals have
  been supplied in these three places.
- **58–70.** Small upper neighbours in 58, 60, 62, 64 and 66 are
  unslashed grace eighths. The G in 68 is slashed and slurred. Equal
  pitches across 59–60, 61–62, 67–68 and 69–70 are tied. The arcs
  over changing notes in 12, 45 and 93–104 are slurs.
- **73–89.** The lone sustained D5 in 73 is a half note. In 74 the
  lower treble head lies on the F♯ line. At 75–78 and 83–86 the
  short secondary beams indicate dotted eighth plus sixteenth. The
  third bass attack of 85 includes F♯3 under D4–F♯4. The rest at 82
  occupies the full treble bar only.
- **93–108.** Retain the extra F♯3 on the second LH attack of 95,
  the B♯5 leading to C♯6 across 97–98, and the alternating dyads and
  single notes in 107. The closing D octaves and treble chord in 108
  last one quarter, followed by the printed rest. Beams and page
  spacing are normalized for modern engraving. Stem directions, repeated
  courtesy signs and exact horizontal placement may vary by reader.

## Playback decisions

The print has no metronome value. The MIDI uses a constant editorial
quarter = 132, 480 ticks per quarter, acoustic grand piano on two channels,
and a conductor track. There is no added pedal, swing, tempo rubato or
fermata extension. Printed dynamics at 1, the pickup in 4, 21, 54, 59
and 93 set the right-hand velocities to 86 (f), 60 (p) or 100 (ff).
The left hand is ten units softer with eight added for a marked accent.
Grace notes are eight units lighter. Each trilled quarter uses five
alternating main and upper notes of 80 ticks, then the two printed graces
of 40 ticks each. Other graces take 60 ticks from the preceding note.
Ties join only their matching pitches. No extra beats accrue.

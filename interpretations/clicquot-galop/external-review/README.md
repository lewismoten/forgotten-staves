# Clicquot Galop · four hands

H. Herman, arranged by H. Maylath. New York, S. T. Gordon & Son, 1874, plate 5903.

This is a manual reading of the two players' pages. I inspected scans 001–008 and enlarged individual systems and chords of 002–007. I excluded the cover/index (001) and the Richardson advertisement (008). I did not use the Audiveris exports. The combined score has four simultaneous piano parts, paired with braces in the order Secondo RH, Secondo LH, Primo RH, Primo LH.

**Both files take one pass in printed order.** Measure 0 is the initial eighth-note pickup. Measures 1–106 are full bars of 2/4. Each numbered ending appears once, including alternatives that a player would ordinarily take on separate passes. The Coda begins at m. 96. There are no automatic repeats or jumps.

## Rebuild and audit

Run `python3 run.py` from this directory, or `python3 external-review/run.py` from its parent. Python 3.9 or later suffices. There are no packages to install. The program reads `notes.txt`, writes `clicquot-galop-combined.musicxml`, then reads that XML to produce `transcription.mid`. The input scans are unnecessary for a rebuild.

Each data row gives the measure number and the four staves in score order. Pitches use scientific notation at the printed staff position, before 8va. C4 is middle C. Each alteration is explicit, even in a key signature. Adjacent pitches within one token form a chord. A space advances time. An equals sign followed by a number copies that staff's material from the indicated bar. The written-out return at mm. 38–52 is an example. Dynamics, clefs, signature changes and octave spans are separate tables in `run.py`.

| Symbol | Reading |
|---|---|
| no prefix, e | eighth |
| h, q, s | half, quarter, sixteenth |
| d, j | dotted eighth, double-dotted quarter |
| t | one of three sixteenths in the time of two |
| r | rest, with the same duration prefixes |
| / | another voice starting at the same barline |
| !, ^, ~ | staccato, fermata, tie to next event |
| ( and ) | slur start and stop |

The build checks each voice at 12 divisions per quarter, then checks the serialized measure durations, chord positions, piano range and ties. All four tracks finish at tick 102,000 at 480 ticks per quarter. The pickup lasts 240 ticks and each full measure lasts 960. The four attack counts are 638, 357, 681 and 526 respectively. I also decoded the MIDI independently and compared every note-on pitch and start tick with the XML, excluding tie continuations. A second build produced identical files. These checks test synchronization and file conversion. They cannot establish that each engraved pitch was read correctly.

## Finding a measure on the scans

The numbers below are editorial and inclusive. Each cell is one printed system, in top-to-bottom order. Both musicians reach the same page turns, but **two openings have different internal line breaks**. The combined XML follows Secondo's breaks.

| Scan | Player | System 1 | System 2 | System 3 | System 4 | System 5 |
|---|---|---|---|---|---|---|
| 002 | Secondo | 0–6 | 7–14 | 15–22 | 23–30 | 31–37 |
| 003 | Primo | 0–6 | 7–13 | 14–21 | 22–30 | 31–37 |
| 004 | Secondo | 38–45 | 46–53 | 54–60 | 61–67 | 68–73 |
| 005 | Primo | 38–45 | 46–53 | 54–60 | 61–67 | 68–73 |
| 006 | Secondo | 74–80 | 81–88 | 89–95 | 96–99 | 100–106 |
| 007 | Primo | 74–80 | 81–89 | 90–95 | 96–99 | 100–106 |

The printed counts including the pickup are 7/8/8/8/7 against 7/7/8/9/7, then 8/8/7/7/6 on both pages, then 7/8/7/4/7 against 7/9/6/4/7. On the middle opening I counted the two sides of the double rule in m. 53 as one bar. On the last opening the repeated F-sharp–G figure in Primo m. 89 belongs with the first offbeat chords on Secondo's third line. No empty synchronization bars were inserted.

## Repeats and the return

| Forward repeat | Common music | First ending and backward repeat | Second ending |
|---|---|---|---|
| 21 | 21–35 | 36 | 37 |
| 58 | 58–68 | 69–73 | 74–78 |
| 79 | 79–93 | 94 | 95 |

I represented repeat points and brackets with non-playing text directions and double rules. For example, m. 73 leads directly to m. 74 in these files. In performance its last four sixteenths would lead back into m. 58. The visibly recopied material at mm. 38–53 is retained.

**My reading of “Da Capo e poi al Coda” at m. 95 is a return to the downbeat of m. 5**, after the Introduzione. The E–F–E triplet and left-hand E at the end of m. 95 supply the same lead-in as the end of m. 4. A literal return to m. 0 would put another pickup immediately after this one. The double rule after the fermata bar and the identical lead-in at m. 37 support m. 5. There is no explicit destination sign there.

For a performed return I would take mm. 5–35, the second ending at 37, then mm. 38–52 and go directly to m. 96. The Coda's first C-major attack takes the place of the cadence at the start of m. 53, avoiding the ensuing one-flat pickup. **The departure point is uncertain.** I find no explicit “To Coda” sign identifying the outgoing bar. The earlier matching cadence at m. 20 is another possible cut. The “2.” at m. 95 identifies the last local ending, not a separately engraved instruction specifying the cut on the return. Neither inferred jump is programmed.

## Meter, pitch and playback

* The opening and Coda show 2/4 and the intermediate music continues in that meter. The neutral signature at the beginning allows the opening E dominant sonority with G-sharp. I used C major as the signature label, G major at m. 21, C major at m. 38, F major from beat two of m. 53, and C major again at m. 96. These labels describe the signatures, not every local harmony.
* Secondo LH stays in bass clef. Secondo RH uses treble from the second eighth of m. 31 through the first three eighths of m. 35, from the second eighth of m. 72 through m. 73, and for mm. 91–95. The Coda resets it to bass, changes to treble after the first attack of m. 96, and returns to bass after the first attack of m. 98. The return clef printed at the end of m. 73 takes effect at m. 74 here.
* Both Primo staves are treble. Only Primo RH is raised an octave. The first span begins with the last triplet of m. 4 and continues through m. 95, following the renewed dashed indications across lines and pages. In the Coda the first span covers m. 96 and the first eighth of m. 97. The second covers mm. 100–101 and the first eighth of m. 102. I read the two short downward hooks as stops. The last three C's in mm. 105–106 consequently sound at C2, C3, C4 and C5 across the four hands.
* XML pitch elements and MIDI use sounding octaves. XML octave-shift directions lower the displayed staff positions under 8va. For example, the last RH triplet of m. 4 is written E5–F5–E5 and sounds E6–F6–E6. Do not apply an extra octave to the MIDI.
* The MIDI is a type-1 audition with a conductor track and four separate piano channels. I chose quarter = 176 for Presto. There is no printed metronome value. Dynamics set velocity for both hands of a player, with slightly lighter LH attacks. Staccato shortens the sounding duration by half. The MIDI keeps a steady pulse through fermatas, uses no pedal and does not simulate the hairpins. The XML retains fermatas, principal dynamic markings, wedges, slurs and articulation. Beam groupings, stem directions and the placement of those marks are normalized for the combined score.

## Readings to spot-check

Pitches in this table refer to the written staves, before any octave shift.

| Measures | Decision and evidence |
|---|---|
| 0–4 | I read the dense initial RH group as the C6–D6–C6 triplet against a single C5 and two Secondo rests. The first two triplet continuations start on B5 and A5. In m. 1 I read Secondo's upper chord as E3–G♯3–D4, with one ledger line below the top head. In m. 3 I carried each G-sharp through the repeated E chords. I read the small initial dynamic as sf. |
| 5–8, 38–41 | The half-note D5 and C5 heads in both Primo hands have their own down-stems. They continue under an eighth rest and three detached chords. I used parallel voices in mm. 5, 7, 38 and 40 and merged the coincident quarter attacks in the following bars. The curved lines to the next downbeat are slurs, so the pitch is struck again. |
| 9–18, 42–51 | I used the two impressions to distinguish small staccato dots from ink gaps. The top G5 heads in Primo RH at the end of m. 15 and beginning of m. 16 look open despite the shared stems and beam. I followed the filled heads in mm. 48–49, using an eighth and a quarter. In mm. 18 and 51 the last Secondo offbeat changes its inner B3 to D4 under F4. |
| 19–20, 52–53 | The closely stacked Primo RH tonic has four pitches C5–E5–G5–C6. The left hand has only the lower three. I counted the isolated upper ledger head as part of the chord. |
| 23, 31–35 | The descending Primo run ends on D5 in m. 23 and E5 in m. 31. My reading of Secondo RH after the clef change is B3–E4–G4 in mm. 31–32, A3–E4–G4 in m. 33 and B3–D4–G4 in m. 34. The small displacement of the bottom heads and ledger lines is easy to miss. In m. 35 I read C4–D4–F♯4, then F♯3–C4–D4 after the bass clef. |
| 36–38 | The first ending has dotted eighth plus sixteenth on beat two in Primo. The second has two short repeated G's in the RH and an E–F♮–E triplet leading into the written return. I treated the natural at the page turn as cancellation of the one-sharp signature. |
| 53–57 | The quarter before the double rule and four sixteenths after it add to 2/4. The flat at the rule is the new B-flat signature. The run starts C–B♮–C–D in four registers. I supplied the faint F-sharp and its cancellation in Secondo LH in m. 56 from the three parallel lines. The Primo lead-in starts on beat two of m. 57 while Secondo rests. |
| 58–73 | The short chromatic figures distinguish B-flat from B-natural in mm. 58–59, 65–67 and 73, C from C-sharp in mm. 61–63, and D from D-sharp in mm. 69–71. I took the pale upper F5 of the last beamed chord in m. 60 as an eighth, as in m. 68. The adjacent heads in m. 72 are D and E, with G-sharp in the accompaniment and a B-natural in each Primo hand at different attacks. The m. 73 slur is closed at the barline for this linear edition. |
| 74–78 | I kept the changed E–F–F♯–G lead-in in the second ending. In m. 77 the high line reads E6–E6–D6–B♮5 over a close F5/G5 pair on the last three attacks. I read the first repeated pair after the downbeat of m. 78 as sixteenths, then two eighths. |
| 79–95 | The bare B's after naturals in mm. 79 and 87 revert to B-flat at the following barlines. In mm. 90–92 the small dots next to the stems lengthen the first note of each dotted pair. In m. 92 I read the Secondo bass as B-flat moving to B-natural against A-flat in the upper chord. In m. 95 I kept the extra low F octave on beat two of Secondo LH. The final two slurs lead off the system toward the presumed return. I closed the RH curve over the triplet and omitted the dangling LH continuation. |
| 96–99 | I read the narrow intervals as C/D-sharp in Primo m. 96 and A-flat/B-natural in m. 97. The RH drops out of 8va just before that A-flat. The matching chromatic thirds in m. 98 are D-sharp/F-sharp. I used the repeated G/C shape in Secondo RH to check the mid-bar change back to bass. |
| 100–106 | The sustained chords in both Secondo hands and Primo LH tie into only the first eighth of m. 101. Primo RH has F-sharp in m. 100 and the printed F-natural in m. 101. Its octave line ends after the high C at the start of m. 102. I retained the full E3–G3–C4 chord on the less distinct second beat of m. 103. The two dots and small double flags in m. 105 give a double-dotted quarter and a sixteenth. The last half notes carry fermatas. |

The most consequential unresolved reading is the D.C. route. The files leave every printed measure available for checking or for a separate performance expansion.

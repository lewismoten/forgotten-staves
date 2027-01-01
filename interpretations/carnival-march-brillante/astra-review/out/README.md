# Carnival. March Brillante

Emile De Coen · piano solo · White, Smith & Co., Boston · 1884  
Source images are `scans/002.jpg` through `006.jpg`, printed music pages 3–7. The dedication reads “To John H. Martin, Esq.” The page foot carries plate 5488–5.

**Reading status.** This is a complete playing transcription with a provisional reconstruction of mm. 76–111. Scan 004 has lost so much vertical detail that several simultaneous pitches, alterations and beams cannot be isolated. The reconstruction puts music at each visible measure position. Its inner voices in particular need comparison with a sharper copy before use as a critical text. Neither the generator nor the hand entry uses the Audiveris exports.

## Regenerate

From this directory, with Python 3.14 (tested with 3.14.9), run

```sh
python -m pip install -r requirements.txt
python run.py
```

In the supplied workspace the preinstalled interpreter is `~/.venvs/forgotten-staves/bin/python`. Running `~/.venvs/forgotten-staves/bin/python run.py` here needs no installation. Outputs are written next to the script even if invoked from elsewhere.

* [score.py](score.py) contains the manual entry in printed order, including explicit calls to reuse figures checked against other occurrences. Each pair of strings is upper staff followed by lower staff. The first field gives successive durations in sixteenths. A `3` is a dotted eighth, `6` a dotted quarter and `t` a triplet sixteenth. Pitches use scientific octave numbers and the prevailing signature. For instance `g3b3e4` means G3, B♭3 and E♭4 sounding together. Overrides `n`, `-` and `#` are local to that pitch. A period repeats a sonority, `r` is a rest, `_` a hidden rest, `/` separates grace and main notes, `~` ties forward and `|` separates voices.
* [run.py](run.py) builds two music21 PartStaff streams under a piano brace, adds the transition triplet at m. 72 and emits [the combined MusicXML](carnival-march-brillante-combined.musicxml). The XML finishing pass places the double bar and signature at the actual subdivision of m. 72, sets the lower voice number consistently and adds wedges and playback tempi.
* The generator reopens the saved XML with music21. It compares spelled pitches, offsets, durations, ties and grace status against the entry, checks both sets of measure boundaries and the two changes of signature, then uses mido to write [transcription.mid](transcription.mid) from that reading. It reopens the MIDI and checks attacks, note releases and total track lengths. These checks test conversion and timing. They cannot settle which notehead lies under a blot.

## Where to find each bar

Numbers are editorial, starting at 1. Each cell gives the inclusive range followed by the number of bars **starting** on the system. The PDF-style page numerals in the print run one ahead of the scan filenames.

| Scan | Printed page | System 1 | System 2 | System 3 | System 4 | System 5 | System 6 | Total |
|---|---:|---|---|---|---|---|---|---:|
| 002 | 3 | 1–6 (6) | 7–12 (6) | 13–19 (7) | 20–26 (7) | 27–33 (7) | — | 33 |
| 003 | 4 | 34–40 (7) | end of 40, 41–47 (7) | 48–54 (7) | 55–61 (7) | 62–68 (7) | 69–75 (7) | 42 |
| 004 | 5 | 76–80 (5) | 81–86 (6) | 87–92 (6) | 93–98 (6) | 99–104 (6) | 105–111 (7) | 36 |
| 005 | 6 | 112–118 (7) | 119–125 (7) | 126–132 (7) | 133–138 (6) | 139–143 (5) | 144–149 (6) | 38 |
| 006 | 7 | 150–154 (5) | 155–159 (5) | 160–164 (5) | 165–169 (5) | 170–174 (5) | 175–178 (4) | 29 |

**Total of 178 measures in 29 systems.** The two staves have 177 full bars of 2/4 plus the three eighths of the final cadence, or 355½ quarter notes each. The two short segments of m. 40 have been joined. The XML starts the next line at m. 41. There are eight visibly separated groups on 003 system 6 if the signature change inside m. 72 is counted as a division.

## Form and playback

* **1–8, Moderato, E♭ major.** Accented bass octaves answer the repeated treble chords. The heading “Tempo March Brillante.” starts over the two sixteenths G–B♭ at the end of 8, just before the double rule.
* **9–24 and 25–40.** The first march strain leads to a second statement in decorated octaves with little upper-staff grace notes and a chromatic cadence. The lone B♭4 over a bass rest at the start of 003 system 2 supplies the fourth eighth of 40.
* **41–56 and 57–72.** A contrasting dotted strain leads back to the decorated material. At 72 the cadence occupies three eighths, then a double rule, a four-flat signature and an E♭–F–G triplet in octaves lead into 73–74. The meter stays 2/4.
* **75–138, Trio, A♭ major.** The actual heading is over the last measure of 003. I hear the opening material in two related spans, 75–90 and 91–106. The latter develops the octave version. The alternating chord and moving bass figures of 107–122 return at 123–138. The rising triplets in 137 land on the high A♭ octave in 138.
* **139–178, E♭ major.** The print cancels D♭ and writes out the introduction, march and octave response again. The closing cadence ends on the third eighth. I find no repeat dots, numbered endings, D.C., D.S., Fine or separately labelled Coda. Ordinary double rules mark divisions. The MIDI plays the engraved sequence once.

The printed words give no metronome values. Playback uses an editorial 88 quarter notes per minute at first and 116 from the pickup in 8, continuing through the Trio and the written return. The numbers are sound attributes only. The MIDI uses two piano tracks plus a timing track, 960 ticks per quarter. Small notes take up to 1/16 of a quarter note from the onset of the principal. Tied notes sound through, and dynamics, accents and wedges affect velocity. There is no added pedal or ritardando.

## Reading log

RH and LH indicate the upper and lower staves. Pitch names here include the operative flats. The entries below cover doubtful readings, variant repetitions and decisions that affect counting or playback. Bar numbers separated by commas identify corresponding occurrences. An unmentioned bar outside 004 had no separate unresolved issue on my reading.

### Scans 002, 003 and their written returns

| Measures | Evidence and decision |
|---|---|
| 1–3, 139–141 | Dense vertical stacks and dots beside the octave accents. I read the opening RH as G–B♭–E♭–G, then A♭–D–F. The octave bass alterations are B natural in 1 and E natural in 3. The dots next to the long bass notes give dotted quarters. |
| 4–6, 142–144 | The smallest spaces between heads are hard to separate. The end of 4 has C4–E♭4–F4. In 5 the crowded sharp and natural are assigned to F and A over E♭, against C♭ octaves. In 6 I read D4 under F4–B natural, with B♭1–B♭2 on the last bass eighth. The return helps distinguish the ledger strokes. |
| 8, 146 | The heading on 002 straddles the boundary. The pickup belongs to the preceding bar on both staves. No new tempo word is printed on 005. |
| 12, 150 | The offset heads at the opening touch. I read simultaneous A♭4 and B♭4 before the repeated B♭s. The natural in the second beat affects A4. |
| 13–15, 29–31, 61–63, 151–153, 167–169 | Last stems and secondary beams run into the wedges. In 13–14 the top voices end E♭ and D, respectively. The corresponding bars 29–30 end D and C. I retained those two versions in their returns. |
| 16, 32, 56, 64, 154, 170 | At 16 the final bass stack has no continuing eighth beam, so it fills a quarter. The ledger-heavy octave run at 32 has A naturals in both registers. At 56 the first RH interval appears wider, G4–E♭5, and the bass starts with E♭3–B♭3–E♭4. |
| 20, 158 | Contrary stems share the last eighth. G4 sustains beneath C5–B♭4. A hidden dotted-quarter rest aligns that second voice. The close LH chord reads G3–B♭3–C4 after E natural. |
| 21–24, 159–162 | The inner thirds and the last LH ledger chords are crowded. The natural in 22 belongs to A. In 23 I read F–E natural–F–F♯–G–G♯–A natural. In 24 the opposed stems at the first B♭ are rendered as one attack, then octaves. I read the LH dyads as B♭–D, F–A♭, E♭–G, B♭–F. |
| 25–27, 33–35, 57–59, 65–67, 163–165, 171–173 | The short curved strokes and flags sometimes meet the principal note. I used slashed eighth graces, including B♭5 before the first two E♭ octaves of 25 and G5 for most other approaches. The final altered grace in 35, 67 and 173 reads E natural. The D♭s are octave alterations. |
| 33, 65, 171 | The low downbeat of 33 has a broken stem and no clear ledger stroke. Its position and the two parallels support E♭2. |
| 35, 67, 173 | The first bass head of 173 sits high against the F line, unlike the clearer E♭ in 35 and 67. I used F3 there. The last chord is read as B♭3–C4–E natural 4. |
| 36–39, 68–71, 174–177 | The A♭ octave ties into beat two. In the following bars multiple ledger lines pass through accidental signs. I read A natural–E♭–F♯ in the LH of 37 and C♭ octaves at its end. The G♭ of 38 continues into the last C♭–E♭–G♭ chord. The octave ascent in 39 distinguishes B♭, B natural, C and C♯. |
| 40, 72, 178 | These share a cadence. In 40 an isolated eighth follows the line break. In 72 three triplet sixteenths fill that time after the signature change. In 178 a final double bar immediately follows the third eighth. I marked this short ending implicit and supplied no extra rest or pickup. |
| 41–43, 49–51 | The dots sit close to the inner heads. I read two dotted-eighth/sixteenth pairs in each of 41–42 and 49–50, with F♯–A natural in the following answer. |
| 44–48, 52 | Parallel arcs on B♭–G in 44 and 52 are ties. The A natural in 45 and flat in 46 affect the lower RH pitch. The high LH ledger head in 45 is E♭4. I read the F♯ in 47 through the last chord and the last isolated RH head of 48 as E♭5. |
| 53–55 | The flat on the low RH head in 53 and the natural on the high bass head are nearly buried. I chose D♭5 and E natural 4. The top alternation in 54 is B♭–A♭. The last RH chord in 55 is A♭–D–F. |
| 73–75 | The thick beams at the key change can resemble an extra voice. I took the repeated C4–A♭4 figures as eighths. The RH stack under “Trio.” reads E♭5–C6–E♭6 by its three ledger lines. |


### Scan 004, printed page 5

**All 36 bars here are uncertain.** I followed the staff bands, barlines, remaining beam groups, vertical separation of dark note centers and the clearer parallel passages. The left end of the first two systems retains individual staff lines. In much of the rest, a single dark oval may cover more than one staff space. The following are specific hypotheses embodied in the files.

| Measures | What survives and what I supplied |
|---|---|
| 76, 84 | Ascending single-note figure after the low neighbor. The sign before that neighbor is indistinct. I chose E♭–D natural–E♭–F–G–A♭–B♭. At 84 the bass and the last steps merge, so I followed 76. |
| 77, 85 | Three high attacks between lower ones. I read the stack as C5–A♭5–C6. The last dyad is especially indistinct in 85, where I used B♭4–C5. |
| 78, 86, 94 | Two groups of four small vertical smears. I read rising thirds with a B natural before C. I inferred the inner pitches and bass inversions from the change of height. The bass changes at 86. |
| 79, 95 | A long opening interval with arcs, then a descending beamed group. I read G–E♭ tied to the first sixteenth, then D♭, D♭, B♭. The lower stack is largely one blob, voiced as E♭–G–D♭. |
| 80, 96 | Wide repeated interval, then two high marks next to an apparent accidental. D♭–A♭ and a D natural leading to E♭ are conjectural. The low first and third bass heads in 96 differ from 80. |
| 81, 97 | Three tied heads are clearest in 81. I read A♭–C–F followed by E♭–C–A♭. At 97 both the inner part and the last two falling notes are indistinct. |
| 82, 98 | Long opening mark, dot, arc and short end note. I used a dotted quarter tied to an eighth, F4 at 82 and E♭ octaves at 98. The lower notes and the distinction between a tie and a slur are weak. |
| 83, 91, 99 | Returns of the leap in 75. I used the clearer RH stack from 75, octave doubling the low RH notes where there are two visible bands. The very low bass in 91 is a conjectural A♭ octave. |
| 87 | The held interval and three falling notes show through, but the interior of the bass chord is lost. I used B♭–G with D♭–B♭–F and a B♭ minor accompaniment. |
| 88 | Repeated high double stops between lower attacks. The density of both chords and the middle bass event are particularly uncertain. I used G–B♭ and B♭–G above repeated G–B♭–D♭ chords. |
| 89 | The bend of the beam survives more clearly than the pitches. A natural as lower neighbor, the descending notes and the B♭-based accompaniment are inferred. |
| 90 | One low head, then repeated octave shapes. Bass heads descend in pairs with an accidental at the second pair. I used E♭ octaves above F, E natural, D♭, D♭. Both the alteration and last bass pitch need checking. |
| 92, 100 | The two ascending rows look like an octave version of 76. I carried the natural into both registers. The first and last octave and LH chord tones are less clear in 92. |
| 93, 101 | I followed the contour of 77 in a higher register. At 93 the last high head seems absent. At 101 I retained the final octave. The inner A♭s are inferred. |
| 102 | Four nearly level octaves followed by a dense accidental group and two narrower intervals. I inferred B♭, B natural and A♭–F. The bass changes register and several ledger notes are unreadable. |
| 103–104 | Arcs followed by four beamed marks appear twice. I used tied A♭–F and C–E♭ with descending sixteenths. The precise intervals, endpoints and LH voicings are speculative. |
| 105 | Octave pairs repeat with a small dip and rise. I chose D natural below E♭, then G and E♭. The low bass and upper dyads are estimates. |
| 106 | A descending chromatic pattern in both hands and a loud mark. I used the more distinct parallel at 122 for the accidentals and subdivisions. |
| 107–110 | Repeated upper stacks, moving bass octaves and long arcs. I used 115–118 and 123–126 for inner chord tones, dot placement, bass ties and rests. The blurred text at 107 is taken as forte. |
| 111 | The paired heads, dotted beam and alternating bass resemble 119, 127 and 135. I used their G–F figure and B♭ bass. |

### Scan 005 and the ending on 006

| Measures | Evidence and decision |
|---|---|
| 112–114, 128–130 | Some ledger heads nearly touch the wedges. I read the high offbeat bass notes as D♭4 in 112 and C4 in 113–114. I retained the repeated A♭2 in 114 and 130. |
| 115–118, 123–126, 131–134 | Closely packed D♭5 and E♭5 belong to a single chord. The repeated RH rhythm has a dotted eighth, sixteenth and two eighths. In the moving bass the second pair is also dotted. At 116, 118 and their parallels I joined the equal bass octaves across the arcs and kept the eighth rest. |
| 119–122, 127, 135–136 | The low first bass note in 120 touches the bottom line, so I used G2 there and B♭2 in 136. The last offbeat in 121 appears to have B♭3 in the middle. I read the run in 122 as G, G♭, F, F♭, E♭ and D natural in octaves after the opening attack. |
| 137–138 | Two groups of three small notes have their own “3”. I gave each group the time of an eighth. The LH spacing is uneven around the barline. I counted four eighths in 137, then an eighth, quarter and eighth rest. The changing bass pitches have slurs. |
| 139–149, 150–178 | Compared with 1–40. Faint print above 150 and 160 appears to be transferred ink. I found no legible new direction there. The opening details, chromatic chords, grace notes, bass variant and curtailed cadence are discussed at their corresponding numbers above. |

### Engraving policy

The MusicXML keeps the two staves together, with page and system hints. The software displaying it controls final spacing. I regularized beam groups, stem directions, courtesy accidentals and opposing stems on shared notes. Dynamics and principal phrasing are encoded. Wedge endpoints are approximate, especially where a wedge crosses a barline or disappears into the following one. Some were shortened to fit a bar. The scan does not reliably distinguish every tiny arc, dot or accent from damage. The file omits paper marks, publication furniture and illegible text. The source numbers above remain the reference for checking a disputed reading.


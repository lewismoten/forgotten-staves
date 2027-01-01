# “The Evening Star” March

F. Fanciulli, Leader, U.S. Marine Band · Piano solo · Hugo Worch & Co., Washington, D.C., 1893

**D.C. returns to the opening A pickup, m. 1.** I found no printed Fine or segno on pp. 3–4. The performance ends on the resolving F in m. 57 on the return. That stop is editorial. The last three eighths on p. 7 and the first eighth on p. 3 fit together to make one bar of 2/4.

## Files and reproduction

Run `python3 run.py` in this directory, or `python3 out/run.py` from its parent. Use Python 3.10 or newer with assertions enabled. The standard library is sufficient. No installation, scan processing, Audiveris run, network access or external sound library is needed. The script overwrites the three files below beside itself and prints their SHA-256 digests. It never reads an older rendition as source.

| File | Contents |
| --- | --- |
| `evening-star-march-combined.musicxml` | MusicXML 4.0, one piano part, two staves, written order, 148 numbered measures |
| `transcription-written.mid` | Both local repeats taken once each, through the final partial bar, about 3 min 02 s |
| `transcription.mid` | Same traversal plus one D.C. with second endings, about 3 min 56 s |
| `score.py` | Editable pitches, durations, articulation, page and system map, directions and variant readings |
| `run.py` | Score encoder, XML reader, route and performance rules, binary Standard MIDI File writer |
| `requirements.txt` | Dependency statement |

The generator uses integer ticks, explicit ordering, UTF-8 and LF line endings. It writes no date, random identifier, path or machine name. The MusicXML document type identifies the standard format. The build does not resolve the DTD. The MIDI renderer reads the saved MusicXML, including its repeat barlines, endings, ties, cue voice and navigation sounds. Edit the ledger and regenerate to keep the files together.

## Plate map and method

I read the music systems in `../scans/0003.jpg` through `0007.jpg`, enlarging individual systems and comparing the two statements of the Trio. I used the corresponding zipped Audiveris XML to check readings. No OMR measure is imported by the build. The title page confirms the imprint. The advertising pages and page furniture are excluded.

| Scan and printed page | Measure ranges in system order | Landmarks |
| --- | --- | --- |
| 0003 · 3 | 1–5, 6–9, 10–13, 14–17, 18–22 | Forte pickup and four-bar introduction, espressivo, one-bar endings |
| 0004 · 4 | 23–28, 29–34, 35–40, 41–46, 47–52, 53–58 | Brillante, two-bar endings, piano restatement, trill and lead-in |
| 0005 · 5 | 59–64, 65–71, 72–78, 79–84, 85–90 | TRIO., first Variante, bass octave pickup to the interlude |
| 0006 · 6 | 91–96, 97–102, 103–108, 109–115, 116–122 | Chromatic interlude, ff espressivo, pp, second trill, Bugles |
| 0007 · 7 | 123–129, 130–136, 137–142, 143–148 | Continuation of the bugle theme, second Variante, D.C. |

The opening clefs each have one flat and 2/4. The same meter is reprinted at the Trio. I declare it once per staff in m. 1, with a common F-major key. **The signature never changes.** The opening strongly emphasizes D minor, the relative minor, and the brillante passage moves to F. The interlude visits D minor, F minor, B-flat minor and A-flat major territory before C7 resolves to F in mm. 114–115. Those changes of tonal center are expressed through accidentals. I found no new printed key signature, including on p. 6.

I count the one-eighth upbeat as m. 1. Measures 2–147 each contain two quarter beats. Measure 148 lasts three eighths. Both partial measures are implicit in MusicXML, with explicit consecutive numbers. There is no silent padding. For example, the first system contains five numbered units including the pickup. The repeated footer on later plates is unrelated to the bar numbers.

The OMR dropped much of m. 2 and the dotted lines at mm. 6 and 10, and split the last page among several parts. The warnings on pp. 4, 6 and 7 were borne out by shifted rests, omitted notes and inconsistent staff assignments. Even on p. 5, the separately detected upper part lost parts of the triplets and runs. The print provides the durations and the common pulse across staves.

## Repeats and return

The first forward dots are at the beginning of the second system on p. 3, after the introduction. The next forward dots are at the beginning of p. 4. The numbered brackets on p. 4 end in its **third system**, with three further systems before the Trio. Its lower right barline has no repeat dots.

| Common music | First ending with backward dots | Second ending | Next music |
| --- | --- | --- | --- |
| 6–20 | 21 | 22 | 23, brillante |
| 23–36 | 37–38 | 39–40 | 41, p espressivo |

The XML has forward repeats at the left of mm. 6 and 23, backward repeats with two total passes at the right of mm. 21 and 38, and numbered start and stop barlines spanning each bracket. The closed second brackets follow the print. Double bars alone do not trigger a repeat.

**Written MIDI** plays 1–21, 6–20, 22–38, 23–36, 39–148. This includes all the Trio material exactly as written, including the separately engraved return of its theme at m. 117. There is no jump at m. 90.

**Performance MIDI** appends 1–20, 22–36, 39–56 and the first eighth of 57. The D.C. is printed over the end of m. 148, with no qualifying destination. The missing eighth matches the opening pickup on both staves. Neither the forward repeat at m. 6 nor the return of espressivo at m. 41 is marked as a jump target. A Fine would specify where to stop after returning, not where to restart.

For the unmarked conclusion I omit further repeats and take the second endings. The C7 with E trill in m. 56 needs its F resolution. The first attack of m. 57 supplies F5 over F3–A3. A rest and the quiet repeated accompaniment then lead to the dotted C call in m. 58. The parallel transition in mm. 114–117 explicitly labels that call “Bugles”. Ending at the first resolution avoids restarting the Trio lead-in. The source does not prescribe this cutoff or whether to repeat on the return. The XML includes visible D.C. and a da capo playback instruction at the end, plus a playback-only fine offset of 240 ticks in m. 57. No printed Fine has been added. Players differ in their handling of returns, partial measures and alternate endings. The MIDI files give the two precise traversals.

## Variant and notation

The small upper staff on pp. 5 and 7 carries its own rests, stem groups, slurs, accidentals and triplets. Its first three bars in each appearance are empty (mm. 72–74 and 130–132). The active music occupies **mm. 75–90 and 133–148**. I folded it into the treble staff as independent voice 5 with cue-size types, keeping the full-size piano melody in voice 1. There is no third staff or separate orchestral part. The empty lead-in is omitted. “Variante” suggests an optional part, so both MIDI files include it quietly on a separate piano track. Muting that track gives the plain piano reading. Playing every layer simultaneously may require redistribution between hands.

The other voices are the main bass (3), additional treble (2) and sustained bass (4). The original page and system starts are encoded as layout hints. Clefs, pitches, rests, note values, ties, phrase slurs, staccatos, accents, trills, dynamic marks, hairpins and performance words are represented. Beams generally follow quarter beats. The original sometimes beams across both beats. I regularized beam breaks, stem direction, placement of accents, redundant accidentals and the horizontal positions of text and wedges. Parallel curves over and under changing chords generally become one phrase slur. Matching sustained pitches use ties. The two labels above the variant share a direction. The title and author are metadata. Typography, exact spacing, the band title, copyright footer and page ornaments are not facsimile reproductions.

## Readings to check

These are the places where the plate, voice allocation or performance admits another reading. Pitch names use scientific notation with middle C = C4. The five parenthesized flats below are editorial. To try the literal naturals, remove the question marks and change the indicated flats to naturals in `score.py`, including both E3s in m. 112.

| Measures | Reading and reason |
| --- | --- |
| 2–3 | The thick opening chords are tightly printed. I read the last right-hand attack of m. 2 as E4–A4–C♯5 and the second of m. 3 as B♭3–D4–G4. The bass octave descent helps distinguish the ledger notes. |
| 6–12, 41–47 | The repeated dotted figures clarify weak beams and speckled bass heads. The small notes in 8, 12, 43 and 47 are C5 graces into B♭4. I read the arcs into repeated A4 as ties. The A4 of m. 43 lacks the clear accent seen in 8. |
| 15, 49–50 | The high bass chord top in 15 reads D4 on both offbeats, matching 50. I kept the repeated A2 bass in 49 even though the corresponding third eighth in 14 is C3. |
| 20–22 | Two adjacent D4 heads in 20 give a sustained half and the dotted start of the moving octave line. Both are encoded, with one piano attack. The upper member moves onto the bass staff at G♯3, continues through the first ending, then crosses back for the A3 pickup. The upper A3 of 22 fills the first eighth before the treble rest. Splitting the line by hands is editorial. |
| 23–34 | The paired arcs in 23–24 and 31–32 connect different intervals. I slur these and tie the unchanged chords in 25–26, 27–28 and 29–30. In 33–34 only A4 and A5 continue under the two outer arcs. The inner voices change and the bass C♯ octaves move to D. |
| 35–40 | Opposing stems in 35 give E5–A5–A4–D5 against a quarter C♯5 and eighths F♯4–F4. In 36 the first bass offbeat has G natural and the last G sharp. The low B octaves are natural in 37, then flat and natural in 38. The lower C♯4 of the second ending remains sharp across the tie into 40. |
| 51–52 | Separate stems imply quarter-length C2 and C♯2 below eighths C3 and C♯3. The two arcs join different pitches, so both are slurs. The analogous bass in 16–17 has shorter octaves. |
| 56–58, 114–116 | The tiny trill endings read D5–E5. Only the upper E trills over the C5 in 114. The last left-hand attack in 58 is F3–A3, while 116 includes C4. The cutoff in 57 applies only on the D.C. |
| 75–90, 133–148 | Short beams under the little 3s give three sixteenths in one eighth followed by a normal eighth. I read the like-pitched A4 arcs across barlines as ties, including at system breaks. The two copies support the A5 grace before G5–F♯5–G5–A5 in 88 and 146 and the high F6 in 90 and 148. The final offbeat of 138 has an extra F3 below A3–C4 compared with 80. In 90 the bass A1–A2 begins the interlude. In 148 all voices end after three eighths. |
| 92–98 | C♯5 carries to the final chord of 92. The sixteenths in 93 ascend G♯5, A5, B♭5, B5, C6, C♯6 into D6. In 97 they ascend B5, C6, C♯6, D6, E♭6, E6 into F6. I include the closely spaced B♭3–C4 atop the left-hand dominant chord in 97. |
| 98–106 | The broad arc from 98 to 101 spans repeated dotted attacks, unlike the octave tie at 101–102. A small blot centered on the first stem of 103 resembles another blot at the next barline. I read only C5 there. The G♭ octaves, D♭s, A♭s and explicit naturals are local. |
| 107, 113 | The bass E2 on beat two has no separate flat. I supply E♭2 in both bars because E♭3 is printed earlier in the bar and the bass outlines A♭ and its fifth. Strict octave-specific accidental scope gives E natural. |
| 110 | I supply D♭5 in the final D–F third. The D♭4 in the accompaniment, the B♭ minor harmony and the expressly flatted repetition at the start of 111 support it. D natural would be a possible chromatic approach. |
| 111 | I supply A♭4 in the staccato C4–A4 sixth. A♭3 appears in the accompaniment, and the A♭ harmony moves to D♭. The upper staff alone would give A natural. |
| 112 | The upper dotted sixth reads E♭4–C♭5 followed by D4–B♭4. I supply E♭3 in the first offbeat chord and retain it on beat two, taking the E♭4 above and the resolution to A♭ as evidence for E♭7 over B♭. E natural in the bass would give a diminished seventh sonority. This is the least certain harmonic reading. |

## Reading the ledger and checking playback

In `score.py` adjacent pitches make a chord and spaces separate attacks. B defaults to B-flat. Use `n`, `#` and `b` for an explicit natural, sharp and flat. Pitches are spelled at every occurrence. A colon followed by a number gives duration in sixteenths, with two the default. `T` is a triplet sixteenth, `g` a short grace and `j` a trill termination. `r` is a rest and `s` a silent forward. The flags `~`, `(`, `)`, `.`, `>`, `t`, `@` and `?` denote tie forward on common pitches, slur start and end, staccato, accent, trill, cross to bass staff and editorial accidental. Copies refer to already transcribed bars, with local substitutions made explicitly.

The MIDI files are format 1 at 480 ticks per quarter, with a conductor track containing measure markers and three piano tracks on channels 1–3. The editorial tempo is 116 quarters per minute. No metronome value is printed. I use a steady pulse, stepped dynamics, lighter offbeats and cue notes, shortened staccatos and small release gaps, with no pedal or random timing. Short graces take 48 ticks from the following note. Trills alternate E5 and F5 three times, then take D5 and E5 within the same quarter. Tied notes sound once.

The build checks consecutive numbering, durations in every active voice, tie continuity, slur balance, XML cursor movement, both playback routes and overlapping MIDI keys. Independent checks with music21 and Mido during preparation found 148 measures on each staff, one 2/4 per staff, four ending brackets, 177 written traversal markers and 231 performance markers. The files end at ticks 168960 and 219360 respectively, with every note released. Those packages are unnecessary for regeneration.

### Reference SHA-256 digests

Verified by an isolated rebuild with Python 3.11 and comparison with Python 3.14 output.

```text
473c84e91437de8a685cb8eef5f3578a916c33e0edbe050360d65fbb72876133  evening-star-march-combined.musicxml
85814358ca936c3597f8087740568384b1a9a152041fd74204cf33a416ed196e  transcription-written.mid
f1e56ce9dd6c4446469fb87eba917cbbc9e7b5f256ef615374b07d26683cf20a  transcription.mid
```

# Temple Cup March · M. Johnson · 1896

This is a manual reading of the piano score on printed pages 3–5, from
`../scans/0003.jpg`, `0004.jpg` and `0005.jpg` in that order. The cover,
blank leaves and Audiveris exports played no part in the transcription.
The score is self-contained in `run.py`. Rebuilding requires neither the
images nor an OMR installation.

## Rebuild

Run the following from this directory with Python 3.10 or newer. The
standard library supplies all dependencies, so `requirements.txt` has
no packages to install.

```sh
python3 run.py
```

The script writes the following files beside itself, replacing previous
outputs of the same names.

* **`temple-cup-march.musicxml`** is an uncompressed MusicXML 4.0 partwise
  score. One piano part has a braced treble and bass staff, printed
  repeats and endings. Break hints follow the 16 systems on the three
  scans. The notation program controls spacing and pagination.
* **`temple-cup-march.mid`** is a type 1 Standard MIDI File, with a
  conductor track, two piano tracks and a measure marker at every visit.
  Both hands use acoustic grand piano. Playback takes 4 min 24 s.

**Compatibility option.** The print has an unmatched forward repeat at
m. 72. The main MusicXML preserves it. Some readers, including music21
10.5.3, can import the score but reject automatic repeat expansion with
that sign present. Run `python3 run.py --paired-only` to also write
`temple-cup-march-paired.musicxml`. This extra copy omits only that
opening barline. The main files stay identical. The supplied MIDI already
follows the three complete repeat pairs.

## Finding a measure in the scans

These are editorial numbers. Each printed span between barlines gets a
number, including the short spans and each alternative ending. Some
programs renumber partial bars. Use the MusicXML measure numbers, MIDI
markers or the numbered lines of `READING` to match this table.

| Scan | System 1 | System 2 | System 3 | System 4 | System 5 | System 6 |
| --- | --- | --- | --- | --- | --- | --- |
| 0003 | 1–5 | 6–10 | 11–16 | 17–23 | 24–29 | 30–35 |
| 0004 | 36–41 | 42–47 | 48–53 | 54–59 | 60–65 | |
| 0005 | 66–71 | 72–76 | 77–81 | 82–86 | 87–91 | |

Common time (C, 4/4) holds throughout. **E-flat major** applies through
m. 53, including the first three systems of 0004. Both staves show four
flats after the double bar at the end of system 3. The next system
reiterates them. The XML puts the change to **A-flat major** at m. 54,
the first affected measure, and retains it through m. 91. The advance
signature at the end of the previous line is a layout convention. There
is no separate bar for it.

## Form and playback

| Forward sign | Common passage | First ending and backward repeat | Second ending |
| --- | --- | --- | --- |
| 17 | 17–31 | 32–33 | 34–35 |
| 36 | 36–49 | 50–51 | 52–53 |
| 54 | 54–67 | 68–69 | 70–71 |
| 72 | 72–91 | None printed | None printed |

Play 1–16 once. For each complete pair, play the common passage and
first ending, return to the forward sign, then take the second ending.
The third pair crosses from 0004 to 0005. Plain double bars follow
mm. 16, 35, 53 and 71. The last bar has a thin line followed by a heavy
line, with no repeat dots. I found no D.C., D.S., Fine, segno or coda
instruction. The final twenty measures play once. Whether the publisher
intended a further repeat cannot be established from these pages.

Measures 16, 17 and 33 contain 3, 1 and 3 quarter beats respectively.
The opening two eighths of m. 17 and its bass quarter rest fill the last
beat after either m. 16 or m. 33. These are implicit measures in XML.
No padding or meter change is inserted. The length before expanding repeats is
359 quarters. The performance visits 134 measure spans totaling 528
quarters, equivalent to 132 full bars.

## Editorial readings and spot checks

**The main rhythmic emendation is m. 43.** The other entries identify
interpretive choices, faint or crowded details, and useful locations
for checking registers. No independent second edition was consulted.

| Measure(s) | Reading and reason |
| --- | --- |
| 4, 8–9, 13, 17 | Curves linking different pitches are slurs. In m. 8 the three short arcs cover successive eighth-note pairs. The first and third pairs also have dots. I read these as staccato under a slur. The small dots are less clear than the noteheads. |
| 10–11, 15, 20–21, 43–45 | I retained explicit resets, including E-flat in m. 11, B-flat in m. 21 and D-naturals in both staves of m. 44. In m. 20 the B-natural carries into the last treble chord. In m. 15 the A-natural returns to A-flat in each hand within the bar. |
| 14 | An isolated spot far below the first treble note has no clear counterpart or attachment. I omitted it as a probable printing or paper blemish. |
| 16, 32–35, 38–39, 42–43, 50–53, 68–71 | Matching pitches joined by arcs are tied, including both pitches of the dyad within m. 16. A tied arrival is held in MIDI. |
| 28 | The two zigzags without vertical strokes above G5 and A-flat5 are encoded as upper mordents (`inverted-mordent`). Their precise execution is unspecified. The MIDI plays G–A-flat–G and A-flat–B-flat–A-flat, with two 32nds followed by the remaining three sixteenths of the beat. |
| 32, 34, 71–72, 80 | The bass descends in octaves through C, B-flat and G in mm. 32 and 34, and through C, B-flat and A-flat at m. 71. The deep E-flat1/E-flat2 at m. 72 is one octave below the corresponding attack in m. 80. I retained the difference. |
| 36–37, 41 | Ledger-line checks on 0004 give A-flat5/A-flat6, F5/F6, then D5/D6 in the treble. At m. 41 beat 2 I read the high bass chord as A-flat3, B-flat3 and F4, with the top head above the second ledger line. |
| **43** | On 0004, system 2, bar 2, the treble shows a tied-in quarter chord, a quarter rest, a dotted B-flat4 quarter and an apparently unflagged B-flat4. That would give 4½ beats. I kept the visible dot and supplied an eighth flag on the last note to agree with the bass and common time. Two plain quarters would also fit if the dot were stray. |
| 56–57 | Opposing stems indicate two independent treble voices. The lower line has A-flat4 and F5 in halves, then A-flat4 held for a whole bar. No extra piano staff is needed. |
| 72–75, 80–83 | I tied every repeated chord member across each barline. The inner curves are crowded. In mm. 72 and 80 I read the adjacent upper heads as D-flat5 and E-flat5 over G4 and B-flat4. The other figures start with F4/A-flat4/E-flat5 in m. 74 and A-flat4/C5/E-flat5 in m. 82. |
| 76–77 | The overlapping heads high in the bass are read as B-flat3, D-flat4 and E-flat4. These close seconds merit a visual check. |
| 86–87, 90–91 | Both octaves carry the printed naturals on B in m. 86 and D in m. 87. I read the four detached octaves in m. 90 as F, E-flat, D-flat and B-flat. The high final chord on beat 3 of m. 91 is A-flat5/C6/E-flat6/A-flat6. |

## Expression and encoding

The visible dynamics are **ff** at m. 1, **sfz** on the bass attack at
m. 33 beat 3, **ff** at m. 35 beat 2 and m. 36, **fz** at m. 53 beat 3,
**p** at m. 54, **ff** at m. 72 and **fz** at m. 91 beat 3. The score
also includes the visible accents and staccatos. I found no printed
metronome number or separate verbal tempo indication. The XML leaves
tempo unspecified.

For audition I chose a steady quarter = 120, 480 ticks per quarter,
and separate channels 1 and 2. Treble velocities are 100 for ff and 56
for p. Bass is eight units lower. Accents add 12 and fz or sfz adds 18
on the marked attack. Staccato halves the sounding length. Other notes
last their written values, with ties merged. Slurs remain in the score.
No pedal, swing, rubato or additional accompaniment was supplied.

To edit a reading, find the bar in `READING` in `run.py`. Columns are
number, treble, bass and optional lower treble voice. Spaces separate
events. Adjacent pitches form a chord. C4 is middle C. Bare letters
follow the key and any earlier accidental in that bar and octave.
Use `n`, `b` or `#` before the octave for a printed natural, flat or
sharp. A rest is `r`. Durations default to quarters. Use `/1`, `/2`,
`/4` or `/8` and an optional dot. Suffixes `~`, `!`, `*`, `^` start a
tie, add an accent, mark staccato and add an upper mordent respectively.
Parentheses after events start and end slurs. Stem placement, beaming,
page dimensions and spacing are engraving choices. Original page numbers,
running footers and scan defects are excluded. The copyright line is in
the score metadata.

## Verification

The builder checks voice lengths, tie targets, serialized MusicXML
backups, piano range, MIDI overlaps and total performance length. I also
imported the score with music21 10.5.3 and read the MIDI with mido 1.3.3.
The two staves each have 91 measures and six ending brackets. Expanding
the compatibility copy reproduced all 134 MIDI marker positions. After
accounting for tie joins, ornaments and staccato, the expanded notes
matched all 626 treble and 1,158 bass attacks and releases. Both files
rebuilt byte-for-byte in a separate directory. These checks establish
agreement between formats. The scan readings above remain open to review.

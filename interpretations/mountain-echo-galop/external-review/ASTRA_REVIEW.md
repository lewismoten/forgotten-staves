# Mountain Echo Galop

**Harry C. Felker · Piano solo · 1872 · J.E.W.187.4.**

[MusicXML](mountain-echo-galop-combined.musicxml) contains the printed sequence once, on a single grand staff. [MIDI](transcription.mid) plays through **Fine.** with the five local repeats and their alternate endings. It lasts about **2 minutes 59 seconds**. There is no Trio heading, D.C., D.S. or additional return after Fine.

## Sources and numbering

I read both hands from all 15 systems in the scans, in order. The first image is the cover and was skipped. The measure numbers below are editorial. Each barline-delimited segment has a unique number, including independent pickups and both alternatives of a volta. Some readers suppress numbers on implicit segments. Use the MusicXML `number` attribute for the exact references.

| Scan | Printed page | System 1 | System 2 | System 3 | System 4 | System 5 |
| --- | --- | --- | --- | --- | --- | --- |
| [002](../scans/002.jpg) | 3 | 1–4 | 5–12 | 13–21 | 22–30 | 31–39 |
| [003](../scans/003.jpg) | 4 | 40–47 | 48–55 | 56–64 | 65–73 | 74–81 |
| [004](../scans/004.jpg) | 5 | 82–89 | 90–97 | 98–106 | 107–115 | 116–124 |

The number of systems here is a count of visible pairs of staves. Audiveris's system diagnostics for 003 and 004 were unreliable. Neither MXL was used for notes, rhythms, bar boundaries or markings. All three pages are hand-entered in [run.py](run.py). Shared figures are defined once with the differences at each return entered separately.

I used `002.mxl` for a comparison after reading the scan. [changes.csv](changes.csv) gives all 54 staff/measure differences in attacks, rests, pitches or durations between that export and this edition. Values are `offset:pitch+pitch(duration)` in quarter notes, relative to the start of each segment. They include sounding pitches under octave signs. Overlapping OMR voices may have the same offset. Staff 1 is treble, staff 2 bass. The OMR labels its second m. 20 as 20X20, so its 21–38 correspond to 22–39 here. The CSV compares the two readings, and does not supply input to the score. Signs, dynamics and repeats are discussed below.

## Printed order and repeats

The opening is in G major, 2/4. The meter is restated at **GALOP.** and stays in force to the end. The key changes are real. The cancellation naturals and returning sharps at system ends apply to the following music. The XML places each signature at its first effective segment.

| Passage | Signature | First time | Second time |
| --- | --- | --- | --- |
| Introduction | G, one sharp | 1–4 | Once only |
| Galop opening | G | 5–19 then 20 | 5–19 then 21 |
| First passage in C | C, no sharps | 22–37 then 38 | 22–37 then 39 |
| Written-out return of opening | G | 40–55 | Once only |
| Passage beginning with double-dotted G | C | 56–71 then 72 | 56–71 then 73 |
| Untitled octave passage crossing the page turn | C | 74–89 | Once only |
| Written-out Galop opening | G | 90–104 then 105 | 90–104 then 106 |
| Final passage in C | C | 107–122 then 123 | 107–122 then 124, Fine. |

All five **backward** repeat signs are visible at the end of the first brackets, in mm. 20, 38, 72, 105 and 123. The adjacent second brackets are each one segment long. The dots facing forward at the ends of mm. 21 and 106 introduce the next pickup. The additional sign at the beginning of the next system on page 3 restates the same boundary. It is encoded once at m. 22.

**Three starts are editorial.** There are no clear forward dots at mm. 5, 56 or 90. The XML makes those returns explicit so readers can expand the backward signs unambiguously. M. 5 begins the newly headed Galop after the Introduction's heavy barline and fresh meter. M. 56 starts after the double bar and key cancellation, and its sixteenth is exactly what the first ending at m. 72 lacks. M. 90 begins after the octave descent, double bar and restored sharp, with the same music and endings as m. 5. This reading confines each return to its own 16-bar strain. The unbracketed return at mm. 40–55 and the octave passage at mm. 74–89 have no backward repeat of their own.

### Split bars

The last sixteenth of a bar can belong to the next repeated phrase. The print gives a **dotted eighth rest** after the quarter in mm. 21, 55 and 106. In mm. 38, 72 and 123 it gives an eighth chord, an eighth rest and a dotted eighth rest. All six segments last 7/4 of a quarter note. Each joins an F♯4 sixteenth over a sixteenth rest, at m. 22, 56 or 107. On the repeat, the same pickup completes the first ending.

| Initial join | Join on the repeat | Full second ending |
| --- | --- | --- |
| 21 + 22 | 38 + 22 | 39 |
| 55 + 56 | 72 + 56 | 73 |
| 106 + 107 | 123 + 107 | 124 |

Each join is 7 + 1 sixteenths. The full endings at mm. 39, 73 and 124 have a quarter rest at the end. Adding padding would delay the next downbeat. The short segments have `implicit="yes"` and retain their actual lengths on both staves.

## Reading and editorial details

- **Mm. 1–4.** The opening D is a dotted quarter. The staccato starts on the following E. The last two measures alternate eighth notes and eighth rests in both hands. The lower staff has octaves throughout this introduction.
- **Mm. 5–21, 40–55, 90–106.** In the rising pickup figures (first at m. 6) the G eighth is followed by a sixteenth rest and G♯ sixteenth. This also resolves the indistinct accidental at m. 14. In m. 7 the beamed A–E pair is followed by a dotted eighth rest and the G♯ an octave higher. The same pattern recurs in mm. 15, 42, 50, 92 and 100. The nested curves across the bars are short and longer slurs over different pitches. The paired curves on the descending thirds in mm. 11–12, 46–47 and 96–97 are also slurs. The accents are clear only at mm. 11–12.
- **Mm. 13–21 and 31–39.** The F clef continues on the lower staff despite the OMR's high pitches. In particular, the warning at m. 18 resolves to four eighths in each hand, G♯–A–B–C above alternating D3 and F♯3–A3–C4. The short curves at mm. 17–19 and 102–104 join G to G♯ and C to C♯. The corresponding run at mm. 52–54 lacks those curves.
- **Mm. 22–34, 56–68 and 107–119.** In the natural signature the F♯s approaching G are local accidentals. The sharp collides with the small rest in mm. 24 and 32. The clearer versions at mm. 62, 109 and 117 support F♯5. M. 109 uses individual flags where the others beam across the rest. The long G4s in mm. 27, 29, 57, 59, 65, 67, 112 and 114 are double-dotted quarters, leaving one sixteenth for F♯5. The alternating high and low F♯s have separate accidentals. Faint left-hand attacks in mm. 109–110 follow the visible stems, beams and parallel mm. 24–25.
- **Mm. 35–39 and 120–124.** Read four even descending staccato octaves per bar, with no triplets. The RH 8va covers the first C octave in mm. 37 and 122. The dotted eighth and sixteenth on beat two are back at written pitch under *loco.* The first C in m. 37 carries a clear staccato dot. The later copy lacks a clear dot there. Worn ledger lines in the bass at mm. 36–37 are clearer in mm. 121–122. The first sonority of m. 37 is C4–E4 in the bass, then C3–G3 on beat two. I checked the entire passage around the OMR's second timing warning, including its spuriously divided descent, the dotted rhythm and both endings.
- **Mm. 56–73.** The return begins with the long G figure over F3 and E3 basses. The close-position F3–G3–B3 on the offbeats in mm. 61–62 and 69–70 has two adjacent heads. The second half of m. 68 goes up to C6, leading to B–A–G–F in m. 69. M. 71 opens with separate single Cs in the two hands, followed by rests and the dotted cadence.
- **Mm. 74–89.** The curves on both notes of the G octave at mm. 74–75 and the C octave at mm. 84–85 are ties. The 8va starts on the last eighth of mm. 76 and 80 and continues through mm. 77 and 81 respectively. The *loco.* instructions fall at mm. 78 and 82. Octave directions are above the treble staff only. MusicXML pitches encode sounding octaves so playback needs no further shift. The bass alternates G2 and D3 under the G octaves. At m. 85 it begins with a single C3, then joins the octave descent. Both hands reach C at m. 89.
- **Layout.** The edition retains the page and system breaks as MusicXML print instructions, normalizes the title and staff spacing, and leaves stem placement and spacing to the reader. The pitched notes, rests and performance signs are the focus. Plate numbers and copyright typography are omitted from the staves. Pagination and courtesy signatures may vary with reader settings.

## Dynamics and ECHO.

There are **11 printed ECHO. cues** and 19 occurrences in the MIDI after repeats. The word above the staff calls for a softer response. The print does not assign a new numerical level or a separate piano sign to each answer.

| Printed cue | Response |
| --- | --- |
| Last sixteenth of 7, 15, 42, 50, 92, 100 | G♯5–A5–E5 answers G♯4–A4–E4, through beat one of the next measure. |
| Start of 12, 47, 97 | The two descending thirds answer the preceding bar an octave higher. |
| Last sixteenth of 29, 114 | F♯5 into the G5–F♯5–G5 figure in 30 or 115. The low F♯4 that follows resumes the next phrase. |

Printed **ff** occurs at 1 and 74, **mf** at 5, 9, 40, 90 and 94, **p** at 22 and 107, and **f** at 20, beat two of 71, and 105. The *cresc.* marks start at 17, 52, 102 and 120. Dashed extensions appear at 17 and 102. The XML preserves these differences, including the absence of an additional *cresc.* at m. 35.

Playback uses editorial quarter-note tempos of 112 for the Introduction and 132 for the Galop. There is no printed metronome number. The MIDI uses two acoustic piano channels with a lighter bass, a small downbeat emphasis, half-length staccatos and accented attacks. The echo lowers RH velocity by 25 and LH by 16 at attacks in the indicated windows. Crescendos build over three measures. The last one carries through the final cadence. The MIDI has no added pedal, delayed notes, ornaments or extra navigation.

## Rebuild and checks

From this directory, using Python 3.14 as tested, run

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python run.py
```

The score data are embedded in the script. Durations in the entry tables are sixteenths, with an eighth as the default. The build writes the XML, parses it with music21, calls `deepcopy(written).expandRepeats()`, checks the route on **both** staves and serializes those expanded events with mido. It reads the MIDI back and compares every note onset and pitch to the expanded parts. It also checks note-offs and track endpoints. The comparison CSV is regenerated when `../omr/002.mxl` is present. Standalone builds keep the supplied comparison and skip checks whose repository scripts are absent.

The following repository checks run automatically in this checkout. To see the full reports, run from `out/`

```sh
python ../../../ocr/check_measure_durations.py mountain-echo-galop-combined.musicxml
python ../../../ocr/timing_check.py mountain-echo-galop-combined.musicxml
```

| Check | Result |
| --- | --- |
| `check_measure_durations.py` | **9 of 124** unique segments flagged on both staves, exit 1 as expected. Mm. 21, 22, 38, 55, 56, 72, 106, 107, 123. |
| `timing_check.py` | **115 full, 9 implicit short**, 0 other short, 0 over, 0 unknown meter. Both voice endpoints agree in every segment. |
| music21 read-back | One piano, two staves, 2/4, six signature entries, 10 volta brackets, four octave lines. RH C4–D7, LH C2–F4. No chord exceeds an octave. |
| Expansion | 202 segments per hand form **196 complete bars**, 392 quarter notes. Every pickup falls on the last sixteenth and every other segment starts on a downbeat. |
| MIDI read-back | 667 RH and 1,371 LH note attacks, 480 ticks per quarter, 188,160 ticks through the final rest, 178.831 seconds. |

The duration checker tests every segment against a full bar, including implicit segments. The build accepts only the nine specific exceptions above. The edition also passed validation against the MusicXML 4.0 schema in the repository's Argus Galop review kit. I checked the three-page rendering in the project's OpenSheetMusicDisplay bundle with XML breaks enabled and zoom set to 0.82.

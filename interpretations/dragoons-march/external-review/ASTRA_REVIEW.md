# The Dragoons March (Two Step)

Charles S. Hill, arranged by Geo. Lowell Tracy. Piano solo. Wm. A. Pond & Co., 1893, plate 12,795. This reading follows the seven supplied scans of printed pages 3–9, in order. Measure numbers follow the combined XML, including the opening pickup as m. 1.

## Score and playback

| File | Contents | Length |
|---|---|---|
| [Corrected MusicXML](dragoons-march-corrected.musicxml) | One piano part with two staves, printed repeats and endings | 203 written measures |
| [Straight MIDI](dragoons-march-straight.mid) | All written measures once, including both endings in order | 605 quarter notes, about 3 min 58 s |
| [Expanded MIDI](dragoons-march-expanded.mid) | 1–113, 82–107, 114–203 | 229 measures, 683 quarter notes, about 4 min 28 s |

**Opening.** The first system of `0002.jpg` has three flats on both staves (B♭, E♭, A♭) and **6/8**. The opening and close support E♭ major. The score starts with a G4 eighth over an eighth rest. Page 4 restates the meter at *Tempo di Marcia Allegro*. The print retains three flats where the combined upper staff shows two in mm. 28–37. The lower staff stays in bass clef, including mm. 29–32, 115–117 and 170–172, where the combined file switches to treble clef.

**Repeat.** On page 6, the forward dots precede m. 82. Ending 1 starts at m. 108, continues across the system break and closes at the backward dots after m. 113. Ending 2 begins at m. 114, with an open bracket over that bar. The combined file omitted the forward repeat, closed ending 1 after m. 112 and assigned ending 2 twice. The two passes now use different endings.

**Close.** The printed *Fine.* appears at m. 203 above the lower staff. The combined file had a final barline but omitted the word. The corrected score includes both the text and a MusicXML fine instruction. The last bar has a tied quarter chord and an eighth rest above a dotted-quarter bass octave. It lasts 1½ quarter notes. No padding has been added to the first or last bar.

## Review record

I read 38 systems and entered the two staves in [reading.txt](reading.txt), checking recurring material against each appearance. For example, m. 31 keeps the B♭3/D4 chord on the second beat where m. 23 returns to F3. The first attack in m. 163 is a single B♭4 where m. 45 has G4/B♭4. I used enlarged scan details for dense chords, grace notes, endings and the close, and checked filled notehead heights against the staff lines. The combined XML served as the comparison baseline. The score builder uses the entered reading.

- [review.csv](review.csv) walks all 406 staff measures, including matches. Each row gives the printed page, system, position in the system, original flags, original events and corrected events.
- [changes.csv](changes.csv) gives the old and new values and reason by measure and staff. It includes event changes in **157 measures** (213 staff measures). Counting changes to markings, key, clef, barlines and incomplete-bar status brings the total to **180 measures**. The remaining measures have no differences in those comparisons.
- [merge.csv](merge.csv) reports all 136 staff measures for the two split exports. Pitch counts include every chord tone. A matching multiset establishes what survived the merge. The scan comparison in the other two files checks the music itself.

The supplied duration report has 55 upper and 99 lower staff entries across 121 distinct measures. All 154 entries were checked. The treble pickup is correct as given. The other 153 flagged staff measures have event edits. Another 36 measures outside the duration lists have event edits.

### Measure index of event changes

The table covers pitches, onsets, lengths, voices, rests, grace notes and ties. Changes confined to markings or structure are listed separately in `changes.csv`. System and bar positions are one-based. Subtract one from the printed page to get the four-digit scan number.

| Page | Measures | Treble changes | Bass changes |
|---|---|---|---|
| 3 | 1–17 | 9, 11–12, 15–17 | 1–10, 12, 15, 17 |
| 4 | 18–49 | 21–23, 25, 27–31, 33–36, 38, 40, 44, 46, 49 | 18–24, 26–34, 36–40, 44–46, 49 |
| 5 | 50–81 | 53–55, 60, 62–64, 70, 77–79, 81 | 50–54, 56–57, 59, 61–64, 66, 68, 70–72, 75–77, 79–81 |
| 6 | 82–117 | 88–89, 91, 93, 95–97, 99, 101–106, 109, 111, 113–115, 117 | 82, 84–85, 88, 90–91, 93–99, 107, 110, 115–117 |
| 7 | 118–151 | 122–123, 130–132, 134, 139–141, 143, 147–151 | 118, 120, 123, 125–126, 128–129, 131–132, 134–137, 140–141, 144–147, 150 |
| 8 | 152–177 | 153–154, 162, 171, 174–175 | 152–153, 156–159, 162–164, 166–168, 170–172, 174–176 |
| 9 | 178–203 | 179, 184, 192, 194, 199, 201–203 | 179, 182–184, 187, 193, 198–201, 203 |

### The five silent-staff flags

| Measure | Scan finding and treatment |
|---|---|
| 88 treble | The upper E♭5 lasts the whole bar. Two dotted-quarter G4s and two offbeat B♭4 eighths make five noteheads. The dummy treble part contains all five inside two nested voices. The combine script tests direct notes and misses them. Three timed voices preserve the printed overlap. |
| 95 bass | Restore B♭1/B♭2, then B♭3 leading into F3/A♭3/B♭3/D4. Neither export part had bass pitches. |
| 97 bass | Restore the G3/B♭3/E♭4 quarter chord with B♭3 carried from m. 96, followed by eighth, quarter and eighth rests. Neither export part had bass pitches. |
| 198 bass | The lower staff is blank. Both moving octave lines appear on the treble staff. A hidden full-bar rest maintains alignment. The first beat of m. 199 is also blank below. |
| 202 treble | Restore the dotted-half G3/B♭3/E♭4 chord and all three ties into m. 203. |

The dummy parts carry the notes in mm. 50–59 and 82–88. The main staves carry the subsequent systems on those pages, subject to the empty bass measures above. No staff measure had pitches in both candidates. Apart from m. 88, every available pitch multiset survived the merge. The wrong notes and timing elsewhere can already be present in the page exports.

### Reading the files

In the CSVs, `v1@3/2+1/2 Bb3,Eb4,G3` means voice 1 at 1½ quarter notes from the bar start, lasting half a quarter note. Commas join simultaneous notes. Pitches use scientific octaves, `b` for flat and `#` for sharp. A suffix `>` starts a tie, `<` ends one, and `<>` continues one. Zero duration denotes a grace note. Voice numbers are local to each staff measure. `space` is a hidden rest. The old values follow the original MusicXML cursor including backup and forward movements. The marks field lists distinct markings at quarter-note offsets. Key and clef rows give the effective state in each affected bar.

In `reading.txt`, each line gives the measure number, treble, a vertical bar and bass. Slashes separate concurrent voices. A reference such as `@18` uses the same staff from that measure. Uppercase letters start in octave 3 and lowercase in octave 4. Each comma lowers an octave and each apostrophe raises one. Pitches default to the three-flat signature on **each token**. Prefix `=`, `-` or `#` for natural, flat or sharp. Adjacent pitches form a chord. The leading number counts eighths, defaulting to one. `h` is a sixteenth, `0` a grace, `r` a rest, `x` a hidden rest and `~` ties the marked pitches into the next event. Dynamics, layout, repeats and other notation are in `run.py`.

### Editorial choices

The scan establishes the printed pitches and rhythm. Some curved marks admit interpretation, especially the bass figures on page 6. I sustain the common B♭3 or F3 into the following chord where the curves join the notes. The larger phrasing arcs, courtesy accidentals, beam layout and engraving details are not a facsimile. The two-staff piano replaces the combined file's two separate parts. Source coordinates, page margins, part IDs and engraving-only differences are outside the CSV comparison.

The print gives verbal tempo directions. Numeric tempos, velocity levels, grace timing and rolled-chord spacing are editorial. Playback starts at quarter = 120, slows to 102 and 85 in mm. 16–17, and moves to 156 at m. 18. The final acceleration reaches 172 at m. 198. Grace notes take a short interval from the following attack. Each MIDI uses two piano tracks and a conductor track.

## Rebuild and checks

Run these commands from this folder in a Python environment with the pinned dependencies. Tested with Python 3.14.

```sh
python -m pip install -r requirements.txt
python run.py
```

The standalone inputs are `reading.txt`, `source.json`, `run.py` and `requirements.txt`. The JSON holds the normalized original comparison data, source checksum, duration lists and merge evidence. When the original XML and diagnostics are in the parent folder, the builder refreshes that baseline. It also rechecks the split parts if both page exports are available. Neither the baseline nor the page exports supply notes to the corrected score.

The script reimports the written MusicXML, checks every pitch, onset, duration and measure offset on both staves, and verifies the full measure sequence returned by music21's `expandRepeats()`. It renders each stream once with mido and rereads the MIDI tracks to check their end times and note releases. A standalone rebuild reproduced the XML, both MIDIs and all three CSVs byte for byte.

The delivered XML passed a local MusicXML 4.0 XSD check and the repository's strict score preflight. All of mm. 2–202 last exactly three quarter notes on both staves. The two short-bar notices and four early-voice notices refer only to mm. 1 and 203. No duration disagreement or append drift remains. The zero-note scanner still flags m. 198 for the printed blank lower staff.

To repeat the repository checks in this worktree, run the following from this folder. The duration checker exits nonzero for the two deliberately short measures.

```sh
python ../../../ocr/score_check.py dragoons-march-corrected.musicxml --strict
python ../../../ocr/zero_note_scan.py dragoons-march-corrected.musicxml
python ../../../ocr/check_measure_durations.py dragoons-march-corrected.musicxml
```

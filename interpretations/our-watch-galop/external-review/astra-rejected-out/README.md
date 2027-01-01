# “Our Watch” Galop · Roe Stephens · 1871

A piano transcription of the Whittemore, Swan & Stephens print, Detroit, introducing Lingard’s “Par Excellence”. I read both staves of all 19 systems from the four supplied JPEGs, using full pages for the form and enlarged crops for individual attacks, beams and accidentals. The entry in `run.py` is independent of the old note data. I consulted the old export’s measure numbers, widths and system breaks to reconcile numbering. No scan, OMR file, network access or prior score is needed to build.

**The signature changes to four flats at measure 37 and back to zero at measure 73.** I count 104 written measures. The final 16 are played twice, giving 120 measures in the MIDI. All measure numbers below count from the Introduction, starting at 1. “Local” starts over at 1 on each JPEG. C4 is middle C.

## Rebuild and verify

Run in this directory with Python 3.10 or later. There are no third-party dependencies to pin. The requirements file is intentionally comment-only.

```sh
sha256sum -c SHA256SUMS
python3 -I run.py
sha256sum -c SHA256SUMS
```

The script writes `our-watch-galop.musicxml`, `transcription.mid` and `provenance.json` beside itself. It prints SHA-256 values for the outputs and the accompanying kit files, including the manifest. The supplied manifest stays fixed so a rebuild can be compared with the delivery. It lists every file except itself. The JSON records the source JPEG hashes, structural decisions, confidence and score hashes. To verify the images, compare `sha256sum ../scans/00[2-5].jpg` with its source entries.

## Find a passage

| Scan | Written measures per system | Global ranges in system order | Total |
|---|---|---|---:|
| [002](../scans/002.jpg) | 4, 5, 6, 5 | 1–4 · 5–9 · 10–15 · 16–20 | 20 |
| [003](../scans/003.jpg) | 5, 6, 5, 6, 5 | 21–25 · 26–31 · 32–36 · 37–42 · 43–47 | 27 |
| [004](../scans/004.jpg) | 5, 6, 5, 5, 6 | 48–52 · 53–58 · 59–63 · 64–68 · 69–74 | 27 |
| [005](../scans/005.jpg) | 7, 7, 6, 5, 5 | 75–81 · 82–88 · 89–94 · 95–99 · 100–104 | 30 |

Page 001 is the omitted cover. The short Introduction is the first system of 002. The old structure combines three pairs of printed bars. On 002 the faint line at about x=1145 separates the D5–C5 bar from the B4 triplet bar. On 005 the first two systems each have seven bars, with weak divisions near x=950 and x=1140 respectively. Separate lower beams and the change of upper rhythm confirm these divisions. The compressed count explains 101 versus 104.

| Old combined number | New global number |
|---|---|
| 1–9 | unchanged |
| 10 | 10 and 11 |
| 11–73 | add 1 |
| 74 | 75 and 76 |
| 75–79 | add 2 |
| 80 | 82 and 83 |
| 81–101 | add 3 |

The table maps bar positions. An individual old voice can contain material from a different staff or bar. In particular, the exported parts disagree on which numbers are present in the fourth system of 005. Use the printed system and its bar position for a spot-check. Coordinates here are approximate original-image pixels from the upper left.

## Key change on 004

**High confidence.** Enlarge the end of system 3 on 003 and the start of *Legato* on system 4. The signature has B♭, E♭, A♭ **and D♭** on both staves. The last flat sits on treble D5 and bass D3. The A♭ bass alternating with E♭ and the A♭–C–E♭ resolutions support A♭ major. The initial three-flat description would raise many D♭s by a semitone. The advance signature after the double bar on 003 takes effect in local 17, global 37.

On 004, inspect x=740–2900, y=3100–3590. Four systems have already supplied 5 + 6 + 5 + 5 = 21 bars. The last system begins with the four-flat signature still in place. Its six bars read as follows.

| Local | Global | Evidence |
|---:|---:|---|
| 22 | 69 | Dotted pairs. C4–E♭4–G♭4 changes to C4–E♭4–G♮4 over A♭3 then G3. |
| 23 | 70 | The upper chord’s top moves A♭4 to A♮4 over G♭3 then F3. |
| 24 | 71 | C4–E♮4–A♮4, then repeated E4s. Bass E♮3 quarter and quarter rest. |
| 25 | 72 | D♮4–E♮4–G♯4, then repeated E4s. Bass E♮2–E♮3 quarter and quarter rest. |
| **26** | **73** | **Double bar near x=2200, four cancellation naturals on each staff, then beat one.** E4 quarter, A4 dotted eighth, B4 sixteenth over A2 and three E3–A3–C4 chords. |
| 27 | 74 | C5 quarter, B4 and A4 eighths over the same bass. |

Thus the signature returns at the **fifth bar of the last system**, old combined 72. The accidentals in 69–72 affect individual pitches. The zero signature covers both C major and A minor. The A-minor tonic and E7 accompaniment make A minor the clearest local hearing at 73–88. “Par Excellence” begins in C major at 89. I use conventional major labels for the signature map, with no extra signature change at 89.

## Page 005 and the reported overruns

**Opening bass, high confidence.** In x=540–1270, y=670–1160, the faint line after the second G♯4 and its rest separates two groups of four stems. The first group starts on E3. The sharp belongs to G3 in the first vertical stack and carries across the bar. The next group repeats the figure with a fresh sharp. Each group has one continuous eighth beam. There are no independent sustained bass notes.

| Written local | Global | Treble | Bass |
|---:|---:|---|---|
| 1 | 75 | G♯4 eighth, eighth rest, G♯4 eighth, eighth rest | E3, [G♯3 B3 D4], [G♯3 B3 D4], [G♯3 B3 D4] |
| 2 | 76 | Slashed E5 grace, accented E4 quarter, quarter rest | Same four eighths |

Both bars fall into old local 1 / combined 74. Each bracket is one simultaneous chord. Each staff has two quarter beats per bar.

**Duration reports, high confidence for the written rhythms.** The two dropped divisions on this page shift the local numbering by two after the opening of system 2. I entered the attacks and rests from the beams, without rescaling an exported voice.

| Old local / combined | Written local / global | Reading |
|---|---|---|
| 12 / 85 | 14 / 88 | System 2, last bar, x≈2455–2750. Four single-beamed E4 eighths against a full-measure bass rest. The preceding bar has E5 eighth, two E4 sixteenths and two E4 eighths. |
| 22 / 95 | 24 / 98 | System 4, fourth bar, x≈1935–2360. Slashed E5 grace into D5, C♯5, B4, C♯5, four eighths beamed in pairs. Bass A2 then three [G3 A3 C♯4] eighths. The small note adds no metrical duration. |

For a check by **literal printed count**, local 12 / global 86 has E5–E4–E5–E4 eighths against accented [E3 B3 D4] and [E3 A3 C4] quarters. Local 22 / global 96 has G4 quarter and a quarter rest over C3 and three [G3 C4 E4] eighths. At local 25 / global 99 the upper staff has two dotted-eighth–sixteenth pairs against four bass eighths. These five readings all total two quarter beats independently on each staff.

## Other editorial decisions

- **Texture and layout.** One piano part, treble and bass clefs, one rhythmic voice per staff. Simultaneous heads share a duration. The whole-rest glyphs at 4, 20 and 88 fill a 2/4 measure. I retain the repeated meter at *Galop*, system and page starts, double bars, printed directions and the final repeat. Software can reflow the page, space notes and choose stem directions. I did not reproduce the original margins, engraving damage, imprint, or exact text spacing.
- **1–4.** I read the rising lower notes of the opening chords as B3, C4, D4 by their position against the first ledger line. The lower answer is an eighth rest, A♭3–G3 sixteenths, G2 eighth and an eighth rest. The accented G3 in 4 stays on the bass staff with the printed R.H. instruction.
- **5–36.** The first ten Galop bars recur in writing at 21–30. In 11 and 27 the small 3 belongs to the three sixteenths B4–C5–B4 after the initial B4 eighth. They occupy one eighth altogether. I take the curved mark over the second 3 as tuplet grouping. The short block beside the second stem of 16 and 32 is a secondary beam hook. The beat-two B4–D5 in 16 has a weak or missing flag. I supply an eighth, supported by the following eighth rest and the clearly flagged parallel at 32. I retain the B♮3 reminder at 16, F♮4 at 34, and the enharmonic contrast between A♯ in the treble and B♭ in the bass at 15.
- **37–68.** The 16-bar passage is printed twice. Both statements are fully entered. I include the small inner notes at 43–44 and 59–60 and the smaller lower notes of the descending thirds at 49–50 and 65–66 as sounding chord members with reduced type size. Their shared stems distinguish them from grace notes. Their optional status is uncertain. At 50 and 66 I read D♭2, [D♭3 F3 A♭3], then [D♮3 F3 B♮3] with *sfz* on beat two.
- **69–88.** In 69–70 the dotted figures apply to both hands. The thin or partially hollow final G3 in 69 has a stem and secondary beam hook. In 72 I retain the touching D4 and E4 heads on the same stem. I interpret the short vertical wedges in 75, 79 and 83 as staccatissimo. Accents on the octave answers and the bass quarters remain distinct. The repeat begins only at 89.
- **89–104.** I retain the dropped upper chord tone on the last two bass attacks of 90. Ledger lines give [G3 D4 F4] at 94 and [G3 B3 F4] at 103. At 97 I assign the flat to B♭3 beside C4, supported by B♭2 below. In 99 the last sharp has faint uprights. I read C♯4 by comparison with 98 and the resolution to D minor. I join the syllables of the dashed *cres-cen-do* across 97–100 as *cresc.* with an extension. The last high C is C6.
- **Playback.** Format 1 MIDI uses two piano channels plus a conductor track, 480 ticks per quarter and an editorial 132 quarters per minute. The print gives character words only. The repeat plays 89–104 a second time. Each slashed grace in 76, 80, 84, 90 and 98 takes 60 ticks from the following upper note, leaving its release and the bass on the grid. Staccatissimo halves the sounding length. Other notes retain their full value. Accents, *mf*, *f*, *sfz*, hairpins and the written crescendo affect velocity. Wedge endpoints are rounded to nearby attacks or barlines. There is no added pedal, rubato or accompaniment.

## Audit and confidence

The score data come first in `run.py`. Read each `bar(upper, lower)` from left to right. Adjacent pitch names form a chord. A space starts another attack and a slash breaks a beam. An unmarked attack is an eighth. Suffixes `q d s t g w` mean quarter, dotted eighth, sixteenth, triplet sixteenth, slashed grace and full-bar rest respectively. `r` is a rest, `n` forces a natural, `~` marks a small head, `>` an accent and `!` a short wedge. Pitches include their actual alterations even under a signature.

The builder rejects any staff whose entered events do not total 24 divisions at 12 per quarter. It reads the serialized XML back, follows the backup, checks chord anchors and compares pitches, rests, onsets and durations. It decodes the MIDI, checks note releases and track ends, and matches every attack to expanded XML with the grace timing above. It never pads, trims or calls a notation repair routine.

I also checked the delivered XML against the MusicXML 4.0 schema and the project’s `score_check.py --strict` and `check_measure_durations.py`. All passed. An independent music21 and mido read gave 104 bars per staff, 208 written quarter beats and 240 played quarter beats. The 501 upper and 855 lower MIDI attacks matched the expanded score by pitch and onset. These additional checks are outside the build.

| Aspect | Confidence and limits |
|---|---|
| Form, meter, signatures, opening of 005 | High. Visible barlines, repeated signatures, beams and parallel passages agree. |
| Flagged rhythms | High. The old-to-new map is structural. I have less confidence about the origin of each corrupt voice in the old fourth system of 005. |
| Simple pitch readings | High. I read every system and checked written returns against one another. |
| Dense passages and expression | Medium. The flag in 16, the status of small heads, crowded accidentals in 69–72 and 97–99, and exact hairpin endpoints warrant a second reader. |
| Overall | Medium-high. This is one reader’s complete transcription. A successful timing check cannot detect a wrong pitch, an omitted inner note or an equally long substitution. |

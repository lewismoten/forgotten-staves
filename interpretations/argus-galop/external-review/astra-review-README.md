# Argus Galop · Ethelbert Baron

Working piano transcription of the 1874 Geo. von Kameke edition, plate G. von K. 64. Source images are the four supplied scans, printed pages 2–5. [Archive item](https://archive.org/details/loc-american-sheet-mus-2023820085-argus-galop/) · [Comparison MusicXML](https://lewismoten.github.io/forgotten-staves/interpretations/argus-galop/argus-galop-combined.musicxml)

Open Reading-desk.html offline. Use the system menu to compare scan and proof. Zoom and scroll horizontally for ledger lines. The score has one piano part, two staves, and extra voices where needed. The PDF uses Verovio. MusicXML contains the written score, including the repeat and a textual return direction. Playback of that direction varies by reader.

## Timing and navigation

- Argus-Galop-written.mid follows all 111 printed segments once in page order for checking, including both endings. Each hand has its own track. Marker events carry bar numbers.
- Argus-Galop.mid takes 1–37, 30–36, 38–111, 13–36, 38–54. I read “Galop D.C.” as a return to the Galop pickup, skipping the internal repeat on return. The last eighth leads into that pickup. The engraving does not specify an exact metronome setting. Both MIDI readings use 120 quarter notes per minute, with editorial dynamics and short grace notes. Fermata length is left to the performer.
- 106 full bars have two quarter beats per voice. Bars 12 and 13 divide 1½ + ½. Bars 74 and 75 divide 1 + 1. Bar 111 lasts 1½. Filling these to two beats would delay the next entrance.
- The earlier combined file has 39 measures where at least one part extends past beat two, and 37 where the two final note endpoints differ. These sets overlap. The comparison measures endpoints from the start of each bar with chords, backups and forwards taken into account. Equal endpoints do not guarantee correct internal rhythm.
- In measure-audit.csv, the old pitch columns list individual XML notes in document order, including chord members. Durations there are rounded to twelfths of a quarter, with a bare pitch meaning 6 units. Old extent columns use exact fractions of a quarter. New columns group chords with + and give durations explicitly. Pitches use scientific notation, C4 = middle C. The third voice is LH in 7–10, RH in 30 and 34. Numbers follow printed segments, including the short ones.

## Editorial review

1. In 2–5 the key signature applies to both F octaves. The octave line includes the first attack of 5. In 5–6 each dotted eighth and sixteenth pair fills one beat. Check the unusual A sharp in the bass of 6.
2. In 7–10 the long bass D sounds alongside the upper bass line. In 30 and 34 the upper melody moves over a separately stemmed F sharp.
3. In 26–28 and 51–53 the low ledger lines look irregular. I interpreted the wide bass leaps as octave doublings. Check against a clearer impression if available. Check the closely stacked chords in 31–38 too.
4. The missing independent bar is 63, page 4 system 2 bar 3. Old 63 has the melody of new 64. Old 62 is crowded and may contain fragments of the missing material. The correspondence is editorial.
5. The mark between the E notes in 75 is unclear. I read dotted eighth and sixteenth against the quarter rest. Check the chromatic spelling in 87–88, the bass clef changes in 92–95 and the ledger-line chords in 99–102 and 110. The alternating octaves on the last page are sequential sixteenths.
6. This is a playable reading. Some slurs, articulations, text positions and beam groupings are simplified. Timing checks cannot confirm every pitch.

The included source folder contains the compact note entry and Python scripts. Run python play.py from source to write XML and MIDI in an existing out directory. Requires lxml and mido. For render.py also install verovio, cairosvg and pymupdf and place the MusicXML 4.0 schema files musicxml.xsd, xml.xsd and xlink.xsd there with local import paths. For report.py place the linked original in source.xml and scans in upload/002.webp through upload/005.webp. Run render.py before report.py. In notes, / separates voices, a standalone integer borrows that voice from an earlier bar, ^ marks grace notes and ! expands each listed pitch into alternating sixteenths an octave apart.

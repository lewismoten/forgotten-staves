# Climax Galop · Findings and file guide

Start with [the offline comparison](out/Reading-desk.html) after extracting this folder. The [detailed review](README.md) gives the measure map, editorial choices, integration instructions and playback route.

## What the checks found

The original has 119 written measures per part. The reading of the scans has 122 segments, including the short close and pickup. The discrepancy is already visible in the raw Audiveris exports.

| Printed page | System | Export | Scan |
|---|---:|---:|---:|
| 2 | 4 | 6 | 5 |
| 3 | 2 | 6 | 7 |
| 3 | 3 | 5 | 6 |
| 4 | 1 | 7 | 8 |
| 4 | 3 | 6 | 7 |

Across the two original parts, 61 part-measures run long and three run short. At least one hand runs long at 45 distinct measure numbers. The two hands end at different times in 41 measures. Three chords contain duplicate pitches. These counts overlap.

Check the opening flats, held bass notes in 30–31, the split between 54 and 55, the overlapping treble voices at 76, 78, 84 and 86, and the lower tied chord at 121–122. The new score passes the timing checks and MusicXML schema validation. Those checks cannot confirm every pitch or the intended repeat route.

## Files

- **attached/** contains the exact PDF supplied with the packaging request. It differs in file bytes from the earlier generated PDF, so both are preserved.
- **out/** contains the rebuilt score in MusicXML, PDF and SVG, both MIDI readings, the offline viewer and a measure comparison. The written MIDI follows page order. The other MIDI includes the editorial repeats.
- **scans/** contains the original JP2 cover and four score pages. The separate PNG crops support the viewer.
- **raw/** and **original.musicxml** are the source exports and original combined score.
- **before/**, **after/** and **preflight/** contain machine-readable findings.
- **ocr/** contains the new reusable checks and 16 tests. Run the page check before combining and the score check before publishing MIDI. Use a shared timeline for both hands.
- **reference/ocr/** preserves the earlier repository scripts for comparison only. The new build does not invoke them.
- **run.py**, the other root Python files, **notes**, **plan.json**, schemas and requirements rebuild the edition.

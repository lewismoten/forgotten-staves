# Count bars before combining pages

The count stage needs Python, NumPy and Pillow. Copy the entire ocr/ directory. Give it music pages in reading order, with one page per file. Keep the scan names distinct.

```sh
python ocr/count.py scans/002.jpg scans/003.jpg scans/004.jpg --omr current/omr --out counts
```

Omit --omr to work from the scans alone. With --omr, the matching 002.mxl or 002.musicxml supplies a comparison after detection. It cannot change the detected count. Use --strict in a pipeline to return a nonzero exit code for an XML disagreement after reports are saved. The original exports here intentionally fail that gate. Use --plan plan.json to compare the scan against a reviewed count as a separate acceptance test.

1. Inspect counts/systems.csv. Check every system even if totals agree. Count from the left boundary to the final stroke. A double or repeat barline is a single boundary. A courtesy key at the end of a line adds no time. Repeat playback is a separate calculation.
2. Open counts/Count.html. Click near a teal line to remove it. Click the image to insert a missed divider. Orange is a borderline candidate excluded by default. Zoom in for dense systems. Export counts saves reviewed-counts.json locally. Copy pages and segments into your plan, preserving the existing key and pickup decisions. Use the layout for human review. Export does not modify source scans or MusicXML.
3. Compare the output with the print again. The detector normalizes width to 1900 pixels. In layout.json the x values and staff rows use that width. To convert x to original pixels multiply by original width / 1900. The system top and bottom use the central reference column. Slope is vertical change per pixel. Each candidate must cover over 93.5 percent of the staff pair in a narrow slanted corridor. Nearby lines merge within 1.6 staff spaces. Local skew estimates help on warped pages. The test is geometric and does not identify repeat direction.
4. For a production gate, run ocr/page_check.py on the raw folder with --plan and --strict. This compares system breaks in each XML part. count.py compares the first part. If the XML lacks print breaks, inspect that first. Incorrect XML line breaks can mimic missing bars. Never pad the first mismatch with rests or shift the remainder of the score without checking the next system.
5. In plan.json meter is expressed in quarter beats. Supply partial exceptions by one-based written position for pickups or split measures. Counted visual intervals are not necessarily full measures. Use keys for reviewed fifth counts, and parallel for triples of first position, second position and shared length. For raw mismatches set alignment by filename and one-based system to a list of page-local XML positions, with null for a missing or fused slot.
6. Run the following checks with your new plan and files.

```sh
python ocr/page_check.py current/omr --plan plan.json --out preflight
python ocr/review.py current/omr --plan plan.json --out preflight
python ocr/score_check.py current/devils-blast-galop-combined.musicxml --out before
python ocr/score_check.py out/Devils-Blast-Galop.musicxml --plan plan.json --out after --strict
```

Review the per-staff key map, parallel phrases and printed type versus encoded duration. Verify chromatic signs, shared bass stems, octave lines, tuplet ratios and grace notes by eye. Check each hand from a common bar start. Do not concatenate damaged parts by their independent durations.

## Limits

Designed for fairly straight, full-page solo piano engravings with connected barlines, two five-line staves per system and visible outer lines. The outer 130 normalized pixels are ignored to remove scan borders. Narrow crop margins, missing outer bars, severe skew, a completely lost staff pair, unjoined barlines, textual inserts, solo staff music, ossias, dense vertical chords or wider staff spacing can defeat this detector. It may reject a page or silently miss a system. Verify the system count against the physical page. Use a new scan or hand-enter a plan if groups are absent. The editor can adjust dividers within detected systems only.

Cross-check on the prior Circus Galop scans gave 30 + 26 written bars, including the previously missed measure. No score-specific count is supplied to the detector. This is a regression example, not a universal accuracy estimate.

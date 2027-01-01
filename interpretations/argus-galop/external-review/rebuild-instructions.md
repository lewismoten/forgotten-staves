# Argus Galop transcription scripts

The five original Python scripts and the hand-entered score in `notes` are unchanged from the review package. This kit adds the required inputs, dependency versions, a runner and a reusable timing checker. The images feed the visual comparison. I read the notes manually and used the supplied MusicXML as a comparison.

## Rebuild

From this directory on Linux or macOS, with Python 3.12 and system Cairo available, run

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python run.py
```

On Ubuntu, the native Cairo runtime package is libcairo2. The build runs offline once dependencies are installed. Use normal Python without optimization so the score assertions run. Open out/Reading-desk.html locally. Rebuilding replaces generated files in out/. The check images check0.png through check3.png go in the project root.

## Reuse on another score

```sh
python3 timing.py source.xml > original-timing.csv
python3 timing.py out/Argus-Galop.musicxml > rebuilt-timing.csv
```

Replace either input with another uncompressed score-partwise MusicXML file. This new tool needs no third-party packages. It follows divisions, time signatures, backups, forwards, chords and rests, skipping grace notes. Each row reports one part and measure, including each staff and voice endpoint in quarter-note units. An endpoint is the furthest note or rest ending. Gaps, pitch accuracy and overlapping notes within a voice need separate review. Short bars can be intentional. A part with several staves may have one voice end early. The script assumes a shared meter within each part.

The supplied source has two piano parts with 44 overlong part rows across 39 distinct bars. The rebuild has one grand staff with 106 full and five intentionally short segments.

## Original scripts and inputs

- audit.py prints events from source.xml, using a rounded 12 units per quarter for display.
- build.py reads notes, checks durations and writes a piano MusicXML score. Ties, phrase marks, layout, key changes, partial bars and repeats are specific to Argus Galop.
- play.py imports build.py and creates both written-order and performance MIDI.
- render.py validates MusicXML against the local schema, then generates the PDF, four SVG pages and PNG proofs.
- report.py imports build.py, compares with the two original parts and builds the CSV and offline viewer using the supplied scans. The crop coordinates and measure alignment are specific to this edition.
- EDITORIAL.md explains the compact notation, playback order, source links and uncertain readings. Its original separate source-folder setup instructions are superseded by run.py here.

The original scripts use relative paths. Run them from this folder with an out directory, or use run.py. Changes to the compact notes affect MusicXML and MIDI together. Replacing source.xml alone changes the comparison only.

## Provenance

The four WebP scans are the supplied pages 2–5 of the 1874 edition. source.xml is the linked Forgotten Staves comparison file. The three schema files are from https://github.com/w3c/musicxml/tree/v4.0/schema with local imports for offline validation. Their attribution is in each file.

# Sounds from the Sea Shore Galop • Chas. N. Weisenborn, 1878

[Source edition](https://archive.org/details/loc-american-sheet-mus-2023831634-sounds-from-the-sea-shore-galop) • H. Weisenborn, Cincinnati • piano

Open out/Review.html after extraction. Start with scan 004 system 3 and scan 005 system 5. Numbers here refer to the new scan segments. Scan 004 is printed page 5.

## What happened at the endings

Scan 004 has five systems of five. Raw measure 12 of that page (old combined 61) mixes material from two bars across the heavy repeat line. The second ending begins before the sharp chord, a full bar earlier than one might infer from the placement of the numeral 2. The first brace covers 60–61 and the second 62–63. Raw 13 maps to 63, raw 14 to 64.

| Segment | What to listen for |
|---|---|
|60|Offbeat D4 G4 B4 D5 chords against bass G and D octaves|
|61|Same offbeats, bass B then low G octaves, backward repeat|
|62|Bass G then A octaves. The offbeats change to B3 E4 G4 then B3 E4 A4|
|63|Accented A3 D♯4 F♯4 B4 over B octaves, then detached repeated Bs in both hands|
|64|Return of the figure heard at 58, outside the endings|

The expanded MIDI plays 1–61, 58–59, 62–99. In the written MIDI every printed segment sounds once. The last beat of scan 002 and the first beat of 003 (24 and 25) are complementary, each lasting one quarter. They remain separate implicit measures to preserve the key change and page layout. Counts are 24 + 25 + 25 + 25 = 99 segments, 98 full 2/4 equivalents, 100 equivalents in expanded playback. Never pad either half.

The signatures read G, D at 25, back to G at 42. The C naturals at 41 anticipate the return. The original combined file starts without a reliable shared signature and later changes keys inconsistently across parts. Three key warnings understated the problem.

## The ending has seven bars

005.mvt1 contains only four usable systems. The fifth system was read from the image. 93 completes the preceding figure, 94 is a short G chord, 95 a full-measure rest, 96 a higher inversion, 97 another full-measure rest. Then 98–99 sustain G across the barline in both hands with fermatas. The tiny ornament before the right hand G is read as A3, a tentative reading. The scan's full-bar rest symbols occupy two beats apiece. They are the only two rest-only notices after rebuilding. The old six-bar ending needs replacement as a unit.

## The 64 tie flags

The original four categories cover 24 distinct old measure numbers. One broken chord can raise a warning per pitch, and a start and stop can generate separate warnings. Counting immediate neighbors gives a different denominator. Of 102 individual playback tie endpoints in the old file, 44 meet a rest, 36 a different pitch, 5 a time mismatch, 3 lack a reciprocal mark, and 14 pair locally. Even a paired link needs visual confirmation. The new six endpoints are the three sustained pitches from 98 to 99.

First align bars, restore voice durations, then test immediate adjacency in the same lane. The four gap warnings at old 61 occur right in the fused endings. In old 86 several repeated chord attacks have been tied across intervening material. Check beams, repeated attacks and printed arcs. The different-pitch arcs in 16, 49 and 79 are slurs. Automatically joining later equal pitches can erase genuine attacks. The counts alone cannot identify which recognition stage introduced a tie.

The horizontal-line detector found only segments 60–63, with coverage of 92–100% rounded. Inspect the vertical hooks and repeat dots to determine the split. A long line alone cannot identify a volta or authorize a playback jump.

## Rebuild and reuse

Tested with Python 3.12 and system Cairo. From this directory run the following with assertions enabled.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python run.py
```

The scans, original combined XML and raw MXLs are inputs. Build output stays local. The original OMR diagnostics printed early in the run are expected. The last strict check is on the rebuilt edition. No online service or Audiveris install is needed.

- **ledger.py** contains the hand-read score, key map, repeats and variations. Adjacent pitch names mean a chord, spaces advance time, a dash is a rest. The default is an eighth. A suffix gives duration in twelfths of a quarter. The edition is a transcription for playback and review. Fingering, pedal, fine articulation and print layout are selective or omitted. Tempo is an editorial 120 quarter notes per minute. Grace notes take 48 of 480 ticks from the following attack. Fermatas do not add MIDI time.
- **out/** contains MusicXML 4.0, PDF, written and expanded MIDI, per-system comparison viewer and changes.csv. Differences are attack, pitch, duration or tie changes, excluding graces. Blank old indices indicate unreliable mapping. The MIDI uses the explicit route from the ledger. Validation checks schema, ledger readback, repeated passages, XML timing, tie pairs, MIDI note lifetimes and track lengths. None of these proves every faint pitch.
- **counts/Count.html** shows barlines over the scans. **preflight/** compares raw page exports to the reviewed plan. **before/** and **after/** check the combined and rebuilt scores. **triage/** groups the old errors. The key-review crosswalk and acceptance tests in proof.py are specific to these editions.
- **ocr/** is portable. For a different piano score run the following in a clean folder with these scripts. Use music pages only and matching scan and MXL basenames. Omit --omr if no raw files are available.

```sh
python ocr/count.py scans/002.jpg scans/003.jpg --omr raw
python ocr/score_check.py original.musicxml --out before
python ocr/triage.py --report before --layout counts/layout.json --scans scans
python ocr/tie_audit.py original.musicxml ties.csv
```

The new triage.py checks near-horizontal ink one to six staff spaces above the upper staff in each bar, allowing modest skew and broken ink. Inspect adjacent high-coverage hits at similar offsets. Beams or text can fool it and partial brackets can be missed. Coordinates use the count tool's 1900-pixel reference width. The optional scan check assumes zero-padded JPG filenames. tie_audit.py reads playback ties in written order, with standard contiguous chords and stable voices. Cross-staff writing, voice changes and ties across alternate endings need manual review. It does not interpret slurs as ties. Neither tool rewrites the input. The edition-specific run.py is a reproducible build, not a generic scan-to-score converter.

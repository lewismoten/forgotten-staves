# Fame Quickstep • E. Mack, 1880

[Source edition](https://archive.org/details/loc-american-sheet-mus-2023838224-fame-quickstep) • White, Smith & Co. • piano

Open out/Review.html after extraction to compare each system to its engraving. The 64 printed measures are intact, 16 + 25 + 23. The expanded performance plays 1–64, returns to 1 and stops after 16 at Fine. No extra Trio label was inferred. Use the expanded MIDI when the player ignores D.C.

## The 38 alerts

Both old parts declare one sharp in 1, two in 17, then nothing changes. Every alert goes from sharp to natural without a corresponding printed accidental in the XML. A scan of the CSV alone gives 18 Fs and 20 Cs. Sort by measure across parts before drawing conclusions.

| Written measures | Scan key | Old key | C alerts | F alerts | Stale default for |
|---|---|---|---:|---:|---|
|1–16|G|G|0|2|neither|
|17–32|D|D|1|6|neither|
|33–48|G|D|6|5|C|
|49–64|C|D|13|5|C and F|

The cancellations are mid-system, just after 32 on scan 003 and after 48 on 004. Inspect double bars as well as the beginnings of systems. For 24 alerts the signature alone would no longer demand a natural sign. The other 14 need a different explanation. Even among those 24, the pitch itself may still be wrong.

- At 50 the left hand plays F natural with G, exactly what C major suggests. At 40 the right hand has F sharp in the upper register. The old F4 also misses the octave. At 9 beat two the scan has D5, so sharpening the flagged F4 would preserve a phantom note.
- At 38 and 44 the key is G but the melody explicitly raises C. Compare with 6 and 12. The actual C sharp is important regardless of whether a changed default silences the warning. Check triage/key-review.csv for every case. Same-time comparisons lose precision when OMR has displaced an onset.
- The return at 33 provides an independent check on the first strain. At 38 the bass shows single repeated F sharps after D instead of the full dyads in 6. This difference was retained. The same-pitch arcs from 3 to 4 and 5 to 6 and analogous returns are interpreted as ties. A stray mark near the right edge of 23 was not counted as another attack. These are editorial readings.

## Before opening the scan

Group flags by step, direction, part and contiguous span. A new concentration on one or two steps from the key signature, especially on both hands after a section boundary, warrants checking cancellations first. Repeated accompaniment can multiply one mistake. A lone chromatic neighbor may be intentional. Compare its analogues and check for an explicit accidental, octave and staff before making edits. A low warning count is weak evidence when the recognizer silently applied its own wrong key.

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

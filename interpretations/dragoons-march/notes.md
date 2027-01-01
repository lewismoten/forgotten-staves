# The Dragoons March (Two Step) (1893)

**Charles S. Hill**, arranged by **Geo. Lowell Tracy** -- published by
Wm. A. Pond & Co., New York, 1893, plate 12,795. Item #1 of "Two Marches
for the Pianoforte" (The Yale March, item #2 on the cover, is not present
in this scan and is out of scope). Same arranger (Geo. Lowell Tracy) as
an earlier Forgotten Staves candidate (The Boston Traveler Polka March,
#119). Archive.org recorded 0 all-time views for this scan before this
transcription, and no existing recording, performance, or modern edition
was found anywhere.

## Form

6/8 time throughout. Opens with a one-eighth-note pickup under "Tempo di
Promenade" (p.3), restates the meter at "Tempo di Marcia Allegro" from p.4
(measure 18). Key signature 3 flats throughout. A forward repeat precedes
measure 82 (p.6) with a first/second-ending bracket pair at measures
108-117. Ends "Fine" at the final bar (measure 203, a short 1.5-beat bar).
No Trio, D.C., D.S., or Coda heading anywhere -- confirmed by direct
visual scan of every system.

Page 0001.jpg is the ornate floral cover/title page for "Two Marches for
the Pianoforte" (no music). Page 0009.jpg is **not** part of this piece --
it's a full-page publisher's advertisement for an unrelated title ("Two
Grand Waltzes" by Ivan di Lenski), confirmed by direct visual inspection
and excluded from `pages_used`.

## Transcription

OMR via Audiveris 5.7.0 on pages 0002-0008 (printed pp.3-9). Pages
0002/0003 were relatively clean; pages 0004-0008 ALL logged blanket
"No target duration for measures" warnings across every system, and
0004/0005 additionally split multi-voice passages into duplicate dummy
"Voice" parts (handled in the combine script by merging per measure on
real-note presence, never on part id). A first-draft combine script
(`ocr/combine-dragoons-march.py`) produced 55 of 203 measures (27%)
failing the duration-balance check -- well above the usual escalation
threshold.

An independent AI review (local Astra via `codex exec -s workspace-write`)
was requested and delivered a complete, byte-reproducible, from-scratch
manual re-transcription (all 38 printed systems read directly from the
scans into `external-review/reading.txt`). Its central claims -- the
3-flat/6/8 signature at measure 1, the repeat/ending structure around
measure 82-117, and the "Fine" placement at measure 203 -- were verified
directly against the real scans and held up. This also caught that the
first-draft combine had mis-assigned the repeat-ending brackets (closed
ending 1 one bar early, assigned ending 2 twice) and silently dropped the
printed "Fine" text. The review was **accepted** and merged as the shipped
transcription. See `provenance.json`'s `escalation` block for the full
verification record (sha256 rebuild match, vision spot-checks, and exact
before/after diagnostic counts).

Post-merge diagnostics: `check_measure_durations.py` 2/203 flagged (was
55/203) -- the 2 remaining are measure 1 (the documented opening pickup)
and measure 203 (the documented short final "Fine" bar), both explained,
not defects. `timing_check.py` 201/203 "full". `score_check.py`
`{'short': 2, 'early_voice': 4}` (was 14 issue categories, hundreds of
hits). `zero_note_scan.py` flags 1 measure (198, confirmed a genuine
printed feature -- both moving lines sit on the treble staff at that bar,
not a dropout).

## Files

- `dragoons-march.mid` -- derived MIDI (Astra's `dragoons-march-straight.mid`),
  playing all 203 written measures once straight through including both
  repeat endings in sequence, about 3:58.
- `dragoons-march-combined.musicxml` -- the combined, two-staff (treble/
  bass) piano score, from Astra's accepted manual re-transcription.
- `omr/` -- the raw per-page Audiveris exports, logs, and the first-draft
  `combine-dragoons-march.py` (kept for reproducibility/reference;
  superseded by the accepted re-transcription).
- `duration-check.json` -- output of the measure-duration-balance QA
  check (2 flagged, both explained -- see above).
- `external-review/` -- Astra's accepted review package: `ASTRA_REVIEW.md`
  (its README), `reading.txt` (the full 38-system manual reading),
  `changes.csv`/`merge.csv`/`review.csv` (every comparison made),
  `run.py`/`requirements.txt`/`source.json` (the rebuildable kit), and
  `diagnostics/` (before/after check-script output). An alternate
  repeat-expanded MIDI (`dragoons-march-expanded.mid`, mm. 1-113, 82-107,
  114-203, about 4:28) is also kept there for anyone who wants the
  full-repeat listening experience; the shipped `dragoons-march.mid` is
  the straight-through reading.
- `provenance.json` -- full sourcing, OMR, and review detail.
- `cover-thumb.jpg` -- small derived cover thumbnail for the site.

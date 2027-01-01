# Measure-duration balance check — findings, 2027-01-01

Idea (Lewis): use the printed time signature as a built-in checksum. A
measure's notes+rests should sum to exactly what its time signature says
it holds (e.g. 2.0 quarter-lengths for every 2/4 measure). A tool added
this session, `ocr/check_measure_durations.py`, re-derives that sum
directly from each shipped combined MusicXML and flags every measure
where it's off — independent of whether Audiveris's own uncertainty log
from OMR time survived into `provenance.json`.

## Results against what's actually shipped right now

```
$ python3 ocr/check_measure_durations.py \
    interpretations/argus-galop/argus-galop-combined.musicxml \
    interpretations/circus-galop/circus-galop-combined.musicxml
```

- **Argus Galop**: 28 of ~110 treble measures and 24 of ~110 bass measures
  don't balance.
- **Circus Galop**: 15 of 55 treble measures and 28 of 55 bass measures
  don't balance.

Full per-measure expected-vs-actual numbers are reproducible by re-running
the command above; not duplicated here since they'll go stale the moment
either file is touched again.

## What this means, honestly

This is a bigger number than the handful of measures each piece's
`provenance.json` currently lists under `known_uncertain_spots` /
`corrections_made`. That's not a contradiction — it's the expected result
of a check that's exhaustive (every measure, every time) instead of a
targeted spot-check that only looked where Audiveris's own sparse log or a
user complaint pointed. **It does NOT mean every flagged measure is
actually wrong** — a dropped note plus an equal-duration phantom note
would cancel out and pass this check; conversely a measure that's
musically correct but uses a tuplet/triplet grouping the check's simple
sum doesn't fully understand could show up as a false positive (worth
re-checking if a flagged piece uses triplets, which these galops/rags do
in places).

## Recommendation

Treat this list as a **priority queue for future vision spot-checks**, not
a confirmed defect list and not something to silently auto-fix. Each
flagged measure is now a cheap, concrete target: open the scan at that
measure, compare, and either fix it (documenting the fix + verification in
`provenance.json`, same standard as every other fix this project has
made) or mark it confirmed-OK if the check was a false positive (document
why, e.g. "this measure uses a triplet, check doesn't model that").

Added to `docs/pipeline-guide.md`'s verification section as a standard
step: run this script on every combined MusicXML before calling a
transcription "reviewed."

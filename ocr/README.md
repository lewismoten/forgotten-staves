# `ocr/` — OMR pipeline scripts

Every script here is committed so another agent (or a human) working on a
new piece doesn't have to rediscover any of this from scratch. Install
dependencies first: `pip install -r ../requirements.txt` (music21, numpy,
Pillow, mido -- see that file's comments for which script needs which).
Several scripts below are deliberately stdlib-only; they're called out.

See `docs/pipeline-guide.md` for the full step-by-step workflow (OMR →
combine → check → review → publish) and `docs/research/omr-tool-choice.md`
for why Audiveris was chosen. This file is just the one-line-each script
index.

## Running OMR itself

No wrapper script exists yet for this step -- run Audiveris directly:

```sh
Audiveris -batch -export -output <dir> -- 002.jpg 003.jpg 004.jpg 005.jpg
```

Audiveris 5.7.0, installed from its own GitHub release
(`Audiveris-5.7.0-ubuntu24.04-x86_64.deb`,
https://github.com/Audiveris/audiveris/releases/tag/5.7.0) via
`apt install ./audiveris.deb`, landing at `/opt/audiveris`.

**Still not built**: a reusable `fetch → OMR → draft-for-review` script that
takes an Internet Archive identifier and page range and produces a draft
transcription automatically. Every piece so far has had this step done by
hand.

## Per-piece combine scripts

Each piece gets its own combine script (copy the closest existing one as a
starting template rather than writing from scratch -- they share most of
their structure: load each page's Audiveris `.mxl` export, normalize
key/time signatures Audiveris got wrong or inconsistent across pages,
strip/renumber voices, splice pages into one continuous `Score`/`Part`,
write combined MusicXML + MIDI with music21). **Write the MIDI output as
`interpretations/<slug>/<slug>.mid`** (and `<slug>-repeats-expanded.mid`
for a repeat-expanded variant) -- not the old generic `transcription.mid`,
see `docs/pipeline-guide.md` §6 for the full naming convention and why.

- `combine-musicxml.py` -- Argus Galop (the original, most heavily-commented
  version; read this one first if you're writing a new piece's script).
- `combine-musicxml-circus-galop.py`, `combine-climax-galop.py`,
  `combine-musicxml-devils-blast-galop.py`,
  `combine-musicxml-fame-quickstep.py`,
  `combine-musicxml-sounds-from-the-sea-shore-galop.py` -- one per
  remaining published piece. (Circus, Climax and Devil's Blast Galop's
  *current* shipped files actually came from an independent Astra
  re-transcription, not these scripts -- see each piece's provenance.json
  `external_review_replacement_2027_01_01` section. The combine scripts are
  kept as the documented history of the original OMR-derived attempt.)
- `fix-dropouts-climax-galop.py` -- one-off patch for a specific Audiveris
  dropout found in Climax Galop; same idea as `zero_note_scan.py` below but
  hand-targeted at measures already identified.

## Pre-merge and diagnostic checks (run these on every new piece)

All of these are safe to run before or after combining pages; none of them
write anything, they only report.

- `zero_note_scan.py` (stdlib-only) -- flags a measure where one hand's
  note count drops to zero while the measures immediately before/after (in
  that same staff) aren't empty. Cheapest, first check to run; catches
  Audiveris's worst failure mode (a whole measure silently dropped).
- `zero_note_detail.py` -- follow-up for a `zero_note_scan.py` hit: is it a
  real dropout, or a legitimate whole-bar rest Audiveris encoded
  correctly? Needs music21.
- `check_measure_durations.py` -- the main duration-balance checksum: every
  measure's note+rest duration must sum to exactly what its time signature
  says. Needs music21. This is the number quoted as "N of M measures
  flagged" throughout `docs/pipeline-guide.md`'s triage table.
- `timing_check.py` (stdlib-only) -- a second, independent, dependency-free
  cross-check of the same idea as `check_measure_durations.py`, contributed
  by the Astra review alongside the Argus Galop fix. Run both; they should
  agree, and disagreement between them is itself worth investigating.
- `score_check.py` (stdlib-only) -- a much richer per-issue-type diagnostic
  (contributed by the Astra review alongside Climax/Circus Galop): key
  consistency, tie continuity, duplicate chord pitches, voice-span overlap,
  append drift, and more, each broken out separately rather than one
  pass/fail number. `--plan <plan.json>` is optional; run without one for a
  first pass. See `docs/pipeline-guide.md` section 5 for what each issue
  type means and how to act on it.
- `count.py` (stdlib argparse + numpy + Pillow) -- geometric, image-only
  bar-counting: detects staff-pair boundaries and barlines directly from
  scan pixels (no OCR, no pitch reading at all) and cross-checks the count
  against Audiveris's own per-system XML. This is the project's first-line,
  Astra-independent defense against a silently missing or fused measure --
  found real structural defects this way on Devil's Blast Galop and Sounds
  from the Sea Shore Galop without any outside review. Usage:
  `python3 ocr/count.py scans/002.jpg scans/003.jpg ... --omr
  interpretations/<slug>/omr --out counts`, then open `counts/Count.html`
  in a browser for a visual editor if you need to hand-correct a detected
  boundary.
- `page_check.py` (stdlib-only) -- checks per-system measure counts against
  a hand-built `--plan <plan.json>` (printed bars-per-system ground truth).
  Getting that plan right by eye is genuinely fiddly (see Devil's Blast
  Galop's provenance.json for a documented case of getting it wrong 3 times
  in a row) -- prefer `count.py` for this unless you already have a
  trustworthy plan from somewhere else (e.g. a prior review's package).
- `review.py` (stdlib-only) -- staff-aware checks against a hand-entered
  `--plan` of the score's actual expected note content. No repairs are
  inferred, only flagged; needs a much more detailed plan than
  `page_check.py`, so it's mainly useful when you already have one (e.g.
  from an external review's package) rather than something you'd build
  from scratch for a new piece.
- `triage.py` (argparse + Pillow; promoted from the Fame Quickstep Astra
  review, 2027-01-01) -- run AFTER `score_check.py` (and `count.py` if you
  have scan layout data). Groups `score_check.py`'s `key_check` flags by
  measure/staff/direction/contiguous span to help tell "one stale
  key-signature assumption is behind most of these" (Fame Quickstep: 38
  flags, nearly all one cause) apart from "these really are N separate
  pitch bugs" -- exactly the judgment call this project didn't have a
  reliable way to make on its own before this tool existed. With
  `--layout <counts/layout.json> --scans <dir>` it additionally
  cross-references near-horizontal ink 1-6 staff spaces above the upper
  staff in each bar (coordinates use `count.py`'s 1900px reference width)
  as a cue for repeat/volta brackets the OMR may have missed -- beams or
  text can produce false positives here, and partial brackets can be
  missed; this is a review cue, not a rewrite. Usage:
  `python3 ocr/triage.py --report <score_check's --out dir> [--layout
  counts/layout.json --scans scans] --out <dir>`. Writes
  `alterations.csv`, `key-changes.csv`, `tie-clusters.csv`, and (with
  `--layout`/`--scans`) `key-review.csv`/`overhead-lines.csv`. Does not
  rewrite the input MusicXML.
- `tie_audit.py <score.musicxml> <out.csv>` (stdlib-only; promoted
  alongside `triage.py`) -- reads MusicXML playback ties in written order
  and flags each tied pair's immediate neighbours, to catch a tie that
  silently drops or restarts rather than sustaining across the barline.
  Handles standard contiguous chords and stable voices; does NOT interpret
  slurs as ties, and cross-staff writing, mid-tie voice changes, and ties
  across first/second endings need manual review on top of this. Run on
  both the pre- and post-fix MusicXML to compare (`before.csv`/`after.csv`
  row counts shrinking is a good, cheap signal a tie-continuity fix
  actually helped).

## Manual inspection helpers

- `dump_notes.py <musicxml>` -- prints every measure's notes/chords/rests
  with pitch, duration, tie, and key signature, one line per measure. The
  basic "just show me what's actually in this file" tool; needs music21.
- `diff_notes.py <a.musicxml> <b.musicxml>` -- compares two MusicXML files'
  pitch content measure-by-measure (ignores ordering/voice grouping within
  a measure) and prints only the measures that differ. Useful for
  comparing an OMR-derived file against a hand/Astra-reviewed one. Needs
  music21.
- `dump_measure.py` -- full note/voice content dump for specific measure
  numbers in a part, for close manual inspection of whatever
  `check_measure_durations.py` flagged. Needs music21.

- `staff_pitch_ruler.py` (Pillow + numpy) -- for hand-transcribing a page
  that's too hard for OMR (e.g. Signal Corps Schottische page 003, dense
  fast 16th-note chordal writing): detects the real staff-line pixel rows
  from the scan and renders a labelled pitch ruler (every line AND space)
  attached to a measure crop, so a vision pass can read a notehead's pitch
  by eye-line instead of counting lines/spaces on a noisy scan. Meaningfully
  reduces line/space ambiguity but does NOT solve chord-stack or grace-note/
  ornament reading by itself -- see its own module docstring for the full
  write-up and limits (confirmed x-bands, 5-line assumption, no clef-change
  handling).

## Catalog integrity

- `validate_catalog.py` (stdlib-only) -- run this AFTER every commit that
  touches `catalog.json` (a new piece, a rebase/union-merge resolution,
  a homepage rewrite). Checks catalog.json is valid JSON, every entry has
  a unique non-empty slug and its required fields (title/composer/year),
  every slug has a matching `player/<slug>.html` and
  `interpretations/<slug>/provenance.json` on disk, and conversely every
  `player/<slug>.html` has a catalog entry. Exists specifically because a
  missing closing brace in one piece's JSON entry silently merged it into
  the next piece and dropped it from the live site with zero error
  anywhere else in the pipeline (found 2027-01-01 on 'vim-galop' /
  'off-for-school-galop', caught by a subagent eyeballing the file, not
  by any script). `python3 ocr/validate_catalog.py` -- no arguments
  needed from the repo root.

## Site-adjacent tooling

- `make_cover_thumbnails.py` (Pillow) -- original, simpler cover-thumbnail
  generator (single-bbox border trim + autocontrast). Superseded by
  `clean_cover_thumbnails.py` below for any scan with a black border,
  adjacent-page sliver, skew, rounded/damaged corners, or an oversized
  white margin with scanner specks -- kept in the repo for reference/the
  simplest possible case, but don't reach for it on a new piece.
- `clean_cover_thumbnails.py` (Pillow + numpy) -- the real cover-thumbnail
  generator to use (`interpretations/<slug>/cover-thumb.jpg`, same output
  path/format as the original script). Deskews via a projection-profile
  angle search, crops out a scanner-bed border AND an adjacent-page
  sliver/gutter line via a run-length-based page-boundary scan (robust to
  a single stray bright/dark outlier pixel, unlike a naive single global
  bbox), denoises scanner specks with a small median filter, crops
  tightly to the real ink/engraving content (not just the physical page
  edge -- trims an oversized white margin too), pads (never stretches) to
  a consistent ~0.773 (US-letter-ish) portrait aspect ratio, then
  autocontrast-stretches and resizes same as before. Flags (prints, does
  not silently ship) any piece where it can't find confident bounds or
  where the deskew search hit its own angle limit (a sign of a likely
  false positive, not a genuinely crooked page -- it skips rotating in
  that case rather than shipping a guaranteed-wrong extreme rotation).
  `--review-dir <dir>` writes a side-by-side before/after PNG per piece
  for a human to spot-check. See the script's own docstring for the full
  pipeline order and why these are a separate, deliberately small derived
  asset from the full (gitignored) scans.

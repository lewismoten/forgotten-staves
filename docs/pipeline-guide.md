# Pipeline guide — finding, transcribing, verifying, and publishing a piece

This file is for anyone (agent or human) picking up Forgotten Staves work:
finding candidate pieces, transcribing them, verifying the transcription is
actually accurate, improving it when it isn't, and publishing. Read
`README.md` first for what this project *is*; this file is how to *do* the
work consistently with what's already here.

The worked example throughout is `interpretations/argus-galop/` — read its
`provenance.json` alongside this file if anything below is unclear; it's the
real, messy, honestly-documented result of one full pass through this whole
pipeline, including a bug that was caught and (separately) fixed.

## 0. Ground rules that apply to every step

- **MIT license, repo-wide.** The underlying old musical works must be
  public domain *themselves* — a PD melody inside a copyrighted modern
  arrangement is NOT PD. Check the specific scanned edition's age, not just
  whether the tune is "old" or famous.
- **Never fabricate a measurement, a verification, or a "looks correct."**
  If you didn't check something, say so. If you checked something and it's
  uncertain, say exactly how uncertain and why. `provenance.json`'s
  `confidence` and `known_uncertain_spots` fields exist so the next person
  (human or agent) knows where to look first if something sounds wrong —
  they are worthless if they're padded or vague.
- **Raw scans never get committed.** `interpretations/*/scans/` is
  gitignored (files run 1.5-2MB/page). Link to the source instead; keep a
  local working copy outside git while you're actively working on a piece.
- **If another agent/session might be touching this repo concurrently**,
  work in your own `git worktree` on your own branch, not the shared
  checkout, and `git pull --rebase origin <branch>` before every commit.
  Don't touch files outside your assigned scope.

## 1. Finding candidate pieces

Goal: real, verifiable, obscure, public-domain sheet music that scans
cleanly enough to OMR. Primary source: archive.org (search
`subject:"sheet music"` or browse a known collection like
`loc-american-sheet-mus-*`); secondary: IMSLP, Mutopia, Library of Congress
direct.

**Before searching, read `docs/research/search-log.csv`** — every title
anyone has already evaluated (candidate, bypassed, rejected, or
transcribed) is logged there by archive.org ID so searches don't re-surface
and re-evaluate the same item. A year-by-year approach works well on
archive.org (e.g. search a specific year + "sheet music" or browse a
collection filtered to that year) — log *everything* you look at, not just
the winners, so the next search session (or year) doesn't redo your work.

For each item you evaluate, append a row to `search-log.csv`: title,
composer, year, archive_org_id, archive_org_url, views_alltime, decision
(`candidate` / `bypassed` / `rejected` / `transcribed`), confidence, reason,
date_logged. Only promote a `candidate` into the curated
`docs/research/candidate-pieces.md` write-up (full verification detail,
scan-quality note, why-interesting blurb) if it's a genuinely strong pick —
the CSV log is the complete record of search effort, the markdown file is
the curated shortlist.

Checking "is this well-known" / popularity signals beyond archive.org's own
view-count API: search YouTube and the general web for the exact title +
composer to see if anyone has recorded, discussed, or re-engraved it — an
absence finding (searched, found nothing) is a real, loggable result, not
a skip.

For each candidate, verify and record (in the CSV log at minimum, full
writeup in candidate-pieces.md for strong picks):

- Exact item identifier + direct URL.
- Title, composer, publication year — read it off the scan itself (title
  page / copyright notice), not just catalog metadata, since metadata can be
  wrong or missing.
- Why it's unambiguously public domain: pre-1929 US publication is the
  bright-line rule used throughout this repo (see Argus Galop's
  `public_domain_basis` block for the exact pattern: cite the printed
  copyright notice on the scan AND the hosting institution's own rights
  statement — two independent confirmations, not one).
- Instrumentation, page count, and an honest look at scan quality — open
  the actual image yourself (you have vision; use it) rather than trusting
  a listing's page-count/quality claims.
- An obscurity check: search IMSLP, Mutopia, general web, for any existing
  transcription/recording/modern edition. Record what you searched and that
  you found nothing (or what you found) — this is a documented *absence*
  finding, not a certainty (see Argus Galop's `obscurity_check` block).
- Prefer carnival/fair/circus-organ-style genre (galops, marches, polkas)
  and well-recognized-feeling old tunes, per the project's actual taste, but
  don't force it — a genuinely interesting obscure piece in another genre is
  fine too.

## 2. Transcribing (OMR)

Tool: **Audiveris** (GPL-licensed tool, but its *output* — plain MusicXML/
MIDI data — carries no license restriction; only redistributing Audiveris's
own code would; see `docs/research/omr-tool-choice.md` for why it was chosen
over alternatives). Install notes are in that same file.

1. Download the piece's page scans locally (gitignored local copy under
   `interpretations/<slug>/scans/`). Skip pure title/cover pages with no
   music.
2. Run Audiveris in batch mode, exporting MusicXML per page:
   `Audiveris -batch -export -output <dir> -- 002.jpg 003.jpg ...`
3. **Save the real per-page MusicXML exports into the repo** (small text
   files, fine to commit) — e.g. `interpretations/<slug>/omr/002.musicxml`.
   This was skipped on the first Argus Galop pass and caused a real,
   hard-to-diagnose bug (see §4) because the exact transform from
   per-page-exports to final MIDI wasn't reproducible. Don't repeat that.
4. **Write and save a real combine script** (e.g.
   `ocr/combine-musicxml.py`, using `music21` or equivalent) that merges
   the per-page exports into one continuous score, matching the piece's
   actual printed form/structure (e.g. Introduction-Galop-Trio-Scherzo-
   Galop D.C.). Audiveris sometimes splits a single page into multiple
   "movements" at an internal section break — handle that explicitly,
   don't let it silently introduce wrong offsets (see §4).
5. Normalize time/key signature across pages if any per-page export is
   missing one (check this — Audiveris sometimes drops the header on a
   page even though the printed signature is visually present and
   unambiguous on every system).
6. Derive `transcription.mid` from the combined, corrected MusicXML.

## 3. Verifying the transcription is actually accurate

This is the step most tempting to skip or fake. Don't.

- **Structural check (always do this, minimum bar):** compare the combined
  score's section labels and measure counts against the scan's visible
  structure (repeat signs, section headers, double bars). Cheap, catches
  big misreads.
- **Byte-level sanity check:** parse the actual MIDI file's raw events
  (VLQ delta-times, note-on/off) yourself rather than trusting a player's
  behavior or a prior claim. This is how Argus Galop's 6-second spurious
  silent lead-in was actually *caught* — not by "it sounded off" but by
  reading the bytes and comparing the first note-on tick against the scan's
  visual start. If `mido` or similar isn't installed/working in your
  environment, write a small raw VLQ parser — it's not hard and it's
  honest; don't skip verification because a library install failed.
- **Note-by-note spot check (do this for at least the first page/system of
  every piece, more if you have time):** open the actual scan image
  (vision) next to the transcribed notation/MusicXML and compare pitch and
  rhythm note by note. Document exactly what you checked, what matched,
  what didn't, and your confidence — not "looks probably fine."
- **Trust Audiveris's own uncertainty, don't discard it.** It logs
  warnings like "No target duration for measures" and "Time inconsistency"
  when its own rhythm/duration reconstruction isn't confident. Carry these
  into `known_uncertain_spots` in `provenance.json` — they're a free,
  honest signal of exactly where a wrong note is most likely hiding.
- **Measure-duration balance check (run this on every combined MusicXML,
  always):** `python3 ocr/check_measure_durations.py <combined.musicxml>`
  re-derives the same signal as Audiveris's "Time inconsistency" warnings
  directly from the shipped score, independent of which OMR tool produced
  it or whether its log survived: every measure's notes+rests must sum to
  exactly what its own time signature says it holds. It's free, automatic,
  needs no ground truth, and catches a real, common OMR failure mode (one
  dropped/extra note, or a misread duration). It is NOT proof of an
  error by itself (a dropped note plus an equal-duration phantom note
  would cancel out and pass; a measure using a triplet/tuplet the check's
  simple sum doesn't fully model can false-positive) — treat every flagged
  measure as a priority vision spot-check, not a confirmed defect. See
  `docs/research/measure-duration-check-findings.md` for what it found on
  the pieces shipped so far (a real backlog bigger than what targeted
  spot-checks alone had caught — don't round that number down).
- **Zero-note-measure check (free, run this too):** flag any measure
  where one hand's note count drops to zero while the measures immediately
  before and after it are non-empty. A Maple Leaf Rag calibration run
  (2027-01-01, see `docs/research/omr-tool-choice.md`) confirmed this
  catches Audiveris's worst failure mode -- it silently drops an entire
  measure's content in one hand on perfectly legible scans, not just
  occasional wrong notes -- at near-zero cost (one pass counting
  notes-per-measure-per-staff). Real silent measures in period piano
  writing are rare and usually have an explicit printed rest, which both
  Audiveris and homr handle correctly most of the time (see the
  calibration's rest-accuracy numbers) -- a hand that goes fully silent
  between two non-silent neighbors with no rest marking is almost always
  a dropout, not real music.
- **Timing/meter-coverage check (free, dependency-free, run this too):**
  `python3 ocr/timing_check.py <piece>.musicxml` -- a lean, stdlib-only
  alternative/companion to `check_measure_durations.py` (no music21
  dependency), contributed alongside an independent Argus Galop
  transcription review 2027-01-01. Reports each part+measure's real
  note/rest endpoint against its declared time signature as `full`
  (matches), `over`/`short` (doesn't match -- same signal as the
  duration-balance check, from different code), or `unknown meter`.
  **`unknown meter` is itself a real finding, not a shrug**: it caught a
  genuine bug in `combine-climax-galop.py` where only the treble part's
  measure 1 had a `<time>` signature inserted, leaving the bass part's
  119 measures with NO declared meter at all -- meaning
  `check_measure_durations.py` had silently been checking only half the
  piece's measures (42 of 119 looked fine only because the other 119
  weren't being checked at all, not because they balanced). Fixed by
  inserting the time signature on both parts' measure 1, not just one --
  worth checking for on every multi-part piece, since it's an easy
  mistake to repeat.
- Record all of this in `provenance.json`'s `human_review` and `confidence`
  blocks, following the Argus Galop structure (`known_uncertain_spots`,
  `corrections_made`, `not_done`, per-aspect `confidence` ratings). Set
  `transcription_status` in `catalog.json` to `"reviewed"` only if you
  actually believe it; use `"reviewed, known issues"` plus a `known_issues`
  string otherwise — don't round up.

## 4. Improving a transcription (common failure modes seen so far)

- **Spurious silence from combining split movements.** If Audiveris splits
  one page into multiple movements at an internal break, naively
  concatenating them in music21 can introduce an unintended leading
  offset/rest on one or more parts. Root-cause it (check each movement's
  actual starting offset before and after the combine step), don't just
  truncate the symptom.
- **Missing time/key signature on some pages but not others.** Check every
  per-page export's header; don't assume consistency.
- **Notehead/duration rendering bugs are a renderer problem, not an OMR
  problem** — if you're working on the player's visual rendering (see
  `player/README.md` / `player/js/score-render.js` or the OSMD-based
  renderer if that's landed by the time you read this) and notice e.g. a
  key-signature accidental placed on the wrong staff line, that's very
  likely a rendering bug independent of whether the underlying
  MusicXML/MIDI data is correct — check the data first, then the renderer.
- **Dense chordal/syncopated passages are genuinely hard for both Audiveris
  and a human reading a photograph of 150-year-old engraving.** Don't
  over-claim confidence here; it's fine and honest to flag a passage as
  medium/low confidence and move on if you don't have a reliable way to
  resolve it (e.g. no second independent OMR pass, no access to a better
  scan).
- **Da Capo / repeat markings:** Audiveris/music21 won't expand a "D.C." or
  similar repeat automatically. Decide explicitly whether your
  `transcription.mid` plays the piece once through linearly (simpler,
  honestly documented as such) or expands the repeat (more "complete" but
  more can go wrong) — either is fine, just say which in `provenance.json`.

## 5. Publishing

1. `interpretations/<slug>/` gets: `transcription.mid`, `provenance.json`
   (full schema per Argus Galop's — don't drop sections), `notes.md` (prose
   version / anything else about the piece), and optionally `omr/*.musicxml`
   per-page exports + the combine script.
2. Add an entry to root `catalog.json`: `slug`, `title`, `composer`, `year`,
   `instrumentation`, `source_name`, `source_url` (the exact archive.org
   item, so the homepage can link to it directly), `duration_seconds`,
   `description`, `transcription_status`, `known_issues` (if any),
   `player_url` (`player/index.html?piece=<slug>`).
3. The homepage (`index.html`) and player (`player/index.html`) are both
   catalog-driven already — adding a `catalog.json` entry is enough to make
   a piece show up and be playable; you should not need to hand-edit either
   HTML file for a new piece.
4. Verify live: serve locally (`python3 -m http.server`), load the homepage,
   confirm the new card appears, search for it, click through to the player,
   confirm it loads/plays with zero console errors. Then commit, push,
   and re-verify against the deployed GitHub Pages URL (it can take ~1-2
   minutes to redeploy after a push — poll, don't assume).

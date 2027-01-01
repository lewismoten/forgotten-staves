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
  **Archive.org's own view-count for the item is weak evidence on its own**
  (flagged by the project owner 2027-01-02): a scan can show 0-12 views
  simply because it was recently digitized/uploaded, independent of whether
  the MUSIC itself is obscure — a newly-scanned copy of a famous song proves
  nothing about the song's fame. Treat the view count as one minor signal
  among several, never the deciding one, and always separately check
  whether the SONG/TUNE itself (not just this specific scanned arrangement)
  has a performance/recording history — Arkansas Traveller's own
  `obscurity_check` already does this correctly (the underlying fiddle tune
  is a famous American standard; this specific 1851 Iucho piano arrangement
  of it is what's actually obscure) and is the template to follow. Comrades
  Waltz's `obscurity_check` does NOT yet do this and needs a follow-up check
  (composer Felix McGlennon's 1887 song "Comrades" was a genuinely famous
  Victorian music-hall hit in its vocal form — whether this piano-solo
  instrumental arrangement of it counts as "obscure" the way the rest of
  this project's pieces are is an open, not-yet-resolved question; don't
  claim either answer without checking). When a piece turns out to be based
  on/derived from a widely-known tune or song, SHIP it anyway if it's
  otherwise a good fit (the instrumental arrangement, specific edition, or
  performance history can still be its own obscure story) — just label it
  honestly on the piece's own page/provenance as "well-known tune, this
  arrangement obscure" rather than silently implying the whole piece is a
  forgotten discovery when the melody itself isn't.
- Prefer carnival/fair/circus-organ-style genre (galops, marches, polkas)
  and well-recognized-feeling old tunes, per the project's actual taste, but
  don't force it — a genuinely interesting obscure piece in another genre is
  fine too. Actively balance the catalog's era/demographic coverage too:
  check candidate-pieces.md's own running tally before choosing a year to
  sweep — Civil War-era (1861-65) pieces and women composers are both
  currently underrepresented and worth deliberately seeking out, not just
  taking whatever the next chronological year turns up.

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
6. Derive `<slug>.mid` from the combined, corrected MusicXML (named after
   the piece's own slug, not a generic `transcription.mid` -- see §6's
   file-naming convention).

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
  `<slug>.mid` plays the piece once through linearly (simpler,
  honestly documented as such) or expands the repeat (more "complete" but
  more can go wrong) — either is fine, just say which in `provenance.json`.
  If you ship both, name the repeat-expanded one `<slug>-repeats-expanded.mid`
  (see §6's file-naming convention) rather than inventing a one-off name.

## 5. Escalating to an independent AI review (Astra) when OMR isn't enough

Twice now (Argus Galop, Climax Galop) a piece with **blanket Audiveris
warnings across every page** (never recognizing the printed time
signature, logging rhythm-confidence/"Time inconsistency" warnings on
every system) turned out to have a real, structurally significant defect
that this project's own automated checks could only indirectly hint at —
a silently dropped measure and a missing accidental on one piece, a
completely missing key signature on the other. Both times, Lewis had an
external AI ("Astra", via ChatGPT) do a full independent manual
re-transcription (visual reading against the scans + programmatic
validation, no OMR at all), and both times it was a large, verified
improvement. This section is how to spot when a piece needs that
treatment, and — just as important — the checks you can now run
**yourself, without Astra**, that those two reviews taught this project.

### Triage: which pieces are worth escalating

Run this check against every already-published piece, not just new ones:

```sh
for piece in <slugs...>; do
  python3 -c "import json; d=json.load(open(f'interpretations/{piece}/duration-check.json')); print(piece, len(d.get('measures',[])))"
done
```

A piece where the duration-balance check flags a large fraction of its
measures (roughly a quarter or more), especially combined with Audiveris
logging blanket low-confidence/missing-time-signature warnings on *every*
page (check `provenance.json`'s `known_uncertain_spots` or the original
Audiveris log), is a strong candidate for the same treatment. As of
2027-01-01 the actual counts across shipped pieces are:

| piece | flagged / total | status |
|---|---|---|
| argus-galop | 5/111 (4.5%) | escalated and fixed 2027-01-01 |
| circus-galop | 0/56 (0%) | escalated and fixed 2027-01-01 (was 32/55, 58% -- a genuinely missing measure was found) |
| climax-galop | 2/122 (1.6%) | escalated and fixed 2027-01-01 |
| devils-blast-galop | 0/68 (0%) | escalated and fixed 2027-01-01 (was 54/67, 81%, the worst backlog shipped -- a fused/missing measure was found) |
| fame-quickstep | 0/64 (0%) | escalated and fixed 2027-01-01 (was 12/64, 19%; count.py found NO structural defect -- root cause was 38 key_check flags from a stale constant-D-major key assumption across a scan that actually changes key G->D->G->C, fixed by Astra 6.3 and independently verified, including a byte-for-byte kit rebuild and a scan spot-check of the measure-38 C-sharp claim) |
| sounds-from-the-sea-shore-galop | 2/99 (2%) | escalated and fixed 2027-01-01 (was 32/97, 33%) -- count.py's page-4 defect confirmed and fixed; its page-5 open question resolved: independently vision-recounted the scan, the final system really is 7 measures, not 6, overturning this project's own prior hand-reconstruction; remaining 2 flagged measures are an intentional complementary pickup pair, not errors |
| zachary-taylors-grand-march-polka | 0/50 (0%) | fully re-transcribed by Astra 2027-01-01 (original OMR-combine attempt had NO content in 8/47 measures and one hand only in another 22, ~64% blanket dropout -- escalated immediately rather than patched) |
| gramercy-park-polka | 15/48 (31%) | published 2027-01-01 with known issues -- Audiveris logged blanket low-confidence warnings on every system of page 2; a local Astra review fixed one confirmed real bug (a key-signature modulation at measures 12-16 that an earlier combine-script draft had wrongly corrected away) but its other claims (a possible missing measure around measures 12-17, clef errors, disputed ties) could not be independently reproduced (review package pointed at an external link instead of writing findings locally) and were not merged -- see interpretations/gramercy-park-polka/provenance.json and diagnostics/ASTRA_REVIEW.md |
| mountain-echo-quickstep | 0/168 (0%, fully resolved 2027-01-01) | Astra review attempted 2027-01-01 and REJECTED (no reproducible output, central key-signature claim failed scan spot-check). Three follow-up self-service passes: (1) fixed the Trio-key disagreement, the treble-m1 dropout, both 1st/2nd-ending repeats, a beam-notation bug, and recovered 8 measures ocr/count.py found missing from OMR extraction, leaving 4 systems disclosed as still needing re-transcription; (2) a same-day pass re-read those 4 systems at barline/notehead zoom, found 3 of them had been geometrically mis-counted (a tie/slur curve mistaken for a second barline, true measure count 171->168), and fully resolved them (0 residual flags); (3) a 4th pass resolved the remaining 33/168 (19.6%, page 2 and Trio/closing sections) by individually vision-checking each flagged measure against the real scan -- first ruling out bar-miscounting (none found, ocr/count.py confirmed scan==declared bar counts everywhere), then fixing 32 genuine OMR content/duration errors (spurious duplicate voices/chords, single misread durations) plus 1 mechanical-rebar leftover artifact (the final measure). check_measure_durations.py now reports 0/168 flagged -- genuinely fully resolved for rhythm/duration balance, though ocr/score_check.py's separate key-signature-metadata-noise and tie/slur-endpoint categories remain open (out of scope for this pass) |
| el-dorado-polka | 0/68 (0%) | Audiveris OMR unusable on 2 of 3 pages (blanket "No target duration" warnings every system, garbled staff split on page 003) -- escalated immediately, fully re-transcribed by local Astra (codex exec) 2027-01-01, rebuild byte-identical, measure-28 ambiguity spot-checked and confirmed genuinely ambiguous (not resolved) |
| picadilly-galop | 3/108 (2.8%) | Audiveris OMR unusable on 2 of 4 pages (blanket "No target duration" warnings every system on pages 003 and 005) -- escalated immediately, fully re-transcribed for those two pages by local Astra (codex exec) 2027-01-01, rebuild byte-identical, measure-1 key/time signature spot-checked against the scan and confirmed; 3 remaining flagged measures (53, 54, 91) are documented intentional short-bar pairs, not errors |
| carnival-march-brillante | 1/178 (0.6%) | Audiveris OMR unusable on all 5 music pages -- page 004 never detected a single staff (failed at SCALE step), pages 003/005/006 logged blanket "No target duration" warnings on every system -- escalated immediately, fully re-transcribed by local Astra (codex exec) 2027-01-01, rebuild byte-identical, key signature (m.1, 3 flats) and Trio key change (m.72-73, 4 flats) both spot-checked and confirmed against the scan; page 004 (mm.76-111, ~20% of the piece) remains a disclosed, NOT independently re-verified reconstruction of a severely blurred scan -- the single remaining flagged measure (178) is an intentional short final bar, not an error |
| belles-of-the-kitchen-galop | 0/121 (0%) | Audiveris OMR unusable on ALL 4 pages (blanket "No target duration" warnings on every system, 27/27 systems, plus internal exceptions on page 005) -- escalated immediately, fully re-transcribed by local Astra (codex exec) 2027-01-01, rebuild byte-identical, blank-Coda-key-signature claim spot-checked and confirmed against the scan; ocr/count.py found an unresolved page-002-system-5 bar-count discrepancy (7 geometric vs 6), likely caused by a repeat-sign barline there but not settled by a follow-up vision recount; no explicit D.C. text found for the Trio-to-Galop return, so this piece plays a single straight-through pass rather than the printed repeat/D.C./go-to-Coda convention |
| friendship-galop | 6/113 (5.3%) | Audiveris OMR unreliable on all 3 music pages -- page 002 was split into two disconnected "movements" at the Introduction/Galop break instead of one sheet, pages 003/004 logged blanket "No target duration for measures" warnings on every system (10/10) -- escalated immediately, fully re-transcribed by local Astra (codex exec) 2027-01-01, rebuild byte-identical, measure-1 key signature (3 flats, E-flat major) and the final D.C. marking's structural target (the Galop's own pickup at m.13, via a segno-like sign) both spot-checked against the scan; all 6 remaining flagged measures (12, 13, 29, 63, 64, 113) are documented intentional short-bar/pickup pairs at section or repeat boundaries, not errors; the shipped MIDI plays all three local repeats but does not expand the final D.C. jump itself -- disclosed as an open interpretive question, not resolved |
| mountain-echo-galop | 9/124 (7.3%) | Audiveris OMR unusable on 2 of 3 music pages (blanket "No target duration" warnings on every system of pages 003/004, page 002 relatively clean) -- escalated immediately, fully re-transcribed by local Astra (codex exec) 2027-01-01, rebuild byte-identical (sha256, rebuilt twice), repeat-barline claim (backward repeat sign before a 1st/2nd ending on page 004) spot-checked and confirmed against the scan; the 9 flagged measures are all independently re-derived as the same documented split-pickup pattern (short closing phrase + short pickup measure completing a repeat), zero unexplained duration discrepancies remain |

| vim-galop | 4/144 (2.8%) | escalated immediately 2027-01-01 (Audiveris OMR unusable on 3 of 4 music pages: page 004 crashed with zero output, pages 003/005 logged blanket "No target duration" on every system) -- fully re-transcribed by local Astra (codex exec), rebuild byte-identical, key-signature scheme (C/G/C/F major) and the first/second-ending repeat location both spot-checked and confirmed against the scan; remaining 4 flagged measures are documented intentional pickup/short bars or a printed rest, not errors; the supplied scan itself ends mid-repeat with no closing double bar/D.C., so the piece is shipped exactly as printed rather than with an invented ending |
| nestor-march | 0/78 (0%) | escalated immediately 2027-01-01 (Audiveris logged blanket "No target duration" warnings across every system of 1 of the piece's 3 pages, split that page into two spurious movements at the Trio, and misread the key signature on every page) -- first Astra attempt's key/time-signature claim (G major cut time -> C major common time) failed a direct scan spot-check and was rejected outright (same failure class as "Our Watch" Galop); a corrected second attempt (D major mm.1-39 -> G major mm.40-78, common time throughout) was independently reproduced byte-for-byte and spot-checked against the scan a second time before merging; one zero-note-measure flag (m.61) and a few minor rhythm/articulation judgment calls remain disclosed but not independently re-verified against the scan |
| off-for-school-galop | 0/80 (0%) | escalated and fixed 2027-01-01 (was 34/80, 42.5% -- Audiveris logged blanket "No target duration" warnings across every system of 2 of the piece's 3 pages) -- fully re-transcribed by local Astra (codex exec), rebuild byte-identical in a fresh venv, the single key change (m.41, F major -> B-flat major, no further change) spot-checked and confirmed against the scan, which also overturned two spurious extra key changes Audiveris's raw output had invented on the final page; matching segno signs at m.9 and m.80 confirmed with no written D.S./D.C./Fine anywhere, so it plays straight through once. Note: the first codex exec attempt for this piece was corrupted by a shared-/tmp-scratch-file race with a concurrent agent's unrelated prompt (see provenance.json's external_review_2027_01_01.operational_note) -- that run was discarded entirely; always write an Astra prompt file to a private path inside the piece's own worktree, never the shared scratch dir |
| mazurka-op-58 | 5/178 (2.8%) | escalated immediately 2027-01-01 (Audiveris logged blanket "No target duration" warnings on 8 of the piece's 9 scanned pages, only the opening page came back clean) -- fully re-transcribed by local Astra (codex exec), no OMR output used at all; rebuilt and matched Astra's own output. The opening key signature (2 sharps) was vision spot-checked against the real scan and THIS PROJECT'S OWN FIRST LOOK initially misread it as 3 sharps -- a tighter crop (avoiding a nearby tuplet-bracket numeral crowding the same region) resolved the discrepancy in Astra's favor; worth remembering for future spot-checks. Also individually scan-confirmed: an intentional unaccompanied bass-only opening (treble rests mm.1-4), a fermata grand-pause full-measure rest at m.8, and a treble rest over an active bass figure at m.51 -- none are dropouts. timing_check.py 177/178 'full' (1 'implicit short', m.6, a documented short/pickup-style measure). 26 of 178 measures carry Astra's own disclosed per-measure confidence notes (dense/ambiguous passages); 3 zero-note-scan flags (mm.55, 147, 151) were not individually re-vision-checked beyond Astra's own review. |

All 8 shipped pieces have now had this review run at least once, and as
of 2027-01-01 6 of them have had Astra's response independently verified
and merged; zachary-taylors-grand-march-polka was added already fully
re-transcribed by Astra at publish time; gramercy-park-polka had ONE of
Astra's claims independently verified and merged while its other claims
were declined (see its row above); mountain-echo-quickstep had its own
Astra attempt rejected outright after a failed scan spot-check and ships
as a plain OMR transcription (see its row above). Keep this table
updated as new pieces get published.

### What to package for Astra

Send the piece's scan pages (the real images, not a description) plus the
current shipped `<slug>-combined.musicxml`, and ask for exactly what
worked both times: "manual visual reading against the scans, validated
programmatically, not OMR" plus a rebuildable script kit (the two
reviews so far arrived as `run.py` + `requirements.txt` + a README
explaining every editorial choice — ask for that shape, it's what made
independent verification possible).

### How to verify what comes back — never merge on trust

Both reviews were merged only after this project independently
reproduced and spot-checked them. Do the same every time:

1. **Rebuild it yourself.** Fresh venv, install the supplied
   `requirements.txt`, run `python run.py`. If it includes unit tests
   (the Climax Galop kit shipped 16), they should pass. Confirm the
   regenerated output hashes match what's in the delivered zip
   (`sha256sum`) — this proves the kit is genuinely reproducible, not
   just a one-off result you're trusting blind.
2. **Pick the single highest-value claim and check it against the real
   scan image yourself**, not the reviewer's own description of it. Crop
   the relevant region, vision-inspect it, and compare directly — e.g.
   for Climax Galop, cropping measure 1 and confirming the printed
   3-flat key signature directly, then confirming the OLD shipped file's
   `music21`-parsed key signature was `None` (0 sharps/flats) in both
   parts. That one check alone was enough to justify the merge.
3. **Re-run this project's own `ocr/check_measure_durations.py` and
   `ocr/timing_check.py` against the new file** and confirm the flagged
   count actually drops, and that any still-flagged measures are ones the
   reviewer's own notes already explain (e.g. an intentional short bar
   paired with a pickup at a section boundary — see below).
4. **Read the reviewer's own notes for explicitly flagged uncertainty**
   and carry those forward honestly into `provenance.json`'s new
   `external_review_replacement_<date>` block (see Argus Galop's and
   Climax Galop's `provenance.json` for the exact shape) — don't present
   a reviewed-by-someone-else transcription as note-perfect just because
   it's a big improvement over what it replaced.

### What these two reviews taught this project to check on its own

You don't need Astra for these — run them yourself on every piece,
new or already-published:

- **Check measure 1's key signature against the real scan image
  directly, every time, even for pieces that already "passed" Audiveris's
  own key-signature detection.** The Climax Galop bug was literally a
  missing key signature (0 sharps/flats where the scan clearly shows 3
  flats) that survived an entire publish-and-review cycle because nobody
  had vision-checked that one specific thing. It's a 30-second check:
  crop the opening system, ask "how many flats/sharps printed here?",
  compare to what `music21` reports for measure 1 of the shipped file.
- **Verify every part/staff has its own time AND key signature inserted
  in the combine script — not just the first one.** The Climax Galop
  bug's root cause (before Astra's full rewrite) was the combine script
  inserting a `<time>` element for the treble part's measure 1 but
  forgetting the bass part's — `ocr/timing_check.py`'s `unknown meter`
  status is the free, automatic way to catch this on every piece.
- **A short/irregular measure right before a Trio, Coda, or other named
  section break is often intentional — a printed short close paired with
  the next section's pickup — not a transcription error.** Both Argus
  Galop and Climax Galop's remaining flagged measures after review are
  exactly this pattern (the two halves sum to a full measure between
  them). Before "fixing" a flagged measure at a section boundary, check
  whether the measures immediately before/after it are pickups/short
  closes on the scan, not just whether the duration check is unhappy.
- **Blanket Audiveris low-confidence warnings across every page of a
  piece is now a standing triage signal**, not just a historical note —
  check it on every already-published piece (see the table above) as
  well as every new one, and prioritize escalation/review accordingly.
- **Count bars from the scan image directly — don't hand-count, use
  `ocr/count.py`.** Contributed alongside the Devil's Blast Galop review
  (2027-01-01) after this project's own agent tried hand-counting bars
  per system to find a Circus-Galop-style missing measure and got it
  wrong 3 times in a row before giving up and escalating honestly.
  `count.py` (needs `numpy` and `Pillow`, both already available in this
  project's environment) detects staff-pair boundaries and barlines
  **geometrically from the raw scan pixels** — no OCR, no pitch reading,
  no OMR output required — and cross-checks the count against the raw
  Audiveris/OMR export's own declared system breaks:
  ```sh
  python3 ocr/count.py scans/002.jpg scans/003.jpg scans/004.jpg --omr interpretations/<slug>/omr --out counts
  ```
  It found the exact real discrepancy (page 004, system 2: 4 real bars,
  Audiveris only saw 3) that this project's own manual attempt couldn't
  pin down. Open `counts/Count.html` afterward for a visual editor (click
  near a line to remove it, click the image to insert a missed divider) —
  read `ocr/count.html`'s own doc comments and
  `interpretations/devils-blast-galop/external-review/COUNTING.md` for
  the full workflow, including how its output feeds `page_check.py`'s
  `--plan`. This is now the project's first-line, Astra-independent
  defense against the "silently missing/fused measure" defect class —
  run it on every new piece before OMR, not just on pieces already
  suspected of a problem.

## 6. Publishing

1. `interpretations/<slug>/` gets: `<slug>.mid` (**not** the old generic
   `transcription.mid` — every piece's MIDI must be named after its own
   slug so a visitor who clicks "download" gets a file that actually says
   what it is, instead of every piece colliding on the same
   `transcription.mid`/`transcription (1).mid`/`transcription (2).mid` in
   their Downloads folder; fixed project-wide 2027-01-01), `provenance.json`
   (full schema per Argus Galop's — don't drop sections), `notes.md` (prose
   version / anything else about the piece), and optionally `omr/*.musicxml`
   per-page exports + the combine script.

   **File-naming convention for downloadable MIDI** (standing rule, not
   per-piece judgment call):
   - Primary, always-present file: `interpretations/<slug>/<slug>.mid`.
     This is the one `player/js/main.js` fetches and the one linked from
     the player page's "Files for this piece" block and `og:audio`/JSON-LD.
   - Repeat-expanded variant (when a piece ships one in addition to the
     plain/written-order MIDI): `interpretations/<slug>/<slug>-repeats-expanded.mid`.
   - A secondary "written, not expanded" MIDI kept alongside an already
     D.C.-expanded primary (rare — e.g. Evening Star March, Winchester
     Storm March-Galop): `interpretations/<slug>/<slug>-written.mid`.
   - Every combine/generation script (`ocr/combine-musicxml*.py`,
     `ocr/combine-climax-galop.py`, `ocr/combine-young-pupils-second-galop.py`)
     must write its OUTPUT using this convention from the start — don't
     write `transcription.mid` and rename afterward, and don't regress a
     future re-run back to the old generic name.
   - Historical external-review/Astra-kit artifacts already sitting under
     `interpretations/<slug>/external-review/` (or `astra-review/`, `out/`,
     `diagnostics/`) keep whatever names they shipped with (e.g.
     `Argus-Galop-written.mid`, `Circus-Galop-written.mid`,
     `Fame-Quickstep-written.mid`) — those are archival records of a
     specific reviewer's delivered kit (sha256-verified against their own
     README), not live site assets, and renaming them would break that
     verification trail for zero benefit since nothing on the live site
     links to them. Only files actually shipped at the piece's own
     `interpretations/<slug>/` root (or referenced by `player/js/main.js`,
     `catalog.json`, or a generated `player/<slug>.html`) follow the
     slug-based convention above.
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

## 7. Player: click-to-seek-and-play (built 2027-01-01)

Clicking anywhere on a rendered measure in `player/js/main.js` now
(re)starts playback from that measure's own position, reusing the existing
WebAudio scheduling path and OSMD cursor machinery rather than inventing a
second system. This is shared by every player page (`main.js` is the one
script all 39+ pages load), so it needed verifying on more than one piece.

**How the click maps to a playback time** (the reverse of the existing
time->cursor walk):

- `buildCursorTimestamps()` already walks the OSMD cursor from start to end
  once at load time, recording each stop's whole-note `RealValue`. It now
  ALSO records, in a `measureStartWholeNotes` map, the first such RealValue
  seen for each printed `MeasureNumber` — same walk, one extra line, not a
  second pass.
- A click resolves to a measure via `findMeasureNumberAtPoint(clientX,
  clientY)`: for each entry in `osmd.GraphicSheet.MeasureList` (one entry
  per measure, across all its staves), union the real `getBoundingClientRect()`
  of each staff's `svgGElement` and test whether the click point falls
  inside (± 4px). This is the same per-measure bbox union the existing
  duration-mismatch highlight already uses, reused rather than duplicated,
  and `getBoundingClientRect()` is in screen pixels already, so no SVG
  user-unit/CTM conversion is needed the way it is for drawing the
  highlight rect itself.
- The matched measure's `measureStartWholeNotes` value, multiplied by
  `osmdSecondsPerWholeNote` (the same per-piece real-tempo constant the
  existing time->cursor sync reads from each piece's own MusicXML —
  see the 2027-01-02 tempo-sync fix above), gives a playback time in
  seconds. `play(seekSeconds)` is called with that value.
- `play(seekSeconds)`: `@avioweave/midi-player`'s `scheduleSong()` has no
  seek/offset option — it always schedules every `song.events` entry at
  `startAt + event.start`. So a seek filters out every event whose `start`
  is before `seekSeconds`, shifts the rest back by `seekSeconds` so the
  earliest kept event starts at offset 0 again, and sets
  `playbackStartCtxTime = startTime - seekSeconds` (not `startTime`) so
  `tick()`'s elapsed-time math keeps reporting position on the FULL
  piece's original timeline — exactly what `updateCursorForElapsed()` and
  the "Finished" check already assume, so cursor sync and the natural-end
  detection keep working unmodified after a seek.
- A click during active playback reuses the existing overlapping-Play-click
  guard (`play()` calls `stop()` first if `scheduledVoices` is already set)
  — restart-from-new-position is the same code path as "Play clicked
  again while already playing," not a second bespoke restart system.
- A shared `advanceCursorTo(targetWholeNotes)` helper (step `cursor.next()`
  until the next stop's RealValue would exceed the target) now backs BOTH
  directions: `updateCursorForElapsed()` (time -> cursor, every animation
  frame) and the immediate cursor jump on a seek click — again to avoid two
  independently-written, driftable implementations of the same stepping
  logic.

**Tested for real** (headless browser, click dispatched at the clicked
measure's real screen coordinates, not simulated): a mid-piece measure
click on Argus Galop (120bpm) started audio within ~0.2s of the expected
computed time (expected 43.0s, first scheduled voice landed at exactly
43.0s after `playbackStartCtxTime`), with the OSMD cursor visibly at that
same measure and zero console errors. Repeated on Comrades Waltz (144bpm,
expected 70.0s, actual 70.0s) and Gramercy Park Polka (112bpm, expected
31.07s, actual ~31.2s — the small gap is the nearest real note-onset at or
after the click point, not drift) to specifically re-confirm the
2027-01-01 tempo-sync fix still holds after this change, since all three
pieces use a different real tempo. Also verified a second click during
active playback (a different, earlier measure) correctly restarts from the
new position rather than layering on top of the old audio.

**Not built, by design**: true per-note resolution. OSMD's DOM structure
makes an individual notehead's own SVG element reachable, but resolving
"was the click within a few px of THIS specific note vs. its neighbor"
reliably across dense chords/beamed groups was judged too fiddly for the
value over per-measure — per the task's own explicit fallback. Revisit if
a future ask specifically wants finer-than-measure seek granularity.

## 8. MusicXML `<lyric>` rendering — verified, not yet needed by any shipped piece

Checked directly (2027-01-01) because none of the 39 currently-published
pieces have printed lyrics to retrofit, but a future vocal-piece
transcription will need to know this without re-deriving it: **OpenSheetMusicDisplay
renders `<lyric>` elements under the staff completely out of the box, with
this project's own default OSMD setup and zero extra code or options.**

Verified by constructing a tiny 4-note MusicXML test file with a `<lyric>`
element (`<syllabic>`/`<text>`) on each note, loading it through
`vendor-osmd.bundle.js` (this repo's actual built OSMD bundle, the same one
`player/js/main.js` uses) with the same `OpenSheetMusicDisplay` options
already used on every player page (`backend: 'svg'`, `drawTitle: false`,
nothing lyric-related set), then rendering and screenshotting it in a real
browser: the syllables appeared correctly positioned under their own
noteheads with no configuration beyond what every player page already has.

**For the next agent transcribing a vocal piece with real printed lyrics**:
just include `<lyric><syllabic>...</syllabic><text>...</text></lyric>`
inside each relevant `<note>` in the combined MusicXML (music21 can attach
lyrics to a `note.Note` via `note.lyric = "..."` before `.write("musicxml")`,
or hand-edit the XML directly) — no change needed to `player/js/main.js`,
`osmd-entry.js`, or the OSMD constructor options. Nothing else to build.

## 9. Per-piece PDF title fonts — `ocr/piece_fonts.json` is the one place to update

`ocr/generate_piece_pdf.py`'s title page uses a per-piece font mapping,
not a hardcoded font name. Full policy + "how to add a new piece-specific
font" checklist: `docs/research/title-fonts-policy.md`. Short version: a
sibling repo, type-workshop (`github.com/lewismoten/type-workshop`), ships
display-font families each literally derived from one specific piece's own
cover lettering. Whenever such a family exists for a piece already in (or
later added to) `catalog.json`, add one line to `ocr/piece_fonts.json`'s
`"fonts"` map pointing that slug at its vendored `.ttf`; every piece
without an entry keeps using `house_font` (today: `ArgusGalopTitle.ttf`,
the universal house style from the PDF rollout in `cb162bd`).
`generate_piece_pdf.py` reads this mapping via `resolve_title_font(slug)`
for BOTH the title's rendered font and the footer credit line's wording —
never map a font to a piece it wasn't literally derived from (e.g. the
`Phonograph` family, from *The Phonograph*'s 1878 cover, stays unmapped;
it must NOT be applied to `circus-galop`, a different cover from the same
collection that isn't even the piece the font came from).

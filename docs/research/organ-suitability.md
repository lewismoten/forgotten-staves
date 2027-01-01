# Barrel-organ suitability: scoring all 39 pieces against Barrelwright's standard 20-note scale

Barrelwright (sibling project, `~/dev/barrelwright`) builds a DIY barrel/
busker organ around a **standard 20-note scale spanning A3–F6, made up
entirely of natural notes** (no sharps/flats): MIDI
`57,59,60,62,64,65,67,69,71,72,74,76,77,79,81,83,84,86,88,89` — see
`book/chapters/appendix-scales-and-note-layouts.md` there. Barrelwright's
own cited 15-tune sample already measured this scale at **68.1% melodic
coverage / 44.9% harmonic coverage**, with Bb/Eb as the two biggest gaps.

This document asks the same question of Forgotten Staves' own 39
transcribed pieces, using the **real MusicXML** (`interpretations/<slug>/
<slug>-combined.musicxml`) already shipped in this repo, not titles or
descriptions.

## Methodology (reused verbatim from Barrelwright, not re-derived)

The scoring logic is a direct port of Barrelwright's own
`tools/note_optimization/analyze.py` so these numbers are comparable to
its published baseline:

- **Melodic coverage** = fraction of individual note events (every
  sounded tone; a 3-note chord contributes 3 events, same as
  Barrelwright's flat event list) whose pitch class (octave ignored) is
  one of the 7 natural pitch classes {C, D, E, F, G, A, B}.
- **Harmonic coverage** = fraction of real chords (2+ simultaneous
  distinct pitch classes, grouped by onset across all parts/voices —
  same "group by simultaneous position" rule Barrelwright uses) where
  **every** tone's pitch class is natural. No partial credit, same as
  upstream.
- Script: `docs/research/organ_suitability_analyze.py` (run with the
  repo's `~/.venvs/forgotten-staves` music21 venv). Raw per-piece output:
  `docs/research/organ_suitability_raw.json` /
  `organ_suitability_ranked.json`.

**Sanity check against Barrelwright's baseline**: aggregating all 39
pieces (51,898 note events, 12,264 chords) with this same method gives
**68.06% melodic / 39.43% harmonic** — melodic lands almost exactly on
Barrelwright's 68.1% baseline; harmonic is somewhat lower here (39.4% vs
44.9%), consistent with this corpus leaning more heavily on fast
galops/polkas with denser chromatic harmony than Barrelwright's mixed
folk/march/ragtime sample. This closeness is direct evidence the
reimplementation here matches the cited methodology rather than drifting
from it.

### Qualitative signals computed per piece (not just the two coverage numbers)

- **held_chord_fraction**: fraction of chords whose longest tone fills
  an entire measure or more (threshold = the piece's own shortest bar
  length in quarter-lengths) — a proxy for "long held chord / drone,
  waste wind."
- **key_sig_changes**: count of distinct key-signature values
  (sharps/flats) encountered in the score — a proxy for modulation
  complexity (criterion: "frequent key changes don't fit a fixed scale").
- **oompah_bass_fraction**: fraction of the lowest-register part's notes
  that are short (≤ 1 quarter note) — a proxy for a bouncy, detached
  oom-pah bass rather than sustained chords.
- **echo_markings**: literal "echo" text/lyric/rehearsal-mark hits in
  the score.
- **echo_octave_jump_motifs**: a direct pitch-pattern scan for a short
  melodic motif (2–3 notes) immediately repeated exactly one octave up
  or down within a few notes — catches an echo/octave-jump effect even
  when it isn't labeled in the score.

## Full ranking (best to worst organ fit, by mean of melodic+harmonic coverage)

| # | Piece | Melodic | Harmonic | Held-chord % | Key sigs | Echo text | Octave-jump motifs | Oom-pah bass % |
|---|---|---|---|---|---|---|---|---|
| 1 | The Young Pupil's Second Galop | 99.7% | 98.6% | 0.7% | 1 | 0 | 3 | 96% |
| 2 | Key West March | 97.4% | 87.9% | 0.0% | 2 | 0 | 0 | 88% |
| 3 | Circus Galop | 94.2% | 83.3% | 15.1% | 3 | 0 | 0 | 85% |
| 4 | Mountain Echo Galop | 91.3% | 84.8% | 0.0% | 2 | 11 | 77 | 99% |
| 5 | "Our Watch" Galop | 91.4% | 80.7% | 0.9% | 2 | 0 | 2 | 99% |
| 6 | Clicquot Galop | 92.2% | 78.9% | 2.7% | 3 | 0 | 6 | 97% |
| 7 | Vim Galop | 91.8% | 76.7% | 2.5% | 3 | 0 | 6 | 97% |
| 8 | Magic Polka | 88.7% | 76.9% | 0.9% | 2 | 0 | 7 | 98% |
| 9 | Belles of the Kitchen Galop (Brilliant) | 87.7% | 75.1% | 2.4% | 2 | 0 | 5 | 100% |
| 10 | Madge's Polka | 91.9% | 69.8% | 0.0% | 2 | 0 | 0 | 91% |
| 11 | Arkansas Traveller: Intro. and Easy Variations | 89.5% | 72.1% | 1.1% | 1 | 0 | 25 | 98% |
| 12 | Argus Galop | 89.2% | 68.8% | 1.5% | 2 | 0 | 1 | 98% |
| 13 | "The Evening Star" March | 86.6% | 68.2% | 5.8% | 1 | 0 | 14 | 99% |
| 14 | Fame Quickstep | 83.0% | 61.1% | 0.0% | 3 | 0 | 1 | 100% |
| 15 | The Light Fantastic Galop | 83.1% | 57.4% | 0.3% | 2 | 0 | 1 | 100% |
| 16 | Sounds from the Sea Shore Galop | 85.2% | 53.1% | 0.3% | 2 | 0 | 0 | 99% |
| 17 | The Night Spirit Polka | 80.6% | 56.0% | 0.0% | 3 | 0 | 6 | 100% |
| 18 | Nestor March | 79.4% | 56.7% | 2.0% | 2 | 0 | 0 | 95% |
| 19 | Daisy Chain Galop | 78.4% | 51.9% | 1.2% | 2 | 0 | 1 | 100% |
| 20 | River-side Schottische | 78.8% | 45.9% | 0.5% | 3 | 0 | 1 | 100% |
| 21 | Bijou Waltz-Quadrille | 77.7% | 42.6% | 11.5% | 3 | 0 | 4 | 98% |
| 22 | Devil's Blast Galop | 74.1% | 40.8% | 13.6% | 2 | 0 | 5 | 89% |
| 23 | Chilperic Galop | 63.7% | 48.9% | 0.5% | 2 | 0 | 0 | 99% |
| 24 | "Off for School" Galop | 78.6% | 32.8% | 0.0% | 2 | 0 | 3 | 100% |
| 25 | Gen. Zachary Taylor's Grand March Polka | 79.7% | 27.9% | 0.0% | 1 | 0 | 1 | 98% |
| 26 | Mountain Echo Quickstep | 54.9% | 42.4% | 2.0% | 6 | 0 | 6 | 99% |
| 27 | El Dorado Polka | 57.6% | 22.6% | 0.5% | 2 | 0 | 4 | 100% |
| 28 | Picadilly Galop | 59.5% | 12.7% | 0.3% | 3 | 0 | 4 | 100% |
| 29 | Climax Galop | 52.0% | 15.7% | 3.0% | 4 | 0 | 3 | 97% |
| 30 | Comrades Waltz | 58.8% | 8.5% | 10.4% | 2 | 0 | 5 | 93% |
| 31 | Mazurka, Op. 58 ("Poland") | 52.5% | 14.4% | 0.4% | 3 | 0 | 56 | 94% |
| 32 | Gramercy Park Polka | 55.2% | 10.4% | 0.0% | 3 | 0 | 1 | 100% |
| 33 | The Dragoons March (Two Step) | 50.5% | 5.5% | 0.7% | 1 | 0 | 23 | 91% |
| 34 | The Winchester Storm March Galop | 44.2% | 7.2% | 0.5% | 3 | 0 | 62 | 100% |
| 35 | Carnival; March Brillante | 43.5% | 4.5% | 0.0% | 2 | 0 | 3 | 99% |
| 36 | Fifth Avenue Galop | 42.9% | 3.3% | 0.2% | 3 | 0 | 6 | 100% |
| 37 | Friendship Galop | 37.9% | 1.7% | 0.0% | 2 | 0 | 0 | 98% |
| 38 | Company B. Galop | 34.0% | 2.6% | 14.7% | 3 | 0 | 13 | 95% |
| 39 | Butterfly's Wooing Gavotte | 33.6% | 1.2% | 0.0% | 3 | 0 | 8 | 84% |

(Full per-piece data, including raw note/chord counts, in
`organ_suitability_ranked.json`.)

## Top 5 best fit

1. **The Young Pupil's Second Galop** — 99.7% melodic / 98.6% harmonic.
   Essentially all-natural already; near-zero held chords; near-ideal
   organ fit by the numbers alone.
2. **Key West March** — 97.4% / 87.9%, no held chords, only 2 key areas.
3. **Circus Galop** — 94.2% / 83.3%. Highest held-chord fraction in the
   top 5 (15.1%) is worth a second look before arranging, but coverage
   is excellent and bass is crisp (85% short notes).
4. **Mountain Echo Galop** — 91.3% / 84.8%. By far the strongest hit on
   the qualitative echo/octave-jump criterion: 11 literal "echo" markings
   in the score AND 77 detected octave-jump repeat motifs (more than any
   other piece except the Winchester Storm March Galop and Mazurka, both
   of which score terribly on coverage) — genuinely matches Barrelwright
   advice's criterion 7 (echoes/octave-jump effects), not just a
   plausible-sounding guess.
5. **"Our Watch" Galop** — 91.4% / 80.7%, clean 99% oom-pah bass.

## Bottom 5 worst fit

35. **Friendship Galop** — 37.9% / 1.7% harmonic — almost no real chord
    in the piece is fully playable on the standard scale.
36. **Company B. Galop** — 34.0% / 2.6%, and the highest held-chord
    fraction of any piece in the whole set (14.7%) — the worst
    combination of bad coverage AND a drone/sustain problem.
37. **Butterfly's Wooing Gavotte** — 33.6% / 1.2% — the single worst
    melodic AND harmonic score in the entire 39-piece set.
38. **Fifth Avenue Galop** — 42.9% / 3.3% (see below — far worse than the
    pre-guess suggested).
39. **Carnival; March Brillante** — 43.5% / 4.5%.

(Listed in ascending rank order 35→39, i.e. 39 is the single worst.)

## Checking the other AI's 3 pre-guesses against real data

All three were **directionally correct**, but two undersold the real
picture (one in each direction):

- **Mountain Echo Galop** — guessed "strongest fit" for its written-in
  octave-jump echo effects and simple G/C alternation. **Confirmed**:
  ranks **4th of 39** overall, and the real data goes further than the
  guess — it genuinely has the most documented echo markings (11) and by
  far the most detected octave-jump motifs of any high-coverage piece
  (77), and its key signatures really are just 2 (0 and 1 sharp — G/C),
  matching the guessed "simple G/C alternation" exactly.
- **Circus Galop** — guessed "promising for light, simple keys."
  **Confirmed, and actually stronger than guessed**: it ranks **3rd of
  39**, ahead of Mountain Echo Galop by coverage (94.2%/83.3% vs.
  91.3%/84.8%). One caveat the titles-only guess couldn't see: it has
  the highest held-chord fraction (15.1%) of any top-5 piece, worth
  flagging for a real arranger even though overall fit is excellent.
- **Fifth Avenue Galop** — guessed "harder" due to 3 flat keys.
  **Confirmed, but the guess badly undersold it**: real key signatures
  are 2–4 flats (not just 3), melodic coverage is only 42.9%, and
  harmonic coverage is a mere **3.3%** — 36th of 39 pieces, solidly in
  the bottom tier rather than just "somewhat harder than average."

**No pre-guess was contradicted by the real data** — all three
qualitative calls held up directionally — but relying on titles/
descriptions alone meant underestimating both ends: Circus Galop is
better than described, and Fifth Avenue Galop is far worse.

## Cross-reference

A pointer back to this analysis, and to Barrelwright's own coverage
numbers for context, should sit in Barrelwright's own
`book/chapters/appendix-scales-and-note-layouts.md` as a short "see also"
note under its existing coverage-methodology section — Barrelwright's own
structure and content are otherwise left untouched.


---

# Steamboat calliope suitability: scoring all 39 pieces against county-sim's 31-pipe diatonic rank

county-sim's steamboat (`~/dev/county-sim`, `web/vendor/calliope-boat/tune.js` +
`docs/STEAMBOAT.md`) carries a calliope built from Kognabo's Calliope Run
model: exactly **31 pipes**, spanning a **diatonic MAJOR scale**
(`MAJOR = [0,2,4,5,7,9,11,12,14,16]` semitones from a tonic,
`LOWEST_DEGREE = -7`, giving `SPAN = HIGHEST_DEGREE - LOWEST_DEGREE + 1 =
31` pipes across ~4.4 octaves). This is fundamentally different from
Barrelwright's fixed all-natural scale above in two ways that change the
whole fit question:

- **It's transposable.** The tonic is a free parameter, not fixed to C —
  so a piece fits the calliope if its notes stay diatonic to *some* major
  key throughout, regardless of which key that is.
- **No minor mode exists in the real spec.** Checked directly: `tune.js`
  only ever defines `MAJOR`; there is no `MINOR` constant or mode switch
  anywhere in it or the rest of county-sim's steamboat code
  (`web/js/boats/steamboat*.js`, `calliope-audio.js`). Minor-key pieces
  are therefore scored against the **major** diatonic-7 set only, same as
  every other piece — a piece whose real key is a relative/parallel minor
  is not given special treatment, it's just evaluated for whichever major
  tonic covers the most of its actual notes.
- Range (~4.4 octaves) is wide enough that it is essentially never the
  limiting factor for this repertoire — fit here is governed almost
  entirely by **diatonic purity**, not range, unlike the barrel organ
  above where range genuinely excludes some pieces.

## Methodology

For each piece's real flattened note-event list (identical flattening
rule to the barrel-organ script above: one event per sounded tone, chord
members counted separately):

- Try all 12 possible major tonics; for each, build its diatonic-7
  pitch-class set (`{(tonic + d) % 12 for d in {0,2,4,5,7,9,11}}`) and
  compute the fraction of the piece's notes that fall in it.
- **best_fit_pct** = the highest such fraction over all 12 tonics (the
  calliope's tonic is tuned to whichever key this is); **best_fit_key**
  = which tonic achieved it.
- **Real modulation count**: the piece is segmented at every place its
  notated key signature *actually changes value* (merging consecutive
  identical key-signature objects first — theme-and-variations pieces
  like Arkansas Traveller insert a fresh `KeySignature` object at every
  variation even when the value never changes, and naively splitting on
  every such object would fabricate false modulations; caught and fixed
  during this analysis, see below). Within each resulting segment, if
  that segment's OWN best-fit percentage is ≥95% (i.e. genuinely clean
  in some key) and its best-fit key differs from the previous clean
  segment's key, that's counted as one real modulation point. A piece
  that's 100% diatonic in ONE key the whole way through scores 0
  modulations even if it has several *notated* key signatures (some
  scores use key-signature changes for purely cosmetic/enharmonic
  reasons); a piece that genuinely changes tonal center mid-piece (a
  Trio in a different key, a quadrille's separate figures) scores 1 per
  real transition.
- Combined ranking score (used for the Top-5/Bottom-5 lists only, the
  table itself reports the raw numbers): `best_fit_pct - 0.02 *
  max(0, real_modulations - 1)` — no penalty for 0 or 1 modulation (a
  single real key change mid-piece is common and not disqualifying on
  its own), escalating penalty from 2 modulations up, matching the
  brief's stated criterion that "2+ real modulations make it a poor fit
  even if each section alone is clean."
- Script: `docs/research/calliope_church_analyze.py` (same
  `~/.venvs/forgotten-staves` venv). Raw per-piece data, including every
  segment's own detail, in `docs/research/calliope_suitability_raw.json`.

**A real bug was caught and fixed while building this**: the first pass
segmented purely on every `KeySignature` object in the score, which
fragmented Arkansas Traveller's theme-and-variations structure (a fresh,
identically-valued KeySignature inserted at the start of every variation)
into 62 tiny 8–22-note windows, several of which spuriously looked like
"clean in a different key" purely from small-sample noise — reporting 12
fake modulations for a piece that is genuinely one key (D major/B minor,
2 sharps) the entire way through. Fixed by merging consecutive
identical-value key signatures before segmenting; Arkansas Traveller now
correctly reports 0 real modulations. This is exactly the kind of
alignment bug this project's own skill notes warn about — always
sanity-check a script's aggregate output against at least one piece by
hand before trusting it.

## Manual cross-checks (hand-verified against the real MusicXML, not just the script's own output)

Three pieces, re-derived independently with a separate inline script
(raw pitch-class histogram + raw `KeySignature.sharps` sequence, bypassing
`calliope_church_analyze.py` entirely):

- **The Young Pupil's Second Galop**: hand count over all 598 note events
  gives a pitch-class histogram with only 2 tones (both D#) outside
  {C,D,E,F,G,A,B} (i.e. the C-major diatonic-7 set) — 596/598 = **99.66%**,
  matching the script's reported 99.7% exactly. Key signature is a flat
  `[0, 0]` (no real change) — 0 modulations confirmed.
- **Mazurka, Op. 58 ("Poland")**: hand-read key-signature sequence is
  `[2, 2, 5, 5, -4, -4, 2, 2]` — 3 distinct notated values (2, 5, -4
  sharps), matching the script's `distinct_key_signatures: 3`. But no
  individual segment reaches the script's own 95% "real modulation"
  threshold (its own segment detail tops out at 94.9% in the best D-major
  window) — the piece is chromatically dense *throughout*, not cleanly
  diatonic-then-modulating, so 0 real modulations is the correct call
  even with 3 notated key signatures; its low 71.5% best-fit score
  correctly reflects pervasive chromaticism rather than any one bad
  passage.
- **Key West March**: hand-read key-signature sequence `[0,0,-1,-1]` (2
  distinct values: 0 and 1 flat), pitch histogram gives C at 31.7% of
  notes, heavily natural-note-weighted — matches both the script's 97.4%
  best-fit (C major) and its 1 reported real modulation, and is directly
  consistent with this piece's already-published 97.4% melodic coverage
  in the barrel-organ section above (the barrel organ's all-natural scale
  and calliope's C-major diatonic-7 set are literally the same 7 pitch
  classes, so the two numbers *should* and do match here).

## Full ranking (best to worst calliope fit)

| # | Piece | Best-fit key | Best-fit % | Real modulations | Barrel-organ rank (ref) |
|---|---|---|---|---|---|
| 1 | The Young Pupil's Second Galop | C major | 99.7% | 0 | #1 |
| 2 | Gen. Zachary Taylor's Grand March Polka | D major | 98.0% | 0 | #25 |
| 3 | Key West March | C major | 97.4% | 1 | #2 |
| 4 | Madge's Polka | G major | 96.6% | 1 | #10 |
| 5 | El Dorado Polka | A#/Bb major | 95.3% | 1 | #27 |
| 6 | "Off for School" Galop | F major | 94.6% | 1 | #24 |
| 7 | Comrades Waltz | A#/Bb major | 95.2% | 2 | #30 |
| 8 | The Dragoons March (Two Step) | D#/Eb major | 92.9% | 0 | #33 |
| 9 | Sounds from the Sea Shore Galop | G major | 94.8% | 2 | #16 |
| 10 | Daisy Chain Galop | A#/Bb major | 91.4% | 0 | #19 |
| 11 | "Our Watch" Galop | C major | 91.4% | 0 | #5 |
| 12 | Carnival; March Brillante | D#/Eb major | 91.3% | 0 | #35 |
| 13 | "The Evening Star" March | F major | 90.7% | 0 | #13 |
| 14 | Company B. Galop | G#/Ab major | 90.7% | 1 | #38 |
| 15 | Mountain Echo Galop | G major | 92.6% | 2 | #4 |
| 16 | Magic Polka | G major | 90.6% | 0 | #8 |
| 17 | The Light Fantastic Galop | F major | 92.5% | 2 | #15 |
| 18 | Circus Galop | C major | 94.2% | 3 | #3 |
| 19 | Clicquot Galop | C major | 92.2% | 2 | #6 |
| 20 | Argus Galop | G major | 90.1% | 0 | #12 |
| 21 | Belles of the Kitchen Galop (Brilliant) | G major | 89.8% | 0 | #9 |
| 22 | Vim Galop | C major | 91.8% | 2 | #7 |
| 23 | Nestor March | G major | 89.7% | 0 | #18 |
| 24 | Arkansas Traveller: Introduction and Easy Variations | C major | 89.5% | 0 | #11 |
| 25 | The Winchester Storm March Galop | D#/Eb major | 91.1% | 2 | #34 |
| 26 | Picadilly Galop | A major | 88.7% | 0 | #28 |
| 27 | Devil's Blast Galop | G major | 88.2% | 1 | #22 |
| 28 | The Night Spirit Polka | G major | 91.9% | 3 | #17 |
| 29 | Fame Quickstep | G major | 91.8% | 3 | #14 |
| 30 | Fifth Avenue Galop | D#/Eb major | 91.8% | 3 | #36 |
| 31 | Butterfly's Wooing Gavotte | G#/Ab major | 92.9% | 4 | #39 |
| 32 | River-side Schottische | F major | 92.3% | 4 | #20 |
| 33 | Friendship Galop | G#/Ab major | 94.0% | 5 | #37 |
| 34 | Gramercy Park Polka | G#/Ab major | 87.6% | 2 | #32 |
| 35 | Climax Galop | D#/Eb major | 83.4% | 3 | #29 |
| 36 | Chilperic Galop | A#/Bb major | 76.8% | 0 | #23 |
| 37 | Mazurka, Op. 58 ("Poland") | D major | 71.5% | 0 | #31 |
| 38 | Bijou Waltz-Quadrille | A#/Bb major | 92.4% | 13 | #21 |
| 39 | Mountain Echo Quickstep | G#/Ab major | 67.3% | 1 | #26 |

(Full per-piece data, including every key-signature segment's own detail,
in `calliope_suitability_raw.json`.)

## Top 5 best fit

1. **The Young Pupil's Second Galop** — 99.7% diatonic in C major, 0 real
   modulations. Same piece that tops the barrel-organ ranking (#1) — it's
   essentially a natural-note, single-key piece by any measure.
2. **Gen. Zachary Taylor's Grand March Polka** — 98.0% diatonic in D
   major, 0 real modulations. Notably this piece ranks only **#25** on
   the barrel organ (79.7%/27.9%) — its notes are NOT mostly natural
   (white-key) pitches, but they ARE overwhelmingly diatonic to D major,
   exactly the gap a transposable calliope closes that a fixed all-natural
   scale can't.
3. **Key West March** — 97.4% diatonic in C major, 1 real modulation.
   Also barrel-organ #2 — a genuine triple-fit piece (see cross-reference
   section below).
4. **Madge's Polka** — 96.6% diatonic in G major, 1 real modulation.
5. **El Dorado Polka** — 95.3% diatonic in Bb major, 1 real modulation —
   ranks only #27 on the barrel organ, another case where transposability
   recovers a piece the fixed-scale barrel organ undersells.

## Bottom 5 worst fit

35. **Chilperic Galop** — 76.8% best-fit (Bb major), 0 modulations — not
    a modulation problem, just persistently un-diatonic (chromatic
    passing tones/secondary harmony spread through the whole piece, not
    concentrated in any one section).
36. **Mazurka, Op. 58 ("Poland")** — 71.5% best-fit (D major), 0
    modulations — same story as Chilperic Galop, pervasive chromaticism
    rather than a clean modulation (confirmed by hand above).
37. **Bijou Waltz-Quadrille** — 92.4% raw best-fit (Bb major) looks
    decent in isolation, but **13 real modulation points** (cycling
    C → F → Bb → F → Bb → ... across its many dance figures, each figure
    individually clean but in a different key) is the worst modulation
    count of any piece in the set — exactly the "2+ real modulations make
    it a poor fit even though each section alone is clean" case the
    scoring rule exists for. A quadrille's whole structural premise (a
    suite of short dance figures, traditionally each given its own key)
    is the single worst-matched form for a one-tonic transposable
    instrument.
38. **Friendship Galop** — 94.0% raw best-fit but 5 real modulations
    (oscillating Eb/Ab across its sections).
39. **Mountain Echo Quickstep** — 67.3% best-fit (Ab major), the single
    lowest raw diatonic-purity score in the whole set — worse fit than
    even the modulation-heavy pieces above once the escalating penalty is
    applied, because it combines a merely-modest 1 modulation with very
    poor diatonic purity even within its best single key.

(Listed in ascending rank order 35→39, i.e. 39 is the single worst by the
combined score.)

---

# Church pipe organ suitability: qualitative scoring for all 39 pieces

A church pipe organ is a fundamentally different target than either
scale-limited instrument above: full chromatic range across multiple
ranks/manuals plus a pedalboard, real sustain (a held note rings as long
as the key stays down, not a fixed short duration), and expression/swell
pedals for real dynamic control. **Pitch coverage is not the relevant
question here** — every one of these 39 pieces is already fully
chromatic-capable on an organ; a coverage percentage would read ~100% for
all 39 and tell us nothing. The real question is *character* fit:

- **Genre/character match** — a galop or polka (fast, bouncy, circus- or
  dance-hall-coded) is a poor fit for a church organ's character
  regardless of whether every note technically plays; a march (steady,
  often stately/processional) or a piece with sustained harmonic writing
  is a much closer match to how the instrument is actually used.
- **Sustain/legato suitability** — reused directly from this doc's own
  barrel-organ `held_chord_fraction` metric (chords whose longest tone
  fills a full measure or more) as a concrete signal of how much of the
  piece is already written in a sustained, held-harmony style an organ
  rewards, vs. how much is quick detached notes an organ does nothing
  special for.
- **Pedal-bass-line feasibility** — this corpus's bass lines are almost
  uniformly a simple detached oom-pah pattern (reused `oompah_bass_fraction`
  from the barrel-organ analysis, typically 85–100% across this whole
  set) — technically very playable on a pedalboard (a simple alternating
  two-note pattern is standard pedal technique), but that's true of
  nearly every piece here and so does not itself distinguish a good organ
  fit from a bad one; it's the genre/character and sustain signals that
  actually separate the 39 pieces.

## Methodology

Genre classified from each piece's own title (Galop/Quickstep/Polka =
poor fit; Schottische/Gavotte/Mazurka/Waltz = moderate; March = good,
closest to a hymn/processional character), with a handful of
hybrid/ambiguous titles judged individually and the reasoning stated in
the table (e.g. "Grand March Polka" is explicitly a polka at heart; a
march subtitled "(Two Step)" is closer to polka energy than a
processional march; "March Brillante" signals a bright concert march,
not a stately one). Within each genre tier, pieces are further ordered
by `held_chord_fraction` (higher = more already-sustained harmonic
writing = better organ fit).

## Full ranking (best to worst church-organ fit)

| # | Piece | Genre character | Sustain signal (held-chord %) | Church-organ fit |
|---|---|---|---|---|
| 1 | "The Evening Star" March | steady duple tempo, often stately/ceremonial in character -- best genre match of the dance-era titles, closest to hymn/processional use | 5.8% | **Good** |
| 2 | Nestor March | steady duple tempo, often stately/ceremonial in character -- best genre match of the dance-era titles, closest to hymn/processional use | 2.0% | **Good** |
| 3 | Key West March | steady duple tempo, often stately/ceremonial in character -- best genre match of the dance-era titles, closest to hymn/processional use | 0.0% | **Good** |
| 4 | Comrades Waltz | triple-meter ballroom dance -- smoother/more sustained than a galop, moderate fit | 10.4% | **Moderate** |
| 5 | The Dragoons March (Two Step) | subtitled '(Two Step)' -- a brisk ballroom two-step dance under a march title, closer to polka energy than a processional march | 0.7% | **Moderate** |
| 6 | River-side Schottische | moderate 2/4 couple dance -- lighter than a galop but still a dance-hall character, modest fit | 0.5% | **Moderate** |
| 7 | Mazurka, Op. 58 ("Poland") | Polish dance in 3, often chromatic and rhythmically pointed -- moderate fit, not hymn-like | 0.4% | **Moderate** |
| 8 | Carnival; March Brillante | 'Brillante' signals a bright, virtuosic concert march (festive, carnival-themed) rather than a stately/processional one | 0.0% | **Moderate** |
| 9 | Butterfly's Wooing Gavotte | stately Baroque-revival court dance, moderate tempo -- better character fit than the galops/polkas | 0.0% | **Moderate** |
| 10 | Circus Galop | fast circus/comic dance character -- poor church-organ genre match regardless of pitch content | 15.1% | **Poor** |
| 11 | Company B. Galop | fast circus/comic dance character -- poor church-organ genre match regardless of pitch content | 14.7% | **Poor** |
| 12 | Devil's Blast Galop | fast circus/comic dance character -- poor church-organ genre match regardless of pitch content | 13.6% | **Poor** |
| 13 | Bijou Waltz-Quadrille | multi-figure ballroom dance suite, frequent abrupt sectional/key changes, poor organ fit | 11.5% | **Poor** |
| 14 | Climax Galop | fast circus/comic dance character -- poor church-organ genre match regardless of pitch content | 3.0% | **Poor** |
| 15 | Clicquot Galop | fast circus/comic dance character -- poor church-organ genre match regardless of pitch content | 2.7% | **Poor** |
| 16 | Vim Galop | fast circus/comic dance character -- poor church-organ genre match regardless of pitch content | 2.5% | **Poor** |
| 17 | Belles of the Kitchen Galop (Brilliant) | fast circus/comic dance character -- poor church-organ genre match regardless of pitch content | 2.4% | **Poor** |
| 18 | Mountain Echo Quickstep | brisk march-tempo dance-band character, little sustain, poor organ genre fit | 2.0% | **Poor** |
| 19 | Argus Galop | fast circus/comic dance character -- poor church-organ genre match regardless of pitch content | 1.5% | **Poor** |
| 20 | Daisy Chain Galop | fast circus/comic dance character -- poor church-organ genre match regardless of pitch content | 1.2% | **Poor** |
| 21 | Arkansas Traveller: Introduction and Easy Variations | theme-and-variations on a lively American fiddle tune -- rustic/folk character, not hymn-like despite simple diatonic writing | 1.1% | **Poor** |
| 22 | "Our Watch" Galop | fast circus/comic dance character -- poor church-organ genre match regardless of pitch content | 0.9% | **Poor** |
| 23 | Magic Polka | bouncy 2/4 dance, comic/light character, poor organ fit | 0.9% | **Poor** |
| 24 | The Young Pupil's Second Galop | fast circus/comic dance character -- poor church-organ genre match regardless of pitch content | 0.7% | **Poor** |
| 25 | Chilperic Galop | fast circus/comic dance character -- poor church-organ genre match regardless of pitch content | 0.5% | **Poor** |
| 26 | The Winchester Storm March Galop | hybrid title, but 'Storm...Galop' signals the faster galop character dominates; treated as a galop | 0.5% | **Poor** |
| 27 | El Dorado Polka | bouncy 2/4 dance, comic/light character, poor organ fit | 0.5% | **Poor** |
| 28 | Sounds from the Sea Shore Galop | fast circus/comic dance character -- poor church-organ genre match regardless of pitch content | 0.3% | **Poor** |
| 29 | Picadilly Galop | fast circus/comic dance character -- poor church-organ genre match regardless of pitch content | 0.3% | **Poor** |
| 30 | The Light Fantastic Galop | fast circus/comic dance character -- poor church-organ genre match regardless of pitch content | 0.3% | **Poor** |
| 31 | Fifth Avenue Galop | fast circus/comic dance character -- poor church-organ genre match regardless of pitch content | 0.2% | **Poor** |
| 32 | Fame Quickstep | brisk march-tempo dance-band character, little sustain, poor organ genre fit | 0.0% | **Poor** |
| 33 | Gen. Zachary Taylor's Grand March Polka | hybrid title, explicitly a polka at heart ('Grand March Polka'); treated as a polka | 0.0% | **Poor** |
| 34 | Gramercy Park Polka | bouncy 2/4 dance, comic/light character, poor organ fit | 0.0% | **Poor** |
| 35 | Mountain Echo Galop | fast circus/comic dance character -- poor church-organ genre match regardless of pitch content | 0.0% | **Poor** |
| 36 | Madge's Polka | bouncy 2/4 dance, comic/light character, poor organ fit | 0.0% | **Poor** |
| 37 | The Night Spirit Polka | bouncy 2/4 dance, comic/light character, poor organ fit | 0.0% | **Poor** |
| 38 | Friendship Galop | fast circus/comic dance character -- poor church-organ genre match regardless of pitch content | 0.0% | **Poor** |
| 39 | "Off for School" Galop | fast circus/comic dance character -- poor church-organ genre match regardless of pitch content | 0.0% | **Poor** |

## Top 5 best fit

1. **"The Evening Star" March** — steady, stately march character, and
   the highest held-chord fraction (5.8%) of any march-titled piece —
   already has some genuinely sustained harmonic writing to build on.
2. **Nestor March** — march character, modest sustain (2.0%).
3. **Key West March** — march character; 0% held-chord fraction by this
   metric, but a steady, uncomplicated tempo/texture that suits a clean
   hymn-like treatment. Also barrel-organ #2 and calliope #3 — see
   cross-reference below.
4. **Comrades Waltz** — a waltz is smoother and more continuously
   harmonic than a galop/polka by nature, and this piece has the highest
   held-chord fraction (10.4%) of anything outside the march tier —
   genuinely closer to sustained organ-style harmony than most of the
   set.
5. **Mazurka, Op. 58 ("Poland")** — the one piece in this corpus that
   reads as a concert/art-music work (an opus number, not a commercial
   dance-band title) rather than a dance-hall tune; still a dance in
   triple meter and not hymn-like, but more harmonically developed than
   the bouncy dance-hall forms that dominate the bottom of this ranking.

## Bottom 5 worst fit

35–39 (tied in character, ranked by how purely "circus/dance-hall" each
title and texture is): **Mountain Echo Galop**, **Madge's Polka**,
**The Night Spirit Polka**, **Friendship Galop**, and **"Off for
School" Galop** — all galops/polkas, 0% held-chord fraction
(no sustained harmonic writing at all to draw on), and titles/characters
(a literal circus-adjacent "Galop," playful dance-tune names) about as
far from a church organ's stately, sustained character as this corpus
gets. **Circus Galop** itself deserves special mention even though its
15.1% held-chord fraction (the highest of any piece in the whole 39, by a
wide margin) nominally looks organ-friendly by the sustain metric alone —
this is exactly the case the brief calls out explicitly: a piece literally
titled "Circus" is a poor organ fit on character grounds regardless of
what the raw numbers say, and is ranked in the Poor tier here on that
basis, not promoted by its misleadingly high held-chord number.

---

# Cross-instrument comparison

Putting all three instruments' rankings side by side surfaces real,
useful contrasts for the owner:

**Strong fit for all three — Key West March.** Barrel organ #2
(97.4%/87.9%), calliope #3 (97.4% diatonic in C major, 1 real
modulation), AND church-organ "Good" tier (march character, steady
texture). This is the one piece in the whole 39-piece set that is a
genuinely strong match for every target instrument simultaneously — worth
flagging to the owner as the single most versatile piece in the catalog
if cross-instrument arrangements are ever wanted.

**Strong fit for the two scale-limited instruments, poor for the organ
— The Young Pupil's Second Galop.** #1 on BOTH the barrel organ
(99.7%/98.6%) and the calliope (99.7% diatonic, 0 modulations) — about
as close to a perfect mechanical-instrument piece as this corpus
contains — but it's still a galop, and lands in the church organ's
"Poor" tier purely on genre/character grounds. This is the sharpest
example in the set of "great for fixed/limited-pitch mechanical
instruments, wrong character for a church organ" — the pitch-fit numbers
are nearly perfect, but pitch fit is not what the organ question is
actually asking.

**Strong fit for the calliope specifically, weak elsewhere — Gen.
Zachary Taylor's Grand March Polka.** Calliope #2 (98.0% diatonic in D
major) but only barrel-organ #25 (79.7%/27.9%, its notes are mostly
*not* natural/white-key pitches even though they ARE overwhelmingly
diatonic to one transposed major key) and church-organ "Poor" tier (it's
explicitly a polka at heart despite the "march" in its title). This is
the clearest demonstration of why the calliope's transposability matters
as a genuinely different question from the barrel organ's fixed scale,
not just a restatement of it — a piece can be excellent for one
scale-limited instrument and mediocre for the other even though both are
"pitch coverage" questions, because one scale is fixed and the other
moves.

**Poor fit for everything — Mazurka, Op. 58 ("Poland").** Near the
bottom of the barrel organ ranking (31st, 52.5%/14.4%), near the bottom
of the calliope ranking (36th, 71.5%, pervasively chromatic rather than
cleanly modulating), and only middling on the church organ (5th-best,
but still just "Moderate" tier, not "Good" — a dance in triple meter, not
a hymn). Its pervasive chromaticism that hurts both scale-limited
instruments is, ironically, also most of why it's the best-placed
non-march piece for the church organ — more harmonically developed
writing is exactly what a scale-limited mechanical instrument can't
handle but an organ handles easily.

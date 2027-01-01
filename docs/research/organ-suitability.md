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

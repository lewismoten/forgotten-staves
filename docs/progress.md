# Progress

Honest done/design-only/unverified tracking, same convention as the
Barrelwright project. Nothing in this file should claim something works
unless it's been actually run and checked.

## Done

- Repository scaffold: README, LICENSE (MIT), this file,
  `docs/research/sources.md` for citations.
- **First real piece through the full pipeline: "Argus Galop" (Ethelbert
  Baron, 1874).**
  - Found on Internet Archive (`loc-american-sheet-mus-2023820085-argus-galop`,
    Library of Congress "Music for the Nation" collection, mirrored by the
    Hessel Digital Library). Searched and found no IMSLP page, no Mutopia
    entry, no modern re-engraving for sale, no recording or performance
    video for this specific piece — see
    `interpretations/argus-galop/provenance.json`'s `obscurity_check`.
  - Confirmed public domain: 1874 publication (printed copyright notice on
    the scan itself), decades before the 1929 US bright-line cutoff.
  - Ran real OMR with Audiveris 5.7.0 (`docs/research/omr-tool-choice.md`
    has the full reasoning), batch mode, against the 4 music pages of the
    scan (the 5th page is the title cover, no notation).
  - Reviewed the OMR output at a **structural** level (section labels,
    measure counts, key/time signature) against the actual scanned pages,
    and spot-checked pitch density in one page programmatically. Did
    **not** hand-verify every pitch/rhythm in the ~110 measures — the
    piece is dense, chorded, and syncopated, and Audiveris's own step log
    flagged real rhythm uncertainty in a meaningful share of it. All of
    that is documented plainly in `provenance.json`'s `human_review`
    section, including exactly which measures are flagged and why. This is
    a genuine, reviewed, best-effort transcription with known rough edges,
    not a note-perfect edition and not an unreviewed guess presented as
    fact.
  - Exported as `interpretations/argus-galop/transcription.mid` (2 parts,
    1057 notes, ~94 seconds, 2/4, one sharp).
- **Web player**: `player/index.html` + `player/js/*.js`.
  - A from-scratch JS Standard MIDI File parser (`js/midi-parser.js`) — no
    external MIDI library, reads the real bytes of `transcription.mid`.
  - A from-scratch WebAudio synthesizer (`js/synth.js`) — additive
    harmonics + per-note envelope, an original instrument design for this
    project, citing its technique sources (see that file's header).
  - A simplified real-glyph score renderer (`js/score-render.js`) — draws
    an actual treble+bass staff using real Bravura/SMuFL vector glyphs
    (`player/assets/music-symbols/`, copied from this repo's own
    `add-music-symbols` branch, not merged into `main`), positioned by
    each note's real pitch, with a playback cursor.
  - **Verified end to end in a headless browser**: page loads with zero
    console errors, status line confirms the MIDI parsed correctly (2
    parts, 1057 notes, 93.7s, 10080 ticks/beat matching the file), the
    score renders 1057 note elements (matching the parsed note count), and
    clicking Play creates exactly 7399 real `AudioContext.createOscillator()`
    nodes (1057 notes × 7 harmonics/note) and 8457 real `createGain()`
    nodes (1057 note-envelope gains + 7399 per-harmonic gains + 1 master) —
    counted by instrumenting the real `AudioContext.prototype` methods, not
    inferred from code reading.

## In progress / known gaps (said plainly, not implied away)

- **Pipeline count: one piece.** Everything above — OMR tool choice,
  review process, MIDI export, player — has only been run end-to-end for
  "Argus Galop." The code is written generically (the player's parser and
  synth don't hard-code this piece's notes), but nothing here should be
  read as "the pipeline handles arbitrary pieces" until a second piece has
  actually gone through it.
- **Score rendering is simplified, not a full engraving.** Horizontal
  spacing is proportional to real time, not rhythm-aware engraving
  spacing — dense 16th-note passages visually crowd noteheads even though
  the underlying audio timing is correct. No beaming, stems, slurs,
  dynamics, or lyrics are drawn. See `player/README.md`'s "Known
  simplifications" for the full list.
- **Da Capo not expanded.** The source's final "Galop D.C." direction
  (repeat the Galop section) is not expanded in the MIDI or the renderer;
  both play the piece through once.
- **Richer synthesis reviewed but not built.** Three real, more
  sophisticated prior-art references were reviewed while building
  `js/synth.js` — `gamemaker-sandbox-engine`'s OPL2/YM3812 FM chip
  emulator, `shoomis-soundtrack`'s full MIDI-playback framework
  (parsing + instrument remapping + sampled/waveform-fallback synthesis),
  and Kaylee's `bworlds` (`kognabo/bworlds`, `develop` branch,
  `apps/web/src/procedural-music-audio-sink.ts`: dual oscillators, vibrato,
  filtered noise transients, EQ, panning, reverb send) — but this pass
  shipped the simpler additive-harmonics instrument instead of adopting
  any of them. A richer instrument graph (filtered transients, reverb, a
  second oscillator layer) is a reasonable next step, not done here.
- A real comparison of OMR tools (Audiveris vs. others, e.g. Oemer) against
  actual period scans — tool choice for this first pass was researched
  (`docs/research/omr-tool-choice.md`) but not benchmarked against a
  second tool on the same source material.
- Any automated pre-1929 PD-date verification tooling (currently manual
  per-piece, same as Barrelwright's accompaniment catalog).
- Feedback loop back into Barrelwright (Lewis reviews candidates here
  first, per his own stated workflow — nothing gets pulled into
  Barrelwright automatically).
- No Tesseract OCR language pack installed for Audiveris's text-OCR step
  (`TEXTS`) — fine for this instrumental piece, a real gap for any future
  piece with sung lyrics under the staff.

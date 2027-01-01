# Forgotten Staves web player

Loads `interpretations/argus-galop/transcription.mid` (currently the only
piece this pipeline has produced - see `docs/progress.md`), parses the raw
MIDI bytes itself in JS (`js/midi-parser.js` - no native `<embed>`/plugin,
browsers don't play `.mid` natively anymore), plays it with a real WebAudio
synthesizer of this project's own design (`js/synth.js`), and renders it as
an actual staff (`js/score-render.js`) using real SMuFL/Bravura vector
glyphs from `assets/music-symbols/`, not a canned "now playing" graphic.

## Run it

Any static file server works (the browser's `fetch()` of `transcription.mid`
and the glyph SVGs needs `http://`, not `file://`, for CORS reasons):

```sh
cd forgotten-staves
python3 -m http.server 8934
# open http://localhost:8934/player/index.html
```

## Files

- `index.html` — the page: Play/Stop controls, status line, the score
  container, and provenance links.
- `js/midi-parser.js` — a small standalone Standard MIDI File reader
  (variable-length deltas, running status, tempo map, note on/off pairing).
  No external MIDI library.
- `js/synth.js` — the synthesizer. See that file's own header comment for
  full citations; short version: additive-harmonics oscillators + a GainNode
  envelope per note, a technique informed by `shoomis-soundtrack`'s WebAudio
  fallback path and sample-generator, with a from-scratch harmonic/envelope
  profile designed for this piece (not copied from shoomi, from any OPL2
  chip patch, or from bworlds' instrument graph — all three were reviewed as
  prior art and are cited in the file, only one technique was actually used).
- `js/score-render.js` — draws a simplified (not fully engraved) grand staff:
  real gClef/fClef/noteheadBlack/accidentalSharp/accidentalNatural glyphs
  from `assets/music-symbols/`, positioned by each note's actual pitch via a
  diatonic-step calculation, with a red cursor that tracks playback time.
- `js/main.js` — fetches the MIDI file, wires the parser → renderer → synth,
  and handles the Play/Stop buttons.
- `assets/music-symbols/` — 253 real Bravura-derived SMuFL glyphs (SIL OFL
  1.1), copied from this repo's own `add-music-symbols` branch (not merged
  into `main` — see that branch's own commit for the extraction toolkit).
  That folder's `README.md` explains the coordinate convention this
  renderer relies on (1 staff space = 250 SVG units, positive Y down).

## Known simplifications (see docs/progress.md for the authoritative list)

- Horizontal note spacing is proportional to real time, not proper
  rhythm-aware engraving spacing — dense 16th-note passages can visually
  crowd noteheads together even though the audio timing is correct.
- No beaming, stems, slurs, dynamics, or lyrics are drawn.
- The Da Capo repeat printed on the final page of the source scan
  ("Galop D.C.") is not expanded in either the MIDI or this renderer —
  both play the piece through once.
- Richer synthesis (FM chip emulation, filtered noise transients, reverb)
  was reviewed as prior art but not built — see `js/synth.js`'s header.

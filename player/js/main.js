// Wires together midi-parser.js, synth.js and score-render.js for
// interpretations/argus-galop/transcription.mid. This is deliberately a
// single fixed piece for now (see docs/progress.md) - the player's code is
// written generically against "parts/notes" but only one piece has been run
// through the full pipeline so far.

const MIDI_URL = '../interpretations/argus-galop/transcription.mid';
const GLYPH_ASSET_BASE = 'assets/music-symbols';
const GLYPH_IDS = ['gClef', 'fClef', 'noteheadBlack', 'accidentalSharp', 'accidentalNatural'];

let audioCtx = null;
let synth = null;
let renderer = null;
let parsedMidi = null;
let playbackStartCtxTime = null;
let rafHandle = null;

function setStatus(text) {
  document.getElementById('status').textContent = text;
}

async function loadAndRender() {
  setStatus('Fetching transcription.mid…');
  const res = await fetch(MIDI_URL);
  if (!res.ok) throw new Error('Could not fetch MIDI file: ' + res.status);
  const buf = await res.arrayBuffer();

  setStatus('Parsing MIDI…');
  parsedMidi = parseMidi(buf);
  document.getElementById('meta').textContent =
    `${parsedMidi.parts.length} part(s), ${parsedMidi.parts.reduce((n, p) => n + p.notes.length, 0)} notes, ` +
    `${parsedMidi.durationSeconds.toFixed(1)}s, ${parsedMidi.ticksPerBeat} ticks/beat`;

  setStatus('Loading notation glyphs…');
  const glyphs = await loadGlyphs(GLYPH_ASSET_BASE, GLYPH_IDS);

  renderer = new ScoreRenderer(document.getElementById('score'), glyphs);
  renderer.render(parsedMidi.parts);

  setStatus('Ready.');
  document.getElementById('play').disabled = false;
}

function play() {
  if (!audioCtx) audioCtx = new (window.AudioContext || window.webkitAudioContext)();
  if (audioCtx.state === 'suspended') audioCtx.resume();
  if (!synth) synth = new ForgottenStavesSynth(audioCtx);

  const startTime = audioCtx.currentTime + 0.15;
  playbackStartCtxTime = startTime;
  for (const part of parsedMidi.parts) {
    synth.scheduleNotes(part.notes, startTime);
  }
  setStatus('Playing…');
  tick();
}

function tick() {
  const elapsed = audioCtx.currentTime - playbackStartCtxTime;
  renderer.updateCursor(Math.max(0, elapsed));
  if (elapsed < parsedMidi.durationSeconds + 0.5) {
    rafHandle = requestAnimationFrame(tick);
  } else {
    setStatus('Finished.');
    renderer.hideCursor();
  }
}

function stop() {
  if (synth) synth.stopAll();
  if (rafHandle) cancelAnimationFrame(rafHandle);
  if (renderer) renderer.hideCursor();
  setStatus('Stopped.');
}

window.addEventListener('DOMContentLoaded', () => {
  document.getElementById('play').addEventListener('click', play);
  document.getElementById('stop').addEventListener('click', stop);
  loadAndRender().catch((err) => {
    console.error(err);
    setStatus('Error: ' + err.message);
  });
});

// Wires together @avioweave/midi-player (real npm package, published
// 2027-01-01 — see vendor-midi-player.bundle.js, built from
// midi-player-entry.js via `npm run build:player`) and this repo's own
// score-render.js for interpretations/argus-galop/transcription.mid.
//
// HEAD START, NOT YET FINISHED: this replaces the from-scratch
// midi-parser.js + synth.js with the real shared library, but score-render.js
// still expects the old parts/notes shape ({pitch,start,end}), so
// toScoreParts() below is a small adapter from the package's flat
// ParsedSong.events into that shape. midi-parser.js/synth.js are kept in the
// repo (unused by this page) until a human decides whether to delete them or
// whether forgotten-staves should diverge from the shared package for some
// reason. This is deliberately a single fixed piece for now (see
// docs/progress.md).

const MIDI_URL = '../interpretations/argus-galop/transcription.mid';
const GLYPH_ASSET_BASE = 'assets/music-symbols';
const GLYPH_IDS = ['gClef', 'fClef', 'noteheadBlack', 'accidentalSharp', 'accidentalNatural'];

let audioCtx = null;
let renderer = null;
let parsedSong = null;
let scoreParts = null;
let scheduledVoices = null;
let playbackStartCtxTime = null;
let rafHandle = null;

function setStatus(text) {
  document.getElementById('status').textContent = text;
}

// Adapter: @avioweave/midi-player's parseMidiFile() returns a flat
// ParsedSong.events[] (each with trackIndex/note/start/duration, seconds).
// score-render.js expects parts[0]=treble/parts[1]=bass, each
// {notes: [{pitch, start, end}]}. Group by trackIndex (ascending, tracks
// with no notes dropped) to rebuild that shape.
function toScoreParts(song) {
  const byTrack = new Map();
  for (const event of song.events) {
    if (!byTrack.has(event.trackIndex)) byTrack.set(event.trackIndex, []);
    byTrack.get(event.trackIndex).push({
      pitch: event.note,
      start: event.start,
      end: event.start + event.duration,
    });
  }
  return [...byTrack.keys()]
    .sort((a, b) => a - b)
    .map((trackIndex) => ({ notes: byTrack.get(trackIndex) }));
}

async function loadAndRender() {
  setStatus('Fetching transcription.mid…');
  const res = await fetch(MIDI_URL);
  if (!res.ok) throw new Error('Could not fetch MIDI file: ' + res.status);
  const buf = await res.arrayBuffer();

  setStatus('Parsing MIDI (via @avioweave/midi-player)…');
  parsedSong = AvioweaveMidiPlayer.parseMidiFile(buf);
  scoreParts = toScoreParts(parsedSong);
  document.getElementById('meta').textContent =
    `${scoreParts.length} part(s), ${parsedSong.events.length} notes, ` +
    `${parsedSong.duration.toFixed(1)}s, ${parsedSong.division} ticks/beat`;

  setStatus('Loading notation glyphs…');
  const glyphs = await loadGlyphs(GLYPH_ASSET_BASE, GLYPH_IDS);

  renderer = new ScoreRenderer(document.getElementById('score'), glyphs);
  renderer.render(scoreParts);

  setStatus('Ready.');
  document.getElementById('play').disabled = false;
}

function play() {
  if (!audioCtx) audioCtx = new (window.AudioContext || window.webkitAudioContext)();
  if (audioCtx.state === 'suspended') audioCtx.resume();

  const startTime = audioCtx.currentTime + 0.15;
  playbackStartCtxTime = startTime;
  scheduledVoices = AvioweaveMidiPlayer.scheduleSong(audioCtx, parsedSong, { startAt: startTime });
  setStatus('Playing…');
  tick();
}

function tick() {
  const elapsed = audioCtx.currentTime - playbackStartCtxTime;
  renderer.updateCursor(Math.max(0, elapsed));
  if (elapsed < parsedSong.duration + 0.5) {
    rafHandle = requestAnimationFrame(tick);
  } else {
    setStatus('Finished.');
    renderer.hideCursor();
  }
}

function stop() {
  // scheduleSong() returns real oscillator ScheduledVoices already started;
  // stop each one now instead of waiting for its natural stopTime.
  if (scheduledVoices) {
    const now = audioCtx.currentTime;
    for (const voice of scheduledVoices) {
      if (voice.source) voice.source.stop(now);
    }
  }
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

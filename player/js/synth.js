// Forgotten Staves' own in-browser synthesizer.
//
// Browsers don't play .mid files anymore, so after midi-parser.js turns the
// transcription into a flat note list, this module is what actually makes
// sound: real WebAudio OscillatorNodes + GainNodes, scheduled per note, no
// samples, no external library.
//
// Technique and prior art (this project wrote its own instrument, but the
// *approach* below is informed by two of Lewis's other MIT-licensed repos,
// credited here per this project's IP policy):
//   - github.com/lewismoten/shoomis-soundtrack - a real in-browser MIDI
//     playback engine (src/player/midi-engine.js) that schedules WebAudio
//     oscillators per note with a small per-waveform gain/attack/release
//     envelope as a fallback synthesis path when its own sampled soundbank
//     doesn't cover a note, and a standalone additive-harmonics renderer
//     (tools/generate-soundbank.mjs) that sums `amount * sin(phase *
//     harmonic)` per harmonic with a simple attack/release envelope to bake
//     its own original soundbank samples. This project reuses that
//     *technique* - oscillator-per-harmonic summing with a gain envelope -
//     live in WebAudio instead of pre-baking samples.
//   - github.com/lewismoten/gamemaker-sandbox-engine - src/audio/opl.ts is a
//     genuine YM3812/OPL2 FM-synthesis chip emulator (9 two-operator FM
//     channels, dB-domain ADSR, 4 waveforms). It was considered for this
//     project (FM synthesis can sound more like a period instrument than
///     plain additive synthesis) but not used here: driving a full register-
//     level FM chip emulation from a generic parsed MIDI file is a lot of
//     moving parts for this pipeline's first working piece, and the
//     additive-harmonics approach below already gives a plausible,
//     honestly-simple piano-like tone with far less code. Revisiting FM
//     synthesis for a richer instrument is a reasonable next step (see
//     docs/progress.md) - not ruled out, just not needed yet.
//
// A third reference was pointed out after this file was written: Kaylee's
// actively-developed bworlds project (kognabo/bworlds on Kaylee's own
// Forgejo, apps/web/src/procedural-music-audio-sink.ts) builds a genuinely
// richer real WebAudio graph per note - dual oscillators (fundamental +
// harmonic), an optional vibrato oscillator, noise/transient layers through
// BiquadFilterNodes for attack character, EQ stages, a stereo panner and a
// reverb send. That's a reasonable future upgrade path for this instrument
// (see docs/progress.md) but this pass keeps the simpler additive-harmonics
// design below rather than reopening already-working, already-verified
// synthesis code.
//
// The instrument itself - harmonic amplitudes, envelope shape - is this
// project's own design, built for a 19th-century solo-piano galop
// specifically: a quick, slightly inharmonic-feeling attack and a fairly
// fast decay (a galop is a fast dance; chords need to get out of the way
// of the next one), NOT a copy of shoomi's waveformDefs, any OPL2 patch
// from any game, or bworlds' instrument graph.

const FORGOTTEN_STAVES_PIANO = {
  // Relative amplitude of each harmonic above the fundamental (index 0 =
  // fundamental, index 1 = 2nd harmonic/octave, etc). Loosely modeled on a
  // struck string's harmonic series tapering off, tuned by ear for a plain,
  // slightly bright "parlor piano" tone rather than a pure sine.
  harmonics: [1.0, 0.55, 0.3, 0.18, 0.1, 0.06, 0.035],
  attack: 0.006, // seconds - fast, percussive (it's a struck string)
  decay: 0.35, // seconds - time to fall from peak to sustain level
  sustainLevel: 0.18, // fraction of peak held during the note
  release: 0.12, // seconds - fade after note-off
};

class ForgottenStavesSynth {
  constructor(audioContext, instrument = FORGOTTEN_STAVES_PIANO) {
    this.ctx = audioContext;
    this.instrument = instrument;
    this.masterGain = audioContext.createGain();
    this.masterGain.gain.value = 0.5;
    this.masterGain.connect(audioContext.destination);
    this.activeNodes = [];
  }

  midiToFrequency(midiNote) {
    return 440 * Math.pow(2, (midiNote - 69) / 12);
  }

  // Schedules one note: sums one oscillator per harmonic into a shared gain
  // envelope, starting at `whenSeconds` (AudioContext time) and lasting
  // `durationSeconds`. Returns the created nodes so a caller (or our own
  // stop()) can disconnect them early if needed.
  scheduleNote({ midiNote, velocity, whenSeconds, durationSeconds }) {
    const { harmonics, attack, decay, sustainLevel, release } = this.instrument;
    const baseFreq = this.midiToFrequency(midiNote);
    const peakGain = 0.22 * (velocity / 127);

    const noteGain = this.ctx.createGain();
    noteGain.gain.setValueAtTime(0, whenSeconds);
    noteGain.connect(this.masterGain);

    const sustainStart = whenSeconds + attack + decay;
    const noteOff = whenSeconds + Math.max(durationSeconds, attack + decay + 0.02);
    const releaseEnd = noteOff + release;

    noteGain.gain.linearRampToValueAtTime(peakGain, whenSeconds + attack);
    noteGain.gain.exponentialRampToValueAtTime(
      Math.max(peakGain * sustainLevel, 0.0001),
      sustainStart
    );
    noteGain.gain.setValueAtTime(Math.max(peakGain * sustainLevel, 0.0001), noteOff);
    noteGain.gain.exponentialRampToValueAtTime(0.0001, releaseEnd);

    const oscillators = harmonics.map((amount, i) => {
      const osc = this.ctx.createOscillator();
      osc.type = 'sine';
      osc.frequency.value = baseFreq * (i + 1);
      const harmonicGain = this.ctx.createGain();
      harmonicGain.gain.value = amount;
      osc.connect(harmonicGain);
      harmonicGain.connect(noteGain);
      osc.start(whenSeconds);
      osc.stop(releaseEnd + 0.05);
      return osc;
    });

    this.activeNodes.push({ noteGain, oscillators, stopAt: releaseEnd + 0.05 });
    return { noteGain, oscillators };
  }

  // Schedules a whole parsed-MIDI "part" (see midi-parser.js), offsetting
  // every note's start time by `startTime` (an AudioContext.currentTime
  // baseline) so playback can begin "now" rather than at time 0.
  scheduleNotes(notes, startTime) {
    for (const n of notes) {
      this.scheduleNote({
        midiNote: n.pitch,
        velocity: n.velocity,
        whenSeconds: startTime + n.start,
        durationSeconds: n.end - n.start,
      });
    }
  }

  stopAll() {
    const now = this.ctx.currentTime;
    for (const { oscillators, noteGain } of this.activeNodes) {
      try {
        noteGain.gain.cancelScheduledValues(now);
        noteGain.gain.setValueAtTime(noteGain.gain.value, now);
        noteGain.gain.linearRampToValueAtTime(0, now + 0.05);
        oscillators.forEach((o) => o.stop(now + 0.06));
      } catch (e) {
        // node may already have stopped; ignore
      }
    }
    this.activeNodes = [];
  }
}

if (typeof module !== 'undefined') module.exports = { ForgottenStavesSynth, FORGOTTEN_STAVES_PIANO };

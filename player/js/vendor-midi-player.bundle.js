var AvioweaveMidiPlayer = (() => {
  var __defProp = Object.defineProperty;
  var __getOwnPropDesc = Object.getOwnPropertyDescriptor;
  var __getOwnPropNames = Object.getOwnPropertyNames;
  var __hasOwnProp = Object.prototype.hasOwnProperty;
  var __export = (target, all) => {
    for (var name in all)
      __defProp(target, name, { get: all[name], enumerable: true });
  };
  var __copyProps = (to, from, except, desc) => {
    if (from && typeof from === "object" || typeof from === "function") {
      for (let key of __getOwnPropNames(from))
        if (!__hasOwnProp.call(to, key) && key !== except)
          __defProp(to, key, { get: () => from[key], enumerable: !(desc = __getOwnPropDesc(from, key)) || desc.enumerable });
    }
    return to;
  };
  var __toCommonJS = (mod) => __copyProps(__defProp({}, "__esModule", { value: true }), mod);

  // player/js/midi-player-entry.js
  var midi_player_entry_exports = {};
  __export(midi_player_entry_exports, {
    parseMidiFile: () => parseMidiFile,
    scheduleSong: () => scheduleSong
  });

  // node_modules/@avioweave/midi-player/src/midi-parser.ts
  function createReader(bytes) {
    return { bytes, position: 0 };
  }
  function readAscii(reader, length) {
    const text = readAsciiFromBytes(reader.bytes, reader.position, length);
    reader.position += length;
    return text;
  }
  function readAsciiFromBytes(bytes, start, length) {
    let text = "";
    for (let index = 0; index < length; index += 1) {
      text += String.fromCharCode(bytes[start + index] ?? 0);
    }
    return text;
  }
  function readU32(reader) {
    const value = reader.bytes[reader.position] << 24 | reader.bytes[reader.position + 1] << 16 | reader.bytes[reader.position + 2] << 8 | reader.bytes[reader.position + 3];
    reader.position += 4;
    return value >>> 0;
  }
  function readU16(reader) {
    const value = reader.bytes[reader.position] << 8 | reader.bytes[reader.position + 1];
    reader.position += 2;
    return value;
  }
  function readVarLen(reader) {
    let value = 0;
    let byte;
    do {
      byte = reader.bytes[reader.position];
      reader.position += 1;
      value = value << 7 | byte & 127;
    } while (byte & 128);
    return value;
  }
  function toSignedByte(value) {
    return value > 127 ? value - 256 : value;
  }
  function bytesToHex(bytes, start, length) {
    let hex = "";
    for (let index = 0; index < length; index += 1) {
      hex += bytes[start + index].toString(16).padStart(2, "0");
    }
    return hex;
  }
  function parseTrack(reader, trackIndex) {
    const trackId = readAscii(reader, 4);
    const trackLength = readU32(reader);
    const end = reader.position + trackLength;
    let tick = 0;
    let runningStatus = 0;
    const events = [];
    const summary = {
      index: trackIndex,
      name: "",
      hasPlayableNotes: false,
      noteCount: 0,
      lyricCount: 0,
      programCount: 0,
      controlChangeCount: 0,
      tempoCount: 0,
      sysexCount: 0,
      metaCount: 0,
      programValues: [],
      controlNumbers: [],
      descriptions: []
    };
    if (trackId !== "MTrk") {
      throw new Error("unsupported track chunk");
    }
    while (reader.position < end) {
      const delta = readVarLen(reader);
      let status = reader.bytes[reader.position];
      tick += delta;
      if (status < 128) {
        status = runningStatus;
      } else {
        reader.position += 1;
        runningStatus = status;
      }
      if (status === 255) {
        const metaType = reader.bytes[reader.position];
        reader.position += 1;
        const metaLength = readVarLen(reader);
        if (metaType === 81 && metaLength === 3) {
          events.push({
            type: "tempo",
            trackIndex,
            tick,
            microsecondsPerQuarter: reader.bytes[reader.position] << 16 | reader.bytes[reader.position + 1] << 8 | reader.bytes[reader.position + 2]
          });
          summary.tempoCount += 1;
        }
        if (metaType === 3) {
          const text = readAsciiFromBytes(reader.bytes, reader.position, metaLength);
          events.push({ type: "trackName", trackIndex, tick, text });
          if (tick === 0) summary.name = text;
        }
        if (metaType === 1) {
          const textValue = readAsciiFromBytes(reader.bytes, reader.position, metaLength);
          const lyricDurationMatch = /^LYRICDUR:(\d+)$/i.exec(textValue);
          if (lyricDurationMatch) {
            events.push({
              type: "lyricDuration",
              trackIndex,
              tick,
              durationTicks: Number(lyricDurationMatch[1])
            });
          } else {
            events.push({ type: "text", trackIndex, tick, text: textValue });
          }
        }
        if (metaType === 2) {
          events.push({
            type: "copyright",
            trackIndex,
            tick,
            text: readAsciiFromBytes(reader.bytes, reader.position, metaLength)
          });
        }
        if (metaType === 5) {
          events.push({
            type: "lyric",
            trackIndex,
            tick,
            text: readAsciiFromBytes(reader.bytes, reader.position, metaLength)
          });
          summary.lyricCount += 1;
        }
        if (metaType === 4) {
          events.push({
            type: "instrumentName",
            trackIndex,
            tick,
            text: readAsciiFromBytes(reader.bytes, reader.position, metaLength)
          });
        }
        if (metaType === 88 && metaLength >= 4) {
          events.push({
            type: "timeSignature",
            trackIndex,
            tick,
            numerator: reader.bytes[reader.position],
            denominator: Math.pow(2, reader.bytes[reader.position + 1])
          });
        }
        if (metaType === 89 && metaLength >= 2) {
          events.push({
            type: "keySignature",
            trackIndex,
            tick,
            sharpsFlats: toSignedByte(reader.bytes[reader.position]),
            scale: reader.bytes[reader.position + 1]
          });
        }
        if (metaType === 127) {
          events.push({
            type: "sequencerSpecific",
            trackIndex,
            tick,
            dataHex: bytesToHex(reader.bytes, reader.position, metaLength)
          });
        }
        summary.metaCount += 1;
        reader.position += metaLength;
        runningStatus = 0;
        continue;
      }
      if (status === 240 || status === 247) {
        reader.position += readVarLen(reader);
        summary.sysexCount += 1;
        runningStatus = 0;
        continue;
      }
      const command = status >> 4;
      const channel = status & 15;
      if (command === 8 || command === 9) {
        const note = reader.bytes[reader.position];
        const velocity = reader.bytes[reader.position + 1];
        reader.position += 2;
        const isNoteOn = command === 9 && velocity !== 0;
        events.push({ type: isNoteOn ? "noteOn" : "noteOff", trackIndex, tick, channel, note, velocity });
        if (isNoteOn) {
          summary.noteCount += 1;
          summary.hasPlayableNotes = true;
        }
        continue;
      }
      if (command === 12) {
        const program = reader.bytes[reader.position];
        events.push({ type: "program", trackIndex, tick, channel, program });
        summary.programCount += 1;
        if (!summary.programValues.includes(program)) summary.programValues.push(program);
        reader.position += 1;
        continue;
      }
      if (command === 11) {
        const controller = reader.bytes[reader.position];
        const value = reader.bytes[reader.position + 1];
        events.push({ type: "controlChange", trackIndex, tick, channel, controller, value });
        summary.controlChangeCount += 1;
        if (!summary.controlNumbers.includes(controller)) summary.controlNumbers.push(controller);
        reader.position += 2;
        continue;
      }
      if (command === 14) {
        const value = reader.bytes[reader.position] | reader.bytes[reader.position + 1] << 7;
        events.push({ type: "pitchBend", trackIndex, tick, channel, value });
        reader.position += 2;
        continue;
      }
      if (command === 10) {
        reader.position += 2;
        continue;
      }
      if (command === 13) {
        reader.position += 1;
      }
    }
    return { events, summary };
  }
  function getProgramAtTick(timeline, tick) {
    if (!timeline) return 0;
    let value = 0;
    for (const entry of timeline) {
      if (entry.tick <= tick) value = entry.program ?? 0;
      else break;
    }
    return value;
  }
  function getControlValueAtTick(timeline, _controller, tick, defaultValue) {
    if (!timeline) return defaultValue;
    let value = defaultValue;
    for (const entry of timeline) {
      if (entry.tick <= tick) value = entry.value ?? defaultValue;
      else break;
    }
    return value;
  }
  function getPitchBendAtTick(timeline, tick) {
    let value = 8192;
    if (!timeline) return value;
    for (const entry of timeline) {
      if (entry.tick <= tick) value = entry.value ?? 8192;
      else break;
    }
    return value;
  }
  function getRpnWriteValueAtTick(channelRpnTimeline, key, tick, defaultValue) {
    if (!channelRpnTimeline || !channelRpnTimeline[key]) return defaultValue;
    let value = defaultValue;
    for (const entry of channelRpnTimeline[key]) {
      if (entry.tick <= tick) value = entry.value ?? defaultValue;
      else break;
    }
    return value;
  }
  function getRpnCoarseTuneAtTick(channelRpnTimeline, tick) {
    return getRpnWriteValueAtTick(channelRpnTimeline, "0:2", tick, 64) - 64;
  }
  function getRpnFineTuneAtTick(channelRpnTimeline, tick) {
    return (getRpnWriteValueAtTick(channelRpnTimeline, "0:1", tick, 64) - 64) / 64;
  }
  function buildRpnTimeline(rawEvents, rpnTimeline) {
    const channelState = {};
    for (const event of rawEvents) {
      if (event.type !== "controlChange" || event.channel === void 0) continue;
      if (!channelState[event.channel]) channelState[event.channel] = { rpnMsb: 127, rpnLsb: 127 };
      const state = channelState[event.channel];
      if (event.controller === 101) {
        state.rpnMsb = event.value;
        continue;
      }
      if (event.controller === 100) {
        state.rpnLsb = event.value;
        continue;
      }
      if (event.controller !== 6) continue;
      if (state.rpnMsb === 127 && state.rpnLsb === 127) continue;
      if (!rpnTimeline[event.channel]) rpnTimeline[event.channel] = {};
      const key = `${state.rpnMsb}:${state.rpnLsb}`;
      if (!rpnTimeline[event.channel][key]) rpnTimeline[event.channel][key] = [];
      rpnTimeline[event.channel][key].push({ tick: event.tick, value: event.value });
    }
  }
  function buildTempoMap(tempoEvents, division) {
    const sorted = [...tempoEvents].sort((left, right) => left.tick - right.tick);
    const map = [];
    let secondsAtTick = 0;
    let previousTick = 0;
    let previousMicrosPerQuarter = 5e5;
    for (const entry of sorted) {
      secondsAtTick += (entry.tick - previousTick) * previousMicrosPerQuarter / division / 1e6;
      map.push({ tick: entry.tick, microsecondsPerQuarter: entry.microsecondsPerQuarter, secondsAtTick });
      previousTick = entry.tick;
      previousMicrosPerQuarter = entry.microsecondsPerQuarter;
    }
    if (!map.length) {
      map.push({ tick: 0, microsecondsPerQuarter: 5e5, secondsAtTick: 0 });
    }
    return map;
  }
  function tickToSeconds(tick, tempoMap, division) {
    let applicable = tempoMap[0];
    for (const entry of tempoMap) {
      if (entry.tick <= tick) applicable = entry;
      else break;
    }
    return applicable.secondsAtTick + (tick - applicable.tick) * applicable.microsecondsPerQuarter / division / 1e6;
  }
  function pairNoteEvents(rawEvents, programTimeline, controllerTimeline, pitchBendTimeline, rpnTimeline, tempoMap, division) {
    const activeNotes = {};
    const result = [];
    for (const event of rawEvents) {
      if (event.type === "noteOn") {
        const key = `${event.channel}:${event.note}`;
        (activeNotes[key] ?? (activeNotes[key] = [])).push(event);
      }
      if (event.type === "noteOff") {
        const key = `${event.channel}:${event.note}`;
        const queue = activeNotes[key];
        if (!queue || !queue.length) continue;
        const noteOn = queue.shift();
        const channel = noteOn.channel;
        const program = channel === 9 ? 0 : getProgramAtTick(programTimeline[channel], noteOn.tick);
        const channelControllers = controllerTimeline[channel];
        const channelRpn = rpnTimeline[channel];
        result.push({
          trackIndex: noteOn.trackIndex,
          channel,
          note: noteOn.note,
          velocity: noteOn.velocity,
          program,
          bankMsb: getControlValueAtTick(channelControllers?.[0], 0, noteOn.tick, 0),
          modulation: getControlValueAtTick(channelControllers?.[1], 1, noteOn.tick, 0),
          bankLsb: getControlValueAtTick(channelControllers?.[32], 32, noteOn.tick, 0),
          dataEntryMsb: getControlValueAtTick(channelControllers?.[6], 6, noteOn.tick, 0),
          channelVolume: getControlValueAtTick(channelControllers?.[7], 7, noteOn.tick, 100),
          expression: getControlValueAtTick(channelControllers?.[11], 11, noteOn.tick, 127),
          pan: getControlValueAtTick(channelControllers?.[10], 10, noteOn.tick, 64),
          sostenuto: getControlValueAtTick(channelControllers?.[66], 66, noteOn.tick, 0),
          softPedal: getControlValueAtTick(channelControllers?.[67], 67, noteOn.tick, 0),
          resonance: getControlValueAtTick(channelControllers?.[71], 71, noteOn.tick, 64),
          releaseTime: getControlValueAtTick(channelControllers?.[72], 72, noteOn.tick, 64),
          attackTime: getControlValueAtTick(channelControllers?.[73], 73, noteOn.tick, 64),
          brightness: getControlValueAtTick(channelControllers?.[74], 74, noteOn.tick, 64),
          reverbSend: getControlValueAtTick(channelControllers?.[91], 91, noteOn.tick, 0),
          tremoloDepth: getControlValueAtTick(channelControllers?.[92], 92, noteOn.tick, 0),
          chorusSend: getControlValueAtTick(channelControllers?.[93], 93, noteOn.tick, 0),
          celesteDepth: getControlValueAtTick(channelControllers?.[94], 94, noteOn.tick, 0),
          nrpnLsb: getControlValueAtTick(channelControllers?.[98], 98, noteOn.tick, 0),
          nrpnMsb: getControlValueAtTick(channelControllers?.[99], 99, noteOn.tick, 0),
          rpnLsb: getControlValueAtTick(channelControllers?.[100], 100, noteOn.tick, 127),
          rpnMsb: getControlValueAtTick(channelControllers?.[101], 101, noteOn.tick, 127),
          pitchBendSensitivity: getRpnWriteValueAtTick(channelRpn, "0:0", noteOn.tick, 2),
          pitchBendValue: getPitchBendAtTick(pitchBendTimeline[channel], noteOn.tick),
          fineTuneSemitones: getRpnFineTuneAtTick(channelRpn, noteOn.tick),
          coarseTuneSemitones: getRpnCoarseTuneAtTick(channelRpn, noteOn.tick),
          start: tickToSeconds(noteOn.tick, tempoMap, division),
          duration: Math.max(0.04, tickToSeconds(event.tick, tempoMap, division) - tickToSeconds(noteOn.tick, tempoMap, division))
        });
      }
    }
    return result.sort((left, right) => left.start - right.start);
  }
  function buildInfoEvents(rawEvents, tempoMap, division) {
    const infoEvents = [];
    for (const event of rawEvents) {
      const start = tickToSeconds(event.tick, tempoMap, division);
      if (event.type === "program") {
        infoEvents.push({ type: "program", trackIndex: event.trackIndex, start, channel: event.channel, program: event.program });
      } else if (event.type === "controlChange") {
        infoEvents.push({
          type: "controlChange",
          trackIndex: event.trackIndex,
          start,
          channel: event.channel,
          controller: event.controller,
          value: event.value
        });
      } else if (event.type === "lyric" || event.type === "text" || event.type === "copyright" || event.type === "trackName" || event.type === "instrumentName") {
        infoEvents.push({ type: event.type, trackIndex: event.trackIndex, start, label: event.text, text: event.text });
      } else if (event.type === "timeSignature") {
        infoEvents.push({
          type: "timeSignature",
          trackIndex: event.trackIndex,
          start,
          label: `${event.numerator}/${event.denominator}`
        });
      } else if (event.type === "keySignature") {
        infoEvents.push({ type: "keySignature", trackIndex: event.trackIndex, start, label: `${event.sharpsFlats}/${event.scale}` });
      } else if (event.type === "sequencerSpecific") {
        infoEvents.push({ type: "sequencerSpecific", trackIndex: event.trackIndex, start, label: event.dataHex });
      }
    }
    return infoEvents;
  }
  function parseMidiFile(input) {
    var _a, _b, _c, _d;
    const bytes = input instanceof Uint8Array ? input : new Uint8Array(input);
    const reader = createReader(bytes);
    const headerId = readAscii(reader, 4);
    if (headerId !== "MThd") {
      throw new Error("unsupported midi file");
    }
    const headerLength = readU32(reader);
    const format = readU16(reader);
    const trackCount = readU16(reader);
    const division = readU16(reader);
    if (headerLength > 6) reader.position += headerLength - 6;
    const tracks = [];
    for (let trackIndex = 0; trackIndex < trackCount; trackIndex += 1) {
      tracks.push(parseTrack(reader, trackIndex));
    }
    let rawEvents = [];
    const trackSummaries = [];
    for (const track of tracks) {
      rawEvents = rawEvents.concat(track.events);
      trackSummaries.push(track.summary);
    }
    rawEvents.sort((left, right) => left.tick !== right.tick ? left.tick - right.tick : 0);
    const tempoEvents = [{ tick: 0, microsecondsPerQuarter: 5e5 }];
    const programTimeline = {};
    const controllerTimeline = {};
    const pitchBendTimeline = {};
    const textMetadata = { copyright: [], text: [], instrument: [] };
    const rpnTimeline = {};
    for (const event of rawEvents) {
      if (event.type === "tempo") {
        tempoEvents.push({ tick: event.tick, microsecondsPerQuarter: event.microsecondsPerQuarter });
      }
      if (event.type === "program") {
        (programTimeline[_a = event.channel] ?? (programTimeline[_a] = [])).push({ tick: event.tick, program: event.program });
      }
      if (event.type === "pitchBend") {
        (pitchBendTimeline[_b = event.channel] ?? (pitchBendTimeline[_b] = [])).push({ tick: event.tick, value: event.value });
      }
      if (event.type === "controlChange" && [0, 1, 6, 7, 10, 11, 32, 66, 67, 71, 72, 73, 74, 91, 92, 93, 94, 98, 99, 100, 101, 121].includes(event.controller)) {
        const channelMap = controllerTimeline[_c = event.channel] ?? (controllerTimeline[_c] = {});
        (channelMap[_d = event.controller] ?? (channelMap[_d] = [])).push({ tick: event.tick, value: event.value });
      }
      if (event.type === "copyright") textMetadata.copyright.push(event.text);
      if (event.type === "text") textMetadata.text.push(event.text);
      if (event.type === "instrumentName") textMetadata.instrument.push({ trackIndex: event.trackIndex, text: event.text });
    }
    buildRpnTimeline(rawEvents, rpnTimeline);
    const tempoMap = buildTempoMap(tempoEvents, division);
    const noteEvents = pairNoteEvents(rawEvents, programTimeline, controllerTimeline, pitchBendTimeline, rpnTimeline, tempoMap, division);
    const infoEvents = buildInfoEvents(rawEvents, tempoMap, division);
    const duration = Math.max(
      0.1,
      Math.max(
        noteEvents.reduce((max, event) => Math.max(max, event.start + event.duration), 0),
        infoEvents.reduce((max, event) => Math.max(max, event.start), 0)
      )
    );
    return {
      format,
      trackCount,
      division,
      duration,
      events: noteEvents,
      infoEvents,
      trackSummaries,
      textMetadata,
      tempoMap
    };
  }

  // node_modules/@avioweave/midi-player/src/program-profiles.ts
  function isDrumBankSelected(bankMsb, bankLsb) {
    return [120, 126, 127].includes(bankMsb) || [120, 126, 127].includes(bankLsb);
  }
  function isPercussionEvent(event, profile) {
    if (event.channel === 9) return true;
    if (profile === "gs" || profile === "xg" || profile === "game") {
      return isDrumBankSelected(event.bankMsb, event.bankLsb);
    }
    return false;
  }

  // node_modules/@avioweave/midi-player/src/pitch.ts
  var A4_MIDI_NOTE = 69;
  var A4_FREQUENCY_HZ = 440;
  function midiNoteToFrequencyHz(note) {
    return A4_FREQUENCY_HZ * Math.pow(2, (note - A4_MIDI_NOTE) / 12);
  }
  function pitchBendValueToSemitones(pitchBendValue, pitchBendSensitivitySemitones) {
    return (pitchBendValue - 8192) / 8192 * pitchBendSensitivitySemitones;
  }

  // node_modules/@avioweave/midi-player/src/sample-bank.ts
  var WAVEFORM_DEFS = {
    sine: { baseGain: 0.24 },
    square: { baseGain: 0.18 },
    triangle: { baseGain: 0.22 },
    sawtooth: { baseGain: 0.15 }
  };
  var DRUM_WAVEFORM_DEFS = {
    42: { waveform: "square", frequencyHz: 820, baseGain: 0.2 },
    // closed hi-hat
    46: { waveform: "sawtooth", frequencyHz: 640, baseGain: 0.22 },
    // open hi-hat
    49: { waveform: "sawtooth", frequencyHz: 420, baseGain: 0.3 },
    // crash cymbal
    51: { waveform: "sawtooth", frequencyHz: 500, baseGain: 0.26 },
    // ride cymbal
    54: { waveform: "triangle", frequencyHz: 900, baseGain: 0.2 },
    // tambourine
    69: { waveform: "triangle", frequencyHz: 700, baseGain: 0.24 }
    // cabasa
  };
  var DRUM_FALLBACK_MAP = {
    35: 49,
    36: 49,
    38: 54,
    40: 54,
    41: 51,
    42: 42,
    43: 51,
    44: 42,
    45: 51,
    46: 46,
    47: 51,
    48: 51,
    49: 49,
    50: 51,
    51: 51,
    52: 49,
    53: 51,
    54: 54,
    55: 49,
    56: 54,
    57: 49,
    58: 69,
    59: 51,
    60: 69,
    61: 69,
    62: 69,
    63: 69,
    64: 69,
    65: 54,
    66: 54,
    67: 54,
    68: 54,
    69: 69
  };
  function resolveDrumWaveform(note) {
    const direct = DRUM_WAVEFORM_DEFS[note];
    if (direct) return direct;
    const mapped = DRUM_FALLBACK_MAP[note];
    if (mapped !== void 0 && DRUM_WAVEFORM_DEFS[mapped]) return DRUM_WAVEFORM_DEFS[mapped];
    const available = Object.keys(DRUM_WAVEFORM_DEFS).map(Number).sort((left, right) => Math.abs(left - note) - Math.abs(right - note));
    return DRUM_WAVEFORM_DEFS[available[0]];
  }
  function normalizeTrackSoundChoice(choice) {
    if (choice && typeof choice === "object") {
      return {
        mode: "drumkit",
        program: 0,
        waveform: "sine",
        drumNote: choice.drumNote,
        drumMap: { ...choice.drumMap }
      };
    }
    if (choice === "drumkit") {
      return { mode: "drumkit", program: 0, waveform: "sine", drumNote: null, drumMap: {} };
    }
    if (typeof choice === "string" && choice.startsWith("program:")) {
      return { mode: "program", program: Number(choice.split(":")[1]) || 50, waveform: "sine", drumNote: null, drumMap: {} };
    }
    if (typeof choice === "string" && choice.startsWith("wave:")) {
      const waveform = choice.split(":")[1] || "sine";
      return { mode: "wave", program: 50, waveform, drumNote: null, drumMap: {} };
    }
    return { mode: "program", program: 50, waveform: "sine", drumNote: null, drumMap: {} };
  }
  function resolvePlaybackAssignment(event, trackSoundMap, profile = "gm") {
    const override = trackSoundMap[event.trackIndex];
    const isPercussion = isPercussionEvent(event, profile);
    const pitchBendSemitones = pitchBendValueToSemitones(event.pitchBendValue, event.pitchBendSensitivity);
    const tuning = { coarseTuneSemitones: event.coarseTuneSemitones, fineTuneSemitones: event.fineTuneSemitones, pitchBendSemitones };
    if (override !== void 0) {
      const normalized = normalizeTrackSoundChoice(override);
      if (normalized.mode === "drumkit") {
        const sourceNote = event.note;
        const mappedNote = normalized.drumMap[sourceNote] ?? normalized.drumNote ?? sourceNote;
        const drum = resolveDrumWaveform(mappedNote);
        return { mode: "wave", waveform: drum.waveform, frequencyHz: drum.frequencyHz, baseGain: drum.baseGain };
      }
      const waveform = normalized.mode === "wave" ? normalized.waveform : "sine";
      return {
        mode: "wave",
        waveform,
        frequencyHz: midiNoteToFrequencyHz(event.note) * semitoneAdjustmentMultiplier(tuning),
        baseGain: WAVEFORM_DEFS[waveform].baseGain
      };
    }
    if (isPercussion) {
      const drum = resolveDrumWaveform(event.note);
      return { mode: "wave", waveform: drum.waveform, frequencyHz: drum.frequencyHz, baseGain: drum.baseGain };
    }
    return {
      mode: "wave",
      waveform: "sine",
      frequencyHz: midiNoteToFrequencyHz(event.note) * semitoneAdjustmentMultiplier(tuning),
      baseGain: WAVEFORM_DEFS.sine.baseGain
    };
  }
  function semitoneAdjustmentMultiplier(tuning) {
    const total = (tuning.coarseTuneSemitones ?? 0) + (tuning.fineTuneSemitones ?? 0) + (tuning.pitchBendSemitones ?? 0);
    return Math.pow(2, total / 12);
  }

  // node_modules/@avioweave/midi-player/src/engine.ts
  var MIN_ATTACK_SECONDS = 5e-3;
  var MIN_RELEASE_SECONDS = 0.03;
  function scheduleSong(audioContext, song, options = {}) {
    const trackSoundMap = options.trackSoundMap ?? {};
    const profile = options.profile ?? "gm";
    const startAt = options.startAt ?? audioContext.currentTime;
    const voices = [];
    for (const event of song.events) {
      const assignment = resolvePlaybackAssignment(event, trackSoundMap, profile);
      const when = startAt + event.start;
      const stopAt = when + Math.max(0.04, event.duration);
      if (assignment.mode === "silent") {
        voices.push({ event, startTime: when, stopTime: stopAt, assignment, source: null });
        continue;
      }
      const gainNode = audioContext.createGain();
      gainNode.connect(audioContext.destination);
      const oscillator = audioContext.createOscillator();
      oscillator.type = assignment.waveform;
      oscillator.frequency.setValueAtTime(assignment.frequencyHz, when);
      oscillator.connect(gainNode);
      const baseGain = assignment.baseGain;
      const velocityScale = Math.max(0.08, Math.min(1, event.velocity / 110));
      const volumeScale = Math.max(0, Math.min(1, event.channelVolume / 127));
      const dynamicGain = baseGain * velocityScale * volumeScale;
      const attack = MIN_ATTACK_SECONDS;
      const release = MIN_RELEASE_SECONDS;
      gainNode.gain.setValueAtTime(1e-4, when);
      gainNode.gain.linearRampToValueAtTime(dynamicGain, when + attack);
      gainNode.gain.setValueAtTime(dynamicGain, Math.max(when + attack, stopAt - release));
      gainNode.gain.exponentialRampToValueAtTime(1e-4, stopAt);
      oscillator.start(when);
      oscillator.stop(stopAt + 0.02);
      voices.push({ event, startTime: when, stopTime: stopAt, assignment, source: oscillator });
    }
    return voices;
  }
  return __toCommonJS(midi_player_entry_exports);
})();
//# sourceMappingURL=vendor-midi-player.bundle.js.map

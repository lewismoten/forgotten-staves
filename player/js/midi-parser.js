// A small, self-contained Standard MIDI File (SMF) reader.
//
// Browsers stopped playing .mid files natively years ago, so this project's
// player has to understand MIDI bytes itself: read variable-length deltas,
// walk events, track tempo-map and time-signature changes, and hand back a
// flat list of notes in *seconds* (already tempo-converted) so the WebAudio
// scheduler and the score renderer can both consume the same data.
//
// Supports SMF format 0 and 1 (format 2 - independent sequences - is not
// handled; this project's own transcriptions are always format 1).

function readVarLen(bytes, pos) {
  let value = 0;
  let b;
  do {
    b = bytes[pos++];
    value = (value << 7) | (b & 0x7f);
  } while (b & 0x80);
  return [value, pos];
}

function parseMidi(arrayBuffer) {
  const bytes = new Uint8Array(arrayBuffer);
  let pos = 0;

  function readUint32() {
    const v = (bytes[pos] << 24) | (bytes[pos + 1] << 16) | (bytes[pos + 2] << 8) | bytes[pos + 3];
    pos += 4;
    return v >>> 0;
  }
  function readUint16() {
    const v = (bytes[pos] << 8) | bytes[pos + 1];
    pos += 2;
    return v;
  }
  function readString(n) {
    let s = '';
    for (let i = 0; i < n; i++) s += String.fromCharCode(bytes[pos++]);
    return s;
  }

  const headerId = readString(4);
  if (headerId !== 'MThd') throw new Error('Not a MIDI file (missing MThd header)');
  const headerLen = readUint32();
  const format = readUint16();
  const numTracks = readUint16();
  const division = readUint16();
  pos += headerLen - 6; // in case header is longer than the 6 bytes we read

  if (division & 0x8000) {
    throw new Error('SMPTE time division is not supported by this parser');
  }
  const ticksPerBeat = division;

  const tracks = [];
  for (let t = 0; t < numTracks; t++) {
    const id = readString(4);
    if (id !== 'MTrk') throw new Error('Expected MTrk chunk, got ' + id);
    const len = readUint32();
    const end = pos + len;
    const events = [];
    let runningStatus = null;
    let absTicks = 0;

    while (pos < end) {
      const [delta, newPos] = readVarLen(bytes, pos);
      pos = newPos;
      absTicks += delta;

      let statusByte = bytes[pos];
      if (statusByte < 0x80) {
        // running status: reuse previous status byte, this byte is data
        statusByte = runningStatus;
      } else {
        pos++;
        runningStatus = statusByte;
      }

      if (statusByte === 0xff) {
        // meta event
        const metaType = bytes[pos++];
        const [metaLen, p2] = readVarLen(bytes, pos);
        pos = p2;
        const data = bytes.slice(pos, pos + metaLen);
        pos += metaLen;
        if (metaType === 0x51 && metaLen === 3) {
          const microsecondsPerBeat = (data[0] << 16) | (data[1] << 8) | data[2];
          events.push({ ticks: absTicks, type: 'setTempo', microsecondsPerBeat });
        } else if (metaType === 0x58 && metaLen >= 2) {
          events.push({ ticks: absTicks, type: 'timeSignature', numerator: data[0], denominator: 1 << data[1] });
        } else if (metaType === 0x2f) {
          events.push({ ticks: absTicks, type: 'endOfTrack' });
        } else if (metaType === 0x03) {
          events.push({ ticks: absTicks, type: 'trackName', name: String.fromCharCode(...data) });
        }
        continue;
      }

      if (statusByte === 0xf0 || statusByte === 0xf7) {
        // sysex: skip
        const [sysexLen, p2] = readVarLen(bytes, pos);
        pos = p2 + sysexLen;
        continue;
      }

      const type = statusByte & 0xf0;
      const channel = statusByte & 0x0f;

      if (type === 0x80 || type === 0x90) {
        const note = bytes[pos++];
        const velocity = bytes[pos++];
        const isNoteOn = type === 0x90 && velocity > 0;
        events.push({
          ticks: absTicks,
          type: isNoteOn ? 'noteOn' : 'noteOff',
          channel,
          note,
          velocity,
        });
      } else if (type === 0xa0 || type === 0xb0 || type === 0xe0) {
        pos += 2; // 2 data bytes
      } else if (type === 0xc0 || type === 0xd0) {
        pos += 1; // 1 data byte (program change / channel pressure)
      } else {
        // Unknown status; bail out of this track rather than desyncing.
        pos = end;
      }
    }
    pos = end;
    tracks.push(events);
  }

  return buildNoteList({ ticksPerBeat, tracks });
}

// Convert raw per-track events into a flat, time-sorted list of notes with
// real start/duration times in seconds, using the merged tempo map from ALL
// tracks (tempo meta-events usually live on track 0 in format-1 files, but we
// don't assume that).
function buildNoteList({ ticksPerBeat, tracks }) {
  const tempoEvents = [];
  for (const events of tracks) {
    for (const e of events) {
      if (e.type === 'setTempo') tempoEvents.push(e);
    }
  }
  tempoEvents.sort((a, b) => a.ticks - b.ticks);
  if (tempoEvents.length === 0 || tempoEvents[0].ticks > 0) {
    tempoEvents.unshift({ ticks: 0, microsecondsPerBeat: 500000 }); // default 120bpm
  }

  function ticksToSeconds(ticks) {
    let seconds = 0;
    let lastTicks = 0;
    let lastTempo = tempoEvents[0].microsecondsPerBeat;
    for (const te of tempoEvents) {
      if (te.ticks >= ticks) break;
      seconds += ((te.ticks - lastTicks) * lastTempo) / 1e6 / ticksPerBeat;
      lastTicks = te.ticks;
      lastTempo = te.microsecondsPerBeat;
    }
    seconds += ((ticks - lastTicks) * lastTempo) / 1e6 / ticksPerBeat;
    return seconds;
  }

  const parts = [];
  let maxTicks = 0;
  tracks.forEach((events, trackIndex) => {
    const name = (events.find((e) => e.type === 'trackName') || {}).name || 'Track ' + trackIndex;
    const active = new Map(); // note -> {startTicks, velocity}
    const notes = [];
    for (const e of events) {
      if (e.type === 'noteOn') {
        active.set(e.note, { startTicks: e.ticks, velocity: e.velocity });
      } else if (e.type === 'noteOff') {
        const on = active.get(e.note);
        if (on) {
          active.delete(e.note);
          notes.push({
            pitch: e.note,
            startTicks: on.startTicks,
            endTicks: e.ticks,
            velocity: on.velocity,
          });
        }
      }
      if (e.ticks > maxTicks) maxTicks = e.ticks;
    }
    if (notes.length === 0) return; // skip tempo-only tracks
    notes.sort((a, b) => a.startTicks - b.startTicks);
    const notesInSeconds = notes.map((n) => ({
      pitch: n.pitch,
      velocity: n.velocity,
      start: ticksToSeconds(n.startTicks),
      end: ticksToSeconds(n.endTicks),
      startTicks: n.startTicks,
      endTicks: n.endTicks,
    }));
    parts.push({ name, notes: notesInSeconds });
  });

  return {
    ticksPerBeat,
    durationSeconds: ticksToSeconds(maxTicks),
    parts,
  };
}

if (typeof module !== 'undefined') module.exports = { parseMidi };

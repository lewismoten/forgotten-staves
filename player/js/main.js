// Wires together @avioweave/midi-player (real npm package, published
// 2027-01-01 — see vendor-midi-player.bundle.js, built from
// midi-player-entry.js via `npm run build:player`) and this repo's own
// score-render.js. Catalog-driven: reads ?piece=<slug> from the URL,
// looks it up in ../catalog.json for title/composer/year/description/etc,
// and loads interpretations/<slug>/<slug>.mid -- not hardcoded to
// a single piece, so the homepage's catalog list can link to any piece.
//
// HEAD START, NOT YET FINISHED: score-render.js still expects the old
// parts/notes shape ({pitch,start,end}), so toScoreParts() below is a
// small adapter from the package's flat ParsedSong.events into that
// shape. midi-parser.js/synth.js are kept in the repo (unused by this
// page) until a human decides whether to delete them or whether
// forgotten-staves should diverge from the shared package for some
// reason.

// Wires together @avioweave/midi-player (real npm package, published
// 2027-01-01 — see vendor-midi-player.bundle.js, built from
// midi-player-entry.js via `npm run build:player`), OpenSheetMusicDisplay
// (real npm package, see vendor-osmd.bundle.js, built from
// osmd-entry.js via `npm run build:osmd`), and this page's controls.
// Catalog-driven: reads ?piece=<slug> from the URL, looks it up in
// ../catalog.json for title/composer/year/description/etc, and loads
// interpretations/<slug>/<slug>.mid for audio playback plus
// interpretations/<slug>/<slug>-combined.musicxml for visual notation
// (both per-piece, named by convention -- see ocr/combine-musicxml.py
// for argus-galop's case).
//
// OSMD renders real paginated, justified, beamed sheet music from the
// MusicXML -- this replaces the old score-render.js output for this
// piece. score-render.js itself is left in the repo, unused (its
// <div id="score"> is hidden in index.html), pending a human decision on
// whether to delete it, same as midi-parser.js/synth.js already are.
//
// OSMD is used for VISUAL rendering only. Audio playback still goes
// through @avioweave/midi-player + WebAudio (parseMidiFile/scheduleSong)
// against <slug>.mid, same as before. The "what's playing"
// highlight during playback uses OSMD's own Cursor API
// (https://opensheetmusicdisplay.org/docs/cursor), driven by elapsed
// WebAudio time converted to quarter-note position using this piece's
// fixed 120bpm tempo assumption (see provenance.json -- no tempo marking
// on the source). OSMD's cursor only supports sequential next()/
// previous() (no direct seek-to-time), so this page precomputes each
// cursor stop's timestamp once after loading, then steps the cursor
// forward to match elapsed playback time on each animation frame.

const CATALOG_URL = '../catalog.json';
const DEFAULT_SLUG = 'argus-galop';
const GLYPH_ASSET_BASE = 'assets/music-symbols';
const GLYPH_IDS = [
  'gClef',
  'fClef',
  'noteheadBlack',
  'noteheadHalf',
  'noteheadWhole',
  'augmentationDot',
  'accidentalSharp',
  'accidentalNatural',
];

// BUG FIX (2027-01-01): OSMD's cursor.iterator.currentTimeStamp.RealValue
// is NOT in quarter-note units -- it's in WHOLE-NOTE units (a quarter
// note's RealValue is 0.25), confirmed directly against OSMD's own
// published timing tutorial ("time": iterator.CurrentSourceTimestamp
// .RealValue * 4, with the comment "a quarter note (0.25) lasts 60/bpm
// seconds" -- https://github.com/opensheetmusicdisplay/opensheetmusicdisplay
// /wiki/Tutorial---Extracting-note-timing-for-playing). The previous code
// here divided elapsed seconds by a QUARTER-note duration and compared the
// result directly against these WHOLE-note RealValues, i.e. it was
// comparing numbers in units 4x too large against the real cursor
// timestamps -- every stop's timestamp looked like it had "already passed"
// almost immediately after playback started, so the cursor raced through
// the whole piece in about 1/4 of its real duration. This is exactly the
// reported symptom ("marker jumping through notes very fast before the
// first note finishes"). Fixed by converting elapsed seconds into
// WHOLE-note units instead, matching RealValue's actual unit.
//
// BUG FIX (2027-01-02): this used to be a single hardcoded
// `const OSMD_SECONDS_PER_QUARTER = 60 / 120` shared by every piece on the
// site, matching only whichever piece's own ocr/combine-musicxml-<slug>.py
// happened to also use 120bpm. But each piece picks its OWN tempo (not
// printed on most source scans) -- e.g. Comrades Waltz uses 144bpm, Gramercy
// Park Polka and River-side Schottische use 112bpm -- and that real tempo is
// already written into both the MIDI (what you hear) and the MusicXML's own
// `<sound tempo="...">` element (what the cursor walk is based on). Hardcoding
// 120 everywhere meant the cursor-to-elapsed-time conversion was simply wrong
// by the ratio of the real tempo to 120 for every piece that wasn't 120bpm --
// for Comrades Waltz (144/120 = 1.2x) the cursor increasingly lags the audio
// as playback progresses, reported as "the music doesn't match the notes
// being highlighted." Fixed by reading the real tempo out of the fetched
// MusicXML text itself (the same value OSMD renders from and the same value
// the combine script wrote into the MIDI) instead of assuming a constant.
let osmdSecondsPerQuarter = 60 / 120; // overwritten per-piece in loadAndRender() below
let osmdSecondsPerWholeNote = osmdSecondsPerQuarter * 4;

// Extracts the first <sound tempo="NNN"/> value from a raw MusicXML string.
// Every piece's combine script writes exactly one such element (see e.g.
// ocr/combine-musicxml-comrades-waltz.py's TEMPO_BPM), so the first match is
// the piece's real tempo. Falls back to 120 (with a console warning so a
// silent wrong-tempo bug doesn't hide again) if a piece's MusicXML is ever
// missing this element.
function extractTempoBpm(musicXmlText) {
  const match = musicXmlText.match(/<sound[^>]*\btempo="([0-9.]+)"/);
  if (!match) {
    console.warn('No <sound tempo="..."/> found in MusicXML; assuming 120bpm. ' +
      'Cursor sync will be wrong if the real tempo differs.');
    return 120;
  }
  return parseFloat(match[1]);
}

let audioCtx = null;
let parsedSong = null;
let scheduledVoices = null;
let playbackStartCtxTime = null;
let rafHandle = null;
let osmd = null;
let cursorTimestamps = []; // quarter-note RealValue at each cursor stop, in order
let cursorIndex = -1; // which stop the OSMD cursor is currently sitting at (-1 = reset/hidden)
// Reverse mapping for click-to-seek: printed MeasureNumber -> the whole-note
// RealValue of the FIRST cursor stop inside that measure (built alongside
// cursorTimestamps in buildCursorTimestamps() below, the same walk --
// deliberately not a second independent system). Clicking a measure looks
// up its stored whole-note position here, multiplies by
// osmdSecondsPerWholeNote (same constant buildCursorTimestamps'
// companion, updateCursorForElapsed, already uses for the time->cursor
// direction) to get a playback time in seconds, then calls play(seconds).
let measureStartWholeNotes = new Map();

function setStatus(text) {
  document.getElementById('status').textContent = text;
}

async function loadAndRender() {
  // Static per-piece pages (player/<slug>/index.html, generated by
  // ocr/generate_piece_pages.py) set data-piece on <body> directly, so
  // crawlers/archivers see the real slug in the page source without
  // running any JS to parse a query string. The old shared
  // player/index.html?piece=<slug> URL still works as a fallback.
  const slug = document.body.dataset.piece || new URLSearchParams(window.location.search).get('piece') || DEFAULT_SLUG;

  setStatus('Loading catalog…');
  const catalogRes = await fetch(CATALOG_URL);
  if (!catalogRes.ok) throw new Error('Could not fetch catalog.json: ' + catalogRes.status);
  const catalog = await catalogRes.json();
  const piece = catalog.find((p) => p.slug === slug);
  if (!piece) throw new Error(`No catalog entry for piece "${slug}"`);

  document.title = `Forgotten Staves — ${piece.title} (${piece.year})`;
  document.getElementById('title').textContent = piece.title;
  document.getElementById('subtitle').textContent =
    `${piece.composer}, ${piece.year} — ${piece.instrumentation}. ${piece.description}`;
  const coverThumbEl = document.getElementById('cover-thumb');
  if (piece.cover_thumbnail) {
    coverThumbEl.src = `../${piece.cover_thumbnail}`;
    coverThumbEl.alt = `${piece.title} — sheet music cover`;
    coverThumbEl.hidden = false;
    // A missing/broken thumbnail shouldn't leave a broken-image icon next
    // to the title -- just hide the element again.
    coverThumbEl.onerror = () => { coverThumbEl.hidden = true; };
  }
  const provEl = document.getElementById('provenance');
  const sourceP = document.createElement('p');
  // Built with textContent/createElement, not innerHTML -- catalog.json is
  // repo-controlled today, but this avoids assuming that forever (e.g. if a
  // contributor-authored piece's description ever has unexpected markup).
  sourceP.append('Source scan: ');
  const sourceLink = document.createElement('a');
  sourceLink.href = piece.source_url;
  sourceLink.textContent = piece.source_url.replace('https://', '');
  sourceP.append(sourceLink, ` (${piece.source_name}). Full provenance, OMR tool/version, and what was hand-reviewed vs. not: `);
  const provLink = document.createElement('a');
  provLink.href = `../interpretations/${slug}/provenance.json`;
  provLink.textContent = 'provenance.json';
  const notesLink = document.createElement('a');
  notesLink.href = `../interpretations/${slug}/notes.md`;
  notesLink.textContent = 'notes.md';
  sourceP.append(provLink, ' · ', notesLink, '.');
  provEl.insertBefore(sourceP, provEl.firstChild);

  // Fame badge: catalog.json's optional fame_label flags a piece built on
  // a genuinely well-known tune/song whose underlying fame shouldn't be
  // silently implied away just because THIS specific arrangement is an
  // obscure find (e.g. Comrades Waltz, Arkansas Traveller). See
  // docs/pipeline-guide.md section 1 and each piece's own provenance.json
  // obscurity_check block for the research behind the label.
  const fameBadgeEl = document.getElementById('fame-badge');
  if (piece.fame_label) {
    fameBadgeEl.textContent = piece.fame_label;
    fameBadgeEl.hidden = false;
  }

  // Composer/piece "story" section: a short, cited research writeup lives
  // in provenance.json's own `story` field (not catalog.json, since it's
  // prose-heavy and piece-specific) — fetch it non-fatally so a missing/
  // malformed provenance.json never blocks the player from loading.
  try {
    const provRes = await fetch(`../interpretations/${slug}/provenance.json`);
    if (provRes.ok) {
      const prov = await provRes.json();
      if (prov.story && Array.isArray(prov.story.paragraphs) && prov.story.paragraphs.length) {
        const storyEl = document.getElementById('story');
        const h2 = document.createElement('h2');
        h2.textContent = 'Composer & piece history';
        storyEl.append(h2);
        for (const para of prov.story.paragraphs) {
          const p = document.createElement('p');
          p.textContent = para;
          storyEl.append(p);
        }
        if (Array.isArray(prov.story.sources) && prov.story.sources.length) {
          const details = document.createElement('details');
          details.className = 'story-sources';
          const summary = document.createElement('summary');
          summary.textContent = 'Sources checked';
          details.append(summary);
          const ul = document.createElement('ul');
          for (const src of prov.story.sources) {
            const li = document.createElement('li');
            li.textContent = src;
            ul.append(li);
          }
          details.append(ul);
          storyEl.append(details);
        }
        storyEl.hidden = false;
      }
    }
  } catch (e) {
    // Non-fatal: the story section is a research bonus, not required for playback.
    console.warn('Could not load story section from provenance.json:', e);
  }

  setStatus(`Fetching ${slug}.mid…`);
  const midiUrl = `../interpretations/${slug}/${slug}.mid`;
  const res = await fetch(midiUrl);
  if (!res.ok) throw new Error('Could not fetch MIDI file: ' + res.status);
  const buf = await res.arrayBuffer();

  setStatus('Parsing MIDI (via @avioweave/midi-player)…');
  parsedSong = AvioweaveMidiPlayer.parseMidiFile(buf);
  document.getElementById('meta').textContent =
    `${parsedSong.events.length} notes, ` +
    `${parsedSong.duration.toFixed(1)}s, ${parsedSong.division} ticks/beat`;

  setStatus('Fetching combined MusicXML…');
  const musicXmlUrl = `../interpretations/${slug}/${slug}-combined.musicxml`;
  const xmlRes = await fetch(musicXmlUrl);
  if (!xmlRes.ok) throw new Error('Could not fetch MusicXML file: ' + xmlRes.status);
  const musicXmlText = await xmlRes.text();

  setStatus('Rendering sheet music (OpenSheetMusicDisplay)…');
  osmdSecondsPerQuarter = 60 / extractTempoBpm(musicXmlText);
  osmdSecondsPerWholeNote = osmdSecondsPerQuarter * 4;
  osmd = new OSMDVendor.OpenSheetMusicDisplay(document.getElementById('osmd-score'), {
    autoResize: true,
    backend: 'svg',
    drawTitle: false, // this page already shows title/composer above the score
    pageFormat: 'Letter_P', // real 8.5x11-style paginated layout with page breaks,
    // not OSMD's default single endless page
  });
  await osmd.load(musicXmlText);
  osmd.render();
  buildCursorTimestamps();
  await highlightDurationMismatches(slug);

  // Set via JS (not the per-piece generated pages' own <style> block --
  // there are 39 of them and main.js is the one file shared by all) so a
  // hovering pointer cursor signals the score itself is clickable.
  document.getElementById('osmd-score').style.cursor = 'pointer';
  document.getElementById('osmd-score').title = 'Click a measure to start playback from there.';

  setStatus('Ready.');
  document.getElementById('play').disabled = false;
}

// Lewis's idea: use the printed time signature as a free checksum --
// ocr/check_measure_durations.py already sums each measure's notes+rests
// and flags any that don't add up to their own time signature, writing
// the result to interpretations/<slug>/duration-check.json. This draws a
// translucent highlight rect behind every flagged measure's grand staff
// (both treble and bass staves, since the mismatch check is per-staff but
// a reader looks at the whole system) directly in OSMD's own rendered SVG,
// using each GraphicalMeasure's real svgGElement.getBBox() -- not a
// guessed unit-to-pixel conversion, which OSMD's internal units don't
// convert to SVG pixels at a uniform ratio for both axes (checked: page
// width converts at a clean 10x, page height does not, so any hand-rolled
// scale factor would have silently drifted).
//
// This is a "go look here" signal, not a correctness verdict -- the
// legend in player/index.html says so explicitly, and this function
// fails soft (logs, doesn't throw) if duration-check.json is missing
// (e.g. a future piece that hasn't had the check run on it yet).
async function highlightDurationMismatches(slug) {
  let data;
  try {
    const res = await fetch(`../interpretations/${slug}/duration-check.json`);
    if (!res.ok) return; // no check run for this piece yet -- not an error
    data = await res.json();
  } catch (err) {
    console.warn('Could not load duration-check.json:', err);
    return;
  }
  const flagged = new Set(data.measures || []);
  if (flagged.size === 0) return;

  const measureList = osmd.GraphicSheet.MeasureList; // [measureIndex][staffIndex]
  let highlightedCount = 0;
  for (const staves of measureList) {
    const first = staves.find(Boolean);
    if (!first) continue;
    const measureNumber = first.MeasureNumber;
    if (!flagged.has(measureNumber)) continue;

    // Union the bounding box across every staff of this measure (treble +
    // bass), in that staff's own SVG's coordinate space -- every staff of
    // one measure is always drawn in the same page/SVG.
    let svgRoot = null;
    let minX = Infinity, minY = Infinity, maxX = -Infinity, maxY = -Infinity;
    for (const staffMeasure of staves) {
      if (!staffMeasure || !staffMeasure.svgGElement) continue;
      const g = staffMeasure.svgGElement;
      const bbox = g.getBBox();
      if (!svgRoot) svgRoot = g.closest('svg');
      minX = Math.min(minX, bbox.x);
      minY = Math.min(minY, bbox.y);
      maxX = Math.max(maxX, bbox.x + bbox.width);
      maxY = Math.max(maxY, bbox.y + bbox.height);
    }
    if (!svgRoot || minX === Infinity) continue;

    const rect = document.createElementNS('http://www.w3.org/2000/svg', 'rect');
    rect.setAttribute('x', minX - 4);
    rect.setAttribute('y', minY - 4);
    rect.setAttribute('width', maxX - minX + 8);
    rect.setAttribute('height', maxY - minY + 8);
    rect.setAttribute('class', 'duration-mismatch-highlight');
    rect.setAttribute('data-measure', String(measureNumber));
    // Insert as the SVG's first child so it draws *behind* the notation
    // (OSMD renders everything else after this point in document order).
    svgRoot.insertBefore(rect, svgRoot.firstChild);
    highlightedCount += 1;
  }
  if (highlightedCount > 0) {
    const legend = document.getElementById('duration-legend');
    if (legend) legend.hidden = false;
  }
}

// Walk the OSMD cursor from the very start to the very end once, recording
// each stop's quarter-note position (Iterator.currentTimeStamp.RealValue),
// then reset it to the start and hide it. This lets tick() step the cursor
// forward to match elapsed playback time without needing a "seek" API,
// which OSMD's cursor doesn't have.
function buildCursorTimestamps() {
  cursorTimestamps = [];
  measureStartWholeNotes = new Map();
  osmd.cursor.reset();
  osmd.cursor.show();
  // The cursor starts at the first position already; record it, then step.
  while (true) {
    const iterator = osmd.cursor.iterator;
    const ts = iterator && iterator.currentTimeStamp;
    if (ts) {
      cursorTimestamps.push(ts.RealValue);
      // Record the FIRST cursor stop seen for each printed measure number --
      // this is the click-to-seek reverse mapping's data source (see the
      // global declaration above). iterator.CurrentMeasure.MeasureNumber is
      // the same printed measure number highlightDurationMismatches() above
      // already keys off of (GraphicalMeasure.MeasureNumber), so a click
      // resolved to a measure number via that same bbox approach looks up
      // cleanly here.
      const measureNumber = iterator.CurrentMeasure && iterator.CurrentMeasure.MeasureNumber;
      if (measureNumber != null && !measureStartWholeNotes.has(measureNumber)) {
        measureStartWholeNotes.set(measureNumber, ts.RealValue);
      }
    }
    if (iterator && iterator.EndReached) break;
    osmd.cursor.next();
    if (osmd.cursor.iterator && osmd.cursor.iterator.EndReached) break;
  }
  osmd.cursor.reset();
  osmd.cursor.hide();
  cursorIndex = -1;
}

// Resolve a mouse click (viewport coordinates, i.e. clientX/clientY) to the
// printed MeasureNumber of whichever measure's grand staff (treble + bass
// union, same bbox-union approach as highlightDurationMismatches() above)
// contains that point, or null if the click missed every measure (e.g. a
// click in the page margin, or before OSMD has rendered anything yet).
// Deliberately uses getBoundingClientRect() (real screen pixels, already
// accounts for SVG viewBox scaling/CSS sizing) rather than SVG user-unit
// bboxes + a hand-derived CTM, since clientX/clientY from the click event
// are already in that same screen-pixel space.
function findMeasureNumberAtPoint(clientX, clientY) {
  if (!osmd || !osmd.GraphicSheet) return null;
  const PAD = 4; // a few px of forgiveness around each measure's tight bbox
  for (const staves of osmd.GraphicSheet.MeasureList) {
    const first = staves.find(Boolean);
    if (!first) continue;
    let minX = Infinity, minY = Infinity, maxX = -Infinity, maxY = -Infinity;
    let found = false;
    for (const staffMeasure of staves) {
      if (!staffMeasure || !staffMeasure.svgGElement) continue;
      const rect = staffMeasure.svgGElement.getBoundingClientRect();
      minX = Math.min(minX, rect.left);
      minY = Math.min(minY, rect.top);
      maxX = Math.max(maxX, rect.right);
      maxY = Math.max(maxY, rect.bottom);
      found = true;
    }
    if (!found) continue;
    if (clientX >= minX - PAD && clientX <= maxX + PAD && clientY >= minY - PAD && clientY <= maxY + PAD) {
      return first.MeasureNumber;
    }
  }
  return null;
}

// Step the OSMD cursor forward (cursor.next(), the only direction OSMD's
// cursor supports) until it's sitting at the last recorded stop whose
// whole-note position is <= targetWholeNotes. Shared by both directions of
// this page's time<->cursor sync: updateCursorForElapsed() (time -> cursor,
// called every animation frame during playback) and playFrom-a-click below
// (also time -> cursor, just driven by a seek instead of elapsed audio
// time) -- kept as one function so there's exactly one cursor-stepping
// implementation, not two that could drift apart.
function advanceCursorTo(targetWholeNotes) {
  while (
    cursorIndex + 1 < cursorTimestamps.length &&
    cursorTimestamps[cursorIndex + 1] <= targetWholeNotes
  ) {
    osmd.cursor.next();
    cursorIndex += 1;
  }
}

function play(seekSeconds = 0) {
  // Guard against overlapping playback: if Play is clicked again while a
  // previous playback is still running (e.g. a piece hasn't finished, a
  // double-click, or a click-to-seek during active playback), stop() the
  // old scheduledVoices FIRST. Previously this just overwrote the
  // scheduledVoices reference, orphaning the old oscillators -- they kept
  // sounding with no way back to them, so the Stop button could only ever
  // silence the LATEST playback, not earlier overlapping ones. That's what
  // "the stop button isn't working" looks like from the outside: press
  // Stop, some audio keeps playing anyway. Reusing this exact
  // stop()-then-play() pattern is also how a click during active playback
  // restarts cleanly from the new position instead of layering on top of
  // whatever was already sounding.
  if (scheduledVoices) {
    stop();
  }

  if (!audioCtx) audioCtx = new (window.AudioContext || window.webkitAudioContext)();
  if (audioCtx.state === 'suspended') audioCtx.resume();

  const startTime = audioCtx.currentTime + 0.15;
  // seekSeconds > 0 means "start playback from partway through the piece"
  // (click-to-seek). @avioweave/midi-player's scheduleSong() has no
  // built-in seek/offset option -- it always schedules every event in
  // song.events at `startAt + event.start` (see vendor-midi-player.bundle.js).
  // To start from seekSeconds we (a) drop every event that starts before
  // that point so earlier notes don't sound, (b) shift the remaining
  // events' start times back by seekSeconds so the EARLIEST kept event now
  // starts at offset 0 again, and (c) set playbackStartCtxTime to
  // startTime - seekSeconds (NOT startTime) so tick()'s elapsed calculation
  // (audioCtx.currentTime - playbackStartCtxTime) still reports position on
  // the FULL piece's original timeline -- this is what
  // updateCursorForElapsed()/the "Finished" check in tick() both assume,
  // and it's what keeps cursor sync correct after a seek for exactly the
  // same reason the tempo-sync fix above reads each piece's own real tempo:
  // one absolute elapsed-time basis, never two.
  playbackStartCtxTime = startTime - seekSeconds;
  const songToSchedule = seekSeconds > 0
    ? {
      ...parsedSong,
      events: parsedSong.events
        .filter((event) => event.start >= seekSeconds)
        .map((event) => ({ ...event, start: event.start - seekSeconds })),
    }
    : parsedSong;
  scheduledVoices = AvioweaveMidiPlayer.scheduleSong(audioCtx, songToSchedule, { startAt: startTime });
  setStatus(seekSeconds > 0 ? 'Playing (from clicked position)…' : 'Playing…');
  if (osmd && cursorTimestamps.length) {
    cursorIndex = 0;
    osmd.cursor.reset();
    osmd.cursor.show();
    if (seekSeconds > 0) {
      // Jump the cursor to match immediately, rather than waiting for the
      // next animation frame's updateCursorForElapsed() call to catch up
      // one stop at a time -- same advanceCursorTo() stepping helper,
      // just called with the seek target instead of elapsed audio time.
      advanceCursorTo(seekSeconds / osmdSecondsPerWholeNote);
    }
  }
  tick();
}

// Click-to-seek-and-play: resolve the click to a measure, look up that
// measure's recorded whole-note position in measureStartWholeNotes (built
// by buildCursorTimestamps() during load), convert to seconds using this
// piece's own real tempo (osmdSecondsPerWholeNote -- the same per-piece
// value the existing time->cursor sync already reads from the MusicXML,
// see the 2027-01-02 tempo bug fix above), then (re)start playback there.
// Works identically whether playback is currently stopped (play() just
// starts fresh at the new position) or already running (play() calls
// stop() first, per the existing guard above, then starts fresh) --
// deliberately the same stop()-then-play() restart path already used for
// the overlapping-Play-click case, not a second bespoke restart system.
function handleScoreClick(event) {
  const measureNumber = findMeasureNumberAtPoint(event.clientX, event.clientY);
  if (measureNumber == null) return;
  const wholeNotes = measureStartWholeNotes.get(measureNumber);
  if (wholeNotes == null) return;
  const seekSeconds = wholeNotes * osmdSecondsPerWholeNote;
  play(seekSeconds);
}

// Advance the OSMD cursor to the stop matching the given elapsed playback
// time (in seconds), using the one-time precomputed timestamp list. Only
// ever steps forward with cursor.next() -- matches how this page plays
// (no seeking/scrubbing controls), and OSMD's cursor itself has no
// direct seek.
//
// BUG FIX (2027-01-01): cursorTimestamps comes from walking OSMD's cursor
// over the DISPLAYED MusicXML, which is NOT repeat-expanded. <slug>.mid
// (the audio) now IS repeat-expanded for pieces whose printed repeat this
// project plays back in full (Devil's Blast Galop as of this fix; likely
// others -- check each piece's provenance.json). That means parsedSong's
// audio duration is longer than what the cursor's own timestamps cover.
// Once cursorIndex reaches the last entry, the loop below simply had
// nothing left to advance to -- so the cursor just sat there, fully
// visible, at the last note it knew about, for the entire repeated tail,
// while the audio kept playing underneath it. Reported symptom: "once it
// reaches the end, the green highlight just stays there while the music
// continues to play." This isn't a corruption, just a stale highlight with
// nothing more to point at -- fixed by hiding the cursor once elapsed time
// clearly passes the score's own last known position (with a small buffer
// for the last displayed note's own ring-out), rather than leaving a
// highlight sitting on a note that finished playing seconds/measures ago.
// This does NOT make the cursor track the repeat itself -- that would need
// cursorTimestamps built from the expanded structure, a separate, bigger
// fix -- it just stops the highlight from looking stuck/broken in the
// meantime.
function updateCursorForElapsed(elapsedSeconds) {
  if (!osmd || !cursorTimestamps.length || cursorIndex < 0) return;
  const elapsedWholeNotes = elapsedSeconds / osmdSecondsPerWholeNote;
  advanceCursorTo(elapsedWholeNotes);
  const lastKnownWholeNotes = cursorTimestamps[cursorTimestamps.length - 1];
  const CURSOR_TAIL_BUFFER_WHOLE_NOTES = 1; // let the final displayed note ring out before hiding
  if (
    cursorIndex === cursorTimestamps.length - 1 &&
    elapsedWholeNotes > lastKnownWholeNotes + CURSOR_TAIL_BUFFER_WHOLE_NOTES
  ) {
    osmd.cursor.hide();
    cursorIndex = -1; // stop re-checking this branch every frame for the rest of playback
  }
}

function tick() {
  const elapsed = audioCtx.currentTime - playbackStartCtxTime;
  updateCursorForElapsed(Math.max(0, elapsed));
  if (elapsed < parsedSong.duration + 0.5) {
    rafHandle = requestAnimationFrame(tick);
  } else {
    setStatus('Finished.');
    if (osmd) osmd.cursor.hide();
    // Playback reached its natural end -- the oscillators have already
    // stopped themselves (scheduled via source.stop(stopTime) at schedule
    // time), so there's nothing left for stop() to silence. Clear the
    // reference so a later play() doesn't call stop() on already-finished
    // AudioBufferSourceNodes (calling .stop() twice on the same node
    // throws InvalidStateError).
    scheduledVoices = null;
  }
}

function stop() {
  // scheduleSong() returns real oscillator ScheduledVoices already started;
  // stop each one now instead of waiting for its natural stopTime.
  if (scheduledVoices) {
    const now = audioCtx.currentTime;
    for (const voice of scheduledVoices) {
      // A voice whose stopTime has already passed (or whose source was
      // already stopped some other way) will throw InvalidStateError on a
      // second .stop() call -- guard each one individually so one already-
      // finished voice can't prevent the rest from being silenced.
      if (voice.source) {
        try {
          voice.source.stop(now);
        } catch (err) {
          // Already stopped; nothing to do.
        }
      }
    }
    scheduledVoices = null;
  }
  if (rafHandle) cancelAnimationFrame(rafHandle);
  if (osmd) {
    osmd.cursor.reset();
    osmd.cursor.hide();
  }
  cursorIndex = -1;
  setStatus('Stopped.');
}

window.addEventListener('DOMContentLoaded', () => {
  document.getElementById('play').addEventListener('click', () => play());
  document.getElementById('stop').addEventListener('click', stop);
  // Click-to-seek-and-play: delegate from the score container (its <svg>
  // pages don't exist yet at this point -- OSMD renders them into
  // #osmd-score asynchronously in loadAndRender() below) rather than
  // attaching per-note/per-measure listeners after every render.
  // handleScoreClick() no-ops safely if OSMD hasn't rendered yet or the
  // click missed every measure.
  document.getElementById('osmd-score').addEventListener('click', handleScoreClick);
  loadAndRender().catch((err) => {
    console.error(err);
    setStatus('Error: ' + err.message);
  });
});

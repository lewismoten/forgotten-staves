// Renders the transcription as a real (if simplified) grand staff using the
// Bravura-derived SMuFL glyphs in assets/music-symbols/, positioned next to
// the WebAudio playback so a visitor can see the score while it plays, not
// just hear it.
//
// This is a deliberately simplified renderer, not a full engraving system:
// - Horizontal spacing is proportional to each note's real start time (in
//   seconds), not proper rhythmic/beam-grouped engraving spacing.
// - Only the accidentals actually needed relative to this piece's G-major
//   (1 sharp) key signature are drawn (sharp/natural); flats are not used
//   since note spelling here assumes a sharp-preferred chromatic mapping.
// - No beaming, stems, slurs, dynamics, or lyrics are drawn - only
//   noteheads, clefs, the key signature's sharp, barlines, and a
//   ledger-line stub for notes outside the staff.
// A full justified, beamed, paginated engraving is a real next step, not
// done here - see docs/progress.md.

const STAFF_SPACE = 250; // SVG units per staff line gap (per catalog.json)
const STEP = STAFF_SPACE / 2; // vertical distance per diatonic step (125)
const LETTER_INDEX = { C: 0, D: 1, E: 2, F: 3, G: 4, A: 5, B: 6 };

// Fixed tempo assumption for this piece/pipeline (120bpm, chosen -- not
// printed on the source; see provenance.json). Needed to classify each
// note's duration into a real note value (half/quarter/eighth/etc.) and
// detect augmentation dots. A future multi-tempo piece will need this
// passed in per-piece instead of hardcoded here.
const SECONDS_PER_QUARTER = 0.5;

// Standard note-value lengths in quarter-note units, longest first, each
// checked both plain and dotted (dotted = base * 1.5). Used to pick a
// notehead shape (open for half/whole, filled for quarter-or-shorter) and
// whether to draw an augmentation dot -- rendering every note as an
// identical filled blob with no dots was the literal complaint that
// prompted this (notes "not looking normal" compared to real engraving).
const NOTE_VALUE_BASES = [4, 2, 1, 0.5, 0.25, 0.125, 0.0625];
const DURATION_TOLERANCE = 0.08; // quarter-note units; OMR durations aren't exact

function classifyDuration(durationSeconds) {
  const units = durationSeconds / SECONDS_PER_QUARTER;
  for (const base of NOTE_VALUE_BASES) {
    if (Math.abs(units - base * 1.5) < DURATION_TOLERANCE) return { base, dotted: true };
    if (Math.abs(units - base) < DURATION_TOLERANCE) return { base, dotted: false };
  }
  // Doesn't cleanly match a standard value (OMR rhythm uncertainty, or a
  // tie/tuplet this renderer doesn't model) -- fall back to a plain filled
  // notehead, no dot, rather than guessing.
  return { base: null, dotted: false };
}

function noteheadGlyphId(base) {
  if (base === 4) return 'noteheadWhole';
  if (base === 2) return 'noteheadHalf';
  return 'noteheadBlack';
}

// Sharp-preferred MIDI pitch-class -> {letter, accidental} spelling, aware of
// this piece's 1-sharp (F#) key signature: plain "F" pitch class is spelled
// as a natural-sign F (since F# is the in-key default), F# itself needs no
// accidental mark, and the other black keys are spelled as sharps.
const PITCH_CLASS_SPELLING = [
  { letter: 'C', accidental: null },
  { letter: 'C', accidental: 'sharp' },
  { letter: 'D', accidental: null },
  { letter: 'D', accidental: 'sharp' },
  { letter: 'E', accidental: null },
  { letter: 'F', accidental: 'natural' },
  { letter: 'F', accidental: null }, // F#, matches the key signature
  { letter: 'G', accidental: null },
  { letter: 'G', accidental: 'sharp' },
  { letter: 'A', accidental: null },
  { letter: 'A', accidental: 'sharp' },
  { letter: 'B', accidental: null },
];

function midiToSpelling(midi) {
  const pc = ((midi % 12) + 12) % 12;
  const octave = Math.floor(midi / 12) - 1; // MIDI 60 = C4
  const { letter, accidental } = PITCH_CLASS_SPELLING[pc];
  const diatonicIndex = octave * 7 + LETTER_INDEX[letter];
  return { letter, octave, accidental, diatonicIndex };
}

// Per-clef reference: a known staff line's diatonic index and its y (SVG
// units, top of 5-line staff = y0, lines every STAFF_SPACE down).
const CLEFS = {
  treble: { referenceDiatonicIndex: 4 * 7 + 4 /* G4 on line 4 of 5 (top-down) */, referenceY: 750 },
  bass: { referenceDiatonicIndex: 3 * 7 + 3 /* F3 on line 2 of 5 (top-down) */, referenceY: 250 },
};

// Middle line of each staff (stem direction flips here, standard engraving
// convention: notes below the middle line point the stem up, notes above
// point it down).
const MIDDLE_LINE_DIATONIC = {
  treble: 4 * 7 + 6, // B4
  bass: 3 * 7 + 1, // D3
};

function noteY(diatonicIndex, clefName) {
  const clef = CLEFS[clefName];
  return clef.referenceY - (diatonicIndex - clef.referenceDiatonicIndex) * STEP;
}

class ScoreRenderer {
  constructor(container, glyphs) {
    this.container = container;
    this.glyphs = glyphs; // id -> inner SVG markup string (see loadGlyphs)
    this.pxPerSecond = 700;
    this.staffGapY = 1600; // vertical gap between treble and bass staff blocks
    this.leftMargin = 90;
  }

  glyphMarkup(id, x, y, scale = 1) {
    const inner = this.glyphs[id];
    if (!inner) return '';
    return `<g transform="translate(${x.toFixed(1)},${y.toFixed(1)}) scale(${scale})">${inner}</g>`;
  }

  staffLinesMarkup(x0, x1, yTop) {
    let s = '';
    for (let i = 0; i < 5; i++) {
      const y = yTop + i * STAFF_SPACE;
      s += `<line x1="${x0}" y1="${y}" x2="${x1}" y2="${y}" stroke="#222" stroke-width="4"/>`;
    }
    return s;
  }

  ledgerLinesMarkup(x, diatonicIndex, clefName) {
    const clef = CLEFS[clefName];
    let s = '';
    const y = noteY(diatonicIndex, clefName);
    if (y < 0) {
      // above the staff: ledger lines at every full line position above y=0
      for (let ly = -STAFF_SPACE; ly >= y - 1; ly -= STAFF_SPACE) {
        s += `<line x1="${x - 35}" y1="${ly}" x2="${x + 35}" y2="${ly}" stroke="#222" stroke-width="4"/>`;
      }
    } else if (y > 1000) {
      for (let ly = 1000 + STAFF_SPACE; ly <= y + 1; ly += STAFF_SPACE) {
        s += `<line x1="${x - 35}" y1="${ly}" x2="${x + 35}" y2="${ly}" stroke="#222" stroke-width="4"/>`;
      }
    }
    return s;
  }

  // parts: [{name, notes: [{pitch, velocity, start, end}]}] from midi-parser.js.
  // Convention used here (documented in docs/progress.md and notes.md): part
  // 0 (first track with notes) renders on the treble staff, part 1 on bass.
  render(parts) {
    const treble = parts[0] || { notes: [] };
    const bass = parts[1] || { notes: [] };
    const allNotes = [...treble.notes, ...bass.notes];
    const maxTime = allNotes.reduce((m, n) => Math.max(m, n.end), 0);
    const width = this.leftMargin + maxTime * this.pxPerSecond + 200;
    const height = this.staffGapY + 1200;

    let body = '';
    body += this.staffLinesMarkup(this.leftMargin - 40, width - 40, 0);
    body += this.staffLinesMarkup(this.leftMargin - 40, width - 40, this.staffGapY);
    body += this.glyphMarkup('gClef', this.leftMargin - 30, CLEFS.treble.referenceY, 0.55);
    body += this.glyphMarkup('fClef', this.leftMargin - 30, this.staffGapY + CLEFS.bass.referenceY - 125, 0.55);
    // Key signature: one sharp (F#) on both staves. Standard engraving
    // position: treble = top line (F5); bass = second line from top (F3,
    // NOT F4 -- an earlier version of this code placed it an octave too
    // high, a real bug caught by comparing against the actual scan).
    body += this.glyphMarkup('accidentalSharp', this.leftMargin + 90, noteY(5 * 7 + 3, 'treble') - 62, 0.45);
    body += this.glyphMarkup(
      'accidentalSharp',
      this.leftMargin + 90,
      this.staffGapY + noteY(3 * 7 + 3, 'bass') - 62,
      0.45
    );

    const drawPart = (notes, clefName, yOffset) => {
      let out = '';
      for (const n of notes) {
        const { diatonicIndex, accidental } = midiToSpelling(n.pitch);
        const x = this.leftMargin + 260 + n.start * this.pxPerSecond;
        const y = yOffset + noteY(diatonicIndex, clefName);
        out += this.ledgerLinesMarkup(x, diatonicIndex, clefName).replace(
          /y1="([-\d.]+)" x2="([-\d.]+)" y2="([-\d.]+)"/g,
          (m, y1, x2, y2) => `y1="${(+y1 + yOffset).toFixed(1)}" x2="${x2}" y2="${(+y2 + yOffset).toFixed(1)}"`
        );
        if (accidental) {
          const glyphId = accidental === 'sharp' ? 'accidentalSharp' : 'accidentalNatural';
          out += this.glyphMarkup(glyphId, x - 40, y - 62, 0.5);
        }
        // Stem: a plain vertical line (no beaming/flags yet -- see the file
        // header), direction following the standard convention of flipping
        // at the staff's middle line, since a stem-less notehead reads as
        // visibly abnormal compared to real engraving (this was the exact
        // complaint that prompted adding stems at all). Whole notes get no
        // stem (standard convention).
        const { base, dotted } = classifyDuration(n.end - n.start);
        const stemUp = diatonicIndex < MIDDLE_LINE_DIATONIC[clefName];
        const stemLength = STAFF_SPACE * 3.2;
        const stemX = x + (stemUp ? 95 : -95);
        const stemY1 = y;
        const stemY2 = y + (stemUp ? -stemLength : stemLength);
        if (base !== 4) {
          out += `<line x1="${stemX.toFixed(1)}" y1="${stemY1.toFixed(1)}" x2="${stemX.toFixed(1)}" y2="${stemY2.toFixed(1)}" stroke="#111" stroke-width="10"/>`;
        }

        out += `<g class="note" data-start="${n.start.toFixed(3)}" data-end="${n.end.toFixed(3)}">`;
        out += this.glyphMarkup(noteheadGlyphId(base), x, y - 63, 0.5);
        out += '</g>';
        if (dotted) {
          // Augmentation dot beside the notehead. Not nudged into the
          // nearest space when the note sits on a line (a further
          // engraving refinement, not done here) -- still a real
          // improvement over no dot at all.
          out += this.glyphMarkup('augmentationDot', x + 80, y - 63, 0.5);
        }
      }
      return out;
    };

    body += drawPart(treble.notes, 'treble', 0);
    body += drawPart(bass.notes, 'bass', this.staffGapY);

    this.cursorX = this.leftMargin + 260;
    body += `<line id="playback-cursor" x1="${this.cursorX}" y1="-100" x2="${this.cursorX}" y2="${height - 100}" stroke="#c0392b" stroke-width="6" opacity="0"/>`;

    // Played/playing note highlight: the glyph markup's own <path> has no
    // inline fill attribute (only its stripped-off wrapper <svg> did -- see
    // loadGlyphs()), so it inherits `fill` from this ancestor <g>. That lets
    // a plain CSS class toggle the notehead color without touching the
    // glyph markup itself.
    const style =
      '<style>.note{fill:#111;}.note.playing{fill:#c0392b;}.note.played{fill:#8a8a8a;}</style>';

    const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="-40 -300 ${width} ${height}" width="${width / 4}" height="${height / 4}">${style}${body}</svg>`;
    // innerHTML here is built entirely from this project's own bundled
    // glyph SVGs (player/assets/music-symbols/, fetched same-origin) plus
    // numbers this code computed itself (note times/pitches from our own
    // transcription.mid) - there is no user-supplied or third-party text
    // anywhere in `svg`, so this isn't an XSS vector the way innerHTML of
    // user input would be.
    this.container.innerHTML = svg;
    this.svgEl = this.container.querySelector('svg');
    this.cursorEl = this.container.querySelector('#playback-cursor');
    this.noteEls = [...this.svgEl.querySelectorAll('.note')].map((el) => ({
      el,
      start: parseFloat(el.dataset.start),
      end: parseFloat(el.dataset.end),
    }));
  }

  // Moves the red cursor line to the given playback time (seconds),
  // highlights every note currently sounding (data-start <= t < data-end,
  // with a small tolerance either side so fast/short notes still read as
  // visibly lit), dims notes already played, and scrolls the cursor into
  // view. Call this from a requestAnimationFrame loop while audio is
  // playing.
  updateCursor(timeSeconds) {
    if (!this.cursorEl) return;
    const x = this.leftMargin + 260 + timeSeconds * this.pxPerSecond;
    this.cursorEl.setAttribute('x1', x.toFixed(1));
    this.cursorEl.setAttribute('x2', x.toFixed(1));
    this.cursorEl.setAttribute('opacity', '1');

    const tolerance = 0.03;
    for (const note of this.noteEls) {
      const isPlaying = timeSeconds >= note.start - tolerance && timeSeconds < note.end + tolerance;
      const isPlayed = !isPlaying && timeSeconds >= note.end + tolerance;
      note.el.classList.toggle('playing', isPlaying);
      note.el.classList.toggle('played', isPlayed);
    }

    if (this.container.scrollWidth > this.container.clientWidth) {
      const target = Math.max(0, (x - this.leftMargin) / 4 - 100);
      this.container.scrollLeft = target;
    }
  }

  hideCursor() {
    if (this.cursorEl) this.cursorEl.setAttribute('opacity', '0');
    for (const note of this.noteEls || []) {
      note.el.classList.remove('playing', 'played');
    }
  }
}

// Fetches the raw SVG text for each requested glyph id from catalog.json +
// svg/* and returns a map of id -> inner markup (the glyph's own <path>
// elements, with the outer <svg>/<metadata>/license wrapper stripped so they
// can be embedded as <g> children of this renderer's own SVG).
async function loadGlyphs(assetBase, ids) {
  const catalogRes = await fetch(`${assetBase}/catalog.json`);
  const catalog = await catalogRes.json();
  const byId = {};
  catalog.items.forEach((item) => (byId[item.id] = item));

  const out = {};
  await Promise.all(
    ids.map(async (id) => {
      const item = byId[id];
      if (!item) {
        console.warn('Unknown glyph id requested:', id);
        return;
      }
      const res = await fetch(`${assetBase}/${item.file}`);
      const text = await res.text();
      const match = text.match(/<\/metadata>([\s\S]*)<\/svg>\s*$/);
      out[id] = match ? match[1] : '';
    })
  );
  return out;
}

if (typeof module !== 'undefined') {
  module.exports = { ScoreRenderer, loadGlyphs, midiToSpelling, noteY, STAFF_SPACE, STEP };
}

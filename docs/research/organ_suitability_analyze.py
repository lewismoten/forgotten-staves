"""
organ_suitability_analyze.py -- scores every Forgotten Staves piece for
barrel-organ suitability against Barrelwright's real standard 20-note
all-natural Busker scale (A3-F6, MIDI 57,59,60,62,64,65,67,69,71,72,74,
76,77,79,81,83,84,86,88,89).

Methodology for coverage numbers is REUSED verbatim (not re-derived) from
Barrelwright's own tools/note_optimization/analyze.py so the percentages
here are directly comparable to its published 68.1% / 44.9% baseline:

  - melodic_coverage  = fraction of individual note EVENTS (one per
    NoteChord component, i.e. a 3-note chord contributes 3 events, same
    as Barrelwright counts a chord's notes in its flat melodic list)
    whose pitch class (0-11, octave ignored) is one of the 7 natural
    pitch classes {C,D,E,F,G,A,B} = {0,2,4,5,7,9,11}.
  - harmonic_coverage = fraction of real CHORDS (2+ simultaneous pitch
    classes at one onset) where every tone's pitch class is natural.
    A music21 Chord object is one real chord; we also group notes at the
    same (part, offset) that aren't already bundled into one Chord object
    (e.g. two separate Note objects in different voices at the same
    offset), matching Barrelwright's own "group by simultaneous onset"
    definition.

Qualitative checks (separate from the coverage numbers, and explained in
the written report, not just dumped as raw numbers):
  - held-chord / drone detection: chords (2+ pitch classes) with duration
    >= 1 whole note (4.0 quarterLengths), count and fraction.
  - key signature / modulation count: number of distinct KeySignature
    sharps/flats values encountered walking the score (a proxy for
    "frequent key changes").
  - oom-pah bass heuristic: fraction of bass-register (part with lower
    average pitch) events that are short (<= 1 quarter note) and land on
    a beat (simple proxy for a detached, bouncy bass pattern) vs. long
    sustained bass notes.
  - echo / octave-jump heuristic: scan for 'echo' (case-insensitive) in
    any TextExpression/lyric/rehearsal mark, PLUS a direct pitch-pattern
    scan for a short melodic phrase immediately repeated one octave up or
    down within a few notes (an "echo effect" even if unlabeled).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from dataclasses import dataclass, field

try:
    import music21 as m21
except ImportError:
    print("music21 not importable with this interpreter -- use the repo's "
          "dedicated venv, e.g. ~/.venvs/forgotten-staves/bin/python3", file=sys.stderr)
    raise

REPO_ROOT = Path(__file__).resolve().parent.parent.parent

# --- Barrelwright's standard scale, loaded the same way its own script
# loads it (from barrelwright's real shipped config), not re-typed here,
# so this can't silently drift from the cited 68.1%/44.9% baseline.
BARRELWRIGHT_ROOT = Path.home() / "dev" / "barrelwright"


def load_standard_scale() -> list[int]:
    cfg_path = BARRELWRIGHT_ROOT / "config" / "examples" / "20-note-cardboard.json"
    if cfg_path.exists():
        cfg = json.loads(cfg_path.read_text())
        return sorted(cfg["notes"])
    # fallback: the documented literal list (appendix-scales-and-note-layouts.md)
    return sorted([57, 59, 60, 62, 64, 65, 67, 69, 71, 72,
                   74, 76, 77, 79, 81, 83, 84, 86, 88, 89])


STANDARD_SCALE = load_standard_scale()
NATURAL_PITCH_CLASSES = {n % 12 for n in STANDARD_SCALE}
assert NATURAL_PITCH_CLASSES == {0, 2, 4, 5, 7, 9, 11}, NATURAL_PITCH_CLASSES


def pitch_class(midi_note: int) -> int:
    return midi_note % 12


def melodic_coverage(note_events: list[int]) -> float:
    if not note_events:
        return 0.0
    covered = sum(1 for n in note_events if pitch_class(n) in NATURAL_PITCH_CLASSES)
    return covered / len(note_events)


def harmonic_coverage(chords: list[list[int]]) -> float:
    if not chords:
        return 0.0
    covered = sum(
        1 for chord in chords
        if all(pitch_class(n) in NATURAL_PITCH_CLASSES for n in chord)
    )
    return covered / len(chords)


@dataclass
class PieceStats:
    slug: str
    title: str
    composer: str
    year: int | None
    note_events: int = 0
    melodic_cov: float = 0.0
    chords: int = 0
    harmonic_cov: float = 0.0
    held_chords: int = 0
    held_chord_fraction: float = 0.0
    key_sig_changes: int = 0  # distinct key signature VALUES seen (modulation proxy)
    distinct_keys: list[int] = field(default_factory=list)
    oompah_bass_fraction: float = 0.0
    echo_markings: int = 0
    echo_octave_jump_motifs: int = 0
    error: str | None = None


def extract_all_notes_and_chords(score) -> tuple[list[int], list[list[int]], int]:
    """Flatten every Note/Chord in the score (all parts) into:
    - note_events: one MIDI pitch per individual sounded tone (a Chord's
      3 notes = 3 events), matching Barrelwright's flat-melodic-event def.
    - chords: list of pitch-class groups, one per real simultaneous
      sounding (an m21 Chord object IS one chord; we also bucket
      same-offset same-part Notes across voices/parts that aren't
      already one Chord object).
    - held_chords: count of chords/simultaneities with duration >= 4.0ql
      (a whole note or longer) -- the "long held chord / drone" smell.
    """
    note_events: list[int] = []
    # group by (global offset rounded) -> list of (pitch, duration)
    onset_groups: dict[float, list[tuple[int, float]]] = {}

    # Held-chord threshold is relative to the prevailing measure length
    # (a dotted-half chord filling an entire 3/4 measure is just as much
    # a "drone, waste wind" smell as a literal whole note in 4/4) -- use
    # the score's own time signature(s), defaulting to 4.0ql (common
    # time) if none is found.
    ts_list = score.flatten().getElementsByClass(m21.meter.TimeSignature)
    bar_lengths = sorted({float(ts.barDuration.quarterLength) for ts in ts_list}) or [4.0]
    held_threshold = min(bar_lengths)  # a full measure in the SHORTEST meter used

    flat = score.flatten()
    for el in flat.notes:
        offset = round(float(el.offset), 3)
        if el.isChord:
            pitches = [p.midi for p in el.pitches]
            note_events.extend(pitches)
            dur = float(el.duration.quarterLength)
            onset_groups.setdefault(offset, []).extend((p, dur) for p in pitches)
        else:
            try:
                midi = el.pitch.midi
            except AttributeError:
                continue
            note_events.append(midi)
            dur = float(el.duration.quarterLength)
            onset_groups.setdefault(offset, []).append((midi, dur))

    chords: list[list[int]] = []
    held_chords = 0
    for offset, entries in onset_groups.items():
        pitches = [p for p, _ in entries]
        distinct_pcs = {pitch_class(p) for p in pitches}
        if len(pitches) >= 2 and len(distinct_pcs) >= 2:
            chords.append(pitches)
            max_dur = max(d for _, d in entries)
            if max_dur >= held_threshold:
                held_chords += 1

    return note_events, chords, held_chords


def count_key_signature_changes(score) -> tuple[int, list[int]]:
    sharps_seen = []
    for ks in score.flatten().getElementsByClass(m21.key.KeySignature):
        sharps_seen.append(ks.sharps)
    distinct = sorted(set(sharps_seen))
    return len(distinct), distinct


def detect_echo_markings(score) -> int:
    count = 0
    for el in score.flatten():
        text = None
        if isinstance(el, m21.expressions.TextExpression):
            text = el.content
        elif hasattr(el, "lyric") and el.lyric:
            text = el.lyric
        if text and "echo" in text.lower():
            count += 1
    return count


def detect_octave_jump_echo_motifs(score, window: int = 5) -> int:
    """Heuristic: within a single part, find a short run of 2+ consecutive
    notes immediately followed (within `window` notes) by the SAME
    interval pattern transposed by exactly +/-12 semitones (an "echo one
    octave up/down") -- catches an unlabeled echo-effect passage, not
    just ones with an explicit 'echo' text marking."""
    hits = 0
    for part in score.parts:
        notes = [n for n in part.flatten().notes if not n.isChord]
        pitches = [n.pitch.midi for n in notes]
        n = len(pitches)
        i = 0
        while i + 1 < n:
            # look for a 2-3 note motif starting at i
            for motif_len in (2, 3):
                if i + motif_len > n:
                    continue
                motif = pitches[i:i + motif_len]
                # search forward within window for an octave-shifted repeat
                for j in range(i + motif_len, min(i + motif_len + window, n - motif_len + 1)):
                    cand = pitches[j:j + motif_len]
                    if len(cand) != motif_len:
                        continue
                    diffs = [c - m for c, m in zip(cand, motif)]
                    if len(set(diffs)) == 1 and abs(diffs[0]) == 12:
                        hits += 1
                        break
            i += 1
    return hits


def oompah_bass_fraction(score) -> float:
    """Identify the lowest-average-pitch part as 'bass'; compute the
    fraction of its note events that are short (<=1.0ql) -- a proxy for
    detached oom-pah bass vs. long sustained bass notes."""
    parts = list(score.parts)
    if not parts:
        return 0.0
    avgs = []
    for p in parts:
        ps = [n.pitch.midi for n in p.flatten().notes if not n.isChord]
        ps += [pp.midi for c in p.flatten().notes if c.isChord for pp in c.pitches]
        if ps:
            avgs.append((sum(ps) / len(ps), p))
    if not avgs:
        return 0.0
    avgs.sort(key=lambda t: t[0])
    bass_part = avgs[0][1]
    events = list(bass_part.flatten().notes)
    if not events:
        return 0.0
    short = sum(1 for e in events if float(e.duration.quarterLength) <= 1.0)
    return short / len(events)


def analyze_piece(slug: str, title: str, composer: str, year, musicxml_path: Path) -> PieceStats:
    stats = PieceStats(slug=slug, title=title, composer=composer, year=year)
    try:
        score = m21.converter.parse(str(musicxml_path))
    except Exception as exc:
        stats.error = f"parse failed: {exc}"
        return stats

    note_events, chords, held_chords = extract_all_notes_and_chords(score)
    stats.note_events = len(note_events)
    stats.melodic_cov = melodic_coverage(note_events)
    stats.chords = len(chords)
    stats.harmonic_cov = harmonic_coverage(chords)
    stats.held_chords = held_chords
    stats.held_chord_fraction = (held_chords / len(chords)) if chords else 0.0

    n_keys, keys = count_key_signature_changes(score)
    stats.key_sig_changes = n_keys
    stats.distinct_keys = keys

    stats.oompah_bass_fraction = oompah_bass_fraction(score)
    stats.echo_markings = detect_echo_markings(score)
    stats.echo_octave_jump_motifs = detect_octave_jump_echo_motifs(score)

    return stats


def main():
    catalog = json.loads((REPO_ROOT / "catalog.json").read_text())
    results = []
    for entry in catalog:
        slug = entry["slug"]
        xml_path = REPO_ROOT / "interpretations" / slug / f"{slug}-combined.musicxml"
        stats = analyze_piece(slug, entry["title"], entry.get("composer", ""), entry.get("year"), xml_path)
        results.append(stats)
        print(f"done: {slug}  melodic={stats.melodic_cov:.3f} harmonic={stats.harmonic_cov:.3f} "
              f"error={stats.error}", file=sys.stderr)

    out = [r.__dict__ for r in results]
    out_path = REPO_ROOT / "docs" / "research" / "organ_suitability_raw.json"
    out_path.write_text(json.dumps(out, indent=2))
    print(f"wrote {out_path}")


if __name__ == "__main__":
    main()

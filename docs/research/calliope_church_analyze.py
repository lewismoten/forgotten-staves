"""
calliope_church_analyze.py -- scores every Forgotten Staves piece for
fit on (1) a steamboat calliope (county-sim's `web/vendor/calliope-boat/
tune.js`: a 31-pipe rank built from a DIATONIC MAJOR scale, degrees
MAJOR=[0,2,4,5,7,9,11,12,14,16] semitones from a tonic, LOWEST_DEGREE=-7,
spanning ~4.4 octaves; transposable -- tonic can be set to any pitch --
and MAJOR-ONLY, no minor-mode constant exists anywhere in that vendored
module or the rest of county-sim's steamboat code -- see the write-up's
"minor mode?" note) and (2) a church pipe organ (qualitative only --
see below).

Calliope scoring, per piece, from the real MusicXML (same files the
barrel-organ analysis in this doc already uses):

  - For every candidate tonic pitch class (0-11) build the diatonic-7
    pitch-class set for a MAJOR key on that tonic: {0,2,4,5,7,9,11} + tonic,
    mod 12. (Minor is NOT scored as a separate mode -- the real calliope
    hardware/software has no minor-mode constant; see docstring above and
    the写-up's "minor mode?" note.)
  - For each of the 12 candidates, compute the fraction of the piece's
    flat note-event list (same flattening as the barrel-organ script:
    one event per sounded tone, chord members separated) that are
    diatonic to that candidate's 7-note set.
  - best_fit_pct = the single best (max) fraction over the 12 candidates,
    and best_fit_key = which pitch class achieved it.
  - Real key changes/modulations: walk the score in order, and at each
    KeySignature object record its sharps count. We additionally detect
    REAL modulation (not just a notated key-signature change that may be
    cosmetic/enharmonic) by segmenting the piece at each KeySignature
    change point and checking whether the best-fit diatonic percentage
    for the WHOLE piece (one key) is markedly worse than evaluating each
    segment independently against its OWN best-fit key. If segment-wise
    best-fit, averaged, is much higher than whole-piece best-fit, that's
    the signature of a real modulation (the piece is genuinely diatonic
    within each segment, just not in one key throughout). We report:
      - distinct_key_signatures: literal notated KeySignature value count
        (same metric already used for the barrel organ; cosmetic changes
        possible)
      - real_modulation_segments: count of KeySignature-delimited segments
        whose OWN best-fit diatonic % is >= 95% while the piece-wide
        best-fit % is below that segment's own, i.e. segments that are
        each clean in a DIFFERENT key. 1 segment = no modulation info
        (nothing to compare); 2+ such clean-but-different segments = a
        real modulation count (segments - 1, i.e. how many modulation
        POINTS occurred), used in the "poor fit because 2+ real
        modulations" criterion.

Church organ scoring is separate and qualitative (see the analysis doc
body, not this script) -- pitch coverage is irrelevant there since the
full chromatic range covers everything; it draws on genre/tempo metadata
already in catalog.json plus the same held-chord/oompah-bass numbers
already computed for the barrel organ (sustained harmonic writing and a
simple bass line are both organ-friendly signals already on hand).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from dataclasses import dataclass, field

try:
    import music21 as m21
except ImportError:
    print("music21 not importable -- use ~/.venvs/forgotten-staves/bin/python3", file=sys.stderr)
    raise

REPO_ROOT = Path(__file__).resolve().parent.parent.parent

MAJOR_DEGREES = [0, 2, 4, 5, 7, 9, 11, 12, 14, 16]  # from county-sim tune.js, semitones from tonic
DIATONIC_7 = sorted({d % 12 for d in MAJOR_DEGREES})  # -> {0,2,4,5,7,9,11} standard major scale


def pitch_class(midi: int) -> int:
    return midi % 12


def best_fit_major_key(note_events: list[int]) -> tuple[int, float, dict[int, float]]:
    """Returns (best_tonic_pc, best_fraction, {tonic_pc: fraction for all 12})."""
    if not note_events:
        return 0, 0.0, {i: 0.0 for i in range(12)}
    pcs = [pitch_class(n) for n in note_events]
    total = len(pcs)
    results = {}
    for tonic in range(12):
        diatonic_set = {(tonic + d) % 12 for d in DIATONIC_7}
        covered = sum(1 for pc in pcs if pc in diatonic_set)
        results[tonic] = covered / total
    best_tonic = max(results, key=results.get)
    return best_tonic, results[best_tonic], results


def extract_flat_note_events(score) -> list[int]:
    """Same flattening rule as the barrel-organ script: one MIDI pitch
    per individual sounded tone, chord members counted separately."""
    events: list[int] = []
    flat = score.flatten()
    for el in flat.notes:
        if el.isChord:
            events.extend(p.midi for p in el.pitches)
        else:
            try:
                events.append(el.pitch.midi)
            except AttributeError:
                continue
    return events


def segment_by_key_signature(score):
    """Split the score's flat note list into segments delimited by REAL
    KeySignature VALUE changes. IMPORTANT: a score can (and does, e.g.
    Arkansas Traveller's theme-and-variations form) insert a new
    KeySignature object at every variation/section even when its sharps
    VALUE is identical to the one already in force -- that is not a real
    modulation boundary and must not fragment the piece into many tiny,
    noise-sensitive windows. Consecutive KeySignature objects with the
    SAME sharps value are merged into one segment before returning."""
    flat = score.flatten()
    key_sigs = sorted(flat.getElementsByClass(m21.key.KeySignature), key=lambda k: k.offset)
    notes = sorted(flat.notes, key=lambda n: n.offset)

    if not key_sigs:
        events = extract_flat_note_events(score)
        return [(0, events)]

    # Merge consecutive same-value key signatures -- only keep a boundary
    # where the sharps value actually CHANGES from the previous one.
    merged_boundaries = []
    for ks in key_sigs:
        if not merged_boundaries or merged_boundaries[-1][1] != ks.sharps:
            merged_boundaries.append((ks.offset, ks.sharps))

    segments = []
    for idx, (off, sharps) in enumerate(merged_boundaries):
        next_off = merged_boundaries[idx + 1][0] if idx + 1 < len(merged_boundaries) else float("inf")
        seg_events = []
        for n in notes:
            if off <= n.offset < next_off:
                if n.isChord:
                    seg_events.extend(p.midi for p in n.pitches)
                else:
                    try:
                        seg_events.append(n.pitch.midi)
                    except AttributeError:
                        continue
        segments.append((sharps, seg_events))
    return segments


@dataclass
class CalliopeStats:
    slug: str
    title: str
    note_events: int = 0
    best_fit_pc: int = 0
    best_fit_key_name: str = ""
    best_fit_pct: float = 0.0
    distinct_key_signatures: int = 0
    real_modulation_points: int = 0
    segment_detail: list = field(default_factory=list)
    error: str | None = None


PC_NAMES = ["C", "C#/Db", "D", "D#/Eb", "E", "F", "F#/Gb", "G", "G#/Ab", "A", "A#/Bb", "B"]


def analyze_calliope(slug: str, title: str, musicxml_path: Path) -> CalliopeStats:
    stats = CalliopeStats(slug=slug, title=title)
    try:
        score = m21.converter.parse(str(musicxml_path))
    except Exception as exc:
        stats.error = f"parse failed: {exc}"
        return stats

    events = extract_flat_note_events(score)
    stats.note_events = len(events)
    best_pc, best_pct, _ = best_fit_major_key(events)
    stats.best_fit_pc = best_pc
    stats.best_fit_key_name = PC_NAMES[best_pc] + " major"
    stats.best_fit_pct = best_pct

    flat = score.flatten()
    key_sigs = flat.getElementsByClass(m21.key.KeySignature)
    distinct_sharps = sorted({ks.sharps for ks in key_sigs})
    stats.distinct_key_signatures = len(distinct_sharps) if distinct_sharps else 1

    # real-modulation detection: per-segment best fit vs whole-piece best fit
    segments = segment_by_key_signature(score)
    clean_segments = []
    for sharps, seg_events in segments:
        if len(seg_events) < 8:  # too short to judge meaningfully
            continue
        seg_pc, seg_pct, _ = best_fit_major_key(seg_events)
        clean_segments.append({
            "sharps": sharps,
            "n_events": len(seg_events),
            "best_fit_pc": seg_pc,
            "best_fit_key": PC_NAMES[seg_pc],
            "best_fit_pct": round(seg_pct, 4),
        })
    stats.segment_detail = clean_segments

    # Count real modulation points: consecutive clean segments (>=95% own
    # best-fit) whose best-fit KEY differs from each other AND from the
    # whole-piece best key -- i.e. genuinely different diatonic centers.
    clean_keys_in_order = [s["best_fit_pc"] for s in clean_segments if s["best_fit_pct"] >= 0.95]
    distinct_clean_keys = []
    for k in clean_keys_in_order:
        if not distinct_clean_keys or distinct_clean_keys[-1] != k:
            distinct_clean_keys.append(k)
    # modulation points = transitions between distinct consecutive clean keys
    stats.real_modulation_points = max(0, len(distinct_clean_keys) - 1)

    return stats


def main():
    catalog = json.loads((REPO_ROOT / "catalog.json").read_text())
    results = []
    for entry in catalog:
        slug = entry["slug"]
        xml_path = REPO_ROOT / "interpretations" / slug / f"{slug}-combined.musicxml"
        stats = analyze_calliope(slug, entry["title"], xml_path)
        results.append(stats)
        print(f"done: {slug}  best_fit={stats.best_fit_pct:.3f} key={stats.best_fit_key_name} "
              f"mods={stats.real_modulation_points} error={stats.error}", file=sys.stderr)

    out = [r.__dict__ for r in results]
    out_path = REPO_ROOT / "docs" / "research" / "calliope_suitability_raw.json"
    out_path.write_text(json.dumps(out, indent=2))
    print(f"wrote {out_path}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Checks a transcription.mid for raw note-on/note-off stream integrity.

Exists because this project's other diagnostics (check_measure_durations.py,
timing_check.py, score_check.py, zero_note_scan.py) all operate on the
MusicXML -- none of them actually open the shipped transcription.mid and
check that every note-on has a matching note-off at a sane time. That gap
let two real, audible bugs ship and go undetected by the normal review
process: magic-polka had 4 notes with NO note-off at all (silently
sustained forever once @avioweave/midi-player's parser has to guess an end
time for them) plus 22 notes lasting 9-18 beats in a fast 2/4 polka, and
gramercy-park-polka had 2 unclosed notes + 12 absurdly long ones even
AFTER a full Astra/Fable review pass that only checked the MusicXML's
measure-duration balance, not the shipped MIDI's own note stream (found
2027-01-02, reported by the project owner as "a note that never comes
off"). Root cause in both cases: tied/repeated notes at the same pitch
whose tie-chain isn't correctly closed before music21's score.write("midi")
-- the MusicXML's note DURATIONS can look fine while the exported MIDI's
raw note-on/off pairing is still broken, because the tie merge happens at
the MIDI-export step, not in the MusicXML's own <note> elements.

Usage:
    python3 ocr/midi_integrity_check.py interpretations/<slug>/transcription.mid
    python3 ocr/midi_integrity_check.py --all   # check every piece in catalog.json

Flags (per track, per (pitch, channel)):
  - UNCLOSED notes: a note-on with no matching note-off anywhere in the
    track -- these are the worst case (the note sustains indefinitely or
    however the player's parser happens to fall back).
  - LONG notes: a note-on/note-off pair whose duration exceeds
    --long-beats beats (default 6) -- implausible for a single note in
    nearly all of this project's dance/march repertoire and a strong
    signal of a tie-chain that merged notes it shouldn't have.

Exit code 0 if nothing flagged, 1 otherwise (so this can gate a commit the
same way validate_catalog.py does).
"""
import argparse
import json
import sys

try:
    import mido
except ImportError:
    print("FAIL: this script needs `mido` (pip install mido) -- not found", file=sys.stderr)
    sys.exit(2)


def check_midi_file(path, long_beats=6):
    """Returns (unclosed_count, long_notes, ticks_per_beat) for one MIDI file."""
    mid = mido.MidiFile(path)
    unclosed_total = 0
    long_notes = []  # (track_index, pitch, channel, start_tick, duration_beats)
    for track_index, track in enumerate(mid.tracks):
        notes_on = {}
        t = 0
        for msg in track:
            t += msg.time
            if msg.type == "note_on" and msg.velocity > 0:
                notes_on.setdefault((msg.note, msg.channel), []).append(t)
            elif msg.type == "note_off" or (msg.type == "note_on" and msg.velocity == 0):
                key = (msg.note, msg.channel)
                starts = notes_on.get(key)
                if starts:
                    start = starts.pop(0)
                    duration_beats = (t - start) / mid.ticks_per_beat
                    if duration_beats > long_beats:
                        long_notes.append((track_index, msg.note, msg.channel, start, duration_beats))
        for starts in notes_on.values():
            unclosed_total += len(starts)
    return unclosed_total, long_notes, mid.ticks_per_beat


def check_piece(slug, long_beats=6, quiet=False):
    path = f"interpretations/{slug}/transcription.mid"
    try:
        unclosed, long_notes, _ = check_midi_file(path, long_beats)
    except FileNotFoundError:
        if not quiet:
            print(f"{slug}: SKIP (no transcription.mid)")
        return True
    ok = unclosed == 0 and not long_notes
    if not ok and not quiet:
        print(f"{slug}: FAIL -- {unclosed} unclosed note(s), {len(long_notes)} note(s) over {long_beats} beats")
        for track_index, pitch, channel, start, dur in long_notes[:10]:
            print(f"    track {track_index} pitch {pitch} ch{channel} start_tick={start} duration={dur:.1f} beats")
        if len(long_notes) > 10:
            print(f"    ... and {len(long_notes) - 10} more")
    elif quiet is False:
        print(f"{slug}: OK")
    return ok


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("midi_path", nargs="?", help="Path to a single transcription.mid to check")
    parser.add_argument("--all", action="store_true", help="Check every piece in catalog.json")
    parser.add_argument("--long-beats", type=float, default=6, help="Flag any single note longer than this many beats (default 6)")
    parser.add_argument("--catalog", default="catalog.json")
    args = parser.parse_args()

    if args.all:
        with open(args.catalog, "r", encoding="utf-8") as f:
            catalog = json.load(f)
        all_ok = True
        for piece in catalog:
            ok = check_piece(piece["slug"], args.long_beats)
            all_ok = all_ok and ok
        sys.exit(0 if all_ok else 1)

    if not args.midi_path:
        parser.error("Provide a transcription.mid path, or use --all")

    unclosed, long_notes, tpb = check_midi_file(args.midi_path, args.long_beats)
    if unclosed == 0 and not long_notes:
        print(f"OK: {args.midi_path} -- no unclosed notes, no notes over {args.long_beats} beats")
        sys.exit(0)
    print(f"FAIL: {args.midi_path}")
    print(f"  unclosed notes: {unclosed}")
    print(f"  notes over {args.long_beats} beats: {len(long_notes)}")
    for track_index, pitch, channel, start, dur in long_notes:
        print(f"    track {track_index} pitch {pitch} ch{channel} start_tick={start} duration={dur:.1f} beats")
    sys.exit(1)


if __name__ == "__main__":
    main()

# Vim Galop (W. F. Sudds, Op.75, 1881) -- OMR escalation request

Audiveris 5.7.0 batch run on all 4 music pages (scans/002.jpg-005.jpg,
2/4 piano solo, 1881, White Smith & Co) produced a blanket-failure
signature across nearly the whole piece, matching this project's own
documented escalation trigger (blanket low-confidence/no-target-duration
warnings across every system):

- page 002: OMR completed but logged "Time inconsistency" on measures #18
  and #42.
- page 003: "No target duration for measures" logged on EVERY system
  (systems 1-5, local measures 1-27) -- blanket failure. Also split into
  two movements and two staves (#3, #4) got "no recognized header clef".
- page 004: CRASHED ENTIRELY (ConcurrentModificationException in
  GridBuilder) -- NO MusicXML export produced at all for this page.
- page 005: "No target duration for measures" logged on EVERY system
  (systems 1-5, local measures 1-33) -- blanket failure.

Net: only page 002 produced a usable (if imperfect) export; pages
003-005 (3 of 4 music pages, ~75% of the piece) are either blanket-
unreliable or produced zero output.

## Request

Please do a full independent manual re-transcription of this piece
directly from the scans in scans/002.jpg, scans/003.jpg, scans/004.jpg,
scans/005.jpg (page images are full scans of the real 1881 printed
edition, piano solo, 2/4 time throughout per visual inspection; key
signature appears to start at 1 sharp (G major) and modulate at least
twice later in the piece -- please read each system's actual printed
key signature directly from the image rather than assuming).

Deliver the standard rebuildable-kit shape used for this project before:
- `run.py` (or equivalent) that regenerates all output from scratch
- `requirements.txt` (pinned versions)
- `README.md` explaining every editorial choice, measure numbering, and
  any passage you are not fully confident about
- The combined MusicXML (`vim-galop-combined.musicxml`)
- A written (straight-through, no repeat expansion) MIDI
  (`transcription.mid`) AND, if the piece contains `<repeat>` barlines,
  a separately repeat-expanded MIDI
- `provenance.json` describing the transcription method
- `SHA256SUMS` of all output files

Please flag explicitly: exact measure numbers of every key/time signature
change, any first/second-ending repeat structure (page 004 appears to show
a "1." / "2." volta pair near the end of its final system), and any
passage you are not fully confident about.

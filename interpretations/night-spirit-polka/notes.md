# The Night Spirit Polka (1852)

Composed for the Piano Forte, respectfully dedicated to Miss Fanny A. Perry,
by Mast. Jos. E. Winner -- "Mast." (Master) signals the composer was still a
boy/young man at the time. Joseph Eastburn Winner is the younger brother of
Septimus Winner (Sep. Winner), already represented in this catalog as the
composer of "Key West March [and] Madge's Polka." Published in Philadelphia
by S. Winner (Septimus, acting as publisher for his younger brother) in 1852
-- a genuine family-business tie-in. Joseph Winner went on to become best
known for "Little Brown Jug" (1869).

2 pages, both carrying music (no separate blank title leaf -- the engraved
title block sits directly above the first system). 40 measures, 2/4
throughout, marked *Animato.* The piece opens in G major, modulates to D
major at measure 9, briefly touches back toward G-major color, then opens a
*Trio* section in C major at measure 29 (marked *pp*). Two printed **D.C.**
(Da Capo) markings appear -- at the end of measure 16 and at the very end
(measure 40) -- but this transcription plays straight through once rather
than executing the repeat (see `provenance.json`'s `not_done` section).

## How this was transcribed

Audiveris's OMR read page 1 cleanly, but logged blanket "No target duration
for measures" warnings on every one of page 2's 5 systems and split that
page into a garbled 4-part structure with dummy placeholder voices --
this project's standing signal to escalate rather than patch measure by
measure (see `docs/pipeline-guide.md` section 5). The whole piece was
re-transcribed from scratch by a local independent AI review ("Astra", via
`codex exec`), which read both scan images directly (no OMR) and delivered
a reproducible kit (`astra-review/run.py` + `requirements.txt` + README).

This project independently verified the kit before shipping it:
- Rebuilt it in a fresh venv; the regenerated MusicXML and MIDI are
  byte-identical (sha256-confirmed) to what Astra delivered.
- Cropped and visually confirmed, against the real scan, Astra's claimed
  key-signature change (1 sharp → 2 sharps) exactly at measure 9 -- the
  scan clearly shows a double barline followed by two stacked sharp
  symbols there, not a lone accidental.
- Ran all four of this project's automated checks
  (`check_measure_durations.py`, `timing_check.py`, `zero_note_scan.py`,
  `score_check.py`) against the delivered file -- all came back clean
  (0 of 40 measures flagged, no unknown-meter gaps, no dropouts, no
  consistency issues).

A number of specific passages (slur endpoints, a couple of articulation
marks, a few crowded bass chords) remain genuine visual judgment calls that
Astra itself flagged as less certain than the rest of the reading -- see
the full list in `provenance.json`'s `known_uncertain_spots`.

**As with every transcription in this project: this is an automated/
OMR-and-AI-assisted first pass, not a hand-verified scholarly edition.**
It's a good first listen and a head start toward a fully correct edition,
not a substitute for one.

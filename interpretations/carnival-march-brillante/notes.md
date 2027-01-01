# Carnival; March Brillante (1884)

**Composer:** Emile De Coen (credited on the cover as "Author of Happy go Lucky
Scottische"). **Publisher:** White, Smith & Co., Boston (also distributed via
Chicago, San Francisco: M. Gray, and Philadelphia: W. H. Boner & Co.).
Dedicated "To John H. Martin, Esq." Library of Congress copyright-received
stamp: JUN 12 1884.

Source: [archive.org](https://archive.org/details/loc-american-sheet-mus-2023852789-carnival-march-brillante),
Library of Congress "Music for the Nation: American Sheet Music" collection.
The scanned item is the **piano solo** edition ("Solo .50" on the cover; a
separate "4 Hands .75" edition also existed but isn't this scan).

## Structure

A Moderato introduction (8 measures, Eb major, 2/4) gives way to the main
"Tempo March Brillante" strain, stated twice with increasingly decorated
octave writing. A contrasting dotted-rhythm strain follows, then a Trio
in Ab major (marked "Trio." directly in the print, on the last system of
page 4/scan 003) with its own lighter, more lyrical material. The piece
closes by writing the opening material out again in full in Eb major --
there is no D.C., D.S., Fine, or separate Coda marking anywhere in the
5 music pages; the return is fully notated, not a repeat instruction.
178 measures total, no repeat signs anywhere in the piece.

## Transcription process

Audiveris OMR was run on all 5 music pages (scans 002-006; page 001 is the
cover and carries no music) and failed badly across the board: page 004
never had a single staff detected (it failed outright at Audiveris's own
SCALE step), and pages 003, 005, and 006 each logged "No target duration
for measures" warnings on every system. This is this project's standing
"blanket OMR failure" signal (see `docs/pipeline-guide.md` section 5), so
the raw OMR output was not used as a combine-script starting point at all.

Instead, the piece was escalated immediately to a full independent manual
transcription by Astra (the local `codex exec` CLI, model `gpt-6.3-astra`),
given the real scan images and explicitly told not to build from the
Audiveris exports. Astra delivered a reproducible generator kit
(`astra-review/out/run.py` + `score.py` + `requirements.txt` + a detailed
`README.md`) rather than a hand-edited final file. This project
independently rebuilt the kit in a brand-new virtual environment with the
pinned dependency versions and confirmed the regenerated MusicXML and MIDI
are SHA-256 byte-identical to what Astra originally delivered -- the kit is
genuinely reproducible, not a one-off result taken on faith.

Two of the kit's highest-value structural claims were independently
spot-checked against the real scan images (not just Astra's own
description): the opening 3-flat (Eb major) key signature, and the
4-flat Trio key change with its triplet transition at measure 72 --
both confirmed present and placed correctly on the scans.

## Known limitation -- please read before trusting every note

**Page 004 (measures 76-111, 36 of the piece's 178 measures, roughly a
fifth of the piece) is a severely degraded scan.** It's the same page that
defeated Audiveris completely. Astra's own transcription documents every
one of these 36 measures individually as a named, specific reading
hypothesis rather than a confident transcription -- see
`astra-review/out/README.md`'s "Scan 004" reading-log table for the exact
reasoning behind each measure. This project did not have access to a
sharper scan and did not independently re-derive these measures pitch by
pitch; they are flagged here as this transcription's single largest area
of real, disclosed uncertainty, not silently smoothed over.

Every other page has individual measures where a crowded chord, a worn
accidental, or overlapping beams/wedges required a judgment call -- all of
these are documented with their specific measure numbers in the same
README, not hidden.

## Automated checks (all ran clean except the intentional final measure)

- `ocr/check_measure_durations.py`: 1 of 178 measures flagged (measure 178,
  the final measure -- intentionally short, 3 printed eighth notes with no
  trailing rest, not a dropped note).
- `ocr/timing_check.py`: 177/178 staff-measures report "full"; measure 178
  reports "implicit short" (same final-measure pattern).
- `ocr/score_check.py`: only two issue codes, both tied to measure 178
  ("short" + "early_voice" x2) -- no key-signature, tie, duplicate-pitch,
  or voice-overlap flags anywhere else in the piece.
- `ocr/zero_note_scan.py`: no dropout candidates found.

## Playback

`carnival-march-brillante.mid` plays the full 178-measure piece straight through once
(no repeats exist in the printed score, so there's no separate
repeats-expanded file). Tempo is editorial (the print gives tempo *words*
only, no metronome marking): 88 BPM for the Moderato intro, 116 BPM from
the "Tempo March Brillante" pickup onward through the Trio and the
written return. Total length ~186 seconds (3:06).

As with every piece in this catalog: **this is an automated/AI-assisted
OMR-and-review transcription, not a hand-verified critical edition.** It's
a good first listen and a head start for anyone who wants to produce a
fully verified score -- not a finished substitute for one, especially
given the disclosed page-004 uncertainty above.

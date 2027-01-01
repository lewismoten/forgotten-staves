# Daisy Chain Galop (1870)

**Composer:** J. M. Lander
**Publisher:** New York, Wm. A. Pond & Co., 547 Broadway, copyright 1870 (plate no. 7976)
**Source:** Library of Congress, *Music for the Nation: American Sheet Music*, via archive.org
(`loc-american-sheet-mus-2023813876-daisy-chain-galop`)

## About the piece

A period piano galop with a decorative cover engraving — a "chain" of daisy
medallions, each naming a period actress or debutante (Lottie Kemble, Ada
Jaffray, Grace M. Paulding, and a dozen others), giving the piece its title.
Structurally it's a standard Galop/Trio/Da Capo form: a brisk F major Galop
(measures 1-64), a contrasting B-flat major Trio with a first/second ending
(measures 65-114, captioned "I'd choose to be a daisy, 8va ad lib."), and a
printed "Galop D.C." at the very end sending the performer back to the start
of the Galop.

As far as this project could determine, nobody alive has heard this piece
played — archive.org recorded 0 all-time views for this scan, and no
recording, modern edition, or discussion of it was found anywhere (IMSLP,
Mutopia, or the general web).

## Transcription notes

Audiveris's OMR read failed in a distinctive way on every single page of
this piece: it logged a blanket "No target duration for measures, please
check time signatures" warning on every system (20 systems, 114 measures),
and never once recognized the printed 2/4 time signature anywhere, even
though it read the key signatures correctly. Per this project's pipeline
guide, that blanket-every-page failure pattern is a standing signal to
escalate straight to an independent AI re-transcription rather than
patch individual measures — which is what happened here.

An independent manual re-transcription (Astra, via the local `codex exec`
CLI) read all 114 measures directly from the four scan pages (no OMR
involved) and delivered a complete, reproducible kit: MusicXML, MIDI, a
standalone rebuild script, and a detailed README of every editorial
decision and uncertainty. This project independently verified the kit
(byte-identical rebuild from a clean environment) and spot-checked its
highest-value structural claim — the Trio's first/second-ending bracket
placement — directly against the scan image before merging it.

**Known issues, honestly disclosed:**
- Two measures (64 and 65, the Galop/Trio section boundary) each read as
  "short" by the automated duration-balance check — this is an intentional
  printed short-close-plus-pickup pair, not an error, and is documented as
  such in both the reviewer's notes and this project's own re-check.
- A single tie continuing from measure 80 into the second Trio ending's
  measure 82 is an editorial judgment call (no separately drawn incoming
  slur/tie is visible there on the scan) — disclosed, not independently
  re-verified against the scan.
- Several passages of closely-spaced, overlapping-headed chords (documented
  in full in `external-review/out/README.md`) are the reviewer's own flagged
  least-certain readings — not individually re-verified note-by-note by
  this project beyond the structural/key-signature spot-checks described
  in `provenance.json`.

**This transcription is automated/OMR-and-AI-derived and known to have
errors.** It's a good first listen and a head start toward a correct,
hand-verified edition — not a finished substitute for one.

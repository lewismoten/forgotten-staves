# Argus Galop — Ethelbert Baron (1874)

The first piece through this project's real pipeline: Internet Archive
scan → Audiveris OMR → human structural review → MIDI → web player.

## The piece

A piano galop published in 1874 by Geo. von Kameke of Brooklyn, NY,
dedicated "To E. J. Case Esq., Brooklyn, N.Y." Composer Ethelbert Baron
— I could not find any biographical information about him beyond this
publication; he does not appear to have other widely-catalogued works
under searches for this project. The piece has the standard 19th-century
galop/dance-suite shape: a slow **Introduction**, the fast **Galop**
proper (with a repeated section, 1st/2nd endings), a contrasting
**Trio**, a **Scherzo**, and a final direction back to "Galop D.C." (Da
Capo — repeat the Galop from the top). 2/4 time throughout, key
signature of one sharp (G major), dense, heavily octave-doubled
right-hand writing typical of a showy parlor galop meant to sound bigger
than a single piano line.

## Why this piece

Internet Archive / the Library of Congress's "Music for the Nation"
sheet-music mirror has thousands of these 1870s–1880s pieces, almost all
of them never transcribed into sound. This one was picked because:
- It's unambiguously public domain (1874, printed copyright notice on
  the cover, collection-level PD rights statement).
- A search turned up no IMSLP page, no Mutopia entry, no modern
  re-engraving for sale, no recording, no performance video — see
  `provenance.json`'s `obscurity_check` for exactly what was searched.
  As far as this project could determine, nobody alive has heard it.
- It's a real, complete, self-contained composition (not a fragment),
  short enough (5 scanned pages, 4 of them music) to run all the way
  through this pipeline's first pass in one sitting.
- It's genuinely hard, not cherry-picked to be easy: dense chords,
  syncopation, octave doublings, several tempo/section changes. That
  made it a realistic first test of what Audiveris can and can't do on
  period engravings, instead of a softball.

## What's honest about this transcription

See `provenance.json` for the full detail, but the short version: the
overall shape (sections, measure counts, 2/4, one sharp) was checked
against the scans and matches. The exact pitches and rhythms in the
busiest chordal passages were **not** independently re-verified
note-by-note — Audiveris's own step log flagged real rhythm uncertainty
in a meaningful share of the piece's ~110 measures (see
`provenance.json` → `human_review.known_uncertain_spots`), and this pass
did not have time to hand-correct all of it against the page images.
This MIDI is a genuine, reviewed, best-effort transcription with known
rough edges — not a polished, verified edition, and not a guess
presented as settled fact either.

The final "Galop D.C." direction (repeat the Galop section) is not
expanded in this MIDI; it plays through once, start to finish.

## Files in this folder

- `transcription.mid` — the playable MIDI, two parts (right hand / left
  hand piano), 120bpm (chosen; not printed on the source).
- `provenance.json` — full machine-readable provenance record.
- `scans/001.jpg`–`005.jpg` — the source page images, unmodified copies
  of what Internet Archive/LOC distribute.

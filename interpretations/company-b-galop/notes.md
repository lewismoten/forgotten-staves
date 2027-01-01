# Company B. Galop (1881)

Jno. P. Dougherty · piano solo · self-published in Chester, Pennsylvania

## The piece

A showy little galop dedicated "To the Charming Lady Friends of Company
'B'" with a period photograph of a local militia company on parade printed
on the cover. Dougherty published it himself at 22 W. Third St., Chester,
PA, rather than through one of the big New York or Boston houses that
publish most of this catalog's other pieces -- a genuine small-town,
self-published historical artifact. Structurally it's a classic period
galop: an Adagio introduction with a long trilled note, a Vivace main
strain in E-flat major with its own 1st/2nd-ending repeat, a second strain
in A-flat major with another repeat, a faster closing strain that climbs
to (an apparent, somewhat faint) D-flat major with a third repeat, then a
D.S. al Coda back to the start of the A-flat strain before the closing
"Fin de Galop."

Like nearly everything in this catalog, nobody appears to have heard this
piece since 1881: zero views on the archive.org scan, and no recordings,
performances, or modern editions turned up anywhere online.

## How this transcription was made

Audiveris (this project's usual OMR tool) failed outright on every one of
the 3 scanned music pages -- one page produced no output at all (it never
even detected staff lines), and the other two logged blanket low-confidence
warnings on every single system. Per this project's own standing rule for
that failure signature, the piece was escalated immediately to a full
independent manual transcription (no OMR) by a local AI reviewer ("Astra"),
verified here by an independent byte-for-byte kit rebuild and a direct
scan spot-check of its central claims. See `provenance.json` for the full
detail, including a correction: this project initially told Astra the
opening key signature was "4 flats, confirmed" -- that was wrong. Astra's
own careful reading (3 flats at the opening, a 4th added partway through,
a disclosed-as-uncertain possible 5th near the end) turned out to be the
correct reading on direct re-inspection of the scan.

## Known issues -- please read before treating this as definitive

- **This is an automated/AI-assisted OMR-and-review transcription, not a
  hand-verified scholarly edition.** It's a solid first listen and a head
  start toward a correct transcription, not a substitute for one.
- The final page (the closing strain, Coda, and ending) is the most
  badly-blurred of the three scanned pages. 12 of 88 measures are rated
  low-confidence there -- mostly the inner voicing of some offbeat bass
  chords, the exact stroke-count of a written tremolo, and the final
  cadence chords.
- The D.S. al Coda return route (measure 79 back toward measure 34, then
  into the Coda at measure 80) is an editorial interpretation of a faint
  printed sign, not a certainty -- this project's own diagnostics flag the
  same spot as worth a second look.
- Neither shipped MIDI file actually plays the D.S. jump: `company-b-galop.mid`
  plays the 88 written measures straight through once;
  `company-b-galop-repeats-expanded.mid` additionally expands the piece's
  three written repeat signs (125 measures total) but still doesn't follow
  the D.S. al Coda text instruction, which music21 doesn't auto-expand.
- The apparent 5th-flat (D-flat major) key change near the end was not
  independently re-verified against the scan -- Astra itself flagged it as
  provisional/faint, and that's carried forward honestly rather than
  resolved.

See `provenance.json` for the full provenance record, including exactly
what was checked and what wasn't, and `external-review/astra-2027-01-01/`
for Astra's own README, confidence notes, and rebuildable source kit.

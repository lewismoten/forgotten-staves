# Circus Galop (Francis Mueller, 1878)

Forgotten Staves' second transcribed piece, and the project's second galop
after Argus Galop (1874).

## What it is

"Circus Galop" is the second of five short pieces in Francis Mueller's
*The Phonograph: Five Easy Pieces for Piano* (Lily Polka, **Circus Galop**,
Midnight Polka, Twilight Schottische, Naiad Queen Waltz), published in 1878
by Oliver Ditson & Co. of Boston. It's a light, two-page parlor galop in
2/4 time -- a Galop section that opens in C major and modulates to G major,
followed by a Trio in F major, ending with a "D.C. al Fine" instruction to
repeat the Galop.

Despite its on-the-nose title, this is not the famous 20th-century "Circus
Galop" pieces people might know (Julius Fučík's "Entry of the Gladiators"
or Marc-André Hamelin's player-piano showpiece of the same name) -- this is
a distinct, genuinely obscure 1878 Ditson parlor piece by a composer with
essentially no other footprint in modern recordings, IMSLP, or Mutopia.
Archive.org recorded 0 all-time views for this specific scan before this
transcription pass.

## A correction to the pre-transcription research note

`docs/research/candidate-pieces.md`'s original write-up for this piece
assumed the archive.org item was a 6-page scan of the *entire* 5-piece
collection, requiring isolating Circus Galop's page range from the other
four pieces. That assumption was wrong (or at least the "6 images" count
was): the actual archive.org item
(`loc-american-sheet-mus-2023830879-circus-galop`) has only 4 images, and
it already isolates just the Circus Galop movement's own two pages
(002.jpg, 003.jpg) from the rest of the collection -- page 001.jpg is the
shared collection cover (included for identification context, showing all
5 titles with "Circus Galop" struck through in an old pencil mark), and
004.jpg is an unrelated Oliver Ditson advertisement page that happened to
be bound into the back of this particular pamphlet. This was confirmed by
opening all 4 pages directly with vision before running OMR, rather than
trusting the page count in the prior research note. `candidate-pieces.md`
has been updated to reflect this.

## Transcription notes

- OMR tool: Audiveris 5.7.0, run on scans/002.jpg and scans/003.jpg (both
  downscaled from ~25M pixels to ~19M pixels first -- Audiveris's 20M-pixel
  limit rejected the original scans).
- Unlike Argus Galop, neither page was split into multiple internal
  "movements" by Audiveris -- this piece's combine step is a much simpler
  two-page concatenation.
- Two real key-signature judgment calls were needed and are documented in
  detail in `provenance.json`'s `known_uncertain_spots`: (1) the treble and
  bass staff exports for page 2 disagreed on exactly which measure the
  printed key changes from C major to G major (m24 vs m18 locally -- m24
  was used for both), and (2) page 3's export carried no key signature at
  all at its start, even though the scan clearly redraws a 1-sharp courtesy
  key signature there, continuing page 2's G major section (normalized by
  inserting it explicitly).
- Audiveris logged a meaningful number of its own "Time inconsistency" and
  "No target duration" rhythm-confidence warnings on both pages -- see
  `provenance.json` for the exact measures. These are carried forward
  honestly as the passages most likely to contain a wrong note or rhythm.
- The printed "D.C. al Fine" is not expanded -- `transcription.mid` plays
  Galop-then-Trio once, start to finish, same simplification choice as
  Argus Galop.
- A first-system spot check against the scan confirmed rhythmic shape,
  register, and chordal texture, but not a guaranteed letter-for-letter
  pitch match on every note -- see `provenance.json`'s `spot_check_2027_01_01`
  for the honest detail.

## Files

- `transcription.mid` -- the playable MIDI, ~71 seconds at an assumed
  120bpm (no tempo is printed on the source).
- `circus-galop-combined.musicxml` -- the combined, corrected MusicXML the
  player renders.
- `omr/002.mxl`, `omr/003.mxl` -- Audiveris's raw per-page exports.
- `provenance.json` -- full source/licensing/review record.

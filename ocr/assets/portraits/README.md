# Composer portraits for PDF back-story pages

Downloaded and re-saved (grayscale, max 500px wide, JPEG quality 85) for use
on `ocr/generate_piece_pdf.py`'s back-story page. Only included when a real,
checkable public-domain source/rationale exists -- see
`ocr/generate_piece_pdf.py`'s `PORTRAITS` dict for which slug maps to which
file. Most pieces in this catalog have NO confirmed portrait and deliberately
ship the back-story page without one (do not add a generic/stock image).

## john-hill-hewitt-1852.jpg
- Composer: John Hill Hewitt (1801-1890), used for `el-dorado-polka`.
- Source: https://commons.wikimedia.org/wiki/File:John_Hill_Hewitt1852.jpg
  (original file name `John_Hill_Hewitt1852.jpg`), credited on that page to
  "Henry Mcaffrey, Baltimore, Publisher", sourced from an IMSLP-hosted score
  (`PMLP784150-The_Dying_Girl_Original_Score.pdf`).
- Rationale: explicit Wikimedia Commons public-domain tag (life + 70 years
  or fewer; Hewitt died 1890, well past any 70-year term) plus the image's
  own pre-1929 publication era (period engraving published with an 1800s
  sheet-music score).

## thomas-westendorf-1880.jpg
- Composer: Thomas Payne Westendorf (1848-1923), used for
  `off-for-school-galop`.
- Source: https://commons.wikimedia.org/wiki/File:Westendorf,_Thomas.jpg
  -- description: "Portrait of Thomas Payne Westendorf, 1880", from
  Westendorf, Thomas P. (1880) "Why don't you write to me darling", W. F.
  Shaw.
- Rationale: explicit Wikimedia Commons PD-US tag -- published (per the
  sheet music it accompanied) before January 1, 1931, well before the
  current US pre-1929 public-domain cutoff.

## felix-mcglennon-1897.jpg
- Composer: Felix McGlennon (1856-1943), used for `comrades-waltz`.
- Source: https://commons.wikimedia.org/wiki/File:Portrait_of_Felix_McGlennon.jpg
  -- "Portrait of Felix McGlennon", 1897, extracted from New York Public
  Library Digital Collections item
  https://digitalcollections.nypl.org/items/510d47de-180f-a3d9-e040-e00a18064a99
  (NYPL Music Division, "American popular songs" collection).
- Rationale: 1897 photograph, pre-1929 US publication; NYPL's own hosting
  plus Wikimedia Commons both tag it public domain (mechanical
  scan/photocopy of a PD original, no independent copyright).

## Pieces checked but NOT given a portrait (no confirmed PD image found)
- `argus-galop` (Ethelbert Baron) -- no biographical trace at all, let
  alone a portrait; the piece's own `story.paragraphs` already documents
  this absence.
- `key-west-march` / `madges-polka` (Sep. Winner / Septimus Winner) --
  Winner (1827-1902) is a well-documented composer, but his Wikimedia
  Commons category contains only sheet-music/instruction-book scans, no
  photograph or engraved portrait of the man himself; none found on
  Wikipedia's infobox either. Do not substitute a generic period
  engraving standing in for him.
- `night-spirit-polka` (Jos. E. Winner / Joseph Eastburn Winner) -- same
  check, same result: no portrait found in his Commons category.
- `picadilly-galop` (John J. Braham) -- no Wikipedia page or Commons
  portrait found under this exact name.

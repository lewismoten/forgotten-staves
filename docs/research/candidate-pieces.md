# Candidate Pieces for Forgotten Staves

Research pass to identify the next pieces for the OCR/OMR → MIDI pipeline, following
*Argus Galop* (Ethelbert Baron, 1874). All candidates below are sourced from
archive.org, mirrored from the Library of Congress "Music for the Nation" /
Hessel Digital Library collections (the same pipeline source as Argus Galop),
except where noted. Every item was opened and at least its first page (and,
where something looked off, additional pages) was inspected directly — findings
below reflect what was actually seen in the scans, not catalog metadata alone.

**Methodology / verification approach**

- Public-domain status: checked that the specific *scanned edition* (not just the
  underlying tune) carries a pre-1930 U.S. copyright/publication date from the
  page images themselves (copyright notices, LOC date stamps) — not just the
  archive.org listing title.
- Obscurity: pulled archive.org's public view-count API
  (`https://be-api.us.archive.org/views/v1/short/<identifier>`) for each item.
  Nearly all show **0–12 all-time views**, and most of these items were only
  mirrored to archive.org in Nov–Dec 2026, so they're about as unplayed/unseen
  as anything on the platform.
- Scan quality: loaded the actual page-image JPEGs (`archive.org/download/<id>/00N.jpg`)
  with vision, not just the listing thumbnail.

---

## 1. Circus galop (1878) — ⭐ TRANSCRIBED (see interpretations/circus-galop/)

- **Archive.org ID:** `loc-american-sheet-mus-2023830879-circus-galop`
- **URL:** https://archive.org/details/loc-american-sheet-mus-2023830879-circus-galop
- **Composer:** Francis Mueller
- **Publisher/Year:** Boston, Oliver Ditson & Co., copyright 1878
- **PD status:** Unambiguous. 1878 publication, explicit "Copyright 1878, by Oliver Ditson & Co." on the title page; LOC "Public Domain Mark 1.0" / no known restrictions.
- **Instrumentation:** Piano solo (the 2nd of "Five Easy Pieces for Piano" by Mueller, titled "The Phonograph": Lily Polka, Circus Galop, Midnight Polka, Twilight Schottische, Naiad Queen Waltz)
- **Pages:** **Correction (post-transcription):** the archive.org item actually has only 4 images, not 6, and it already isolates just the Circus Galop movement (002.jpg, 003.jpg) from the rest of the 5-piece collection — 001.jpg is the shared collection cover (context only, all 5 titles listed, no standalone music), and 004.jpg is an unrelated Oliver Ditson advertisement page bound at the back of this particular pamphlet. Confirmed by opening all 4 pages directly before OMR; see `interpretations/circus-galop/notes.md` for detail. The original "6 images... isolate the movement's page range" assumption below was wrong.
- **Scan quality:** Clean, sharp, well-lit title page; ornate but legible period typography; no skew or staining observed. High confidence OMR candidate — confirmed in practice (Audiveris needed only a pixel-count downscale, no other preprocessing).
- **Obscurity:** 0 all-time views recorded via archive.org stats API; mirrored to archive.org 2026-11-16.
- **Why interesting:** Literally titled "Circus Galop" — directly on-genre with Argus Galop and carnival/circus organ repertoire, by a different, even more obscure composer (not to be confused with the famous Julius Fučík "Entry of the Gladiators" or the player-piano "Circus Galop" by Marc-André Hamelin, which are unrelated modern/other pieces — this is a distinct, little-known 1878 Ditson parlor piece).
- **Status:** Transcribed and published as Forgotten Staves' 2nd piece. See `interpretations/circus-galop/provenance.json` for full review detail, including two key-signature normalization judgment calls and Audiveris's own rhythm-confidence warnings.

---

## 2. Sounds from the sea shore galop (1878)

- **Archive.org ID:** `loc-american-sheet-mus-2023831634-sounds-from-the-sea-shore-galop`
- **URL:** https://archive.org/details/loc-american-sheet-mus-2023831634-sounds-from-the-sea-shore-galop
- **Composer:** Chas. N. Weisenborn
- **Publisher/Year:** Cincinnati, H. Weisenborn, copyright 1878 (title page literally reads "Copyrighted 1878 by Chas. N. Weisenborn")
- **PD status:** Unambiguous, pre-1930.
- **Instrumentation:** Piano solo
- **Pages:** 6
- **Scan quality:** Legible but visibly aged — foliated/browned paper, faint rubber-stamp overprint near top-left, a torn corner at top-right, and generally lower contrast/faded ink compared to other candidates here. Still fully readable; would likely OMR fine but may need more contrast correction than others.
- **Obscurity:** 0 all-time views.
- **Why interesting:** Genre match (galop) with a seaside/novelty program-music title; good "nobody alive has heard this" candidate.

---

## 3. Climax galop (1881)

- **Archive.org ID:** `loc-american-sheet-mus-2023839238-climax-galop`
- **URL:** https://archive.org/details/loc-american-sheet-mus-2023839238-climax-galop
- **Composer:** Gaylord B. White
- **Publisher/Year:** New York, Wm. A. Pond & Co., copyright 1881
- **PD status:** Unambiguous.
- **Instrumentation:** Piano solo
- **Pages:** 6
- **Scan quality:** Very clean, high-contrast scan with ornate Victorian title lettering; some heavy black vignetting/shadow around the page edges (likely from the book-cradle scanning rig) but the printed area itself is crisp and undistorted.
- **Obscurity:** 0 all-time views.
- **Why interesting:** Same genre/era as Argus Galop; strong visual/engraving quality for OMR testing.

---

## 4. Clicquot galop (1874) — flag: this edition is a 4-hand arrangement, not solo

- **Archive.org ID:** `loc-american-sheet-mus-2023821007-clicquot-galop`
- **URL:** https://archive.org/details/loc-american-sheet-mus-2023821007-clicquot-galop
- **Composer:** B. (H.) Herman; this specific scan is **"Arranged by H. Maylath"** as part of a "Popular Compositions Arranged for Four Hands" set (New York: S. T. Gordon & Son)
- **Publisher/Year:** Entered according to Act of Congress in the year 1874 by S. T. Gordon & Son
- **PD status:** Unambiguous (1874).
- **Instrumentation:** **Piano, four hands (duet)** — note this explicitly, since the underlying galop was presumably composed for solo piano but *this particular scanned print* is Maylath's piano-duet ("Primo"/"Secondo") arrangement, bundled with four other pieces (New World Galop, Clear the Track Galop, Evangeline Valse). Check the project's scope before transcribing — it is a small-ensemble (2-player) piece, not solo.
- **Pages:** 9 (cover/index page + bundled pieces; "Clicquot Galop" itself starts on page 2 of the scan)
- **Scan quality:** Good, legible, minor age spotting; engraved music notation is crisp.
- **Obscurity:** 3 all-time views.
- **Why interesting:** Still a galop in the right era, but documented here mainly as a **caution case**: this is exactly the "PD melody in a specific edition — verify the edition, not just the tune" trap the project needs to watch for. The edition is fine PD-wise (1874, pre-1930), but instrumentation doesn't match "piano solo" — it's a duet arrangement nested in a multi-piece compilation.

---

## 5. Chilperic galop (1881)

- **Archive.org ID:** `loc-american-sheet-mus-2023839953-chilperic-galop`
- **URL:** https://archive.org/details/loc-american-sheet-mus-2023839953-chilperic-galop
- **Composer:** Chas. D. Blake
- **Publisher/Year:** Boston, White, Smith & Co., copyright 1881
- **PD status:** Unambiguous.
- **Instrumentation:** Piano solo
- **Pages:** 7
- **Scan quality:** Title page (p.1) is a reused "Chilpéric" opera-bouffe advertisement cover listing the whole set (waltz/quadrille/galop) — the actual galop's own title+music begins cleanly on p.2 with "CHILPERIC GALOP. By Chas. D. Blake" and is sharp, well-engraved, unambiguous piano-solo two-stave notation.
- **Obscurity:** 0 all-time views.
- **Why interesting:** A galop arranged from Hervé's 1868 opera-bouffe *Chilpéric* — period "pop music" that was once ubiquitous parlor fare and is now completely forgotten; fits "well-recognized old tune, now obscure" framing loosely (the opera was famous in its day, this piano arrangement isn't).

---

## 6. Gen. Zachary Taylor's grand march polka (1848)

- **Archive.org ID:** `loc-american-sheet-mus-2023800815-gen-zachary-taylor-s-grand-march-polka`
- **URL:** https://archive.org/details/loc-american-sheet-mus-2023800815-gen-zachary-taylor-s-grand-march-polka
- **Composer:** Samuel Ackerman; "Arranged for the Piano by Asahel Abbot"
- **Publisher/Year:** New York, C. Holt Jr., 1848 (deposit-stamped "June 21, 1848" at foot of last page)
- **PD status:** Unambiguous — one of the oldest candidates here (1848).
- **Instrumentation:** Piano solo
- **Pages:** 3 (short piece — title + music all on a few leaves)
- **Scan quality:** Good overall; music notation starts directly below the title (no separate blank title page), page is slightly aged/toned but legible; a later owner's pencil/ink annotations (checkmark, handwritten date) are present but don't obscure the printed music.
- **Obscurity:** 10 all-time views — among the higher-traffic items here (still tiny), likely because of the election-year historical-political subject tag drawing casual interest; the music itself is unknown.
- **Why interesting:** A presidential-campaign novelty piece (1848 election of Zachary Taylor) — historically notable hook ("well-recognized" name attached to an otherwise unheard piece), short and simple enough to be a quick win.

---

## 7. Key West march [and] Madge's polka (1883) — flag: accompaniment arrangement

- **Archive.org ID:** `loc-american-sheet-mus-2023850520-key-west-march-and-madge-s-polka`
- **URL:** https://archive.org/details/loc-american-sheet-mus-2023850520-key-west-march-and-madge-s-polka
- **Composer:** Sep. Winner
- **Publisher/Year:** Philadelphia, Sep. Winner & Son, dated "12.18.83" (Dec 1883) at foot of page
- **PD status:** Unambiguous.
- **Instrumentation:** Piano part is headed **"Accomp: for Violin, Flute, and Small Orchestra"** — i.e., this is the piano-conductor/accompaniment reduction for a small-orchestra march, not a freestanding piano solo. The piano line is complete and playable alone, but it was designed as accompaniment.
- **Pages:** 5
- **Scan quality:** Good — clear engraving, readable; page 1 is actually a Sep. Winner & Son publisher's catalog/advertisement page (violin & piano duets) with a handwritten marginal note pointing to "Madge's Polka," and the real "Key West March" title+music is on page 2. Worth noting the unusual cover-page situation for anyone prepping the scan for OMR (crop/skip page 1 or treat as front matter).
- **Obscurity:** 0 all-time views.
- **Why interesting:** Sep. Winner is a recognizable 19th-century American popular-song figure (he wrote "Ten Little Indians" and arranged "Listen to the Mockingbird" among others) — a "known name, unknown piece" case matching the brief's "well-recognized old tunes" angle, albeit via the composer's fame rather than the tune's.

---

## 8. River-side schottische (1870)

- **Archive.org ID:** `loc-american-sheet-mus-2023812784-river-side-schottische`
- **URL:** https://archive.org/details/loc-american-sheet-mus-2023812784-river-side-schottische
- **Composer:** Phebe A. Little ("Author of Flour City March")
- **Publisher/Year:** Rochester, NY, Joseph P. Shaw, entered 1870
- **PD status:** Unambiguous.
- **Instrumentation:** Piano solo ("Riverside Schottische! for the Piano")
- **Pages:** 7
- **Scan quality:** Clean, sharp, undamaged title page with decorative border engraving; very legible.
- **Obscurity:** 3 all-time views.
- **Why interesting:** Female composer (uncommon credit line for the era/genre), a schottische broadens the project beyond galops/marches into another dance-hall genre that would have been heard at the same fairs/carnivals.

---

## 9. Fame quickstep (1880)

- **Archive.org ID:** `loc-american-sheet-mus-2023838224-fame-quickstep`
- **URL:** https://archive.org/details/loc-american-sheet-mus-2023838224-fame-quickstep
- **Composer:** E. Mack
- **Publisher/Year:** Boston, White, Smith & Co., copyright "MDCCCLXXX" (1880), printed on the music page itself
- **PD status:** Unambiguous.
- **Instrumentation:** Piano solo (one movement excerpted/reprinted from Mack's "Piano at Home — A New Sett of Easy Brilliant Pieces," whose cover/index page is bundled as page 1 of this scan, but the actual "Fame Quickstep" piece on page 3 is a clean standalone piano solo with its own copyright line)
- **Pages:** 5
- **Scan quality:** Excellent — sharp engraving, no fading or skew, clear copyright imprint.
- **Obscurity:** 0 all-time views.
- **Why interesting:** "Easy Brilliant Pieces" marketing implies a short, technically approachable piece — good candidate if the project wants a fast, low-risk transcription between bigger pieces.

---

## 10. Mountain echo quickstep (1880)

- **Archive.org ID:** `loc-american-sheet-mus-2023835681-mountain-echo-quickstep`
- **URL:** https://archive.org/details/loc-american-sheet-mus-2023835681-mountain-echo-quickstep
- **Composer:** J. A. Buxton
- **Publisher/Year:** Cincinnati, John Church & Co., copyright 1880
- **PD status:** Unambiguous.
- **Instrumentation:** Piano solo
- **Pages:** 6
- **Scan quality:** Very clean — illustrated title vignette (two figures looking at mountains) is crisp, no fading/skew.
- **Obscurity:** 0 all-time views.
- **Why interesting:** Attractive period illustration for any companion web-playback page; good engraving quality to test OMR against illustrated (not purely typographic) covers.

---

## 11. Arkansas traveller (1851) — well-recognized old tune

- **Archive.org ID:** `loc-american-sheet-mus-2023803842-arkansas-traveller`
- **URL:** https://archive.org/details/loc-american-sheet-mus-2023803842-arkansas-traveller
- **Composer/arranger:** William Iucho ("Introduction and Easy Variations" on the tune, dedicated to the "Young Ladies of the Academic Department... Spingler Institute, New York")
- **Publisher/Year:** New York, Firth, Pond and Co., deposited 1851 (stamped "Reed at D.S. 19 April 1852" and "Deposited in Clerk's Office S. Dist. NY Dec 21 1857" — multiple period deposit stamps visible)
- **PD status:** Unambiguous — 1851, well over a century clear of any U.S. term.
- **Instrumentation:** Piano solo
- **Pages:** 6
- **Scan quality:** Good; ornate calligraphic title page, clearly printed engraving (not manuscript); slightly curled/wavy paper at the edges but the printed area is flat and legible; minor period ink annotations in the margins.
- **Obscurity:** 12 all-time views — the highest of this batch, but still minimal; this specific *variations* arrangement is unknown even though the underlying folk tune ("Arkansas Traveler") is still widely recognized today as American fiddle-tune standard.
- **Why interesting:** Directly matches the brief's "well-recognized old tune people would find satisfying to hear restored" criterion — listeners will know the melody, but this specific 1851 parlor-piano variations treatment (aimed at genteel "young ladies" piano students) has essentially never been heard since.

---

## 12. Carnival; March brillante (1884)

- **Archive.org ID:** `loc-american-sheet-mus-2023852789-carnival-march-brillante`
- **URL:** https://archive.org/details/loc-american-sheet-mus-2023852789-carnival-march-brillante
- **Composer:** Emile De Coen
- **Publisher/Year:** Boston, White, Smith & Co.; LOC copyright-received stamp "JUN 12 1884"
- **PD status:** Unambiguous.
- **Instrumentation:** Piano solo ("Solo .50"; a separate "4 Hands .75" edition also existed per the cover, but the scanned print here is explicitly the solo edition)
- **Pages:** 7
- **Scan quality:** Clean, sharp ornamental title lettering; no fading, skew, or staining observed.
- **Obscurity:** 0 all-time views.
- **Why interesting:** Literally titled "Carnival" — the most on-the-nose title match for the carnival/fair-music priority in this search, by a composer with no other presence in modern recordings or IMSLP as far as this search found.

---
## 13. Light Fantastic Galop (1870)

- **Archive.org ID:** `loc-american-sheet-mus-2023813620-light-fantastic-galop`
- **URL:** https://archive.org/details/loc-american-sheet-mus-2023813620-light-fantastic-galop
- **Composer:** Vienna Demorest
- **Publisher/Year:** New York, William A. Pond & Co., copyright 1870 (confirmed on p.2: "Entered according to Act of Congress in the Year 1870 by Wm. A. Pond & Co.")
- **PD status:** Unambiguous.
- **Instrumentation:** Piano solo (confirmed on p.2 -- standard 2-staff notation, no duet/orchestra markings)
- **Pages:** 5
- **Scan quality:** Clean, sharp, ornate Victorian title lettering; minor period library stamps in the margins but no damage to the printed area.
- **Obscurity:** 0 all-time views. Web search turned up only LOC/archive.org/University-of-Tennessee-mirror catalog listings -- no recordings, IMSLP entries, or discussion found.
- **Why interesting:** Same genre/era as Argus Galop; the composer name "Vienna Demorest" is unusual for the period and worth a footnote if anyone researches attribution further.

---

## 14. Daisy Chain Galop (1870)

- **Archive.org ID:** `loc-american-sheet-mus-2023813876-daisy-chain-galop`
- **URL:** https://archive.org/details/loc-american-sheet-mus-2023813876-daisy-chain-galop
- **Composer:** J. M. Lander
- **Publisher/Year:** New York, William A. Pond & Co., copyright 1870 (confirmed on p.2)
- **PD status:** Unambiguous.
- **Instrumentation:** Piano solo (confirmed on p.2)
- **Pages:** 6
- **Scan quality:** Clean; decorative cover is a ring of named "daisies" (period actresses/debutantes linked in a chain motif) -- good visual for a companion web page.
- **Obscurity:** 0 all-time views. Web search found only LOC/HathiTrust catalog entries, nothing modern.
- **Why interesting:** Attractive illustrated cover with real period name-dropping (minor celebrity tie-in of its day), now completely forgotten.

---

## 15. "Our Watch" Galop (1871)

- **Archive.org ID:** `loc-american-sheet-mus-2023814941-our-watch-galop`
- **URL:** https://archive.org/details/loc-american-sheet-mus-2023814941-our-watch-galop
- **Composer:** Roe Stephens
- **Publisher/Year:** Detroit, Whittemore, Swan & Stephens, copyright 1871 (confirmed on p.2)
- **PD status:** Unambiguous.
- **Instrumentation:** Piano solo (confirmed on p.2)
- **Pages:** 5
- **Scan quality:** Clean, ornate pocket-watch-themed engraving on the cover; legible throughout.
- **Obscurity:** 0 all-time views. Web search found no recordings/discussion -- only unrelated noise (watch-repair businesses, horse racing owners named Stephens).
- **Why interesting:** Subtitled "Introducing Lingard's 'Par Excellence'" -- a nod to William Horace Lingard, a well-known music-hall performer of the day -- a minor period pop-culture reference baked into an otherwise unknown piece.

---

## 16. Mountain Echo Galop (1872)

- **Archive.org ID:** `loc-american-sheet-mus-2023816435-mountain-echo-galop`
- **URL:** https://archive.org/details/loc-american-sheet-mus-2023816435-mountain-echo-galop
- **Composer:** Harry C. Felker
- **Publisher/Year:** Philadelphia, J. E. Winner, copyright 1872 (confirmed on p.2 and by LOC catalog record)
- **PD status:** Unambiguous.
- **Instrumentation:** Piano solo, explicitly labeled "PIANO." on the system (confirmed p.2)
- **Pages:** 5
- **Scan quality:** Clean, sharp engraving with call-and-response "ECHO." performance markings built into the score.
- **Obscurity:** 0 all-time views. Web search confirmed only LOC/HathiTrust catalog records (HathiTrust also separately catalogs an 1875 printing) -- no recordings or discussion.
- **Why interesting:** Built-in echo effects (dynamic p/f antiphony labeled directly in the score) would make an unusually demonstrative OMR/transcription test case; a different title-genre "echo" piece from the galops already logged.

---

## 17. Picadilly Galop (1872)

- **Archive.org ID:** `loc-american-sheet-mus-2023816665-picadilly-galop`
- **URL:** https://archive.org/details/loc-american-sheet-mus-2023816665-picadilly-galop
- **Composer/arranger:** John J. Braham
- **Publisher/Year:** Boston, White & Goullaud, 1872
- **PD status:** Unambiguous.
- **Instrumentation:** Piano solo (confirmed on p.2, headed "Arr. by John Braham")
- **Pages:** 6
- **Scan quality:** Clean, ornate title lettering ("To Fred Foster").
- **Obscurity:** 0 all-time views. Web search found only his later Broadway/H.M.S.-Pinafore biography, nothing on this piece.
- **Why interesting:** Composer is the same John J. Braham who went on to conduct the first American production of *H.M.S. Pinafore* (Boston, 1878) and worked closely with the D'Oyly Carte organization -- a "known theatrical name, unknown early piece" case.

---

## 18. Fifth Avenue Galop (1873)

- **Archive.org ID:** `loc-american-sheet-mus-2023819760-fifth-avenue-galop`
- **URL:** https://archive.org/details/loc-american-sheet-mus-2023819760-fifth-avenue-galop
- **Composer:** "Musicus" (pseudonym)
- **Publisher/Year:** New York, William A. Pond & Co., 1873
- **PD status:** Unambiguous.
- **Instrumentation:** Piano solo -- cover explicitly reads "Composed for the Piano Forte by Musicus."
- **Pages:** 7
- **Scan quality:** Clean, bold lettering, no damage.
- **Obscurity:** 0 all-time views. Web search found no recordings of this piece.
- **Why interesting / caution:** A *different, unrelated* "Fifth Avenue Galop" by Myron A. Cooney (1870, J. N. Pattison & Co., tied to the Fifth Avenue Theatre) also circulates in other library catalogs -- the two must not be conflated when citing sources. This entry is specifically the 1873 Pond/"Musicus" piece.

---

## 19. Winchester Storm March Galop (1875)

- **Archive.org ID:** `loc-american-sheet-mus-2023822773-winchester-storm-march-galop`
- **URL:** https://archive.org/details/loc-american-sheet-mus-2023822773-winchester-storm-march-galop
- **Composer:** Chas. D. Pape
- **Publisher/Year:** Boston, Oliver Ditson & Co., 1875 (confirmed by LOC catalog record)
- **PD status:** Unambiguous.
- **Instrumentation:** Piano solo (confirmed on p.2 -- opens with a notated bugle-call introduction played on piano, then a standard galop)
- **Pages:** 6
- **Scan quality:** Clean, no fading or skew.
- **Obscurity:** 0 all-time views. Web search found only LOC/finding-aid records.
- **Why interesting:** Dedicated "To the Ladies of Winchester, Va." -- a localized, occasion-specific piece with a bugle-call hook that could make for a distinctive arrangement.

---

## 20. Belles of the Kitchen Galop (Brilliant) (1876)

- **Archive.org ID:** `loc-american-sheet-mus-2023825021-belles-of-the-kitchen-galop`
- **URL:** https://archive.org/details/loc-american-sheet-mus-2023825021-belles-of-the-kitchen-galop
- **Composer:** J. S. Knight
- **Publisher/Year:** New York, C. H. Ditson & Co., 1876 (confirmed by LOC catalog record)
- **PD status:** Unambiguous.
- **Instrumentation:** Piano solo (confirmed on p.2)
- **Pages:** 5
- **Scan quality:** Clean, bold title lettering, dedicated "To the Vokes Family."
- **Obscurity:** 0 all-time views. Web search found background on the source play and tune-archive notes, but no recordings of this specific piece.
- **Why interesting:** Ties to the 1873 comedy *Belles of the Kitchen*, a transatlantic hit starring the Vokes Family of performers, which spawned several same-titled dance pieces (galop, polka, schottische) by different composers across the decade -- a genuine period pop-culture tie-in now entirely forgotten.

---

## 21. Friendship Galop (1877)

- **Archive.org ID:** `loc-american-sheet-mus-2023828949-friendship-galop`
- **URL:** https://archive.org/details/loc-american-sheet-mus-2023828949-friendship-galop
- **Composer:** R. L. Apgar
- **Publisher/Year:** New York, for sale by Wm. A. Pond & Co., copyright 1877 by R. L. Apgar (confirmed by LOC catalog and on cover)
- **PD status:** Unambiguous.
- **Instrumentation:** Piano solo -- cover explicitly reads "FOR PIANO by R.L. Apgar."
- **Pages:** 5
- **Scan quality:** Clean, ornate lettering, dedicated "To Miss Louisa Ogden, Elizabeth, N.J."
- **Obscurity:** 0 all-time views. Web search found no recordings/discussion.
- **Why interesting / caution:** A *different, much older* 1852 "Friendship Galop" also exists in the same LOC collection under a different composer -- keep the two separated in any future citation.

---

## 22. Devil's Blast Galop (1880)

- **Archive.org ID:** `loc-american-sheet-mus-2023836585-devil-s-blast-galop`
- **URL:** https://archive.org/details/loc-american-sheet-mus-2023836585-devil-s-blast-galop
- **Composer:** H. B. Hart
- **Publisher/Year:** New York, R. A. Saalfield, copyright 1880 (confirmed by LOC catalog record)
- **PD status:** Unambiguous.
- **Instrumentation:** Piano solo (confirmed on p.2 -- standard 2-staff "Tempo di Galop" notation)
- **Pages:** 6
- **Scan quality:** Clean; striking cover illustration of a devil blowing a trumpet-banner reading "The Devil's Blast."
- **Obscurity:** 0 all-time views. Web search found only LOC/PICRYL public-domain-image reuse listings, no recordings or discussion.
- **Why interesting:** The devilish/circus-adjacent imagery is a strong visual and thematic match for the project's existing circus/carnival-organ repertoire (Circus Galop, Carnival; March Brillante, etc.) -- would pair well in a themed set.

---

## 23. Vim Galop (1881)

- **Archive.org ID:** `loc-american-sheet-mus-2023840097-vim-galop`
- **URL:** https://archive.org/details/loc-american-sheet-mus-2023840097-vim-galop
- **Composer:** W. F. Sudds (Op. 75)
- **Publisher/Year:** Boston, White, Smith & Co., copyright 1881 (confirmed on p.2 and by LOC catalog record)
- **PD status:** Unambiguous.
- **Instrumentation:** Piano solo (confirmed on p.2)
- **Pages:** 5
- **Scan quality:** Clean, no damage.
- **Obscurity:** 0 all-time views for this piece. Sudds himself has a sliver of modern recognition among reed-organ-revival hobbyists (several of his works are on IMSLP; a different Sudds waltz has a single YouTube upload by an enthusiast), but "Vim Galop" specifically was not found recorded, catalogued on IMSLP, or discussed anywhere.
- **Why interesting:** A composer with a small existing modern niche following, but this specific piece appears to be a total gap in that following -- a good test of whether "somewhat known composer, unknown piece" resonates differently from "totally unknown composer."

---

## 24. Company B. Galop (1881)

- **Archive.org ID:** `loc-american-sheet-mus-2023842204-company-b-galop`
- **URL:** https://archive.org/details/loc-american-sheet-mus-2023842204-company-b-galop
- **Composer:** Jno. P. Dougherty
- **Publisher/Year:** Chester, PA, self-published by the composer, copyright 1881 (confirmed on p.2 and by LOC catalog record)
- **PD status:** Unambiguous.
- **Instrumentation:** Piano solo (confirmed on p.2 -- standard 2-staff notation with an ad for another of the composer's pieces at the foot of the page)
- **Pages:** 5
- **Scan quality:** Clean; cover features an actual period photograph of a local militia company ("Company B") on parade, dedicated "To the Charming Lady Friends of Company 'B'."
- **Obscurity:** 0 all-time views. Web search found only LOC/getarchive public-domain-image reuse listings, no recordings or discussion.
- **Why interesting:** A genuine small-town, self-published historical artifact with an embedded period photograph -- strong companion-page material, and a rare self-publishing composer (not a major NY/Boston house) among this batch.

---

## 25. "Off for School" Galop (1882)

- **Archive.org ID:** `loc-american-sheet-mus-2023845399-off-for-school-galop`
- **URL:** https://archive.org/details/loc-american-sheet-mus-2023845399-off-for-school-galop
- **Composer:** Thos. P. Westendorf
- **Publisher/Year:** copyright 1882 by W. F. Shaw
- **PD status:** Unambiguous.
- **Instrumentation:** Piano solo -- cover explicitly reads "for the Piano" (confirmed on p.2)
- **Pages:** 5
- **Scan quality:** Clean, ornate title lettering.
- **Obscurity:** 0 all-time views. Web search found no recordings/discussion of this specific galop.
- **Why interesting:** Composer is the same Thos. P. Westendorf famous for the enduring parlor song "I'll Take You Home Again, Kathleen" (1875) -- another "well-known songwriter name, completely unknown instrumental piece" case, in the same spirit as the already-logged Sep. Winner entry (#7).

---

## 26. Un de Plus Galop (1887)

- **Archive.org ID:** `loc-american-sheet-mus-2024749157-un-de-plus-galop`
- **URL:** https://archive.org/details/loc-american-sheet-mus-2024749157-un-de-plus-galop
- **Composer:** Carrie Uhlmann
- **Publisher/Year:** New York, William A. Pond & Co., copyright 1887 (confirmed on p.2: "Copyright 1887 by Wm. A. Pond & Co.")
- **PD status:** Unambiguous.
- **Instrumentation:** Piano solo (confirmed on p.2 -- 2-staff notation with ff/p dynamic contrasts)
- **Pages:** 6
- **Scan quality:** Clean, legible engraving throughout.
- **Obscurity:** 0 all-time views. Web search found no recordings or discussion -- only archive.org's own listing and unrelated French horse-racing "galop" results.
- **Why interesting:** Female composer credit ("pour Piano par Carrie Uhlmann"), echoing the same "uncommon era credit" interest already noted for Phebe A. Little's River-side Schottische (#8); a French-titled galop by an American publisher, suggesting either a French-American composer or a stylish title choice of the day.

---

## 27. Artistic Galop Brillante (1884) -- flag: not fully scan-verified this pass

- **Archive.org ID:** `loc-american-sheet-mus-2023851773-artistic-galop`
- **URL:** https://archive.org/details/loc-american-sheet-mus-2023851773-artistic-galop
- **Composer:** Frank Blackett
- **Publisher/Year:** Joint Chicago (F. S. Chandler & Co.) / Boston (O. Ditson & Co.) / New York (Wm. A. Pond & Co.) / Philadelphia (J. E. Ditson & Co.) imprint, copyright 1884 by Frank Blackett
- **PD status:** Unambiguous (copyright line visible on cover).
- **Instrumentation:** Believed piano solo -- the cover is a standalone title page (not a multi-piece contents list; "Beauties of the Piano and Organ" is just a publisher's series banner), but the inside music page was **not vision-verified this pass** due to time, so this is flagged medium confidence rather than fully confirmed like the others in this batch.
- **Pages:** Not yet counted past the cover.
- **Scan quality:** Clean cover, standard period typography.
- **Obscurity:** 0 all-time views. No web search hits found for this specific piece.
- **Why interesting / caution:** A *different, unrelated, and still modern-day circulated* "Artistic Galop" by Thomas H. Rollinson (1881, J. W. Pepper) is a real brass-band/duet standard sold today (e.g. esuitemusic.com, modern brass-duet anthologies) -- this Blackett piece must not be confused with the Rollinson one in any future write-up or citation. Needs an inside-page check before being treated as fully confirmed.



## Candidate considered and rejected

**Arion's carnival march (1888)** — `loc-american-sheet-mus-2025702122-arion-s-carnival-march` (https://archive.org/details/loc-american-sheet-mus-2025702122-arion-s-carnival-march). Despite the perfect-sounding title, this was **dropped** after inspection: page 1 is a "Banjorine: Banjo, Mandolin, Guitar and Piano" publisher's catalog cover (Fairbanks & Cole) that merely *lists* "Arion's Carnival March" among dozens of banjo/guitar/piano-combo arrangements available for purchase — it is not the piece's own title page, and the genre/instrumentation (banjo ensemble, not solo piano) is a mismatch for the project. Page 2 of the scan is also a near-blank sheet showing only ink bleed-through from the facing page — a real scan-quality problem. Flagging this rather than silently omitting it, since it surfaced repeatedly in searches for "carnival march."

---

## Summary table

| # | Title | Year | Composer | Archive.org ID | Pages | Views (all-time) | Instrumentation |
|---|---|---|---|---|---|---|---|
| 1 | Circus galop (TRANSCRIBED) | 1878 | Francis Mueller | loc-american-sheet-mus-2023830879-circus-galop | 4 (2 music pages) | 0 | Piano solo |
| 2 | Sounds from the sea shore galop | 1878 | Chas. N. Weisenborn | loc-american-sheet-mus-2023831634-sounds-from-the-sea-shore-galop | 6 | 0 | Piano solo |
| 3 | Climax galop | 1881 | Gaylord B. White | loc-american-sheet-mus-2023839238-climax-galop | 6 | 0 | Piano solo |
| 4 | Clicquot galop (arr. Maylath) | 1874 | B. Herman | loc-american-sheet-mus-2023821007-clicquot-galop | 9 | 3 | Piano, 4 hands |
| 5 | Chilperic galop | 1881 | Chas. D. Blake | loc-american-sheet-mus-2023839953-chilperic-galop | 7 | 0 | Piano solo |
| 6 | Gen. Zachary Taylor's grand march polka | 1848 | Samuel Ackerman | loc-american-sheet-mus-2023800815-gen-zachary-taylor-s-grand-march-polka | 3 | 10 | Piano solo |
| 7 | Key West march [and] Madge's polka | 1883 | Sep. Winner | loc-american-sheet-mus-2023850520-key-west-march-and-madge-s-polka | 5 | 0 | Piano (orchestra accompaniment reduction) |
| 8 | River-side schottische | 1870 | Phebe A. Little | loc-american-sheet-mus-2023812784-river-side-schottische | 7 | 3 | Piano solo |
| 9 | Fame quickstep | 1880 | E. Mack | loc-american-sheet-mus-2023838224-fame-quickstep | 5 | 0 | Piano solo |
| 10 | Mountain echo quickstep | 1880 | J. A. Buxton | loc-american-sheet-mus-2023835681-mountain-echo-quickstep | 6 | 0 | Piano solo |
| 11 | Arkansas traveller (Iucho variations) | 1851 | William Iucho | loc-american-sheet-mus-2023803842-arkansas-traveller | 6 | 12 | Piano solo |
| 12 | Carnival; March brillante | 1884 | Emile De Coen | loc-american-sheet-mus-2023852789-carnival-march-brillante | 7 | 0 | Piano solo |
| 13 | Light Fantastic Galop | 1870 | Vienna Demorest | loc-american-sheet-mus-2023813620-light-fantastic-galop | 5 | 0 | Piano solo |
| 14 | Daisy Chain Galop | 1870 | J. M. Lander | loc-american-sheet-mus-2023813876-daisy-chain-galop | 6 | 0 | Piano solo |
| 15 | "Our Watch" Galop | 1871 | Roe Stephens | loc-american-sheet-mus-2023814941-our-watch-galop | 5 | 0 | Piano solo |
| 16 | Mountain Echo Galop | 1872 | Harry C. Felker | loc-american-sheet-mus-2023816435-mountain-echo-galop | 5 | 0 | Piano solo |
| 17 | Picadilly Galop | 1872 | John J. Braham | loc-american-sheet-mus-2023816665-picadilly-galop | 6 | 0 | Piano solo |
| 18 | Fifth Avenue Galop | 1873 | "Musicus" | loc-american-sheet-mus-2023819760-fifth-avenue-galop | 7 | 0 | Piano solo |
| 19 | Winchester Storm March Galop | 1875 | Chas. D. Pape | loc-american-sheet-mus-2023822773-winchester-storm-march-galop | 6 | 0 | Piano solo |
| 20 | Belles of the Kitchen Galop (Brilliant) | 1876 | J. S. Knight | loc-american-sheet-mus-2023825021-belles-of-the-kitchen-galop | 5 | 0 | Piano solo |
| 21 | Friendship Galop | 1877 | R. L. Apgar | loc-american-sheet-mus-2023828949-friendship-galop | 5 | 0 | Piano solo |
| 22 | Devil's Blast Galop | 1880 | H. B. Hart | loc-american-sheet-mus-2023836585-devil-s-blast-galop | 6 | 0 | Piano solo |
| 23 | Vim Galop | 1881 | W. F. Sudds | loc-american-sheet-mus-2023840097-vim-galop | 5 | 0 | Piano solo |
| 24 | Company B. Galop | 1881 | Jno. P. Dougherty | loc-american-sheet-mus-2023842204-company-b-galop | 5 | 0 | Piano solo |
| 25 | "Off for School" Galop | 1882 | Thos. P. Westendorf | loc-american-sheet-mus-2023845399-off-for-school-galop | 5 | 0 | Piano solo |
| 26 | Un de Plus Galop | 1887 | Carrie Uhlmann | loc-american-sheet-mus-2024749157-un-de-plus-galop | 6 | 0 | Piano solo |
| 27 | Artistic Galop Brillante (flag: cover-only verified) | 1884 | Frank Blackett | loc-american-sheet-mus-2023851773-artistic-galop | ? | 0 | Believed piano solo |

**27 verified candidates** (plus Arion's Carnival March rejected, and 24 further items evaluated and bypassed/rejected for compilation, instrumentation-mismatch, or wrong-content reasons -- see `search-log.csv` for the full dedup log of every item opened across the 1870-1888 systematic year-by-year sweep).

## Recommendation: what to transcribe next

**Circus galop (1878, Francis Mueller)** remains the standing top recommendation from the original pass — it is the single most on-theme title available (an actual period piece literally called "Circus Galop," not a modern-era piece of the same name), the scan is clean and high-contrast, the edition is unambiguously public domain, and it currently has zero recorded archive.org views, meaning essentially nobody has looked at this specific digitization since it went up. It keeps Forgotten Staves squarely in the same carnival/circus-organ idiom as Argus Galop while being a different composer and publisher, so it won't feel repetitive. The only wrinkle is that the scanned print bundles five short pieces together — the transcription pass will need to isolate the "Circus Galop" movement's page range from the other four (Lily Polka, Midnight Polka, Twilight Schottische, Naiad Queen Waltz), all of which could become quick follow-on candidates from the very same scan.

**New top pick from this year-by-year sweep: Devil's Blast Galop (1880, H. B. Hart, #22).** It is a clean, fully-confirmed piano solo (unlike several compilation/duet traps found alongside it), unambiguously public domain, zero views, completely unfound anywhere on the web, and -- unlike most of the other candidates here, which are generic dance-title galops -- it has a genuinely striking, on-brand cover illustration (a devil blowing a trumpet) that fits the project's carnival/circus-adjacent aesthetic even better than some of the literal "circus"/"carnival" titles already logged. It is also a single, self-contained piece (no bundled multi-piece isolation needed, unlike Circus Galop), making it a faster, lower-friction next transcription if the project wants a quick win before tackling the bundled Circus Galop set.

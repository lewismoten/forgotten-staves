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

## 1. Circus galop (1878) — ⭐ top recommendation

- **Archive.org ID:** `loc-american-sheet-mus-2023830879-circus-galop`
- **URL:** https://archive.org/details/loc-american-sheet-mus-2023830879-circus-galop
- **Composer:** Francis Mueller
- **Publisher/Year:** Boston, Oliver Ditson & Co., copyright 1878
- **PD status:** Unambiguous. 1878 publication, explicit "Copyright 1878, by Oliver Ditson & Co." on the title page; LOC "Public Domain Mark 1.0" / no known restrictions.
- **Instrumentation:** Piano solo (one of "Five Easy Pieces for Piano" by Mueller — this scan is the full set: Lily Polka, Circus Galop, Midnight Polka, Twilight Schottische, Naiad Queen Waltz — "Circus Galop" is one movement within it)
- **Pages:** 6 images total (title page + the 5-piece collection; Circus Galop itself is a few pages in)
- **Scan quality:** Clean, sharp, well-lit title page; ornate but legible period typography; no skew or staining observed. High confidence OMR candidate.
- **Obscurity:** 0 all-time views recorded via archive.org stats API; mirrored to archive.org 2026-11-16.
- **Why interesting:** Literally titled "Circus Galop" — directly on-genre with Argus Galop and carnival/circus organ repertoire, by a different, even more obscure composer (not to be confused with the famous Julius Fučík "Entry of the Gladiators" or the player-piano "Circus Galop" by Marc-André Hamelin, which are unrelated modern/other pieces — this is a distinct, little-known 1878 Ditson parlor piece).
- **Note:** This is a multi-piece collection scan; the transcription would need to isolate the "Circus Galop" movement's pages from the other four pieces in the same print run (all are short and could also be separate candidates later).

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

## Candidate considered and rejected

**Arion's carnival march (1888)** — `loc-american-sheet-mus-2025702122-arion-s-carnival-march` (https://archive.org/details/loc-american-sheet-mus-2025702122-arion-s-carnival-march). Despite the perfect-sounding title, this was **dropped** after inspection: page 1 is a "Banjorine: Banjo, Mandolin, Guitar and Piano" publisher's catalog cover (Fairbanks & Cole) that merely *lists* "Arion's Carnival March" among dozens of banjo/guitar/piano-combo arrangements available for purchase — it is not the piece's own title page, and the genre/instrumentation (banjo ensemble, not solo piano) is a mismatch for the project. Page 2 of the scan is also a near-blank sheet showing only ink bleed-through from the facing page — a real scan-quality problem. Flagging this rather than silently omitting it, since it surfaced repeatedly in searches for "carnival march."

---

## Summary table

| # | Title | Year | Composer | Archive.org ID | Pages | Views (all-time) | Instrumentation |
|---|---|---|---|---|---|---|---|
| 1 | Circus galop | 1878 | Francis Mueller | loc-american-sheet-mus-2023830879-circus-galop | 6 | 0 | Piano solo |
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

**12 verified candidates** (plus one rejected and documented: Arion's Carnival March).

## Recommendation: what to transcribe next

**Circus galop (1878, Francis Mueller)** — it is the single most on-theme title available (an actual period piece literally called "Circus Galop," not a modern-era piece of the same name), the scan is clean and high-contrast, the edition is unambiguously public domain, and it currently has zero recorded archive.org views, meaning essentially nobody has looked at this specific digitization since it went up. It keeps Forgotten Staves squarely in the same carnival/circus-organ idiom as Argus Galop while being a different composer and publisher, so it won't feel repetitive. The only wrinkle is that the scanned print bundles five short pieces together — the transcription pass will need to isolate the "Circus Galop" movement's page range from the other four (Lily Polka, Midnight Polka, Twilight Schottische, Naiad Queen Waltz), all of which could become quick follow-on candidates from the very same scan.

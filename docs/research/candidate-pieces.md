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

## 2. Sounds from the sea shore galop (1878) — ⭐ TRANSCRIBED (see interpretations/sounds-from-the-sea-shore-galop/)

- **Archive.org ID:** `loc-american-sheet-mus-2023831634-sounds-from-the-sea-shore-galop`
- **URL:** https://archive.org/details/loc-american-sheet-mus-2023831634-sounds-from-the-sea-shore-galop
- **Composer:** Chas. N. Weisenborn
- **Publisher/Year:** Cincinnati, H. Weisenborn, copyright 1878 (title page literally reads "Copyrighted 1878 by Chas. N. Weisenborn")
- **PD status:** Unambiguous, pre-1930.
- **Instrumentation:** Piano solo
- **Pages:** **Correction (post-transcription):** the archive.org item actually has only 5 images, not 6 -- 001.jpg is the cover/title page (no music), and 002-005.jpg are the 4 music pages (printed page numbers 3-6). Confirmed by checking the item's full file listing and opening every page directly before OMR; see `interpretations/sounds-from-the-sea-shore-galop/notes.md` for detail.
- **Scan quality:** Legible but visibly aged — foliated/browned paper, faint rubber-stamp overprint near top-left, a torn corner at top-right, and generally lower contrast/faded ink compared to other candidates here. Contrast-corrected (autocontrast) and downscaled before OMR; this worked fine, no further preprocessing was needed.
- **Obscurity:** 0 all-time views.
- **Why interesting:** Genre match (galop) with a seaside/novelty program-music title; good "nobody alive has heard this" candidate.
- **Status:** Transcribed and published. The piece's final 6 measures were hand-reconstructed from the scan (Audiveris's own output for that passage merged both hands into one mis-registered staff); a printed repeat bracket on page 4 was not cleanly captured (forward-repeat barline found, no matching backward repeat) and is not performed. See `interpretations/sounds-from-the-sea-shore-galop/provenance.json` for full review detail.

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

## 4. Clicquot galop (1874) — flag: this edition is a 4-hand arrangement, not solo — ✅ TRANSCRIBED 2027-01-01 (documented exception, see interpretations/clicquot-galop/)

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

## 6. Gen. Zachary Taylor's grand march polka (1848) (TRANSCRIBED)

- **Archive.org ID:** `loc-american-sheet-mus-2023800815-gen-zachary-taylor-s-grand-march-polka`
- **URL:** https://archive.org/details/loc-american-sheet-mus-2023800815-gen-zachary-taylor-s-grand-march-polka
- **Composer:** Samuel Ackerman; "Arranged for the Piano by Asahel Abbot"
- **Publisher/Year:** New York, C. Holt Jr., 1848 (deposit-stamped "June 21, 1848" at foot of last page)
- **PD status:** Unambiguous — one of the oldest candidates here (1848).
- **Instrumentation:** Piano solo
- **Pages:** 2, not 3 (corrected 2027-01-01 during transcription: archive.org's own `/metadata` endpoint for this identifier lists only `001.jpg`/`002.jpg` — no `003.jpg` exists. Title+music begin on p.1, continuation/ending on p.2.)
- **Scan quality:** Good overall; music notation starts directly below the title (no separate blank title page), page is slightly aged/toned but legible; a later owner's pencil/ink annotations (checkmark, handwritten date) are present but don't obscure the printed music.
- **Obscurity:** 10 all-time views — among the higher-traffic items here (still tiny), likely because of the election-year historical-political subject tag drawing casual interest; the music itself is unknown.
- **Why interesting:** A presidential-campaign novelty piece (1848 election of Zachary Taylor) — historically notable hook ("well-recognized" name attached to an otherwise unheard piece), short and simple enough to be a quick win.
- **Transcription note (2027-01-01):** Audiveris's own OMR export suffered a blanket ~64% measure-dropout rate across the whole piece (zero recoverable content in 8/47 measures, one hand only in another 22) — escalated to a full independent manual re-transcription rather than patched. See `interpretations/zachary-taylors-grand-march-polka/provenance.json` for the full accounting, including an explicit note that this candidate's task framing referenced "10 caution notes" that do not actually exist in `search-log.csv` (the "10" there is the views-alltime count, not a caution count).

---

## 7. Key West march [and] Madge's polka (1883) — ⭐ TRANSCRIBED (see interpretations/key-west-march/ and interpretations/madges-polka/)

- **Archive.org ID:** `loc-american-sheet-mus-2023850520-key-west-march-and-madge-s-polka`
- **URL:** https://archive.org/details/loc-american-sheet-mus-2023850520-key-west-march-and-madge-s-polka
- **Composer:** Sep. Winner
- **Publisher/Year:** Philadelphia, Sep. Winner & Son, dated "12.18.83" (Dec 1883) at foot of page
- **PD status:** Unambiguous.
- **Instrumentation:** Each piano part (Key West March, page 002; Madge's Polka, page 004) is headed **"Accomp: for Violin, Flute, and Small Orchestra"**, but is itself a complete, self-contained two-hand piano score that plays start to finish with nothing missing — the heading describes a SEPARATE optional violin/flute accompaniment part (page 003) for an ensemble performance, not a reduction the piano part depends on. Transcribed 2027-01-01 as piano solo, per the project's existing pattern of transcribing the piano part and noting (not transcribing) an ad-lib ensemble part; this reverses this entry's original "edition trap" framing, which conflated "has an optional ensemble part" with "is itself a reduction."
- **Pages:** 4 (corrected from "5" — archive.org's own file listing for this ID has 001.jpg–004.jpg only).
- **Two pieces in one scan:** This item bundles two complete, independent compositions (different keys, meters, and material) rather than one multi-movement work. Shipped as TWO separate catalog entries — see each piece's `provenance.json` `bundling_note` for the full reasoning.
- **Scan quality:** Good — clear engraving, readable; page 1 is a Sep. Winner & Son publisher's catalog/advertisement page ("First Class Duets" for violin & piano) with a handwritten marginal note pointing to "Madge's Polka," not a dedicated cover for either piece; the real "Key West March" title+music is on page 2, "Madge's Polka" on page 4, and a shared violin/flute accompaniment part for both pieces is on page 3.
- **Obscurity:** 0 all-time views. No existing transcription, recording, or modern edition found for either piece.
- **Why interesting:** Sep. Winner is a recognizable 19th-century American popular-song figure (best known, under a pseudonym, as the author of "Listen to the Mocking Bird") — a "known name, unknown piece" case matching the brief's "well-recognized old tunes" angle, albeit via the composer's fame rather than the tune's.
- **Transcription note (2027-01-01):** Key West March's Audiveris OMR read showed blanket "no target duration" warnings across every system; Madge's Polka showed no blanket log warning but still failed this project's own duration-balance check on 65% of its measures. Both escalated to independent manual re-transcription (Astra/codex exec) rather than patched. See each piece's `provenance.json` for the full accounting.

---

## 8. River-side schottische (1870) — ⭐ TRANSCRIBED (see interpretations/river-side-schottische/)

- **Archive.org ID:** `loc-american-sheet-mus-2023812784-river-side-schottische`
- **URL:** https://archive.org/details/loc-american-sheet-mus-2023812784-river-side-schottische
- **Composer:** Phebe A. Little ("Author of Flour City March")
- **Publisher/Year:** Rochester, NY, Joseph P. Shaw, entered 1870
- **PD status:** Unambiguous.
- **Instrumentation:** Piano solo ("Riverside Schottische! for the Piano")
- **Pages:** **Correction (post-transcription):** the archive.org item actually has only 6 images, not 7 -- 001.jpg is the title page, 002.jpg and 006.jpg are J.P. Shaw publisher advertisement pages (no music), and 003-005.jpg are the 3 real music pages. Confirmed by opening all 6 pages directly before OMR.
- **Scan quality:** Clean, sharp, undamaged title page with decorative border engraving; very legible.
- **Obscurity:** 3 all-time views.
- **Why interesting:** Female composer (uncommon credit line for the era/genre), a schottische broadens the project beyond galops/marches into another dance-hall genre that would have been heard at the same fairs/carnivals.
- **Status:** Transcribed and published. Audiveris's OMR read failed badly (73% of measures duration-flagged on pages 4-5, caused by missing several real printed repeat barlines) and was discarded in favor of an independent from-scratch visual re-transcription, spot-verified against the scan; see `interpretations/river-side-schottische/provenance.json` for full detail, including one still-unresolved key-signature disagreement around measure 25.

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

## 10. Mountain echo quickstep (1880) — ✅ TRANSCRIBED 2027-01-01

- **Archive.org ID:** `loc-american-sheet-mus-2023835681-mountain-echo-quickstep`
- **URL:** https://archive.org/details/loc-american-sheet-mus-2023835681-mountain-echo-quickstep
- **Composer:** J. A. Buxton
- **Publisher/Year:** Cincinnati, John Church & Co., copyright 1880
- **PD status:** Unambiguous.
- **Instrumentation:** Piano solo
- **Pages:** 5 total (1 title page + 4 music pages) — corrected from this entry's original "6" note, which didn't match the actual archive.org item (only 001.jpg-005.jpg exist).
- **Scan quality:** Very clean — illustrated title vignette (two figures looking at mountains) is crisp, no fading/skew.
- **Obscurity:** 0 all-time views.
- **Why interesting:** Attractive period illustration for any companion web-playback page; good engraving quality to test OMR against illustrated (not purely typographic) covers.
- **Transcription result:** see `interpretations/mountain-echo-quickstep/` — shipped with known issues. Audiveris logged blanket rhythm-confidence failures across every system of every page; an Astra/codex independent review was attempted and rejected after its central claim failed a scan spot-check. Duration-balance check flags 45/163 measures (~28%). Full detail in `provenance.json`.

---

## 11. Arkansas traveller (1851) — well-recognized old tune — ⭐ TRANSCRIBED (see interpretations/arkansas-traveller-iucho-variations/)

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

## 12. Carnival; March brillante (1884) — ✅ TRANSCRIBED 2027-01-01 (see interpretations/carnival-march-brillante/)

- **Archive.org ID:** `loc-american-sheet-mus-2023852789-carnival-march-brillante`
- **URL:** https://archive.org/details/loc-american-sheet-mus-2023852789-carnival-march-brillante
- **Composer:** Emile De Coen
- **Publisher/Year:** Boston, White, Smith & Co.; LOC copyright-received stamp "JUN 12 1884"
- **PD status:** Unambiguous.
- **Instrumentation:** Piano solo ("Solo .50"; a separate "4 Hands .75" edition also existed per the cover, but the scanned print here is explicitly the solo edition)
- **Pages:** 6 (corrected 2027-01-01 at transcription time — re-checked directly against archive.org's own /metadata endpoint: the item has only 001.jpg-006.jpg, no 007.jpg exists. Previously listed as 7, which was wrong.)
- **Scan quality:** Clean, sharp ornamental title lettering; no fading, skew, or staining observed.
- **Obscurity:** 0 all-time views.
- **Why interesting:** Literally titled "Carnival" — the most on-the-nose title match for the carnival/fair-music priority in this search, by a composer with no other presence in modern recordings or IMSLP as far as this search found.

---
## 13. Light Fantastic Galop (1870) — ⭐ TRANSCRIBED (see interpretations/light-fantastic-galop/)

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

## 14. Daisy Chain Galop (1870) — TRANSCRIBED 2027-01-01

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

## 15. "Our Watch" Galop (1871) (TRANSCRIBED)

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

## 16. Mountain Echo Galop (1872) -- TRANSCRIBED 2027-01-01

- **Archive.org ID:** `loc-american-sheet-mus-2023816435-mountain-echo-galop`
- **URL:** https://archive.org/details/loc-american-sheet-mus-2023816435-mountain-echo-galop
- **Composer:** Harry C. Felker
- **Publisher/Year:** Philadelphia, J. E. Winner, copyright 1872 (confirmed on p.3 and by LOC catalog record)
- **PD status:** Unambiguous.
- **Instrumentation:** Piano solo, explicitly labeled "PIANO." on the system (confirmed p.3)
- **Pages:** 4 total (1 cover + 3 music pages, pp.3-5) -- CORRECTED 2027-01-01 at transcription time; the archive.org item itself only hosts 4 numbered page images (001-004), not 5 as originally estimated here.
- **Scan quality:** Clean, sharp engraving with call-and-response "ECHO." performance markings built into the score.
- **Obscurity:** 0 all-time views. Web search confirmed only LOC/HathiTrust catalog records (HathiTrust also separately catalogs an 1875 printing) -- no recordings or discussion.
- **Why interesting:** Built-in echo effects (dynamic p/f antiphony labeled directly in the score) would make an unusually demonstrative OMR/transcription test case; a different title-genre "echo" piece from the galops already logged. Shipped as `mountain-echo-galop` -- a clearly distinct piece/slug from the already-published `mountain-echo-quickstep` (1880, J. A. Buxton). Audiveris OMR was unreliable (blanket rhythm-confidence failures) on 2 of the 3 music pages; escalated immediately to a full local Astra (codex exec) re-transcription, independently rebuilt byte-identical and spot-checked against the scan. See `interpretations/mountain-echo-galop/provenance.json`.

---

## 17. Picadilly Galop (1872) -- TRANSCRIBED 2027-01-01

- **Archive.org ID:** `loc-american-sheet-mus-2023816665-picadilly-galop`
- **URL:** https://archive.org/details/loc-american-sheet-mus-2023816665-picadilly-galop
- **Composer/arranger:** John J. Braham
- **Publisher/Year:** Boston, White & Goullaud, 1872
- **PD status:** Unambiguous.
- **Instrumentation:** Piano solo (confirmed on p.2, headed "Arr. by John Braham")
- **Pages:** 5 (corrected 2027-01-01 -- the real archive.org item has only
  001-005.jpg per its own /metadata/ listing, not 6 as originally logged here)
- **Scan quality:** Clean, ornate title lettering ("To Fred Foster").
- **Obscurity:** 0 all-time views. Web search found only his later Broadway/H.M.S.-Pinafore biography, nothing on this piece.
- **Why interesting:** Composer is the same John J. Braham who went on to conduct the first American production of *H.M.S. Pinafore* (Boston, 1878) and worked closely with the D'Oyly Carte organization -- a "known theatrical name, unknown early piece" case.

---

## 18. Fifth Avenue Galop (1873) — ✅ TRANSCRIBED 2027-01-01 (see interpretations/fifth-avenue-galop/)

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

## 19. Winchester Storm March Galop (1875) (TRANSCRIBED)

- **Archive.org ID:** `loc-american-sheet-mus-2023822773-winchester-storm-march-galop`
- **URL:** https://archive.org/details/loc-american-sheet-mus-2023822773-winchester-storm-march-galop
- **Composer:** Chas. D. Pape
- **Publisher/Year:** Boston, Oliver Ditson & Co., 1875 (confirmed by LOC catalog record)
- **PD status:** Unambiguous.
- **Instrumentation:** Piano solo (confirmed on p.2 -- opens with a notated bugle-call introduction played on piano, then a standard galop)
- **Pages:** 4 (corrected 2027-01-01 -- the archive.org item only has 001-004.jpg; 005/006.jpg return HTTP 404 Page-Not-Found HTML, not images. Earlier "6" figure was stale/wrong metadata.)
- **Scan quality:** Clean, no fading or skew.
- **Obscurity:** 0 all-time views. Web search found only LOC/finding-aid records.
- **Why interesting:** Dedicated "To the Ladies of Winchester, Va." -- a localized, occasion-specific piece with a bugle-call hook that could make for a distinctive arrangement.
- **Transcribed 2027-01-01:** Audiveris OMR showed blanket rhythm-confidence failure on every page; escalated directly to an independent manual re-transcription (local Astra). See `interpretations/winchester-storm-march-galop/`.

---

## 20. Belles of the Kitchen Galop (Brilliant) (1876) -- TRANSCRIBED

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

## 21. Friendship Galop (1877) -- TRANSCRIBED 2027-01-01

- **Archive.org ID:** `loc-american-sheet-mus-2023828949-friendship-galop`
- **URL:** https://archive.org/details/loc-american-sheet-mus-2023828949-friendship-galop
- **Composer:** R. L. Apgar
- **Publisher/Year:** New York, for sale by Wm. A. Pond & Co., copyright 1877 by R. L. Apgar (confirmed by LOC catalog and on cover)
- **PD status:** Unambiguous.
- **Instrumentation:** Piano solo -- cover explicitly reads "FOR PIANO by R.L. Apgar."
- **Pages:** 4 (1 cover + 3 music pages, printed pages 3/4/5) -- corrected 2027-01-01; archive.org's own item metadata for this identifier lists only 001.jpg-004.jpg, not 5 pages as originally logged here.
- **Scan quality:** Clean, ornate lettering, dedicated "To Miss Louisa Ogden, Elizabeth, N.J."
- **Obscurity:** 0 all-time views. Web search found no recordings/discussion.
- **Why interesting / caution:** A *different, much older* 1852 "Friendship Galop" also exists in the same LOC collection under a different composer -- keep the two separated in any future citation.
- **Transcription note (2027-01-01):** Audiveris OMR was unreliable -- it split the Introduction/Galop page into two disconnected movements, and logged blanket "No target duration for measures" warnings on every system of the other two pages. Escalated immediately to an independent AI review (local codex exec / Astra) rather than patched; see `interpretations/friendship-galop/provenance.json`.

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

## 23. Vim Galop (1881) — ⭐ TRANSCRIBED (see interpretations/vim-galop/)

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

## 24. Company B. Galop (1881) (TRANSCRIBED)

- **Archive.org ID:** `loc-american-sheet-mus-2023842204-company-b-galop`
- **URL:** https://archive.org/details/loc-american-sheet-mus-2023842204-company-b-galop
- **Composer:** Jno. P. Dougherty
- **Publisher/Year:** Chester, PA, self-published by the composer, copyright 1881 (confirmed on p.2 and by LOC catalog record)
- **PD status:** Unambiguous.
- **Instrumentation:** Piano solo (confirmed on p.2 -- standard 2-staff notation with an ad for another of the composer's pieces at the foot of the page)
- **Pages:** 4, not 5 -- corrected 2027-01-01 during transcription: archive.org's own /metadata endpoint for this identifier lists only 001.jpg (cover) through 004.jpg; no 005.jpg exists (confirmed a direct request 404s). The cover is page 1; the music is printed pp.3-5 as 002/003/004.jpg.
- **Scan quality:** Clean; cover features an actual period photograph of a local militia company ("Company B") on parade, dedicated "To the Charming Lady Friends of Company 'B'."
- **Obscurity:** 0 all-time views. Web search found only LOC/getarchive public-domain-image reuse listings, no recordings or discussion.
- **Why interesting:** A genuine small-town, self-published historical artifact with an embedded period photograph -- strong companion-page material, and a rare self-publishing composer (not a major NY/Boston house) among this batch.

---

## 25. "Off for School" Galop (1882) (TRANSCRIBED)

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



## 28. Gramercy Park Polka (1852) — ⭐ TRANSCRIBED (see interpretations/gramercy-park-polka/)

- **Archive.org ID:** `loc-american-sheet-mus-2023805224-gramercy-park-polka`
- **URL:** https://archive.org/details/loc-american-sheet-mus-2023805224-gramercy-park-polka
- **Composer:** Giovanni A. Sconcia
- **Publisher/Year:** New York, S. Pearson, 78 Bleecker Street; "Entered according to Act of Congress A.D. 1852 by Sidney Pearson in the Clerk's Office of the District Court of the Southern District of New York" printed directly below the music on p.1, plus a handwritten deposit stamp "Deposited in Clerk's Office So. Dist. N.Y. Dec. 31, 1852" -- both visible on the same page.
- **PD status:** Unambiguous -- explicit 1852 printed copyright notice AND handwritten period deposit date, both on the scan itself; LOC hosts as public domain.
- **Instrumentation:** Piano solo -- confirmed directly: the music itself (2-staff notation, treble+bass) starts immediately below the title on p.1, no separate title page.
- **Pages:** 2
- **Scan quality:** Clean, sharp, legible engraving; no damage.
- **Obscurity:** 1 all-time archive.org view. Web search found only a 2020s-era Gramercy Park neighborhood-history blog post mentioning the piece existed ("the square already had its own parlor dance tune") -- no recordings, no modern edition, no IMSLP entry.
- **Why interesting:** A hyper-local novelty -- written just 21 years after Gramercy Park itself was laid out in Manhattan, it's a genuine "named after a real place, now completely forgotten" piece with a built-in companion-page hook (the neighborhood's own history blog already references the title without anyone having heard the music).

---

## 29. El Dorado Polka (1852) (TRANSCRIBED)

- **Archive.org ID:** `loc-american-sheet-mus-2023805448-el-dorado-polka`
- **URL:** https://archive.org/details/loc-american-sheet-mus-2023805448-el-dorado-polka
- **Composer:** John H. Hewitt
- **Publisher/Year:** Baltimore, G. Willig Jr.; "Entered according to Act of Congress in the year 1852 by G. Willig in the Clerk's Office of the District Court of Maryland" printed at the foot of the music page (p.2); cover also carries a handwritten "Copyright secured April 1st 1852 / Publication deposited same day" note.
- **PD status:** Unambiguous -- two independent period confirmations (printed notice + handwritten deposit note) plus LOC/Sheet Music Plus both list it as 1852.
- **Instrumentation:** Piano solo -- confirmed on p.2 (plain 2-staff notation); Sheet Music Plus's modern digital reprint explicitly labels it "Piano Solo."
- **Pages:** 4
- **Scan quality:** Clean cover, clean music page; no damage observed.
- **Obscurity:** 6 all-time views -- the highest of this batch, still minimal. Web search found only a modern Sheet Music Plus reprint listing (no recordings) and two academic bibliographies (UT Austin polka-repertoire index) that list the title among hundreds of period polkas with no further discussion.
- **Why interesting:** Composer John H. Hewitt is a genuinely significant 19th-century American song/poetry figure ("the Father of the American Ballad," wrote the famous Confederate song "All Quiet Along the Potomac Tonight") -- a "well-recognized songwriter name, unknown instrumental piece" case, same pattern as the already-logged Sep. Winner and Westendorf entries. Dedicated to "Dr. Oliver Holmes of San Francisco, California" (not the famous poet Oliver Wendell Holmes -- a different, California-based dedicatee of the same era, worth a footnote so the two aren't conflated).

---

## 30. Magic Polka (1852) — ⭐ TRANSCRIBED (see interpretations/magic-polka/)

- **Archive.org ID:** `loc-american-sheet-mus-2023805450-magic-polka`
- **URL:** https://archive.org/details/loc-american-sheet-mus-2023805450-magic-polka
- **Composer:** Henry G. Thunder
- **Publisher/Year:** Baltimore, Henry McCaffrey; "Entered according to Act of Congress in the year 1852 by H. McCaffrey in the Clerk's Office of the District Court of Maryland" printed at the foot of the music page (p.2); cover also carries a handwritten "Copyright secured April 26th 1852 / Publication deposited same day" note.
- **PD status:** Unambiguous -- same double-confirmation pattern as El Dorado Polka above, both on the same LOC 1852 Maryland copyright-deposit volume.
- **Instrumentation:** Piano solo -- confirmed on p.2, headed "PIANO." with standard 2-staff notation (introduction + polka section with pedal markings).
- **Pages:** 4
- **Scan quality:** Clean, legible, no damage.
- **Obscurity:** 3 all-time views. Web search found only a contemporaneous 1852 Thunder piece ("The Empire Hook & Ladder Polka") with modern LOC/Levy catalog records -- no recordings, discussion, or modern edition of "Magic Polka" itself was found anywhere.
- **Why interesting:** Dedicated "to Miss Cecelia Cunningham" in ornate period calligraphy -- a good example of the personal-dedication convention of the era; composer has a sliver of modern catalog presence (via the fire-themed companion piece) but this specific polka is a total gap, similar in spirit to the already-logged Vim Galop/Sudds case.

---

## 31. The Night Spirit Polka (1852) (TRANSCRIBED)

- **Archive.org ID:** `loc-american-sheet-mus-2023805325-the-night-spirit-polka`
- **URL:** https://archive.org/details/loc-american-sheet-mus-2023805325-the-night-spirit-polka
- **Composer:** "Mast. Jos. E. Winner" (Joseph Eastburn Winner)
- **Publisher/Year:** Philadelphia, S. Winner; "Entered according to Act of Congress in the Year 1852 by S. Winner in the Clerk's Office of the District Court of the Eastern District of Penn'a" printed at the foot of the music page; LOC catalog (item 2023805325) independently confirms "Philadelphia : S. Winner, 1852."
- **PD status:** Unambiguous.
- **Instrumentation:** Piano solo -- the music (headed "PIANO.", standard 2-staff notation) begins directly on the title page itself (no separate blank title leaf).
- **Pages:** 2
- **Scan quality:** Clean, sharp; a period owner's signature/deposit stamp ("Mr 3129... Deposited March 20 [18]5_ ... S. Winner, Pub.") in the top-right margin doesn't obscure the printed music.
- **Obscurity:** 3 all-time views. Web search found only the LOC catalog entry and a Wikipedia page on Joseph Winner himself (best known for "Little Brown Jug," 1869) -- no recordings or discussion of this specific 1852 piece.
- **Why interesting:** Joseph E. Winner is the younger brother of Sep. Winner (Septimus Winner), already logged in this document as the composer of "Key West March [and] Madge's Polka" (#7) -- this is an early (the composer's teenage-era "Mast." = "Master," indicating he was still a boy/young man) piece by the *other* Winner brother, published by the family's own Philadelphia firm (S. Winner = Septimus acting as publisher for his younger brother). A genuine family-business tie-in to an entry already in this document.

---

## 32. The Young Pupil's Second Galop (1853)

- **Archive.org ID:** `loc-american-sheet-mus-2023806504-the-young-pupil-s-second-galop`
- **URL:** https://archive.org/details/loc-american-sheet-mus-2023806504-the-young-pupil-s-second-galop
- **Composer:** Francis H. Brown
- **Publisher/Year:** New York, Firth, Pond & Co.; "Entered according to Act of Congress AD 1853 by Firth, Pond & Co in the Clerk's Office of the District Court of the Southern District of New York" printed at the foot of the music page, plus a handwritten "Deposited in Clerk's Office So. Dist. NY Jan. 28, 1853" note.
- **PD status:** Unambiguous; LOC catalog (item sm1853.210580) independently confirms "Firth, Pond and Co., New York, 1853."
- **Instrumentation:** Piano solo -- confirmed directly, 2-staff notation with first/second endings and an 8va passage, beginning immediately below the title (no separate title page).
- **Pages:** 2
- **Scan quality:** Clean, sharp engraving; ornate period lettering on the title line itself.
- **Obscurity:** 3 all-time views. Web search found only the LOC catalog record, which also lists three sibling pieces in the same series ("The Young Pupil's First/Third/Fourth Galop," 1852-1855) -- no recordings or modern edition of any of them found.
- **Why interesting:** Part of a graded pedagogical series for young piano students (same "easy/progressive pieces for learners" marketing angle already noted for Fame Quickstep, #9) -- and its three sibling galops in the same LOC collection are themselves unevaluated candidates for a future search pass if this one is well received.

---

## 33. Light of Other Days Quickstep (1853)

- **Archive.org ID:** `loc-american-sheet-mus-2023807888-light-of-other-days-quickstep`
- **URL:** https://archive.org/details/loc-american-sheet-mus-2023807888-light-of-other-days-quickstep
- **Composer:** Adam Stewart
- **Publisher/Year:** Boston, Geo. P. Reed & Co.; "Entered according to Act of 1853 by Horace Waters in the Clerk's office of the District Court of the Southern District of New York" printed at the foot of the cover (the copyright was evidently held by Waters as an intermediary/agent even though Reed & Co. is the retail publisher named on the cover -- worth noting for citation accuracy).
- **PD status:** Unambiguous, 1853.
- **Instrumentation:** Piano solo -- confirmed on p.2 ("LIGHT OF OTHER DAYS. QUICKSTEP. by ADAM STEWART"), standard 2-staff notation including a triplet passage with pedal markings.
- **Pages:** 3 (ornate engraved title page + 2 music pages)
- **Scan quality:** Clean, no damage; elaborate calligraphic title-page engraving (good companion-page visual).
- **Obscurity:** 4 all-time views. Web search found only LOC/Getarchive/PICRYL public-domain-image reuse listings -- no recordings or discussion.
- **Why interesting:** Title borrows the line "The light of other days" from Thomas Moore's well-known 1813 poem/song "Oft, in the Stilly Night" -- a "familiar-sounding phrase, completely unheard specific piece" angle distinct from this project's usual "well-known tune" hook.

---

## 34. The Waterloo Polka (1857) -- note: cover also lists a piano-with-cornet edition

- **Archive.org ID:** `loc-american-sheet-mus-2023812016-the-waterloo-polka`
- **URL:** https://archive.org/details/loc-american-sheet-mus-2023812016-the-waterloo-polka
- **Composer:** D. Godfrey ("Godfrey's Celebrated Waterloo Polka," formerly titled "Gazelle Polka"), piano arrangement credited to "Bayley" on the cover.
- **Publisher/Year:** Philadelphia, G. André & Co. (German publisher J. André, Offenbach am Main, operating a Philadelphia branch); "Ent'd acc. to Act of Congress 1857 by G. André & Co in the Clerk's Office of the Dt. Ct. of the Eastern Dt. of Pa." printed at the foot of the cover, plus a handwritten "Dep't Dec. 21st 1857" deposit note.
- **PD status:** Unambiguous, 1857.
- **Instrumentation:** Piano solo -- the cover explicitly advertises two separate editions for sale ("Piano solo" and "Piano with Cornet"), and the actual scanned music page (p.2) shows only plain 2-staff piano notation with no cornet part present, confirming **this specific scanned copy is the piano-solo edition**. Flagging the dual-edition cover here the same way Clicquot Galop (#4) flags its duet trap -- always check which edition a multi-edition cover's bound copy actually is before transcribing.
- **Pages:** 2
- **Scan quality:** Clean, legible; decorative floral title-page border.
- **Obscurity:** 1 all-time view. Web search found only modern library-catalog/Levy-collection mentions of a same-titled "Gazelle" piece by a different composer (G. D. Wilson, 1882) -- unrelated, must not be conflated; no recordings or discussion of this specific 1857 Godfrey/Bayley piece.
- **Why interesting:** An arrangement of a British bandmaster's (Dan Godfrey Sr.'s) polka via a German-American publisher's Philadelphia branch -- an unusually international publication chain for this collection, and a genuine "solo vs. combo edition" verification case worth keeping as a teaching example alongside Clicquot Galop.

---

## 35. The Fire Bell: A Grand Descriptive Galop (1857)

- **Archive.org ID:** `loc-american-sheet-mus-2023812021-the-fire-bell-a-grand-descriptive-galop`
- **URL:** https://archive.org/details/loc-american-sheet-mus-2023812021-the-fire-bell-a-grand-descriptive-galop
- **Composer:** Edward L. Walker
- **Publisher/Year:** Philadelphia, Edward L. Walker (self-published); "Entered according to act of Congress AD 1857 by E.L. Walker at the Clerks office Ea Dis Pa" printed on the cover, plus a handwritten "Dep'd Apr. 26th 1857" note. IMSLP independently lists "First Publication: 1857 -- Philadelphia: Edward L. Walker" with a Public Domain tag.
- **PD status:** Unambiguous -- two independent confirmations (printed notice + IMSLP's own PD tag sourced from a US-Wc/Library of Congress scan).
- **Instrumentation:** Piano solo -- confirmed on p.3 (headed "THE FIRE BELL. Composed by Edward L. Walker"), standard 2-staff notation with a notated "State house bell" programmatic effect in the introduction.
- **Pages:** 6
- **Scan quality:** Clean, ornate engraved title page (illustrated bell and church/fire tower); sharp, undamaged music pages.
- **Obscurity:** 3 all-time views on this specific archive.org mirror. IMSLP hosts a scan of the same piece (305 downloads as of this search -- still very low for a 15-year-old IMSLP listing) but no recordings were found anywhere.
- **Why interesting:** A genuinely "descriptive"/programmatic galop with a notated bell effect built into the score (echoing the already-logged "echo" effects in Mountain Echo Galop, #16) -- strong demonstrative test case, and already independently confirmed PD by IMSLP, giving this candidate an unusually solid paper trail for a piece this obscure.

---

## 36. "Zeta Psi" Galop (1868)

- **Archive.org ID:** `loc-historic-sheet-mus-2023788836-zeta-psi-galop`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023788836-zeta-psi-galop
- **Composer:** Louis Davis
- **Publisher/Year:** Troy, NY, A. Metzger & Son. The scan's own cover does not carry a fully legible printed copyright year (the "Entered according to Act of Congress..." line is present but only partially legible in this specific digitization); HathiTrust's independent catalog record and Sheet Music Plus's modern reprint both confirm "Published 1868 by A. Metzger & Son in Troy, N.Y." -- used here as the second independent confirmation in place of a fully-legible printed notice.
- **PD status:** Pre-1929, confirmed via two independent modern catalog sources (HathiTrust + Sheet Music Plus) rather than a fully legible on-scan notice -- flagging this explicitly as a slightly weaker evidence chain than the printed-notice cases above, though still well outside any remaining copyright term.
- **Instrumentation:** Piano solo -- confirmed on p.3 (headed "'ZETA PSI' GALOP. Louis Davis."), standard 2-staff notation with accent marks; Sheet Music Plus's listing explicitly tags it "Piano Solo."
- **Pages:** 6
- **Scan quality:** Clean, ornate fraternity-crest title-page engraving ("Dedicated to the Pi Chapter, Troy N.Y." -- Zeta Psi fraternity); sharp, legible music pages.
- **Obscurity:** 0 all-time views. Web search found only LOC/HathiTrust/Sheet-Music-Plus/Levy-collection catalog listings -- no recordings or discussion.
- **Why interesting:** A college-fraternity commission piece (Zeta Psi's Pi Chapter at RPI, Troy NY) -- a different flavor of period dedication/commission (collegiate rather than military, civic, or personal) than most entries in this document, and a genuinely attractive fraternity-crest cover illustration for a companion page.

---

## 37. Sparkle Schottische (1868) -- note: scan carries a later 1896 office stamp, trust the earlier catalog date

- **Archive.org ID:** `loc-historic-sheet-mus-2023789474-sparkle-schottische`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023789474-sparkle-schottische
- **Composer:** C. T. Lockwood
- **Publisher/Year:** Cleveland, S. Brainard's Sons. LOC's own catalog record (`loc.gov/item/ihas.100002141`) gives "[S. Brainard's Sons, Cleveland, 1868]" -- the bracketed year indicates LOC's own cataloguers assigned it, not a transcription of an explicit printed date on this copy. The cover of this specific scanned copy instead shows a LIBRARY OF CONGRESS COPYRIGHT OFFICE rubber stamp reading "JUL 6 1896," plus a "COPY DELIVERED TO..." oval stamp -- these are later registration/office-processing stamps from when this particular physical copy was formally deposited/registered, not necessarily the original composition date.
- **PD status:** Unambiguous either way -- both the 1868 LOC catalog estimate and the 1896 office stamp on the scan itself are comfortably pre-1929. Flagging the date discrepancy explicitly (per this project's "check the scan, don't round to metadata" rule) rather than silently repeating either number as definitive; **1868 is used in the summary table below** since it's LOC's own assigned composition/publication estimate, with the caveat that this copy's actual deposit/registration paperwork is stamped nearly 30 years later.
- **Instrumentation:** Piano solo -- LOC's own subject heading says "For piano"; confirmed directly on p.3 (headed "SPARKLE SCHOTTISCHE. C.T. Lockwood."), standard 2-staff notation marked "brillante."
- **Pages:** 6
- **Scan quality:** Clean; bold sunburst-motif title-page illustration ("dedicated to Minnie Morris & Maggie Crofoot").
- **Obscurity:** 0 all-time views. Web search found only LOC catalog records (including sibling pieces by the same composer, "Little Stub Toe Polka" and "Shun the Broad Road") -- no recordings or discussion of this piece.
- **Why interesting:** The date-stamp discrepancy itself is a useful teaching example for this project's sourcing methodology (illustrates exactly why "check the scan, not just the catalog metadata" matters even on an already-PD-safe item) -- beyond that, an attractive illustrated cover and a genre (schottische) already established as a good project fit via River-side Schottische (#8).

---

## 38. "Fly Away" Galop, Op. 154 (1866)

- **Archive.org ID:** `loc-historic-sheet-mus-2023789484-fly-away-galop`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023789484-fly-away-galop
- **Composer:** John M. Loretz, Jr.
- **Publisher/Year:** Brooklyn, NY, J. W. Smith Jr.; cover carries an "Entered according to Act of Congress..." line (partially legible on this scan) naming dedicatee Charles Carroll Sawyer as the copyright claimant. IMSLP independently confirms "First Publication: 1866 -- Brooklyn: J. W. Smith, Jr." with an explicit Public Domain tag, sourced from a US-Wc (Library of Congress) scan.
- **PD status:** Unambiguous -- IMSLP's own PD tag plus the (partially legible but consistent) on-scan notice together satisfy the two-source rule.
- **Instrumentation:** Piano solo -- confirmed on p.3 (headed "'FLY AWAY' GALOP. JOHN M. LORETZ, Jr. Op.154"), standard 2-staff notation with dynamic-contrast markings (ff/p) in the introduction.
- **Pages:** 7
- **Scan quality:** Clean, ornate scrollwork title-page border.
- **Obscurity:** 0 all-time views on this archive.org mirror. IMSLP hosts the same piece with two amateur-submitted synthesized/MIDI "performances" (not real recordings) from 2018 -- worth noting honestly, since this gives it a thin sliver of modern digital presence unlike most entries here, though still no actual recorded performance exists.
- **Why interesting:** Composer John M. Loretz Jr. was a prolific, French-born American composer (patriotic anthems, waltzes, sacred music) with a real if minor modern IMSLP footprint (41 listed works) -- a "known-to-specialists composer, essentially unperformed piece" case in the same spirit as the already-logged Vim Galop/Sudds entry (#23).

---

## Caution case: The Target Galop (1853) -- likely a piano arrangement of an orchestral original, flagged not promoted

- **Archive.org ID:** `loc-historic-sheet-mus-2023789287-the-target-galop`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023789287-the-target-galop
- **Composer credited:** "Jullien" -- i.e. Louis-Antoine Jullien, the famous French orchestral bandmaster/showman, not a name that normally denotes a piano-specific composer. LOC's own catalog record lists it as one of twelve numbers collected in "Jullien's Music for the Million" (New York: S. C. Jollie, 1853), alongside quadrilles, another galop, a valse, and songs -- i.e., a piano arrangement/reduction of a piece most likely composed originally for Jullien's famous touring orchestra, not an original piano solo.
- **PD status:** The 1853 date itself is unambiguous (confirmed by LOC and a separate Oliver Ditson, Boston 1853 edition also catalogued by LOC) -- this is a PD-safe *edition*, same as the already-logged Clicquot Galop.
- **Instrumentation:** The scanned music page IS plain 2-staff piano notation (no orchestral parts bound in), so by the project's literal "is the scanned print itself piano solo" test it would pass -- but per the Clicquot Galop precedent, **the underlying composition was almost certainly written for Jullien's orchestra and arranged for piano by an uncredited arranger**, which is a meaningfully different case from an original-for-piano galop like the rest of this batch. Flagging this distinction rather than silently promoting it to a full candidate.
- **Pages:** Not fully counted this pass.
- **Scan quality:** This specific archive.org mirror's cover image carries a visible PICRYL reuse watermark ghosted across the page -- still legible, but noticeably lower-quality presentation than this batch's other candidates; the LOC-hosted version (`loc.gov` item 2023789287, a different scan of the same piece from the Edison Sheet Music Collection) does not have this watermark and would be the better source copy if this piece is ever pursued.
- **Obscurity:** 0 all-time views (this mirror). No recordings or discussion found.
- **Why flagged rather than promoted:** Same spirit as Clicquot Galop (#4) and the Chilperic Galop opera-derivation note (#5) -- a PD-safe edition that nonetheless isn't a clean "composed originally and only for solo piano" case. Worth a future look if the project wants to test OMR against a confirmed piano-reduction-of-orchestral-original, but not counted among this pass's promoted candidates.

---

## 39. March Scotia (1889)

- **Archive.org ID:** `loc-historic-sheet-mus-2023790015-march-scotia`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023790015-march-scotia
- **Composer:** Charles Puerner
- **Publisher/Year:** Philadelphia, Harry Coleman, copyright 1889 (printed on the music page itself)
- **PD status:** Unambiguous.
- **Instrumentation:** Piano solo -- cover explicitly reads "for Piano."
- **Pages:** 6 (5 real page images + a duplicate cover scan)
- **Scan quality:** Clean, ornate Victorian title lettering; legible throughout.
- **Obscurity:** 0 all-time views. Web search found only LOC catalog records, no recordings or discussion.
- **Why interesting:** Found via the new year+"sheet music" archive.org search technique (broader than the `hessel-digital-library` collection alone) -- same collection prefix (`loc-historic-sheet-mus-*`) but surfaced by a different query.

---

## 40. The Constance Waltz (1889)

- **Archive.org ID:** `loc-historic-sheet-mus-2023789830-the-constance-waltz`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023789830-the-constance-waltz
- **Composer:** Louisa Morrison
- **Publisher/Year:** New York, Geo. M. Klenk & Co, copyright 1889 (printed on both cover and music page)
- **PD status:** Unambiguous.
- **Instrumentation:** Piano solo, confirmed on p.2.
- **Pages:** 8
- **Scan quality:** Clean, ornate engraving, dedicated "To His Excellency Lord Stanley of Preston, Governor General of Canada, By special permission."
- **Obscurity:** 0 all-time views. Web search found only the LOC catalog record (which also lists an unrelated 1887 song by the same composer), no recordings.
- **Why interesting:** Female composer credit, same "uncommon era credit" interest already noted for Phebe A. Little (#8) and Carrie Uhlmann (#26); a Canadian vice-regal dedication is an unusual hook for this mostly-American collection.

---

## 41. Soldier's Life March (1889)

- **Archive.org ID:** `loc-historic-sheet-mus-2023789302-soldier-s-life-march`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023789302-soldier-s-life-march
- **Composer:** Paul Keller
- **Publisher/Year:** White, Smith & Co, copyright 1889 (printed on the music page)
- **PD status:** Unambiguous.
- **Instrumentation:** Piano solo, confirmed on p.3.
- **Pages:** 5 music pages (the scan's pp.1-2 are reused publisher's-catalog covers for "Odor of Flowers," a 6-piece teaching collection this march belongs to -- White, Smith & Co isolated this one title into its own archive.org item, same pattern as Fame Quickstep, #9).
- **Scan quality:** Clean, legible.
- **Obscurity:** 0 all-time views. Web search found no recordings/discussion.
- **Why interesting:** A short, teaching-repertoire march from the same "Latest Easy Teaching Pieces" publisher family already represented by Fame Quickstep.

---

## 42. General Grant's Grand March (1862, this print 1889/1890) -- note: multi-edition piece, check date carefully

- **Archive.org ID:** `loc-civil-war-sheet-mu-2023782255-general-grant-s-grand-march`
- **URL:** https://archive.org/details/loc-civil-war-sheet-mu-2023782255-general-grant-s-grand-march
- **Composer:** E. Mack
- **Publisher/Year:** This archive.org mirror is catalogued under year 1889 (an Oliver Ditson Co. reprint), but the scan's own printed notice reads "Entered according to Act of Congress, in the year 1862, by Lee & Walker... Copyright 1890 by Mrs. E. Mack" -- a later reissue of an 1862 original. IMSLP independently confirms 1862 (Philadelphia: Lee & Walker); Penn Libraries holds a separate 1864 printing; LOC catalogs multiple distinct editions (1862-1890) of the same piece.
- **PD status:** Unambiguous either way (both 1862 and 1890 are comfortably pre-1929) -- flagging the discrepancy explicitly per this project's "check the scan, don't round to metadata" rule, same as Sparkle Schottische (#37).
- **Instrumentation:** Piano solo, confirmed ("Piano." label, standard 2-staff notation).
- **Pages:** 6
- **Scan quality:** Clean; striking period lithograph portrait of Grant on the cover, plus a catalog of other "General Grant" march/polka/quickstep spin-offs by various composers.
- **Obscurity:** 0 all-time views on this specific mirror. Already hosted on IMSLP (no recordings there either) -- logged medium confidence since IMSLP hosting is a step beyond "totally unknown," even though no actual performance was found anywhere.
- **Why interesting / caution:** A genuine Civil-War-era patriotic-march subgenre (a Grant-themed march "franchise" with many spinoff titles/arrangements by different composers/publishers) -- worth noting this specific Ditson piano-solo edition if pursued, not a different arrangement of the same tune.

---

## 43. Gavotte, Op. 29 No. 4 (1889, from "Vier Klavierstücke")

- **Archive.org ID:** `loc-historic-sheet-mus-2023788585-gavotte-op-29-no-4`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023788585-gavotte-op-29-no-4
- **Composer:** W. L. Blumenschein
- **Publisher/Year:** Boston, Arthur P. Schmidt & Co, copyright 1889 (printed on the music page)
- **PD status:** Unambiguous.
- **Instrumentation:** Piano solo, confirmed on p.3.
- **Pages:** 6 (cover is the "Vier Klaviersticke Op.29" 4-piece set title page -- Sadness/Coquetry/Reminiscence/Gavotte, each separately priced; this scan isolates the Gavotte).
- **Scan quality:** Clean, legible German/English bilingual engraving.
- **Obscurity:** 0 all-time views. Web search found no recordings or further discussion.
- **Why interesting:** Dedicated "To Dr. Louis Maas, Boston Mass." -- a minor period Boston-conservatory-scene dedication; same "isolate one piece from its own numbered multi-piece set" pattern as Fame Quickstep and Soldier's Life March above.

---

## 44. Menuett (1889, from "4 Compositions for Piano")

- **Archive.org ID:** `loc-historic-sheet-mus-2023789976-menuett`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023789976-menuett
- **Composer:** Walter Petzet
- **Publisher/Year:** Boston, Arthur P. Schmidt, copyright 1889 (printed on the music page); IMSLP independently confirms the full 4-piece set's first publication as 1889, Boston: Arthur P. Schmidt.
- **PD status:** Unambiguous, two independent confirmations.
- **Instrumentation:** Piano solo, confirmed on p.3.
- **Pages:** 6 (cover is "Vier Compositionen für das Pianoforte" 4-piece set -- Menuett/Romanze/Albumblatt/Scherzo mélancolique, each separately priced; this scan isolates the Menuett).
- **Scan quality:** Clean, ornate Art Nouveau-style title-page engraving.
- **Obscurity:** 0 all-time views. Composer Walter Petzet has a modest modern IMSLP footprint (several works hosted, a German-American composer/pianist/Chicago Musical College faculty member), but web search found no recordings of this specific Menuett.
- **Why interesting:** "Known-to-specialists composer, essentially unperformed piece" case, same spirit as Vim Galop/Fly Away Galop (#23, #38); dedicated "To Miss Seebass in New-York."

---

## 45. Sonatina (1889, by Geo. Philipp, from "Sonatinas for the Pianoforte" collection)

- **Archive.org ID:** `loc-historic-sheet-mus-2023789977-sonatina`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023789977-sonatina
- **Composer:** Geo. Philipp
- **Publisher/Year:** Boston, Arthur P. Schmidt & Co, copyright 1889, copyright renewed 1917 (both printed on the music page)
- **PD status:** Unambiguous.
- **Instrumentation:** Piano solo, confirmed on p.3.
- **Pages:** 5 (cover is "Sonatinas for the Pianoforte" anthology title page listing sonatinas by Beethoven/Reinecke/Ritter/Maylath/Krause/Clementi/Philipp, each sold separately; this scan isolates Philipp's own Sonatina).
- **Scan quality:** Clean, legible, ornate border engraving on cover.
- **Obscurity:** 0 all-time views. Web search found only LOC/getarchive catalog listings, no recordings; "Geo. Philipp" is a genuinely obscure name even relative to the (mostly far more famous) other composers in the same teaching anthology.
- **Why interesting:** A short teaching-repertoire piece by perhaps the most obscure name in an anthology otherwise dominated by Beethoven/Clementi/Reinecke -- an interesting contrast case.

---

## 46. "Many a Time" Waltz / "We'd Both Been There Before" (1889) -- note: piano arrangement of a popular tune, not an original composition

- **Archive.org ID:** `loc-historic-sheet-mus-2023788317-many-a-time-waltz`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023788317-many-a-time-waltz
- **Composer/arranger:** Arr. Jas. J. Freeman
- **Publisher/Year:** New York, M. Muetzler, copyright 1889 (printed as "Mdccclxxxix" on the music page)
- **PD status:** Unambiguous.
- **Instrumentation:** Piano solo, confirmed on p.3.
- **Pages:** 4
- **Scan quality:** Clean, legible.
- **Obscurity:** 0 all-time views. Web search found only unrelated period Freeman dance-title catalog listings (he was a prolific period arranger -- Aida Waltz, Pansy Waltz, etc.), no recordings of this specific piece.
- **Why interesting / caution:** This is Freeman's piano-waltz arrangement of a pre-existing popular song tune ("We'd Both Been There Before"), not an original-for-piano composition -- same caution class as Clicquot Galop (#4) and The Target Galop (caution case below). Logged medium confidence for that reason; still promoted since the arrangement itself is a clean, confirmed piano solo, genuinely unheard specific print.

---

## 47. The Brigands March (1889, from "Gems of Comic Opera: Les Brigands," after Offenbach) -- note: opera-derived arrangement

- **Archive.org ID:** `loc-historic-sheet-mus-2023789900-the-brigands-march`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023789900-the-brigands-march
- **Composer/arranger:** Arr. Jas. J. Freeman (after Jacques Offenbach's 1869 opera-bouffe *Les Brigands*)
- **Publisher/Year:** New York, The Standard Music Co. / Chas. J. Derner, copyright 1889 (printed on the music page)
- **PD status:** Unambiguous.
- **Instrumentation:** Piano solo, confirmed on p.3.
- **Pages:** 6 (cover is "Gems of Comic Opera -- Les Brigands" listing Waltz/March/Polka/Galop, each arranged by Freeman and sold separately; this scan isolates the March).
- **Scan quality:** Clean, legible.
- **Obscurity:** 0 all-time views. Web search found only LOC/getarchive image-reuse listings, no recordings of this specific 1889 arrangement.
- **Why interesting / caution:** Same caution class as Chilperic Galop (#5) -- an opera-derived arrangement, not an original-for-piano composition, but still promoted on the same precedent (confirmed PD piano-solo edition, genuinely unheard specific print). NOTE: an *unrelated*, much older (1846) "Brigand's March" by Francis H. Brown also exists in other library catalogs (HathiTrust) -- do not conflate the two in any future citation.

---

## Caution case: Crown of Roses Waltz, "Revised Edition" (1889) -- simplified teaching re-arrangement, flagged not promoted

- **Archive.org ID:** `loc-historic-sheet-mus-2023791684-crown-of-roses-waltz`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023791684-crown-of-roses-waltz
- **Arranger:** H. Carmer ("Revised Edition")
- **Publisher/Year:** New York, S.T. Gordon & Son / Hamilton S. Gordon, copyright 1889 (printed on the music page). The PD status itself is fine (1889, well outside any copyright term).
- **Why flagged rather than promoted:** Cover is "Pleasant Hours: A Collection of Easy and Instructive Pieces, arranged by H. Carmer," a 16-title teaching anthology sold in multiple instrumentations (Piano/Organ Solo, Four Hands, Violin & Piano, Violin Solo, Flute & Piano, Flute Solo) per title. The music page itself is headed "CROWN OF ROSES WALTZ. REVISED EDITION. Arr'd by H. Carmer" -- i.e. this is a simplified teaching re-arrangement of a pre-existing waltz melody (the title and "Revised Edition" label both imply an earlier original this pass did not track down), not an original-for-piano composition. Same caution class as Clicquot Galop (#4); not promoted pending either tracking down the original or finding a cleaner alternative.

---

## 48. West End Grand Military March (1890)

- **Archive.org ID:** `loc-historic-sheet-mus-2023790827-west-end-grand-military-march`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023790827-west-end-grand-military-march
- **Composer:** John Wiegand
- **Publisher/Year:** White-Smith Music Publishing Co, copyright 1890 (printed on the music page)
- **PD status:** Unambiguous.
- **Instrumentation:** Piano solo, confirmed on p.3, standard 2-staff notation.
- **Pages:** 8
- **Scan quality:** Clean; cover is a lithograph of the "West End Grand Military Orchestra, New Orleans LA," the dedicatee ensemble ("As played by..."), not a bundled multi-piece collection.
- **Obscurity:** 0 all-time views.
- **Why interesting:** A New Orleans bandstand/orchestra dedication piece, a different regional flavor than the mostly Boston/New York/Philadelphia publishers already represented.

---

## 49. General Banks' March (1890)

- **Archive.org ID:** `loc-historic-sheet-mus-2023790117-general-banks-march`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023790117-general-banks-march
- **Composer:** T. H. Rollinson
- **Publisher/Year:** Boston, Oliver Ditson Company, copyright 1890 (printed on the music page)
- **PD status:** Unambiguous.
- **Instrumentation:** Piano solo, confirmed on p.3 ("PIANO." label, 2-staff notation).
- **Pages:** 7 (cover is "Popular Compositions by T.H. Rollinson" listing 9 separately-priced titles; this scan isolates "Gen. Banks' March").
- **Scan quality:** Clean, legible.
- **Obscurity:** 0 all-time views.
- **Why interesting:** Dedicated to Gen. Nathaniel P. Banks, a genuine Civil War general and U.S. politician -- a "known historical name, unknown piece" case in the same spirit as several earlier entries.

---

## 50. Floating Zephyr Waltz (1878, reissued 1890 -- No. 21 from "Les Sylphes")

- **Archive.org ID:** `loc-historic-sheet-mus-2023789417-floating-zephyr-waltz`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023789417-floating-zephyr-waltz
- **Composer:** Pierre Latour
- **Publisher/Year:** Archive.org catalogs this under 1890, but the music page's own printed notice reads "Copyright 1878, by F.A. North & Co." -- this is piece No.21 from Latour's 24-title "Les Sylphes" anthology, reissued by Oliver Ditson Company under a new 1890 cover, but the piece itself dates to 1878.
- **PD status:** Unambiguous either way.
- **Instrumentation:** Piano solo, confirmed (2-staff notation, "Public Performance Permitted" printed).
- **Pages:** 5 (cover is the full "Les Sylphes" 24-title anthology listing)
- **Scan quality:** Clean; the cover has an attractive period illustration of dancing figures.
- **Obscurity:** 0 all-time views.
- **Why interesting / caution:** Same "isolate one piece from a large numbered anthology, verify the piece's OWN date, not the reissue cover's" teaching case as Gavotte Op.29/Menuett/Sonatina above -- logged medium confidence for the date correction.

---

## 51. Barn-Yard Waltz (1890, from "Golden Grains" collection)

- **Archive.org ID:** `loc-historic-sheet-mus-2023790857-barnyard-waltz`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023790857-barnyard-waltz
- **Composer:** Sep. Winner
- **Publisher/Year:** Boston, Oliver Ditson Company (printed on cover, partial copyright visible crediting Sep. Winner)
- **PD status:** Unambiguous.
- **Instrumentation:** Piano solo, confirmed on p.3 ("Piano" label, 2-staff notation).
- **Pages:** 6 (cover is "Golden Grains for the Piano or Organ, by Sep. Winner," a ~16-title teaching collection; this scan isolates "Barn-Yard Waltz").
- **Scan quality:** Clean, ornate wheat-sheaf title-page illustration.
- **Obscurity:** 0 all-time views.
- **Why interesting:** Composer Sep. Winner is already logged (#7, Key West March [and] Madge's Polka) -- another entry in the same family of "well-known songwriter name, unknown instrumental piece" cases.

---

## 52. Inspiration Waltz, Op. 2 (1890)

- **Archive.org ID:** `loc-historic-sheet-mus-2023790879-inspiration-waltz-op-2`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023790879-inspiration-waltz-op-2
- **Composer:** Flora Woog
- **Publisher/Year:** New York, F. A. Rockar, copyright 1890 (printed on both cover and music page)
- **PD status:** Unambiguous.
- **Instrumentation:** Piano solo, confirmed on p.2.
- **Pages:** 7
- **Scan quality:** Clean, ornate title-page engraving, dedicated "To Mr. and Mrs. Levison."
- **Obscurity:** 0 all-time views.
- **Why interesting:** Another female composer credit (following the pattern of Phebe A. Little, Carrie Uhlmann, and Louisa Morrison above) -- a standalone, non-bundled single-piece publication.

---

## 53. "Somnia" Caprice (1890) -- note: opus-number discrepancy between cover and music page

- **Archive.org ID:** `loc-historic-sheet-mus-2023790080-somnia-caprice`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023790080-somnia-caprice
- **Composer:** M. B. Richards
- **Publisher/Year:** Brooklyn, NY, Spaulding & Kornder, copyright 1890 (printed on the music page)
- **PD status:** Unambiguous.
- **Instrumentation:** Piano solo, confirmed on p.2 ("PIANO." label, 2-staff notation).
- **Pages:** 7
- **Scan quality:** Clean, ornate Art Nouveau title-page lettering, dedicated "To Miss Mamie O'Brien, New York."
- **Obscurity:** 0 all-time views.
- **Why interesting / caution:** The cover reads "Op.24" while the music page itself reads "Op.21" -- an internal opus-number discrepancy, noted for accurate future citation even though it doesn't affect PD status or instrumentation.

---

## 54. Our Governor's March (1900) -- note: archive.org mis-years this as 1890, scan itself says 1900

- **Archive.org ID:** `loc-historic-sheet-mus-2023790361-our-governor-s-march`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023790361-our-governor-s-march
- **Composer:** George Stahl
- **Publisher/Year:** Chicago/New York, National Music Co.; printed notice reads "Copyright, MDCCCC, by National Music Co." -- roman numeral 1900, NOT 1890 as archive.org's own year field claims.
- **PD status:** Unambiguous (1900, comfortably pre-1929).
- **Instrumentation:** Piano solo ("FOR PIANO FORTE" on cover, 2-staff notation p.2).
- **Pages:** 6
- **Scan quality:** Clean; photographic-halftone cover portrait of Richard Yates, Governor of Illinois (inaugurated January 1901 -- so this is likely a governor-elect dedication piece from late 1900).
- **Obscurity:** 0 all-time views.
- **Why interesting / caution:** Found via the 1890 broad-search query, but the scan's own printed date is a full decade later -- a clean example of why this project checks the scan itself rather than trusting archive.org's year metadata.

---

## 55. Favorite Mazourka (1890)

- **Archive.org ID:** `loc-historic-sheet-mus-2023789785-favorite-mazurka`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023789785-favorite-mazurka
- **Composer:** J. N. Miller
- **Publisher/Year:** Cincinnati, The John Church Co., copyright 1890 (printed on the music page)
- **PD status:** Unambiguous.
- **Instrumentation:** Piano solo, confirmed on p.3 ("for the PIANO" on cover, 2-staff notation).
- **Pages:** 6
- **Scan quality:** Clean, ornate floral title-page engraving.
- **Obscurity:** 0 all-time views.
- **Why interesting:** A standalone single-piece publication, no compilation/arrangement caveats.

---

## 56. Parade March of the 22nd Regiment N.Y.S.M. "Union-Greys" (1862, reissued 1890)

- **Archive.org ID:** `loc-civil-war-sheet-mu-2023782189-parade-march-of-the-22nd-regiment-n-y-s`
- **URL:** https://archive.org/details/loc-civil-war-sheet-mu-2023782189-parade-march-of-the-22nd-regiment-n-y-s
- **Composer:** F. B. Helmsmuller
- **Publisher/Year:** The music page carries TWO printed copyright notices side by side: "Copyright, 1862, by Firth Pond & Co." and "Copyright, 1890, by Heirs of F.B. Helmsmuller" -- an 1862 Civil War-era original, formally re-copyrighted by the composer's heirs in 1890.
- **PD status:** Unambiguous either way; logging the original composition year (1862).
- **Instrumentation:** Piano solo, confirmed (2-staff notation with pedal markings).
- **Pages:** 6
- **Scan quality:** Clean; illustrated cover showing three 22nd Regiment N.Y.S.M. "Union Greys" soldiers. Printed page number "13" suggests original issuance within a larger bound serial/anthology, though the archive.org item itself isolates just this one march.
- **Obscurity:** 0 all-time views.
- **Why interesting / caution:** Same "multi-edition piece, log the original composition date" teaching case as General Grant's Grand March (#42) above -- a genuine Civil War militia commission piece, formally reissued by the composer's heirs a generation later.

---

## 57. Dulcimer Mazurka (1890, No. 9 from "Happy Moments: Twelve Very Interesting Pieces for Piano")

- **Archive.org ID:** `loc-historic-sheet-mus-2023789816-dulcimer-mazurka`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023789816-dulcimer-mazurka
- **Composer:** Theodore Moelling
- **Publisher/Year:** Washington, D.C., John F. Ellis & Co., copyright 1890 (printed on the music page)
- **PD status:** Unambiguous.
- **Instrumentation:** Piano solo, confirmed on p.3, standard 2-staff notation.
- **Pages:** 4 (cover is "Happy Moments: Twelve Very Interesting Pieces for Piano by Theodore Moelling," a 12-piece teaching collection; this scan isolates No.9, "Dulcimer Mazurka").
- **Scan quality:** Legible, ornate chromolithograph title-page (somewhat blurred/low-res reproduction of the cover specifically, but the music pages themselves are sharp).
- **Obscurity:** 0 all-time views.
- **Why interesting:** Same "isolate one numbered piece from its own teaching collection" pattern as several entries above (Fame Quickstep, Soldier's Life March, Gavotte Op.29, Menuett, Sonatina).

---

## 58. Comrades Waltz (1891) -- TRANSCRIBED 2027-01-01, see interpretations/comrades-waltz/

- **Archive.org ID:** `loc-historic-sheet-mus-2023789690-comrades-waltz`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023789690-comrades-waltz
- **Composer:** Felix McGlennon (arr. L. Raymond)
- **Publisher/Year:** New York, Wm. A. Pond & Co., copyright 1891 (printed on the music page itself)
- **PD status:** Unambiguous; also independently confirmed in the 1891 Catalog of Copyright Entries.
- **Instrumentation:** Piano solo, confirmed on p.2.
- **Pages:** 5 (cover is the "Instrumental Gems" anthology title page, Wm. A. Pond & Co; this scan isolates "Comrades Waltz")
- **Scan quality:** Clean, legible.
- **Obscurity:** 0 all-time views. Web search found only catalog/finding-aid records and one MuseScore user-submitted "piano tutorial" of the title (thin modern digital presence -- a synthesized amateur video, not a real recording -- logged honestly per the same precedent as Fly Away Galop, #38).
- **Why interesting:** Found via the new 1891 year+sheet-music broad-search sweep; a standard Pond anthology piece with solid paper trail.

---

## 59. Nestor March (1891) — ✅ TRANSCRIBED 2027-01-01 (see interpretations/nestor-march/)

- **Archive.org ID:** `loc-historic-sheet-mus-2023790119-nestor-march`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023790119-nestor-march
- **Composer:** T. H. Rollinson
- **Publisher/Year:** Boston, Oliver Ditson Company; "Copyright MDCCCXCI by Oliver Ditson Company" printed on the music page itself
- **PD status:** Unambiguous.
- **Instrumentation:** Piano solo, confirmed on p.3.
- **Pages:** 3 (cover is "T.H. Rollinson's Popular Concert Programme," a catalog listing 6 separately-sold titles including Nestor March; this scan isolates just the march)
- **Scan quality:** Clean, legible.
- **Obscurity:** 0 all-time views. Web search found only LOC catalog records, no recordings.
- **Why interesting:** Same composer (T.H. Rollinson) already logged via General Banks' March (#49) -- a second piece by a prolific, still largely-unrecorded period bandmaster/arranger.

---

## 60. Evening Star Polka (1891) -- note: an unrelated, much older same-titled piece also exists

- **Archive.org ID:** `loc-historic-sheet-mus-2023788927-evening-star-polka`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023788927-evening-star-polka
- **Composer:** J. M. Dungan
- **Publisher/Year:** LaFayette, IN, The Echo Music Company; "Copyrighted, 1891, by The Echo Music Company" printed on the cover
- **PD status:** Unambiguous.
- **Instrumentation:** Piano solo ("for Piano or Cabinet Organ"), confirmed on p.2.
- **Pages:** 3 (cover + 2 music pages)
- **Scan quality:** Clean, bold lettering.
- **Obscurity:** 0 all-time views. Web search found no recordings of this 1891 piece. CAUTION: a different, much older "The evening star polka" by Francis Rziha (Boston: A. and J.P. Ordway, 1848) also exists in LOC's catalog -- do not conflate the two in any future citation.
- **Why interesting:** Dedicated "To my Friends of the E.S.Q. of 1890-1891"; composer's wife Helen Silcott Dungan was a locally notable hymn-lyric writer, a minor period family-history hook.

---

## 61. Prussian Dress Parade March (1891) -- note: possible composer tie to Circus Galop

- **Archive.org ID:** `loc-historic-sheet-mus-2023789844-prussian-dress-parade-march`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023789844-prussian-dress-parade-march
- **Composer/arranger:** Arr. Francis Mueller, Sr.
- **Publisher/Year:** Chicago, The S. Brainard's Sons Co.; "Copyrighted MDCCCXCI by The S. Brainard's Sons Co." printed on the collection cover
- **PD status:** Unambiguous.
- **Instrumentation:** Piano/organ teaching piece ("Pupils very first little Pieces for the Piano or Organ"), standard 2-staff notation confirmed on p.3 (the scan's own p.2 is an unrelated publisher advertisement page, not the music).
- **Pages:** 3 (cover is "Sunbeams for Little Folks," a 9-piece teaching set; this scan isolates piece #7, "Prussian Dress Parade March")
- **Scan quality:** Clean, legible.
- **Obscurity:** 0 all-time views. Web search found only LOC/PICRYL catalog listings, no recordings.
- **Why interesting / caution:** Arranger credited as "Francis Mueller, Sr." -- the same surname as Francis Mueller, composer of Circus Galop (already transcribed, Forgotten Staves' 2nd piece). Not confirmed whether this is the same person (possibly father/son, given the "Sr." suffix here and none on the Circus Galop credit), but worth a footnote for anyone researching attribution.

---

## 62. Gen. Sherman's Funeral March (Basler, 1891) -- note: two other same-titled 1891 pieces also exist, see #63

- **Archive.org ID:** `loc-civil-war-sheet-mu-2023782022-general-sherman-s-funeral-march`
- **URL:** https://archive.org/details/loc-civil-war-sheet-mu-2023782022-general-sherman-s-funeral-march
- **Composer:** Horace R. Basler
- **Publisher/Year:** Pittsburgh, PA, self-published by H. R. Basler; "Copyright, 1891, by H. R. Basler" printed on the music page, plus a contemporaneous "COPYRIGHT APR[...] 1891" office stamp on the cover
- **PD status:** Unambiguous, two independent on-scan confirmations.
- **Instrumentation:** Piano solo ("Tempo di Marcia Funebra," pedal markings throughout), confirmed.
- **Pages:** 4
- **Scan quality:** Clean; cover is a lithograph portrait of Gen. William T. Sherman.
- **Obscurity:** 0 all-time views. Web search found only a 1905 newspaper account of an unspecified "Gen. Sherman's Funeral March" being played at an unrelated funeral procession -- no modern recording of this specific Basler edition found anywhere.
- **Why interesting / caution:** At least THREE different, unrelated 1891 pieces share near-identical titles: this Basler edition, a Bennett edition (White-Smith Music Publishing Co, logged separately as #63), and Susan McFarland Parkhurst/"Mrs. Parkhurst Duer"'s "General Sherman's Funeral March" (Brooklyn: Alphonzo Smith, 1891 -- hosted on IMSLP with a PD tag, no recording found there either). Do not conflate any of the three in future citation.

---

## 63. Gen. Sherman's Funeral March (Bennett, 1891) -- caution: weaker on-scan date legibility, see #62 for the same-title trap

- **Archive.org ID:** `loc-civil-war-sheet-mu-2023782023-gen-sherman-s-funeral-march`
- **URL:** https://archive.org/details/loc-civil-war-sheet-mu-2023782023-gen-sherman-s-funeral-march
- **Composer:** H. J. Bennett
- **Publisher/Year:** Boston, White-Smith Music Publishing Co.; cover carries a copyright-office stamp whose year is partially worn/torn ("COPYRIGHT APR[...] 1891" -- the exact day is illegible on this specific copy, but "1891" itself is legible). LOC's own independent catalog record (item 2023782023) confirms "Date: 1891," White-Smith Music Publishing Co. as publisher.
- **PD status:** Unambiguous (1891 is confirmed by two sources -- the partial on-scan stamp plus LOC's independent catalog record -- though the on-scan evidence alone is weaker/less legible than most entries in this document; flagged explicitly per the same precedent as Sparkle Schottische, #37, and Zeta Psi Galop, #36).
- **Instrumentation:** Piano solo ("For Pianofurte"), standard 2-staff notation confirmed on p.3.
- **Pages:** 4
- **Scan quality:** Clean; cover is an eagle/flag/Sherman-portrait illustration, distinct from the Basler edition's plain photographic-portrait cover.
- **Obscurity:** 0 all-time views. Web search found no recordings of this Bennett edition specifically (search results instead surfaced the unrelated Basler and Parkhurst/Duer pieces -- see #62's caution note).
- **Why interesting:** A genuinely different musical setting of the same real-world historical event (Sherman's February 1891 death and funeral) from a different publisher than #62 -- an interesting companion-piece pairing if the project ever wants to present both side by side.

---

## 64. Mazurka, Op. 58 (1891, "Poland," No. 4 from "Dances of the Nations") — ⭐ TRANSCRIBED 2027-01-01 (see interpretations/mazurka-op-58/)

- **Archive.org ID:** `loc-historic-sheet-mus-2023790629-mazurka-op-58`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023790629-mazurka-op-58
- **Composer:** Franz Wald
- **Publisher/Year:** Cincinnati, The John Church Co.; "Copyright, 1891, by The John Church Co." printed directly on the music's own title page (p.3)
- **PD status:** Unambiguous.
- **Instrumentation:** Piano solo, confirmed throughout (standard 2-staff notation, "Tempo di Mazurka").
- **Pages:** 13 (cover is "Dances of the Nations," a 10-piece collection of national-dance "characteristic pieces for the Piano" by Franz Wald -- Waltz/Czárdás/Polka/Mazurka/Gavotte/Moresca/Passamezzo-Saltarello/Jig/Contra Dance/Reel; this scan isolates the Mazurka, labeled "Dances of the Nations. No.4")
- **Scan quality:** Clean, ornate cover engraving.
- **Obscurity:** 0 all-time views. Web search found no recordings of this specific piece (only unrelated Chopin/Szymanowska/Scharwenka mazurka discography).
- **Why interesting:** Part of a didactic "national dance" anthology (each piece subtitled with its supposed country of origin) -- an unusual conceptual framing distinct from the single-dance anthologies already logged (Fame Quickstep, Soldier's Life March, etc.).

---

## 65. Alma Schottische Militaire (1891) -- note: cover also lists 5 separate editions

- **Archive.org ID:** `loc-historic-sheet-mus-2023790659-alma-schottische-militaire`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023790659-alma-schottische-militaire
- **Composer:** Charles A. Ware
- **Publisher/Year:** Philadelphia, Chas. F. Escher, Jr.; "Copyright 1891 by Chas. F. Escher Jr." printed on the cover
- **PD status:** Unambiguous.
- **Instrumentation:** Piano solo -- the cover advertises 5 separate editions for sale (Piano / Violin & Piano / Small Orchestra / Large Orchestra / Violin, Piano & Cornet), but the scanned music page itself (p.3) is plain 2-staff piano notation only, confirming this specific scan is the piano-solo edition. Same "multi-edition cover, verify which copy this actually is" pattern as The Waterloo Polka, #34.
- **Pages:** 6
- **Scan quality:** Clean, ornate Art Nouveau title lettering, dedicated "To Miss Helen Dorothy Tighe."
- **Obscurity:** 0 all-time views. Web search found no recordings or discussion.
- **Why interesting:** A schottische broadens the genre mix alongside River-side Schottische (#8) and Sparkle Schottische (#37); the multi-edition cover is a useful second teaching example of the solo-vs-combo verification case.

---

## New section (2027-01-01): the 1893-1928 plateau is solved -- fielded query results below

**Key finding: the `<year> sheet music` full-text plateau documented above is a
query-technique limitation, not a real gap in available material.** Switching
to a FIELDED query (`year:<YYYY> AND collection:(loc-american-sheet-mus OR
loc-historic-sheet-mus OR hessel-digital-library)`, run as a single large
`advancedsearch.php` request -- see `ocr/search_archive_by_year_fielded.py`)
returns genuinely year-specific result pools for every year 1893-1928 tested
(337 for 1893, up to 2058 for 1908, down to 125 for 1928 -- real numbers, not
a frozen ~160-192 plateau). The candidates below (#123-135) are the first
batch pulled this way, covering 1893 and 1894; both years' full filtered
pools are saved in `/tmp/sweep2/*.json` during this session for continuation
(not committed -- regenerate with the new script, it's fast) and years
1895-1928 have already been fetched and filtered but not yet manually
vetted -- see the "what's left" note at the end of this section.

---

## 123. Kirmess Polka (1893)

- **Archive.org ID:** `loc-historic-sheet-mus-2023788520-kirmess-polka`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023788520-kirmess-polka
- **Composer:** E. W. Berry
- **Publisher/Year:** Boston/New York/Chicago, White-Smith Music Publishing Co.; "Copyright 1893 by White-Smith Music Publishing Co." printed on the music page (p.3)
- **PD status:** Unambiguous, pre-1930, explicit 1893 copyright notice on the music page itself.
- **Instrumentation:** Piano solo, confirmed p.3 (2-staff, "for Pianoforte" on cover).
- **Scan quality:** Clean, sharp, ornate period cover lettering; legible music pages.
- **Obscurity:** 0 all-time views (archive.org views API).
- **Why interesting:** Dedicated "Respectfully to A.J. MacDonnell, Galveston, Tex." Web search found no recordings of this piece (only unrelated "Commodore Polka" discography hits).

---

## 124. Grant March (1893, No. 1 of "Our American Heroes: Six Easy Pieces for Piano")

- **Archive.org ID:** `loc-historic-sheet-mus-2023789223-grant-march`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023789223-grant-march
- **Composer:** Eduard Holst
- **Publisher/Year:** Published by Chas. W. Held, Brooklyn, N.Y.; "Copyright MDCCCXCIII by Chas. W. Held" (=1893) printed on the music page.
- **PD status:** Unambiguous pre-1930.
- **Instrumentation:** Piano solo, confirmed p.3 (2-staff).
- **Scan quality:** Clean; ornate chromolithograph cover depicting six Civil War generals (Grant, Sherman, Sheridan, Logan, Hancock, Farragut) in medallion portraits -- this is one of six marches/dances in the collection, each presumably its own archive.org item; only the Grant March movement is in this scan.
- **Obscurity:** 0 all-time views.
- **Why interesting:** Period "patriotic hero" pedagogical collection (six easy pieces, one per general) -- a genre not yet represented in the candidate list. Web search found no recordings.

---

## 125. The Shriners' March (1893) -- novelty "camel" program piece

- **Archive.org ID:** `loc-historic-sheet-mus-2023790907-the-shriners-march`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023790907-the-shriners-march
- **Composer:** Credited on the music page to "Hash-eesh prepared by Majes Ah Yarrum" (a joke pseudonym consistent with the piece's Orientalist "Mystic Shrine" novelty theme -- not treated as a real composer name; logged as printed)
- **Publisher/Year:** Cincinnati/New York/Chicago, The John Church Company; "Copyright 1893 by The John Church Co." printed on the music page.
- **PD status:** Unambiguous pre-1930.
- **Instrumentation:** Piano solo, confirmed p.3 (2-staff, "(With a few remarks)" spoken-cue captions printed above the staff, e.g. "The Camels are coming," "'Tis an echo of some familiar strain" -- these are performance-direction captions, not a vocal part; no separate vocal staff exists).
- **Scan quality:** Clean; elaborate color cover, "Dedicated to the Nobles of the Mystic Shrine," depicting a Shriner rider on a camel inside a crescent moon.
- **Obscurity:** 0 all-time views.
- **Why interesting:** A genuine novelty/program-music oddity (Shriner fraternal-order march with camel sound-effect captions) distinct from the usual march repertoire already logged. Web search found no recordings.

---

## 126. Butterfly's Wooing Gavotte (1893) -- TRANSCRIBED 2027-01-01

- **Archive.org ID:** `loc-historic-sheet-mus-2023790606-butterfly-s-wooing-gavotte`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023790606-butterfly-s-wooing-gavotte
- **Composer:** H. C. Verner (same composer logged previously for Prussian Dress Parade March, #61)
- **Publisher/Year:** New York/Chicago, The S. Brainard's Sons Co.; "Copyright 1893 by H.C. Verner" printed on the music page.
- **PD status:** Unambiguous pre-1930.
- **Instrumentation:** Piano solo, confirmed p.3 (2-staff, explicitly titled "...Gavotte. Piano." on the cover).
- **Scan quality:** Clean; ornate title lettering with a butterfly/floral motif, "Respectfully dedicated to Amy Leslie, Chicago."
- **Obscurity:** 0 all-time views.
- **Why interesting:** Same composer as an existing candidate (#61) gives a second data point on H.C. Verner's output. Web search found no recordings.

---

## 127. Last Summer Waltz (1893)

- **Archive.org ID:** `loc-historic-sheet-mus-2023790109-last-summer-waltz`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023790109-last-summer-waltz
- **Composer:** Lizbeth Beede Robinson
- **Publisher/Year:** Boston, Miles & Thompson; "Copyright 1893 by Miles & Thompson" printed on the music page.
- **PD status:** Unambiguous pre-1930.
- **Instrumentation:** Piano solo, confirmed p.3 (2-staff, "Cantabile").
- **Scan quality:** Hand-drawn whimsical cover (owls on a branch, four-leaf clovers), legible music pages.
- **Obscurity:** 0 all-time views.
- **Why interesting:** A woman composer, dedicated "To 'Wee' Four"; adds to the small but growing number of women-composed candidates already logged (e.g. #50-53). Web search found no recordings.

---

## 128. The Dragoons March (Two Step) (1893, No. 1 of "Two Marches for the Pianoforte") -- TRANSCRIBED (see interpretations/dragoons-march/)

- **Archive.org ID:** `loc-historic-sheet-mus-2023789189-the-dragoons-march`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023789189-the-dragoons-march
- **Composer:** Charles S. Hill (arranged by Geo. Lowell Tracy -- same arranger credited as composer of The Boston Traveler Polka March, #119, under his own name)
- **Publisher/Year:** Wm. A. Pond & Co., New York; "Copyright 1893 by Wm. A. Pond & Co." printed on the music page.
- **PD status:** Unambiguous pre-1930.
- **Instrumentation:** Piano solo, confirmed p.3 (2-staff, explicit "PIANO." staff-bracket label). Cover lists this item as "Two Marches for the Pianoforte" (The Dragoons March + The Yale March) -- this scan only contains The Dragoons March movement.
- **Scan quality:** Clean; ornate floral cover, "To Miss Marguerite Hidden."
- **Obscurity:** 0 all-time views.
- **Why interesting:** Same arranger (Geo. Lowell Tracy) as an already-promoted candidate gives a second data point. Web search found no recordings (only unrelated folk-tune/traditional "Dragoon" titles).

---

## 129. The White City Wedding March (1894)

- **Archive.org ID:** `loc-historic-sheet-mus-2023789013-the-white-city-wedding-march`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023789013-the-white-city-wedding-march
- **Composer:** Newton Fitz
- **Publisher/Year:** Washington, D.C., John F. Ellis & Co. (published for the author); "Copyright MDCCCXCIV by Newton Fitz" (=1894) printed on the music page.
- **PD status:** Unambiguous pre-1930.
- **Instrumentation:** Piano solo, confirmed p.3 (2-staff).
- **Scan quality:** Clean; plain typographic cover ("The White City Wedding March," a reference to the 1893 Chicago World's Fair's "White City"), dedicated "To Mr. and Mrs. H.S. Bailey."
- **Obscurity:** 0 all-time views.
- **Why interesting:** World's Columbian Exposition ("White City") commemorative theme, a genre already represented by other 1893-adjacent pieces in this project. Web search found no recordings.

---

## 130. Sweet Dreamland Gavotte (1894)

- **Archive.org ID:** `loc-historic-sheet-mus-2023790090-sweet-dreamland-gavotte`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023790090-sweet-dreamland-gavotte
- **Composer:** Chas. J. Richter
- **Publisher/Year:** St. Louis, Mo., Bollman-Drumheller Music Co.; "Copyright MDCCCXCIV by Bollman-Drumheller Music Co." (=1894) printed on the music page.
- **PD status:** Unambiguous pre-1930. NOTE: this is a DIFFERENT, unrelated same-titled piece from an 1884 "Sweet dreamland" also on archive.org (`loc-american-sheet-mus-2023853170-sweet-dreamland`) -- do not conflate the two.
- **Instrumentation:** Piano solo, confirmed p.3 (2-staff). CAUTION: the item's own page 2 (an inside-cover advertisement) is actually for a DIFFERENT Bollman-Drumheller piece ("Dance of the Water Nymphs" by Charles Drumheller) bound into the same pamphlet -- the real Sweet Dreamland Gavotte music starts on page 3, not page 2. Verify page numbers directly before OMR.
- **Scan quality:** Clean, ornate Art Nouveau cover with a riverside vignette, dedicated "To Miss Josie Yeager, St. Louis."
- **Obscurity:** 0 all-time views.
- **Why interesting:** Distinguishing this 1894 piece from the unrelated 1884 same-titled item is itself a useful documented caution case. Web search found no recordings (only an unrelated 1884 item and an unrelated "Sweet Dreamland Faces" Victor recording).

---

## 131. Eulalie Schottische (1894)

- **Archive.org ID:** `loc-historic-sheet-mus-2023790839-eulalie-schottische`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023790839-eulalie-schottische
- **Composer:** Jessie Williams
- **Publisher/Year:** New York, Hitcock Publishing House (also Chicago: National Music Co.); "Copyright 1894 by C.A. Hitchcock" printed on the music page.
- **PD status:** Unambiguous pre-1930.
- **Instrumentation:** Piano solo, confirmed p.3 (2-staff).
- **Scan quality:** Clean; ornamental cover with torch/banner motifs.
- **Obscurity:** 0 all-time views.
- **Why interesting:** Another woman composer candidate. Web search found no recordings (only unrelated modern namesakes -- an actor Jesse Williams and a band of the same name).

---

## 132. Fort Griswold March (Two-Step) (1894)

- **Archive.org ID:** `loc-historic-sheet-mus-2023790831-the-fort-griswold-march`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023790831-the-fort-griswold-march
- **Composer:** Fred C. Wight
- **Publisher/Year:** Salem, Mass., published by Jean M. Missud; "Copyright MDCCCXCIV by Jean Missud, Salem Mass." (=1894) printed on the music page.
- **PD status:** Unambiguous pre-1930.
- **Instrumentation:** Piano solo, confirmed p.3 (2-staff, explicit "PIANO" staff-bracket label).
- **Scan quality:** Clean; cover includes a period photograph of the Fort Griswold House hotel, New London, Conn. ("Respectfully dedicated to Mr. C. Rowe Eldridge, Proprietor of the Fort Griswold House").
- **Obscurity:** 0 all-time views.
- **Why interesting:** Hotel-commission commemorative march with an embedded period photograph, a distinct sub-genre from the patriotic/fraternal-order pieces already logged. Web search found no recordings.

---

## 133. Scintillation March (1894, No. 6 of "Representative American Marches")

- **Archive.org ID:** `loc-historic-sheet-mus-2023790120-scintillation-march`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023790120-scintillation-march
- **Composer:** T. H. Rollinson
- **Publisher/Year:** Oliver Ditson Company, Boston/New York/Phila./London/Chicago; "Copyright MDCCCXCIV by Oliver Ditson Company. Copyright secured in England." (=1894) printed on the music page.
- **PD status:** Unambiguous pre-1930.
- **Instrumentation:** Piano solo, confirmed p.3 (2-staff, "Piano." label). Cover lists this as one of 8 marches in the "Representative American Marches" collection (by key/measure-length); this scan isolates only the Scintillation March movement.
- **Scan quality:** Clean.
- **Obscurity:** 0 all-time views.
- **Why interesting:** CAUTION for future transcription: T.H. Rollinson is a well-documented 19th/20th-century concert-band arranger whose march is still listed (title only, no audio) in at least one modern concert-band music-lending-library catalog (marshallsband.org) alongside dozens of other period marches -- this is a catalog-availability listing of printed sheet music for band directors to rent/purchase, NOT evidence of an actual modern audio recording or performance; no audio/video of this specific piece was found. Flagging explicitly since the catalog hit could be mistaken for a recording at a glance.

---

## 134. Iyanough Waltz (1894)

- **Archive.org ID:** `loc-historic-sheet-mus-2023789080-iyanough-waltz`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023789080-iyanough-waltz
- **Composer:** Herbert Hallett
- **Publisher/Year:** Hyannis, Mass., H.A. Stevens & Co.; "Copyright 1894 by Herbert Hallett" printed on the music page.
- **PD status:** Unambiguous pre-1930.
- **Instrumentation:** Piano solo, confirmed on the music page (printed page number "2" -- this item's music starts one page earlier than most other candidates in this batch; verify actual page numbering directly before OMR) (2-staff).
- **Scan quality:** Legible but visibly aged/foliated paper with scanner-bed shadow banding; no tears or missing content observed.
- **Obscurity:** 0 all-time views.
- **Why interesting:** Cape Cod place-name theme (Iyanough was a Mashpee Wampanoag leader; Hyannis is named for him) -- a distinct regional/historical dedication theme. Web search found no recordings.

---

## 135. L'Estelle Waltz (1894)

- **Archive.org ID:** `loc-historic-sheet-mus-2023790323-l-estelle-waltz`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023790323-l-estelle-waltz
- **Composer:** Hubbard T. Smith
- **Publisher/Year:** Washington, D.C., The Hubsmith Company / John F. Ellis & Co.; "Copyright MDCCCXCIV by John F. Ellis & Co." (=1894) printed on the music page (cover's own small print reads "Copyright 1894 by Hubbard T. Smith" -- same cover-vs-music-page copyright-holder discrepancy class already documented elsewhere in this file; both say 1894 so the year is not in dispute, only the named copyright holder).
- **PD status:** Unambiguous pre-1930.
- **Instrumentation:** Piano solo, confirmed p.3 (2-staff).
- **Scan quality:** Clean, ornate calligraphic cover, dedicated "To Mrs. W. Henderson Moses, Washington, D.C."
- **Obscurity:** 0 all-time views.
- **Why interesting:** Composer credited elsewhere on the same cover with "The Governor's March" and "The Battery Park Waltz" and "The Country Club Polka" -- a composer with an identifiable small body of similar work, useful if a later sweep wants to follow up on his other pieces. Web search found no recordings.

---

## 136. New York Giants' March (1895)

- **Archive.org ID:** `loc-baseball-sheet-mus-2016571682-new-york-giants-march`
- **URL:** https://archive.org/details/loc-baseball-sheet-mus-2016571682-new-york-giants-march
- **Composer:** W. A. Gardner
- **Publisher/Year:** Published by W. A. Gardner, New York; "Copyrighted 1895 by W.A. Gardner" printed on the cover.
- **PD status:** Unambiguous pre-1930.
- **Instrumentation:** Piano solo, confirmed p.3 (2-staff, includes a Trio section).
- **Scan quality:** Clean. From LOC's "Baseball Americana" collection (same sub-collection as #85/#88/#91). Cover is a striking period New York Giants team portrait (individual player photos arranged in an oval).
- **Obscurity:** 0 all-time views.
- **Why interesting:** Baseball-themed march, same on-brand genre as the project's three earlier baseball picks. Web search found only LOC/HOF archival listings, no recordings.

---

## 137. American Navy March (1895)

- **Archive.org ID:** `loc-historic-sheet-mus-2023790807-american-navy-march`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023790807-american-navy-march
- **Composer:** W. A. White
- **Publisher/Year:** T. B. Harms & Co., New York; "Copyright 1895 by Gotham Music Co." printed on the music page.
- **PD status:** Unambiguous pre-1930.
- **Instrumentation:** Piano solo, confirmed p.3 (2-staff).
- **Scan quality:** Clean. Cover photo of the U.S. cruiser Columbia.
- **Obscurity:** 0 all-time views.
- **Why interesting:** Naval/patriotic theme. Web search found no recordings.

---

## 138. Heart of Maryland March (Two Step) (1895)

- **Archive.org ID:** `loc-historic-sheet-mus-2023788691-heart-of-maryland-march`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023788691-heart-of-maryland-march
- **Composer:** Isidore Burns
- **Publisher/Year:** Petrie Music Company, New York/Chicago; "Copyright 1895 by H.W. Petrie" printed on the cover.
- **PD status:** Unambiguous pre-1930.
- **Instrumentation:** Piano solo, confirmed p.3 (2-staff, Fine/D.C. form).
- **Scan quality:** Clean, striking bell-tower/belfry cover illustration.
- **Obscurity:** 0 all-time views.
- **Why interesting:** CAUTION note for future transcription: a same-titled vocal song "There's a girl in the heart of Maryland" has real historical recordings (1913 jukebox disc) -- confirmed unrelated to this instrumental march (different title, different genre), but worth keeping the two straight if this piece is revisited.

---

## 139. El Encanto Mazurka (The Charm) (1895)

- **Archive.org ID:** `loc-historic-sheet-mus-2023788225-el-encanto-mazurka`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023788225-el-encanto-mazurka
- **Composer:** George Barker
- **Publisher/Year:** Published by George Barker, Boston; "Copyright 1895 by George Barker" printed on the music page.
- **PD status:** Unambiguous pre-1930.
- **Instrumentation:** Piano solo, confirmed p.2 (2-staff).
- **Scan quality:** Clean. CAUTION: the item's cover page is a generic series title page ("Amateur Series: Easy and Progressive Compositions for Pianoforte... by George Barker") listing ~18 different short pieces -- this specific archive.org scan isolates only the 2-page "El Encanto Mazurka" movement itself (confirmed by title+composer+copyright printed directly on p.2), not the whole collection. IMSLP separately lists "El Encanto" as its own catalogued work.
- **Obscurity:** 0 all-time views.
- **Why interesting:** Web search found only LOC/IMSLP catalog listings, no recordings.

---

## 140. Tuxedo Polka (1895)

- **Archive.org ID:** `loc-historic-sheet-mus-2023789088-tuxedo-polka`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023789088-tuxedo-polka
- **Composer:** Annie E. Hampton
- **Publisher/Year:** E. Jonassohn, New York; "Copyright 1895 by E. Jonassohn" printed on the cover.
- **PD status:** Unambiguous pre-1930.
- **Instrumentation:** Piano solo, confirmed p.3 (2-staff, ends "Fine"). Note: cover also advertises a "Full Orchestra 60¢" edition, but this scan's own music pages are plain 2-staff piano notation.
- **Scan quality:** Worn/creased cover (torn corners) but legible; music pages clean.
- **Obscurity:** 0 all-time views.
- **Why interesting:** Woman composer, dedicated to "my friends, and members of the Tuxedo Circle, Brooklyn, E.D." Web search found no recordings.

---

## 141. The Coming Woman (New Military Schottische and Caprice) (1895)

- **Archive.org ID:** `hdl-levy-007-021`
- **URL:** https://archive.org/details/hdl-levy-007-021
- **Composer:** Monroe H. Rosenfeld
- **Publisher/Year:** "Copyright 1895. All rights reserved" printed on the cover (small print beside the cover photo).
- **PD status:** Unambiguous pre-1930.
- **Instrumentation:** Piano solo, confirmed p.3 (2-staff, Trio section, Fine).
- **Scan quality:** Clean. Levy Sheet Music Collection item (not an `loc-*` id). Cover is a political-novelty illustration of President Grover Cleveland holding an infant, captioned with a short verse.
- **Obscurity:** 0 all-time views.
- **Why interesting:** CAUTION for future transcription: Sheet Music Plus sells a modern reprint/digital edition of this same piece -- confirmed this is a printed-score sales listing (engraving reprint), not an audio/video recording of a performance, so it does not fail the project's "nobody has heard this" criterion, but flagged here so it isn't mistaken for a recording at a glance.

---

## 142. Bloomer Brigade March (or Two Step) (1895)

- **Archive.org ID:** `loc-historic-sheet-mus-2023790299-bloomer-brigade-march`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023790299-bloomer-brigade-march
- **Composer:** F. A. Sedgwick
- **Publisher/Year:** Published by F. A. Sedgwick, Hartford, Conn.; "Copyright 1895 by F.A. Sedgwick, 27 Pratt St. Hartford, Conn." printed on the music page.
- **PD status:** Unambiguous pre-1930.
- **Instrumentation:** Piano solo ("for Pianoforte" on cover), confirmed p.4 (2-staff).
- **Scan quality:** Clean. Cover illustration of a "Bloomer Girl" cyclist in period dress.
- **Obscurity:** 0 all-time views.
- **Why interesting:** 1890s bicycling/"New Woman" fashion theme. Web search found no recordings.

---

## 143. The 999th Artillery March (1895)

- **Archive.org ID:** `loc-historic-sheet-mus-2023788224-the-999th-artillery-march`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023788224-the-999th-artillery-march
- **Composer:** George Barker
- **Publisher/Year:** Published by George Barker, Boston; "Copyright 1895 by George Barker" printed on the music page.
- **PD status:** Unambiguous pre-1930.
- **Instrumentation:** Piano solo, explicitly labeled "PIANO." on the music page (2-staff).
- **Scan quality:** Clean. Dedicated "To the Battery at Charlestown, Mass."; cover notes it was "Played for the March of the Amazons in 'The Beggar Student' at the Castle Square Theatre, Boston."
- **Obscurity:** 0 all-time views.
- **Why interesting:** CAUTION: this title is also catalogued on IMSLP and on musopen.org's George-Barker-of-Boston composer page; musopen's site was Cloudflare-blocked from direct inspection this session, so it could not be confirmed whether that specific page hosts only a sheet-music PDF (the norm for obscure public-domain titles on musopen) or an actual performed/MP3 recording. No recording turned up in general web search or on any other site. Flagging for a quick musopen-specific recheck (via a different network path or a human) before/at transcription time, rather than either promoting or rejecting on incomplete evidence.

---

## 144. America's Beautiful Women Waltz (1895)

- **Archive.org ID:** `loc-historic-sheet-mus-2023789297-america-s-beautiful-women-waltz`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023789297-america-s-beautiful-women-waltz
- **Composer:** Alfred Karger
- **Publisher/Year:** National Music Co., Chicago; "Copyright 1895 by National Music Co." printed on the cover.
- **PD status:** Unambiguous pre-1930.
- **Instrumentation:** Piano solo, confirmed p.3 (2-staff, ends "Fine").
- **Scan quality:** Clean, ornate Art Nouveau cover lettering with a period studio portrait.
- **Obscurity:** 0 all-time views.
- **Why interesting:** Dedicated "To the Ladies of America." Web search found no recordings.

---

## 145. Enterprise Cadets March (1895)

- **Archive.org ID:** `loc-historic-sheet-mus-2023789593-enterprise-cadets-march`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023789593-enterprise-cadets-march
- **Composer:** J. C. Macy
- **Publisher/Year:** Oliver Ditson Company; "Copyright MDCCCXCV by Oliver Ditson Company" (=1895) printed in small italic text on the cover.
- **PD status:** Unambiguous pre-1930.
- **Instrumentation:** Piano solo, confirmed p.4 (2-staff).
- **Scan quality:** Clean, engraved-instrument-motif cover (sword, bugle, drum).
- **Obscurity:** 0 all-time views.
- **Why interesting:** Web search found no recordings.

---

## 146. Arethusa (Two-Step) March (1895)

- **Archive.org ID:** `loc-historic-sheet-mus-2023789603-arethusa-march`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023789603-arethusa-march
- **Composer:** Frank N. Mandeville
- **Publisher/Year:** Mandeville Music Publishing Co., Rochester, N.Y.; "Copyright 1895 by Mandeville Music Pub. Co." printed on the music page.
- **PD status:** Unambiguous pre-1930.
- **Instrumentation:** Piano solo, confirmed p.3 (2-staff). Cover separately prices Piano Solo/Orchestra/Military Band editions; this scan's music pages are plain 2-staff piano.
- **Scan quality:** Clean. "As Played by the Famous Chicago Marine Band." Dedicated "to the Arethusa Society."
- **Obscurity:** 0 all-time views.
- **Why interesting:** Web search found no recordings (unrelated Irish/English folk tunes called "Arethusa"/"Princess Royal" surfaced but are a different, centuries-older tune family, not this piece).

---

## 147. Boston Press Club March (1895)

- **Archive.org ID:** `loc-historic-sheet-mus-2023789014-boston-press-club-march`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023789014-boston-press-club-march
- **Composer:** Dave Fitzgibbon
- **Publisher/Year:** White-Smith Music Pub. Co.; "Copyright 1895 by White-Smith Music Pub. Co." printed on the music page.
- **PD status:** Unambiguous pre-1930.
- **Instrumentation:** Piano solo, explicitly labeled "PIANO." (2-staff).
- **Scan quality:** Clean, collage cover made of period Boston newspaper mastheads (Globe, Herald, Journal, Post, etc.).
- **Obscurity:** 0 all-time views.
- **Why interesting:** On-brand "print media" novelty cover theme, distinct from the project's usual dance/military themes. Web search found no recordings.

---

## 148. The Meadow Brook Hunt Two Step, Op. 12 (1895)

- **Archive.org ID:** `loc-historic-sheet-mus-2023789498-the-meadow-brook-hunt-two-step-op-12`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023789498-the-meadow-brook-hunt-two-step-op-12
- **Composer:** Helen Frances Lowe
- **Publisher/Year:** Oliver Ditson Company; "Copyright MDCCCXCV by Oliver Ditson Company" (=1895) printed in small italic text on the cover.
- **PD status:** Unambiguous pre-1930.
- **Instrumentation:** Piano solo, confirmed p.3 (2-staff).
- **Scan quality:** Clean calligraphic cover.
- **Obscurity:** 0 all-time views.
- **Why interesting:** Woman composer. Web search found no recordings.

---

## 149. The Roof Garden Two-Step (1895)

- **Archive.org ID:** `loc-historic-sheet-mus-2023790021-the-roof-garden-two-step`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023790021-the-roof-garden-two-step
- **Composer:** Charles Quinn
- **Publisher/Year:** Lyon & Healy, Chicago; "Copyright, MDCCCXCV, by Lyon & Healy" (=1895) printed on the music page.
- **PD status:** Unambiguous pre-1930.
- **Instrumentation:** Piano solo, confirmed p.3 (2-staff).
- **Scan quality:** Clean. Dedicated "To Geo. A. Fair."
- **Obscurity:** 0 all-time views.
- **Why interesting:** CAUTION: an unrelated 20th-century piece called "The Roof Garden" by Deems Taylor (a movement of his "City of Joy" Op. 9) has a real YouTube recording -- confirmed unrelated (different composer, different work, decades later); not a conflict for this 1895 Charles Quinn two-step.

---

## 150. Boston Templar March (1895)

- **Archive.org ID:** `loc-historic-sheet-mus-2023788999-boston-templar-march`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023788999-boston-templar-march
- **Composer:** Richard Ferber
- **Publisher/Year:** White-Smith Music Pub. Co.; "Copyright 1895, by White-Smith Music Pub. Co." printed on the music page.
- **PD status:** Unambiguous pre-1930.
- **Instrumentation:** Piano solo, explicitly labeled "PIANO." (2-staff).
- **Scan quality:** Clean, elaborate color-printed Knights Templar/Boston Commandery cover.
- **Obscurity:** 0 all-time views.
- **Why interesting:** Masonic/Knights Templar fraternal-order theme (same genre class as #125 The Shriners' March). Web search found no recordings.

---

## 151. The College March (Two Step) (1895)

- **Archive.org ID:** `loc-historic-sheet-mus-2023788921-college-march`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023788921-college-march
- **Composer:** E. Park Dudley
- **Publisher/Year:** Published by Thompson Park, New York; "Copyright 1895 by Thompson Park" printed on the music page.
- **PD status:** Unambiguous pre-1930.
- **Instrumentation:** Piano solo ("For Piano" on cover), confirmed p.3 (2-staff).
- **Scan quality:** Clean. Dedicated to Alexander Lambert, Director of the New York College of Music.
- **Obscurity:** 0 all-time views.
- **Why interesting:** Web search found no recordings (an unrelated, differently-titled "College life march" exists in LOC's jukebox collection -- confirmed distinct).

---

## 152. Geneviève Gavotte (1895)

- **Archive.org ID:** `loc-historic-sheet-mus-2023788914-genevie-ve-gavotte`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023788914-genevie-ve-gavotte
- **Composer:** Wm. Dressler
- **Publisher/Year:** Oliver Ditson Company; "Copyright MDCCCXCV by Oliver Ditson Company" (=1895) printed on the music page.
- **PD status:** Unambiguous pre-1930.
- **Instrumentation:** Piano solo, confirmed p.2 (2-staff).
- **Scan quality:** Clean. Affectionately dedicated "to my daughter-in-law, Mrs. Louis R. Dressler."
- **Obscurity:** 0 all-time views.
- **Why interesting:** Web search found no recordings.

---

## 153. The Ashland Club Two-Step (1895)

- **Archive.org ID:** `loc-historic-sheet-mus-2023788262-the-ashland-club-two-step`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023788262-the-ashland-club-two-step
- **Composer:** Wm. S. Baxter
- **Publisher/Year:** Raphael Fassett, Madison, Wis.; "Copyright 1895 by Raphael Fassett" printed on the cover.
- **PD status:** Unambiguous pre-1930.
- **Instrumentation:** Piano solo, confirmed p.3 (2-staff, Trio section).
- **Scan quality:** Clean. Cover photo of the Ashland Club building, Chicago.
- **Obscurity:** 0 all-time views.
- **Why interesting:** Web search found no recordings.

---

## 154. The Ohio Napoleon March (Two Step) (1895)

- **Archive.org ID:** `loc-historic-sheet-mus-2023789860-the-ohio-napoleon-march`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023789860-the-ohio-napoleon-march
- **Composer:** Fred. L. Neddermeyer
- **Publisher/Year:** "Copyright 1895 by Fred. L. Neddermeyer" printed on the music page.
- **PD status:** Unambiguous pre-1930.
- **Instrumentation:** Piano solo, confirmed p.3 (2-staff).
- **Scan quality:** Clean.
- **Obscurity:** 0 all-time views.
- **Why interesting:** Web search found no recordings.

---

## 155. The Evening Leader March (and Two-Step) (1895)

- **Archive.org ID:** `loc-historic-sheet-mus-2023788186-the-evening-leader-march`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023788186-the-evening-leader-march
- **Composer:** Geo. L. Atwater, Jr.
- **Publisher/Year:** C. M. Loomis' Sons, New Haven, Conn.; "Copyright MDCCCXCV" (=1895) printed on the cover.
- **PD status:** Unambiguous pre-1930.
- **Instrumentation:** Piano solo, confirmed p.4 (2-staff, Trio).
- **Scan quality:** Clean, collage cover of "The Evening Leader" newspaper front page.
- **Obscurity:** 0 all-time views.
- **Why interesting:** Dedicated to The Evening Leader, New Haven. Web search turned up only an unrelated modern "Atwater-Donnelly" folk duo (confirmed no connection -- different person, different era); no actual recording of this piece found.

---

## 156. The Ideal Railway Galop (1895)

- **Archive.org ID:** `hdl-levy-057-155`
- **URL:** https://archive.org/details/hdl-levy-057-155
- **Composer:** Joseph Knecht
- **Publisher/Year:** Oliver Ditson Company; "Copyright MDCCCXCV by Oliver Ditson Company" (=1895) printed on the cover.
- **PD status:** Unambiguous pre-1930.
- **Instrumentation:** Piano, 2-staff throughout. CAUTION: the music page carries orchestral-color performance cues written directly into the piano notation ("Trombone," "Cimbales") -- same "band-reduction-for-piano" style as the project's existing Circus Galop; confirmed still 2-staff piano notation, not a full orchestral score, but flagging since the cues could look like a multi-instrument arrangement at a glance.
- **Scan quality:** Clean. "As performed at the Boston Music Hall Promenade Concerts."
- **Obscurity:** Levy Sheet Music Collection item (not `loc-*`); views not separately tracked the same way, but no evidence of any modern recording.
- **Why interesting:** On-brand for the project's existing "band-music-reduced-for-piano" circus/promenade-concert idiom (same genre class as Circus Galop). Web search found only the Levy Collection's own catalog page and a Sheet Music Plus reprint listing (confirmed a score-sales listing, not an audio recording).

---

## 157. University of Pennsylvania March and Two-Step (1895)

- **Archive.org ID:** `hdl-levy-045-059`
- **URL:** https://archive.org/details/hdl-levy-045-059
- **Composer:** Julius Adler
- **Publisher/Year:** Adler & Geller, Philadelphia; "Copyright 1895 by Adler & Geller" printed on the cover.
- **PD status:** Unambiguous pre-1930.
- **Instrumentation:** Piano solo, confirmed p.4 (2-staff, Trio).
- **Scan quality:** Clean, photo cover of the College Hall building, dedicated to Provost Charles C. Harrison.
- **Obscurity:** Levy Sheet Music Collection item; no recording found.
- **Why interesting:** Web search found only a modern, differently-composed "University of Pennsylvania Band March" listed in a band-music PDF library -- confirmed a distinct, later work, not this 1895 Adler piece.

---

## 158. The Boston Subway March (Two Step) (1895)

- **Archive.org ID:** `hdl-levy-061-009`
- **URL:** https://archive.org/details/hdl-levy-061-009
- **Composer:** J. H. Woods (Op. 90)
- **Publisher/Year:** The Loveland Music Publishing Co., Boston; "Copyright MDCCCXCV by C.F. Loveland" (=1895) printed on the music page.
- **PD status:** Unambiguous pre-1930.
- **Instrumentation:** Piano solo, confirmed p.3 (2-staff).
- **Scan quality:** Clean, period illustration of the Boston subway/trolley line with trees.
- **Obscurity:** Levy Sheet Music Collection item; no recording found.
- **Why interesting:** CAUTION: a MuseScore user has transcribed/uploaded this exact piece with MuseScore's standard synthesized playback -- confirmed this is a synthesized MIDI-style render from a fan transcription, not a human performance/recording, so it does not fail the project's "nobody has heard this performed" criterion as currently applied, but flagged since a naive search hit could be mistaken for a real recording.

---

## 159. Georgetown University March (Two-Step) (1895)

- **Archive.org ID:** `hdl-levy-044-054`
- **URL:** https://archive.org/details/hdl-levy-044-054
- **Composer:** L. A. Callan
- **Publisher/Year:** John F. Ellis & Co., Washington, D.C.; "Copyright 1895 by John F. Ellis & Co." printed in small text on the cover.
- **PD status:** Unambiguous pre-1930.
- **Instrumentation:** Piano solo, confirmed p.4 (2-staff).
- **Scan quality:** Clean calligraphic cover. Dedicated "to the Faculty and Students of Georgetown University."
- **Obscurity:** Levy Sheet Music Collection item; no recording found (a Sheet Music Plus reprint listing is a score sale, not a recording).

---

## 160. Queen and Crescent Route March (1895)

- **Archive.org ID:** `hdl-levy-058-149`
- **URL:** https://archive.org/details/hdl-levy-058-149
- **Composer:** Herman Bellstedt, Jr.
- **Publisher/Year:** "Copyright, 1895, by Chas. W. Zell" printed on the music page.
- **PD status:** Unambiguous pre-1930.
- **Instrumentation:** Piano solo, confirmed p.3 (2-staff).
- **Scan quality:** Clean, railroad-car cover illustration.
- **Obscurity:** Levy Sheet Music Collection item; no recording found.
- **Why interesting:** Railroad-commission piece (the Queen & Crescent Route, a real 1890s rail line). Web search found only the Levy Collection's own catalog entries.

---

## 161. Weary Walker's March (1895)

- **Archive.org ID:** `hdl-levy-059-136`
- **URL:** https://archive.org/details/hdl-levy-059-136
- **Composer:** Chas. L. Johnson
- **Publisher/Year:** Published by J. R. Bell, Kansas City, Mo.; "Copyright 1895 by J.R. Bell" printed on the music page.
- **PD status:** Unambiguous pre-1930.
- **Instrumentation:** Piano solo, confirmed p.3 (2-staff).
- **Scan quality:** Clean. Dedicated to Chas. H. Smith, Kansas City, Kas. CAUTION: this item's cover page is shared with a second, differently-titled piece ("Wayside Willie's March") by the same composer/publisher -- this scan's actual music pages are "Weary Walker's March" only (confirmed by title+composer printed directly on p.3); "Wayside Willie's March" is a separate, unexamined piece on the same cover sheet.
- **Obscurity:** Levy Sheet Music Collection item; no recording found.

---

## 162. The United States Wheel March (1895)

- **Archive.org ID:** `hdl-levy-061-059`
- **URL:** https://archive.org/details/hdl-levy-061-059
- **Composer:** Charles Smith Tarbox, Op. 333
- **Publisher/Year:** The Chicago Stamping Co.; "Copyright, 1895, by The Chicago Stamping Co." printed (faintly) on the music page.
- **PD status:** Unambiguous pre-1930.
- **Instrumentation:** Piano solo, confirmed p.3 (2-staff, D.C. al Fine).
- **Scan quality:** Legible but faded/low-contrast scan throughout.
- **Obscurity:** Levy Sheet Music Collection item; no recording found (only a Sheet Music Plus reprint listing, a score sale not a recording).
- **Why interesting:** 1890s bicycle-craze theme, same genre class as #142 Bloomer Brigade March and #156-area Keating-branded bicycle marches seen in this sweep.

---

## 163. Red and Blue March (Two Step) (1895)

- **Archive.org ID:** `hdl-levy-045-005`
- **URL:** https://archive.org/details/hdl-levy-045-005
- **Composer:** R. H. Smith (Roland H. Smith)
- **Publisher/Year:** R. H. Smith & Co., Philadelphia; "Copyright 1895 by Roland H. Smith" printed (faintly) on the cover.
- **PD status:** Unambiguous pre-1930.
- **Instrumentation:** Piano solo, confirmed p.4 (2-staff, Trio).
- **Scan quality:** Clean, bold red/white/blue striped cover design.
- **Obscurity:** Levy Sheet Music Collection item; no recording found.
- **Why interesting:** Respectfully dedicated to the Mask and Wig Club (University of Pennsylvania's student theatrical troupe).

---

## 164. The Giant's Mascot March (1895)

- **Archive.org ID:** `hdl-levy-027-042`
- **URL:** https://archive.org/details/hdl-levy-027-042
- **Composer:** Mark F. Richardson
- **Publisher/Year:** Duryee Brothers & Co., New York; "Copyright, MDCCCXCV, by Duryee Brothers & Co." (=1895) printed in small text on the cover.
- **PD status:** Unambiguous pre-1930.
- **Instrumentation:** Piano, 2-staff throughout, no lyrics (confirmed p.4).
- **Scan quality:** Clean, period team photo of the New York Giants baseball club.
- **Obscurity:** Levy Sheet Music Collection item; no recording found (only a Sheet Music Plus reprint listing, a score sale not a recording).
- **Why interesting:** A second 1895 baseball-themed march (alongside #136 New York Giants' March), dedicated "To the New York Base-Ball Team." Extends the project's growing baseball-genre cluster (#85, #88, #91, #136, #164).

---

**1895 sweep summary (prior pass):** 1895 is now thoroughly swept: of its 44 `search_archive_by_year_fielded.py`-filtered hits, all but a handful have been opened and vision-checked (29 promoted above as #136-164; 1 excluded pre-vision as a vocal-song collection [`hdl-levy-097-274`]; rejections logged in `search-log.csv` for a wrong-instrumentation guitar-arrangement trap [`loc-historic-sheet-mus-2023790132-la-cantinera-polka`], a piece with a real YouTube recording of the original [`loc-historic-sheet-mus-2023789340-the-minstrel-king-march`], and a piece with both a documented 1903 commercial Victor disc AND a modern concert-band sheet-music sale implying active performance [`loc-historic-sheet-mus-2023788224-the-999th-artillery-march` was promoted with caution, not rejected -- see its own entry; the actual rejection was Victor Herbert's `hdl-levy-075-131` "Salute to Atlanta March," rejected for a modern Barnhouse band-arrangement sale plus an existing MIDI render implying it is still actively programmed] and a Chicago-baseball-adjacent George Rosey march with a real 1903 Victor Grand Concert Band recording [`hdl-levy-028-066`, "The Handicap"]). Three 1895 `hdl-levy-*` items remain genuinely UNOPENED: `hdl-levy-061-048` (Keating Galop), `hdl-levy-041-054` (The Opening March Two Step), `hdl-levy-061-087` (Pingree March) -- all three showed piano solo notation when briefly previewed but lacked a legible on-scan copyright date in the pages checked so far; a future pass should re-check their remaining pages for the printed copyright before deciding.

---

## 165. McKinley and Hobart March (1896)

- **Archive.org ID:** `hdl-levy-008-068`
- **URL:** https://archive.org/details/hdl-levy-008-068
- **Composer:** Leopold Kessler
- **PD status:** Unambiguous pre-1930. "Copyright MDCCCXCVI by Oliver Ditson Company" (=1896) printed on cover.
- **Instrumentation:** Piano solo, confirmed p.3 (2-staff).
- **Scan quality:** Clean, bold gold-ink cover with portraits of McKinley and Hobart.
- **Obscurity:** Levy Sheet Music Collection item; zero views; no recording found.
- **Why interesting:** First of a 7-piece presidential-campaign-march cluster from the 1896 McKinley/Bryan election, flagged by the prior continuation and fully vetted this pass (#165-171). Composer Leopold Kessler later became a notable South African mining engineer -- an unusual biographical footnote.


---

## 166. Our President (Caprice for Piano) (1896)

- **Archive.org ID:** `hdl-levy-008-085`
- **URL:** https://archive.org/details/hdl-levy-008-085
- **Composer:** J. Alex. Silberberg
- **PD status:** Unambiguous pre-1930. "Copyright, MDCCCXCVI by Brooks & Denton Co." printed on the music page.
- **Instrumentation:** Piano solo, confirmed p.3 (2-staff).
- **Scan quality:** Clean cyanotype-tinted cover portrait of McKinley.
- **Obscurity:** Levy Sheet Music Collection item; zero views; no recording found.
- **Why interesting:** Dedicated to Hon. William McKinley. Part of the 1896 presidential cluster.


---

## 167. Our President (Two Step) (1896)

- **Archive.org ID:** `hdl-levy-008-087`
- **URL:** https://archive.org/details/hdl-levy-008-087
- **Composer:** Richard L. Weaver
- **PD status:** Unambiguous pre-1930 (archive.org/Levy metadata: 1896).
- **Instrumentation:** Piano solo, confirmed p.3 (2-staff).
- **Scan quality:** Bold red/blue patriotic cover with flags and shields.
- **Obscurity:** Levy Sheet Music Collection item; zero views; no recording found.
- **Why interesting:** A second, distinct "Our President" -- this one a Two Step by a different composer/publisher (M.D. Swisher, Philadelphia) than #166's Caprice. Part of the 1896 presidential cluster.


---

## 168. McKinley Grand March (1896)

- **Archive.org ID:** `hdl-levy-008-071`
- **URL:** https://archive.org/details/hdl-levy-008-071
- **Composer:** M. Rishell
- **PD status:** Unambiguous pre-1930. "Copyright, 1896, by Union Mutual Music Co." printed on cover and music page.
- **Instrumentation:** Piano solo, confirmed p.3 (2-staff).
- **Scan quality:** Clean blue-ink cover portrait of McKinley.
- **Obscurity:** Levy Sheet Music Collection item; zero views; no recording found.
- **Why interesting:** Part of the 1896 presidential cluster; distinct from the already-promoted #117 "McKinley's Republican Victory March" (different composer George Schleiffarth and publisher).


---

## 169. Republican National Convention March (1896)

- **Archive.org ID:** `hdl-levy-008-103`
- **URL:** https://archive.org/details/hdl-levy-008-103
- **Composer:** Al. G. Mark
- **PD status:** Unambiguous pre-1930. "Copyright January 1896 by Mark Bros. Co." printed on music page.
- **Instrumentation:** Piano solo, confirmed p.3 (2-staff, with notated drum-roll and bugle-call imitations in the introduction).
- **Scan quality:** Clean, with a full-page photo-collage of St. Louis city officials on the cover.
- **Obscurity:** Levy Sheet Music Collection item; zero views; no recording found.
- **Why interesting:** Souvenir item for the 1896 St. Louis Republican National Convention that nominated McKinley. Part of the presidential cluster.


---

## 170. Our Candidate March (1896)

- **Archive.org ID:** `hdl-levy-008-082`
- **URL:** https://archive.org/details/hdl-levy-008-082
- **Composer:** Edward E. Rice
- **PD status:** Unambiguous pre-1930. "Copyright MDCCCXCVI by T.B. Harms & Co" printed on the music page.
- **Instrumentation:** Piano solo, confirmed p.3 (2-staff).
- **Scan quality:** Clean, with a facsimile of William McKinley's own signed autograph under his cover portrait.
- **Obscurity:** Levy Sheet Music Collection item; zero views; no recording found.
- **Why interesting:** Part of the presidential cluster; dedicated to "my Friend Mr. Charles A. Hess."


---

## 171. Bryan Free Silver March (1896)

- **Archive.org ID:** `hdl-levy-008-017`
- **URL:** https://archive.org/details/hdl-levy-008-017
- **Composer:** L. M. French
- **PD status:** Unambiguous pre-1930 (cover stamped "S.B. 1896"; archive.org/Levy metadata confirms 1896).
- **Instrumentation:** Piano solo, confirmed p.3 (2-staff).
- **Scan quality:** Clean, published by Sol Bloom, Chicago.
- **Obscurity:** Levy Sheet Music Collection item; zero views; no recording found.
- **Why interesting:** The Democratic/free-silver counterpart to the McKinley pieces above, completing the 7-item 1896 presidential-campaign cluster (#165-171) -- the project's first piece representing the losing side of a campaign, a nice balance point for the historical-curio framing.


---

## 172. Festival March (1896)

- **Archive.org ID:** `loc-historic-sheet-mus-2023788123-festival-march-op-63`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023788123-festival-march-op-63
- **Composer:** Gisela Frankl
- **PD status:** Pre-1930; no legible on-scan copyright year (only an LOC accession stamp is visible), but LOC/archive.org catalog metadata states 1896.
- **Instrumentation:** Piano solo, confirmed (2-staff, with a 6/8 Trio).
- **Scan quality:** Clean, with a studio photo of the dedicatee holding a guitar.
- **Obscurity:** LOC Historic Sheet Music collection; zero views; no recording found.
- **Why interesting:** Dedicated to suffragist/attorney Florence Sutro; composer Gisela Frankl was a Vienna-born pianist/composer who emigrated to New York in 1891 -- a genuinely interesting, under-documented woman composer.


---

## 173. Pleading and Practice (2 Step Grand March) (1896)

- **Archive.org ID:** `hdl-levy-061-088`
- **URL:** https://archive.org/details/hdl-levy-061-088
- **Composer:** Geo. H. Bishop
- **PD status:** Unambiguous pre-1930. "Copyright 1896 by Geo. H. Bishop" printed on the cover.
- **Instrumentation:** Piano solo, confirmed p.3 (2-staff).
- **Scan quality:** Vivid, colorful lithographed cover of a horse-drawn carriage and marching band carrying giant law-book props.
- **Obscurity:** Levy Sheet Music Collection item; zero views; no recording found.
- **Why interesting:** An overtly promotional piece for the Edward Thompson Company's "Pleading and Practice" legal encyclopedia -- a genuinely odd corporate-sheet-music curio distinct from anything else in the collection so far.


---

## 174. Omaha, Turner Wheel Club March (Two-Step) (1896)

- **Archive.org ID:** `hdl-levy-061-076`
- **URL:** https://archive.org/details/hdl-levy-061-076
- **Composer:** Olaf E. Pedersen
- **PD status:** Unambiguous pre-1930; JHU Levy catalog record states "Date Copyrighted: 1896."
- **Instrumentation:** Piano solo, confirmed p.4 (2-staff, 6/8 Trio).
- **Scan quality:** Clean, period photo of the Omaha Turner Wheel Club cycling club in front of their building.
- **Obscurity:** Levy Sheet Music Collection item; zero views; no recording found.
- **Why interesting:** Self-published by the composer in Omaha -- a genuinely local/regional piece, part of the project's growing 1890s cycling-craze cluster.


---

## 175. Marie Antoinette (Two Step) (1896)

- **Archive.org ID:** `loc-historic-sheet-mus-2023788774-marie-antoinette-two-step`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023788774-marie-antoinette-two-step
- **Composer:** W. A. Corey
- **PD status:** Unambiguous pre-1930. "Copyright MDCCCXCVI by The Berge Music Co." printed on the cover.
- **Instrumentation:** Piano solo, confirmed p.3 (2-staff); cover itself lists a separate "Piano Solo" priced edition distinct from band/orchestra/banjo/mandolin arrangements, confirming the solo-piano edition is genuine, not a reduction.
- **Scan quality:** Clean, with a painted cameo portrait of Marie Antoinette.
- **Obscurity:** LOC Historic Sheet Music collection; zero views; no recording found.
- **Why interesting:** Not to be confused with Scott Joplin's unrelated 1906 march "Antoinette" (a different piece, dedicated to a different Marie Antoinette).


---

## 176. The Howard (March Two-Step) (1896)

- **Archive.org ID:** `loc-historic-sheet-mus-2023789239-the-howard-march-two-step`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023789239-the-howard-march-two-step
- **Composer:** Jos. E. Howard
- **PD status:** Unambiguous pre-1930. "Copyright, 1896, by Chas. K. Harris" printed on the music page.
- **Instrumentation:** Piano solo, confirmed p.3 (2-staff, 6/8).
- **Scan quality:** Clean, with a circular cameo photo portrait of Joseph Clauder.
- **Obscurity:** LOC Historic Sheet Music collection; zero views; no recording found despite the composer's later fame.
- **Why interesting:** An early work (one of his first) by Joseph E. Howard, who went on to become a major Tin Pan Alley songwriter ("I Wonder Who's Kissing Her Now") -- this specific obscure early march has no known recording.


---

## 177. National League (Two Step) (1896)

- **Archive.org ID:** `loc-baseball-sheet-mus-2016571612-national-league-two-step`
- **URL:** https://archive.org/details/loc-baseball-sheet-mus-2016571612-national-league-two-step
- **Composer:** Roy B. Simpson
- **PD status:** Unambiguous pre-1930. "Copyright 1896 by Roy B. Simpson" printed on the music page.
- **Instrumentation:** Piano solo, confirmed p.3 (2-staff, 6/8).
- **Scan quality:** Vivid blue-ink illustrated cover of a period baseball game.
- **Obscurity:** LOC Baseball Sheet Music collection; zero views; no recording found.
- **Why interesting:** Extends the project's baseball-genre cluster (#85, #88, #91, #136, #164) with a new title/composer -- dedicated "to the players and admirers of the national game." Distinct from the unrelated 1897 "National League march" by C.W. Bennet (a salon-orchestra arrangement, not opened this pass).


---

## 178. Houston Club March (1896)

- **Archive.org ID:** `hdl-levy-044-068`
- **URL:** https://archive.org/details/hdl-levy-044-068
- **Composer:** W. J. Goeckel
- **PD status:** Unambiguous pre-1930. "Copyright 1896 by W.H. Boner & Co." printed on the cover.
- **Instrumentation:** Piano solo, confirmed p.4 (2-staff, Trio).
- **Scan quality:** Clean collegiate-pennant cover design.
- **Obscurity:** Levy Sheet Music Collection item; zero views; no recording found.
- **Why interesting:** Dedicated to the Houston Club of the University of Pennsylvania. The composer, William J. Goeckel, later wrote Penn's enduring fight song "The Red and Blue," making this an interesting earlier work by him.


---

## 179. Harvard (Two Step) (1896)

- **Archive.org ID:** `hdl-levy-044-063`
- **URL:** https://archive.org/details/hdl-levy-044-063
- **Composer:** Geo. H. Hayes
- **PD status:** Pre-1930; no legible printed copyright date found on any scanned page, but JHU Levy catalog record states "Date Copyrighted: 1896."
- **Instrumentation:** Piano solo, confirmed p.3-4 (2-staff).
- **Scan quality:** Clean red/black cover with a Harvard pennant graphic and the Harvard seal.
- **Obscurity:** Levy Sheet Music Collection item; zero views; no recording found.
- **Why interesting:** Dedicated to John Philip Sousa.
- **Caution:** On-scan copyright date could not be directly confirmed -- relies on the institution's own catalog record.


---

## 180. Chicago Post March (1896)

- **Archive.org ID:** `loc-historic-sheet-mus-2023788653-chicago-post-march`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023788653-chicago-post-march
- **Composer:** Ellis Brooks
- **PD status:** Unambiguous pre-1930. "Copyright MDCCCXCVI by The S. Brainard's Sons Co." printed on the cover.
- **Instrumentation:** Piano solo, confirmed p.4 (2-staff).
- **Scan quality:** Striking cover, a full collage of ~80 small portrait photos of Brooks' Famous 2nd Regiment Band members.
- **Obscurity:** LOC Historic Sheet Music collection; zero views; no recording found.
- **Why interesting:** Band-history sources state this was reportedly one of President McKinley's favorite marches, but no actual audio recording of it (period or modern) was located -- genuinely unheard despite the historical claim.


---

## 181. Fort Thomas March (1896)

- **Archive.org ID:** `loc-historic-sheet-mus-2023788878-fort-thomas-march`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023788878-fort-thomas-march
- **Composer:** Frank Donaldson
- **PD status:** Unambiguous pre-1930. "Ent. Accd. to Act of Congress with the Librarian at Wash. A.D. 1896 by Frank Donaldson" printed on the cover.
- **Instrumentation:** Piano solo, confirmed p.3 (2-staff).
- **Scan quality:** Vivid illustrated cover of a marching military band with a Kentucky river-town backdrop.
- **Obscurity:** LOC Historic Sheet Music collection; zero views; no recording found.


---

## 182. University Cadets March (Two Step) (1896)

- **Archive.org ID:** `hdl-levy-045-053`
- **URL:** https://archive.org/details/hdl-levy-045-053
- **Composer:** Emanuel Poppen
- **PD status:** Pre-1930; no legible printed copyright date found on scanned pages, but JHU Levy catalog record states "Date Copyrighted: 1896."
- **Instrumentation:** Piano solo, confirmed p.4 (2-staff).
- **Scan quality:** Clean typographic cover.
- **Obscurity:** Levy Sheet Music Collection item; zero views; no recording found.
- **Why interesting:** Dedicated to the students of Capital University, Columbus, OH; "as played by the 2nd Reg't Band."


---

## 183. March Auditorium (Two Step) (1896)

- **Archive.org ID:** `hdl-levy-039-056`
- **URL:** https://archive.org/details/hdl-levy-039-056
- **Composer:** Geo. B. Charles
- **PD status:** Pre-1930; no legible printed copyright date found on scanned pages, but JHU Levy catalog record states "Date Copyrighted: 1896."
- **Instrumentation:** Piano solo, confirmed p.3-4 (2-staff).
- **Scan quality:** Clean, with a cover photo of the Baltimore Auditorium Music Hall building.
- **Obscurity:** Levy Sheet Music Collection item; zero views; no recording found.
- **Why interesting:** Dedicated to James L. Kernan, manager of the Auditorium Music Hall, Baltimore.


---

## 184. The Cycle King (Two Step) (1896)

- **Archive.org ID:** `hdl-levy-061-016`
- **URL:** https://archive.org/details/hdl-levy-061-016
- **Composer:** Fred L. Moreland
- **PD status:** Unambiguous pre-1930; JHU Levy catalog record states "Date Copyrighted: 1896" (cover also carries a contemporary handwritten "1896" annotation).
- **Instrumentation:** Piano solo, confirmed p.4 (2-staff, 6/8 Trio).
- **Scan quality:** Vivid, ornate bicycle-themed cover featuring period racing cyclists.
- **Obscurity:** Levy Sheet Music Collection item; zero views; no recording found.
- **Why interesting:** Dedicated "To the Cyclists of America." Another strong entry in the project's 1890s cycling-craze cluster alongside #174, #187, #189.


---

## 185. Cap and Gown (March and Two Step) (1896)

- **Archive.org ID:** `hdl-levy-044-022`
- **URL:** https://archive.org/details/hdl-levy-044-022
- **Composer:** Fanny S. Pearson
- **PD status:** Pre-1930; no legible printed copyright date found on scanned pages, but JHU Levy catalog record states "Date Copyrighted: 1896" (one secondary biographical source instead lists 1897 -- minor discrepancy flagged, not resolved).
- **Instrumentation:** Piano solo, confirmed p.3 (2-staff).
- **Scan quality:** Clean, with graduation-cap-and-gown portrait photos of the two dedicatees.
- **Obscurity:** Levy Sheet Music Collection item; zero views; no recording found.
- **Why interesting:** Dedicated to the Class of 1896, Western Maryland College.
- **Caution:** A generic-titled modern song also called "Cap and Gown" exists on Spotify (2026), and an unrelated 1903 piece titled "Cap and Gown March" by Bert L. Fulton has its own recording -- both confirmed distinct from this 1896 Pearson piece, not a conflict.


---

## 186. Our Own Waltz (1896)

- **Archive.org ID:** `hdl-levy-058-112`
- **URL:** https://archive.org/details/hdl-levy-058-112
- **Composer:** A. B. de Frece
- **PD status:** Unambiguous pre-1930. "Copyright MDCCCXCVI by Wm. A. Pond & Co" printed on the cover.
- **Instrumentation:** Piano solo, confirmed p.3 (2-staff).
- **Scan quality:** Clean red/tan cover portrait of the dedicatee.
- **Obscurity:** Levy Sheet Music Collection item; zero views; no recording found.
- **Why interesting:** Dedicated to Hon. Chauncey M. Depew, LL.D. -- the project's first waltz pick from the 1896 sweep, a change of pace from the many marches/two-steps.


---

## 187. Upatree March (1896)

- **Archive.org ID:** `hdl-levy-061-129`
- **URL:** https://archive.org/details/hdl-levy-061-129
- **Composer:** J. I. Alexander
- **PD status:** Unambiguous pre-1930 (small-print "Copyright MDCCCXCVI by Perry Bros." on cover).
- **Instrumentation:** Piano solo, confirmed p.4 (2-staff, Trio).
- **Scan quality:** Striking period photo of a local bicycle club posed in/on a large tree.
- **Obscurity:** Levy Sheet Music Collection item; zero views; no recording found.
- **Why interesting:** Dedicated to officers/members of the 9th Reg't Band; cover documents the Wilkes-Barre Wheelmen cycling club at Bear Creek, PA, April 19, 1896. Part of the 1890s cycling cluster.


---

## 188. The Yellow Fellow (Two-Step) (1896)

- **Archive.org ID:** `hdl-levy-061-153`
- **URL:** https://archive.org/details/hdl-levy-061-153
- **Composer:** Walter B. Rogers
- **PD status:** Pre-1930; no legible printed copyright date found on scanned pages, but JHU Levy catalog record and Sheet Music Plus both independently state 1896.
- **Instrumentation:** Piano solo, confirmed p.4 (2-staff, 6/8 Trio).
- **Scan quality:** Striking gold/black cover with a bicycle-wheel graphic and the Stearns bicycle logo.
- **Obscurity:** Levy Sheet Music Collection item; zero views; no recording found.
- **Why interesting:** Dedicated to riders of the Stearns "Yellow Fellow" bicycle model; composer Walter B. Rogers was bandmaster of the 7th Regiment Band, N.Y. Part of the cycling cluster.


---

## 189. The "Norwood Bicycle" March (1896)

- **Archive.org ID:** `hdl-levy-061-071`
- **URL:** https://archive.org/details/hdl-levy-061-071
- **Composer:** Harry Beaumont
- **PD status:** Unambiguous pre-1930. "Copyright, 1896, by The Schleuter Cycle Mfg. Co." printed on the music page.
- **Instrumentation:** Piano solo, confirmed p.2 (2-staff).
- **Scan quality:** Clean, with line-drawing illustrations of the Norwood men's and women's bicycle models.
- **Obscurity:** Levy Sheet Music Collection item; zero views; no recording found.
- **Why interesting:** An overtly promotional piece for the Norwood bicycle brand (H.F. Schlueter Cycle Mfg. Co., Cincinnati) -- closes out the project's 1890s cycling cluster (#174, #184, #187, #189) from this pass.


---

## 190. Jolly Days March (Two Step) (1896)

- **Archive.org ID:** `hdl-levy-062-030`
- **URL:** https://archive.org/details/hdl-levy-062-030
- **Composer:** A. G. Clark
- **PD status:** Pre-1930; no specific year printed on scanned pages beyond a generic "Copyright for all Countries" notice, but JHU Levy catalog record states "Date Copyrighted: 1896."
- **Instrumentation:** Piano solo, confirmed p.3 (2-staff).
- **Scan quality:** Vivid, colorful cover illustration of a horse-drawn coach party.
- **Obscurity:** Levy Sheet Music Collection item; zero views; no recording found.
- **Why interesting:** A cheerful genre piece rounding out the 1896 sweep's non-thematic marches.


---

## 191. New York and Coney Island Cycle March (Two-Step) (1896)

- **Archive.org ID:** `hdl-levy-061-070`
- **URL:** https://archive.org/details/hdl-levy-061-070
- **Composer:** E. T. Paull
- **PD status:** Unambiguous pre-1930 (NYPL/Levy/Stanford catalogs all independently confirm 1896; "Copyright 1896 by E.T. Paull" per catalog records).
- **Instrumentation:** Piano solo, confirmed (2-staff) -- a vocal/lyric line also appears under the piano part on later pages (a song version exists alongside the instrumental); isolate the piano-only passages carefully during transcription.
- **Scan quality:** One of E.T. Paull's famously elaborate multi-color lithographed covers, depicting Coney Island amusement-park scenes through bicycle-wheel-shaped vignettes.
- **Obscurity:** Levy Sheet Music Collection item; zero views.
- **Why interesting:** PROMOTED WITH CAUTION, not rejected. Closes the cycling cluster with the best-known composer of the group.
- **Caution:** billsaudioreferencelibrary.com hosts a synthesized Finale/Garritan-piano audio render of this exact piece (confirmed via the site's own "About" page: all audio is computer-rendered via Finale + sample libraries, not a human performance) -- the same caution class as prior MuseScore-synthesized flags (e.g. #158 The Boston Subway March), not a rejection under current criteria. Paull is a well-documented, actively collected composer whose other works have similar synthesized renders, slightly raising the bar versus a truly obscure composer, but no human performance recording was found.


---

### 2027-01-01 continuation: 1896 fully swept (#165-191), 1897+ not yet reached

This continuation fetched 1896 and 1897's `search_archive_by_year_fielded.py`-filtered pools fresh (50 and 37 raw hits respectively before dedup against already-logged identifiers), deduped against every identifier already in `search-log.csv`, and vetted **every remaining 1896 item found by the query, including the full 7-item presidential-campaign-march cluster flagged by the prior pass** (McKinley/Hobart, both "Our President" pieces, McKinley Grand March, Republican National Convention March, Our Candidate March, Bryan Free Silver March -- promoted as #165-171) plus a second strong thematic cluster, five 1890s bicycle-craze marches (#174, #184, #187-189, one -- #191 E.T. Paull's New York and Coney Island Cycle March -- promoted with caution for an existing synthesized audio render, not rejected). In total this pass opened 29 distinct 1896 candidates (2 were pre-existing baseball promotions #85/#88/#91 already deduped by identifier before vision-checking, per the prior pass's note) and promoted **27 as #165-191**, all logged with full reasoning in `search-log.csv`. Two items noted by the prior pass as part of the presidential cluster ("McKinley's republican victory march" and "Bryan's democratic success march") were found to already be logged/promoted from an earlier pass (#117 and a bypassed caution entry respectively) -- not re-processed. A non-sheet-music broadside (`loc-broadsides-ephemer-2020780318`) and a multi-piece Foster-Hall biographical reproduction collection (`hdl-levy-070-030`) surfaced by the same title-filter were excluded pre-vision as off-scope. **1896 is now fully swept** by this query/filter combination.

**1897's baseball sub-cluster was opened and vetted this same pass** (4 items, continuing the numbering): `loc-baseball-sheet-mus-2017570165-the-ball-player-march-two-step` promoted clean as #192 (genuine dedicated piano solo, per LOC's own bibliography); `loc-baseball-sheet-mus-2016571656-national-league-march-two-step` and `loc-baseball-sheet-mus-2016571694-adelbert-two-step-or-march` promoted WITH CAUTION as #193-194 (both are salon-orchestra/instrumental sets whose self-contained PIANO part was used -- not dedicated piano-solo publications; #194 additionally may not be the baseball-cover edition LOC's bibliography says exists separately); `loc-baseball-sheet-mus-2017570103-on-the-diamond-schottische` was REJECTED (orchestra-only part-set, no piano part present at all). See their individual entries below and `search-log.csv` for full reasoning.

---

## 192. The Ball Player (March Two-Step) (1897)

- **Archive.org ID:** `loc-baseball-sheet-mus-2017570165-the-ball-player-march-two-step`
- **URL:** https://archive.org/details/loc-baseball-sheet-mus-2017570165-the-ball-player-march-two-step
- **Composer:** Burt Brenton
- **PD status:** Unambiguous pre-1930. "52416-1897" copyright registration stamp visible on cover; LOC's own published bibliography confirms 1897.
- **Instrumentation:** Piano solo, confirmed p.3 (2-staff) AND independently confirmed by LOC's own bibliography ("Baseball's Greatest Hits") as "For solo piano" -- a pure piano-solo publication.
- **Scan quality:** Clean blue-ink typographic cover.
- **Obscurity:** LOC Baseball Sheet Music collection; zero views; no recording found.
- **Why interesting:** Dedicated "to the ball players of '97." Extends the project's baseball cluster (#85, #88, #91, #136, #164, #177, #192) with a genuinely clean, unambiguous piano-solo publication.


---

## 193. National League March (Two-Step) (1897)

- **Archive.org ID:** `loc-baseball-sheet-mus-2016571656-national-league-march-two-step`
- **URL:** https://archive.org/details/loc-baseball-sheet-mus-2016571656-national-league-march-two-step
- **Composer:** C. W. Bennet
- **PD status:** Unambiguous pre-1930. "Copyright MDCCCXCVII by Oliver Ditson Company" (=1897) printed clearly on the PIANO part.
- **Instrumentation:** Piano solo content confirmed (2-staff, self-contained), but published as the piano part of a larger salon-orchestra set (horns-in-F, cornet, and other instrument parts scanned alongside it).
- **Scan quality:** Clean, legible music-type engraving.
- **Obscurity:** LOC Baseball Sheet Music collection; zero views; no recording found.
- **Why interesting:** PROMOTED WITH CAUTION. LOC's own bibliography lists this as "For salon orchestra"/"Piano and orchestral parts," not a dedicated piano-solo publication -- but the PIANO-labeled part itself is self-contained, full 2-staff notation playable alone (same pattern already accepted for #156 Ideal Railway Galop). Distinct from the already-promoted #177 National League Two Step (Roy B. Simpson, 1896, a genuine dedicated piano solo) -- two different pieces with confusingly similar titles from consecutive years.
- **Caution:** Originally issued as part of a multi-instrument salon-orchestra set, not a standalone piano-solo edition -- confirm the isolated piano part plays as a complete, satisfying solo before committing to transcription.


---

## 194. Adelbert Two Step (or March) (1897)

- **Archive.org ID:** `loc-baseball-sheet-mus-2016571694-adelbert-two-step-or-march`
- **URL:** https://archive.org/details/loc-baseball-sheet-mus-2016571694-adelbert-two-step-or-march
- **Composer:** J. D. Johnston
- **PD status:** Pre-1930; no copyright year visible on scanned pages, but LOC's own bibliography dates it 1897 (copyright registration #20019).
- **Instrumentation:** Piano solo content confirmed (p.1, 2-staff, self-contained), but published as the piano part of a larger instrumental set (trombone-in-Bb, cello, solo-cornet parts also scanned alongside it).
- **Scan quality:** Clean, legible music-type engraving.
- **Obscurity:** LOC Baseball Sheet Music collection; zero views; no recording found.
- **Why interesting:** PROMOTED WITH CAUTION. Composer J.D. "Jimmy" Johnston was later first principal viola of the Cleveland Orchestra; the piece commemorates Adelbert Hall/Adelbert College (Western Reserve).
- **Caution:** LOC's own bibliography notes a DIFFERENT, separately-published true solo-piano edition exists with an athletes/baseball-themed cover -- the item opened here has a plain typographic cover with no baseball imagery, meaning this may be the non-baseball instrumental-set edition rather than the baseball-themed one. A future pass should search for and open the baseball-cover edition specifically before treating this as the definitive baseball-cluster entry.


---

**1897 is now fully swept.** This continuation re-fetched the fielded `year:1897` pool with `ocr/search_archive_by_year_fielded.py` (37 filtered hits), deduped against every identifier already in `search-log.csv`, excluded 4 non-sheet-music formats incidentally caught by the genre-word filter (stereograph card, broadside, film record), and vision-checked all 25 remaining genuine candidates: `hdl-levy-008-074` McKinley's Grand Protection March, `hdl-levy-012-095` The Examiner's March, `hdl-levy-008-111` Second Battalion March, and `loc-historic-sheet-mus-2023789980` The Old Battle Flag March promoted as #195-198; `hdl-levy-016-145` Ye Boston Tea-Party (Arthur Pryor) rejected for composer fame/recording risk (Discography of American Historical Recordings + Archeophone Records reissues); the remaining 20 (`hdl-levy-016-145` counted, plus J.A.T., Athletic Club, The Campus, On To Victory, The Bride-Elect, The Great Duel, Lafayette Two Step Polka, Belle of the Orient, The Pacers, The Sada Fountain Set, McKinley Inauguration March, Big Four, Rosey's Scorcher, Vanderbilt March, Cyclists National Grand March, Baltimore Letter Carriers March, March of the Famous, Zim Caprice, Charles Galop, Times Star March) were opened and vision-checked this same pass -- see `search-log.csv` for each one's full reasoning (most are college/club two-steps with no printed copyright year, requiring the LOC/archive.org metadata `year` field as the sole date source, consistent with this project's existing practice for that situation).

**1898-1928 remain to be swept.** Pool sizes documented in the prior pass's summary (1898:39, 1899:30, 1900:16, 1901:42, 1902:65, 1903:31, 1904:116, 1905:68, 1906:58, 1907:52, 1908:117, 1909:74, 1910:90, 1911:94, 1912:86, 1913:50, 1914:49, 1915:80, 1916:53, 1917:50, 1918:44, 1919:23, 1920:15, 1921:18, 1922:35, 1923:64, 1924:34, 1925:5, 1926:0, 1927:1, 1928:4) were re-verified fresh for 1898-1901 this pass (39/30/16/42 raw filtered hits match), and after excluding non-sheet-music formats (`loc-jukebox-*` audio recordings, `loc-stereograph-cards-*`, `loc-broadsides-ephemer-*` -- a new, larger class of false positive first seen at this query's 1900s end, since the jukebox 78rpm-record collection also carries period instrumental titles) there are 35/27/12/12 genuine sheet-music candidates respectively still queued for vision-checking.

---

## 195. McKinley's Grand Protection March (1897)

- **Archive.org ID:** `hdl-levy-008-074`
- **URL:** https://archive.org/details/hdl-levy-008-074
- **Composer:** W. E. Johnston
- **PD status:** Unambiguous pre-1930. "Copyright 1897 by W.E. Johnston" printed clearly at bottom of p.2.
- **Instrumentation:** Piano solo, confirmed 2-staff.
- **Obscurity:** Zero views. No recording found (SheetMusicPlus listing is a modern digital engraving reprint, not audio).
- **Why interesting:** Published Sedalia MO by A.W. Perry & Sons' Music Co. Extends the project's presidential-campaign-march cluster (#165-171) with a distinct McKinley title.


---

## 196. The Examiner's March (El Libertador) (1897)

- **Archive.org ID:** `hdl-levy-012-095`
- **URL:** https://archive.org/details/hdl-levy-012-095
- **Composer:** F. Fanciulli
- **PD status:** Unambiguous pre-1930. "Copyrighted Nov. 21. 1897" printed on cover.
- **Instrumentation:** Piano solo, confirmed 2-staff.
- **Obscurity:** Zero views. No recording of this specific piece found (SheetMusicPlus listing is a modern digital reprint, not audio).
- **Why interesting:** Supplement to The Examiner newspaper, Jan 9 1898; dedicated to Karl Decker.
- **Caution:** PROMOTED WITH CAUTION. Composer Francesco Fanciulli was formerly leader of the U.S. Marine Band (Sousa's successor) -- a well-documented historical bandmaster, raising the bar slightly versus a truly obscure composer.


---

## 197. Second Battalion March (1897)

- **Archive.org ID:** `hdl-levy-008-111`
- **URL:** https://archive.org/details/hdl-levy-008-111
- **Composer:** Frank R. Gillis
- **PD status:** Unambiguous pre-1930. "Copyright 1897 by National Music Co." printed on cover.
- **Instrumentation:** Piano solo, confirmed 2-staff.
- **Obscurity:** Zero views.
- **Why interesting:** Dedicated to officers/seamen of the 2nd Naval Battalion, Brooklyn NY; cover photo shows the battalion on parade at Sands Point, Long Island.
- **Caution:** PROMOTED WITH CAUTION. grainger.de (Ditty Box Enterprises, DBE 941) currently sells a modern recorder/saxophone-sextet arrangement of this exact piece with a low-quality sample MP3 available -- a different ensemble/medium from piano solo, same caution class as prior synthesized-piano-render flags, not a rejection.


---

## 198. The Old Battle Flag March and Two Step (1897)

- **Archive.org ID:** `loc-historic-sheet-mus-2023789980-the-old-battle-flag-march-and-two-step`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023789980-the-old-battle-flag-march-and-two-step
- **Composer:** Frederick Phinney
- **PD status:** Unambiguous pre-1930. Metadata year field confirms 1897.
- **Instrumentation:** Piano solo, confirmed 2-staff.
- **Obscurity:** Zero views. No recording found.
- **Why interesting:** Composer Frederick Phinney, Bandmaster of Phinney's U.S. Band; published S. Brainard's Sons Co., Chicago.


---

## 199. M.A.U. March and Two Step (1897)

- **Archive.org ID:** `hdl-levy-027-084`
- **URL:** https://archive.org/details/hdl-levy-027-084
- **Composer:** R. M. Stults
- **PD status:** Unambiguous pre-1930. Metadata year field confirms 1897.
- **Instrumentation:** Piano solo, confirmed 2-staff.
- **Obscurity:** Zero views.
- **Why interesting:** Dedicated "to the Athletic Clubs of America."
- **Caution:** PROMOTED WITH CAUTION. Composer R.M. Stults is moderately well-documented (DAHR lists 67 historic recordings of his other works, mostly "The Sweetest Story Ever Told"/"Birds and the Brook") though grainger.de's own bibliography (which lists this piece as "M.A.C." -- a possible title variant worth flagging) shows no recording or modern arrangement specifically of this march.


---

## 200. Athletic Club (March-Two-Step) (1897)

- **Archive.org ID:** `hdl-levy-027-002`
- **URL:** https://archive.org/details/hdl-levy-027-002
- **Composer:** W. W. Pickerill
- **PD status:** Unambiguous pre-1930. Metadata year field confirms 1897.
- **Instrumentation:** Piano solo, confirmed 2-staff.
- **Obscurity:** Zero views. No grainger.de composer entry at all -- strong obscurity signal.
- **Why interesting:** Published Seattle WA by Winter & Harper, a rare West Coast publisher in this mostly East-Coast sweep. Cover photo shows a real athletic-club gymnasium interior.


---

## 201. The Campus (March Two-Step) (1897)

- **Archive.org ID:** `hdl-levy-028-016`
- **URL:** https://archive.org/details/hdl-levy-028-016
- **Composer:** Paul Cohn
- **PD status:** Unambiguous pre-1930. Metadata year field confirms 1897.
- **Instrumentation:** Piano solo, confirmed 2-staff.
- **Obscurity:** Zero views.
- **Why interesting:** Dedicated "to all college boys"; published M. Witmark & Sons. grainger.de's Paul Cohn bibliography lists this title with no recording/arrangement remark, unlike the Gillis/Ephraim entries in the same sweep.


---

## 202. On to Victory (March Two-Step) (1897)

- **Archive.org ID:** `hdl-levy-041-052`
- **URL:** https://archive.org/details/hdl-levy-041-052
- **Composer:** Ellis R. Ephraim
- **PD status:** Unambiguous pre-1930. Cover copyright notice faintly legible as "Copyright 1897 by P.J. Lammers," Baltimore.
- **Instrumentation:** Piano solo, confirmed 2-staff.
- **Obscurity:** Zero views.
- **Why interesting:** Published P.J. Lammers, Baltimore.
- **Caution:** PROMOTED WITH CAUTION. grainger.de (Ditty Box Enterprises, DBE468) sells a modern recorder-quintet arrangement of this exact piece with a downloadable MP3 sample and MIDI file -- same caution class as #197, not a rejection.


---

## 203. The Great Duel (March) (1897)

- **Archive.org ID:** `hdl-levy-026-035`
- **URL:** https://archive.org/details/hdl-levy-026-035
- **Composer:** Cesare Torsiello
- **PD status:** Unambiguous pre-1930. "Copyright 1897 by Myll Bros 43 W 28th St. N.Y." printed on p.2.
- **Instrumentation:** Piano solo, confirmed 2-staff.
- **Obscurity:** Zero views. No recording found.
- **Why interesting:** Commemorates a real historical event: a duel fought between Prince Henri of Orleans and the Count of Turin, August 15 1897; cover includes period photos of both duelists and composer/director Cesare Torsiello (Torsiello Marine Band).


---

## 204. Lafayette Two Step Polka (1897)

- **Archive.org ID:** `hdl-levy-028-085`
- **URL:** https://archive.org/details/hdl-levy-028-085
- **Composer:** C. Harry Kain
- **PD status:** Unambiguous pre-1930. "Copyright 1897 by Wm. H. Keller" printed on p.2.
- **Instrumentation:** Piano solo, confirmed 2-staff.
- **Obscurity:** Zero views for this archive.org item.
- **Why interesting:** Dedicated to Lafayette College's victorious football team (cover photo of the team).
- **Caution:** PROMOTED WITH CAUTION. Web search for the exact title surfaces an UNRELATED modern Cajun folk tune also called "Lafayette Two-Step" (recorded by Lawrence Walker and others) -- pure title collision, not the same piece, flagged to avoid future confusion.


---

## 205. Belle of the Orient (Two-Step) (1897)

- **Archive.org ID:** `hdl-levy-040-019`
- **URL:** https://archive.org/details/hdl-levy-040-019
- **Composer:** Josie F. Abbott
- **PD status:** Unambiguous pre-1930. "Copyright 1897, Geo. Willig & Co." printed on cover.
- **Instrumentation:** Piano solo, confirmed 2-staff.
- **Obscurity:** Zero views.
- **Why interesting:** Female composer (credited as "Author of Race of the Hounds"), catalogued on ragtimepiano.ca's list of female ragtime-era composers -- no recording of this specific piece found.


---

## 206. The Pacers (Two-Step) (1897)

- **Archive.org ID:** `hdl-levy-061-083`
- **URL:** https://archive.org/details/hdl-levy-061-083
- **Composer:** Anna Stafford Henry
- **PD status:** Unambiguous pre-1930. "Copyright 1897 by F.A. Mills 45 W.29th St. N.Y." printed on p.2.
- **Instrumentation:** Piano solo, explicitly labeled "Piano" on p.2 (2-staff).
- **Obscurity:** Zero views. No recording found.
- **Why interesting:** Female composer; cover photo shows a tandem-bicycle racing team, extending the project's 1890s bicycle-craze cluster (#174, #184, #187-189, #191) into 1897.


---

## 207. The Soda Fountain Set (Lemon Two Step, etc.) (1897)

- **Archive.org ID:** `hdl-levy-104-064`
- **URL:** https://archive.org/details/hdl-levy-104-064
- **Composer:** Beardsley Woods
- **PD status:** Unambiguous pre-1930. "Copyright MDCCCXCVII by Wulschner & Son" (=1897) printed on cover, Wulschner-Stewart Music Co., Indianapolis.
- **Instrumentation:** Piano solo content confirmed, 2-staff.
- **Obscurity:** Zero views.
- **Why interesting:** A 6-piece bundled compilation sharing a soda-fountain theme (Strawberry Waltz, Orange Polka, Chocolate March, Lemon Two Step, Vanilla Schottisch, Nectar Nocturne).
- **Caution:** PROMOTED WITH CAUTION. Needs isolation of one movement's page range before transcription, same pattern as #100 Lewis and Clark Exposition March.


---

## 208. Big Four (Two-Step) (1897)

- **Archive.org ID:** `hdl-levy-057-027`
- **URL:** https://archive.org/details/hdl-levy-057-027
- **Composer:** Gus. W. Bernard
- **PD status:** Unambiguous pre-1930. "Copyright 1897 by J.C. Groene Co." printed on cover.
- **Instrumentation:** Piano solo, confirmed 2-staff.
- **Obscurity:** Zero views. No recording found.
- **Why interesting:** Promotional piece dedicated by permission to the "Big Four Route" railroad (Cincinnati, OH); cover notes it was "now being played by all bands and orchestras" at the time, but no period or modern recording was actually found.


---

## 209. Rosey's Scorcher (March and Two-Step) (1897)

- **Archive.org ID:** `hdl-levy-061-105`
- **URL:** https://archive.org/details/hdl-levy-061-105
- **Composer:** George Rosey
- **PD status:** Unambiguous pre-1930. Cover copyright stamp reads "Copyright 1897."
- **Instrumentation:** Piano solo, confirmed 2-staff.
- **Obscurity:** Zero views.
- **Why interesting:** Dedicated "to the L.A.W." (League of American Wheelmen); cover shows a woman cyclist in period dress -- extends the bicycle-craze cluster into 1897. Composer George Rosey (pseudonym of George Rosenberg, Jos. W. Stern & Co. house composer) was prolific but this specific title surfaced only in sheet-music-collector blog posts and museum catalog entries, never an audio recording.


---

## 210. Vanderbilt (March for Piano) (1897)

- **Archive.org ID:** `hdl-levy-059-125`
- **URL:** https://archive.org/details/hdl-levy-059-125
- **Composer:** F. E. Casonato
- **PD status:** Unambiguous pre-1930. "Copyright 1897 by F.E. Casonato" printed on cover.
- **Instrumentation:** Piano solo, explicitly labeled "March for Piano" on cover (2-staff).
- **Obscurity:** Zero views.
- **Why interesting:** Commemorates a statue of Cornelius Vanderbilt; dedicated to Major E.C. Lewis. grainger.de's bibliography states Casonato is a "one-off composer" known only for this single piece -- about as obscure as a composer can get.


---

## 211. Musical Souvenir of the Cyclists National Grand March (1897)

- **Archive.org ID:** `hdl-levy-061-017`
- **URL:** https://archive.org/details/hdl-levy-061-017
- **Composer:** George Maywood
- **PD status:** Unambiguous pre-1930. "Copyrighted 1897" per cover.
- **Instrumentation:** Piano solo, confirmed 2-staff (with an optional cornet cue marked on the introduction) across pp.2-5.
- **Obscurity:** Zero views. No recording found.
- **Why interesting:** The scan interleaves the march's own pages with period bicycle-trade advertisements (rubber mackintoshes, bicycle shoes, bicycle headlights/bells) as a sponsor-funded promotional booklet, not a bundled second piece -- confirmed by reading every page, not just a sampled one. Cover photo shows a real period bicycle race crowd; extends the bicycle-craze cluster into 1897.


---

## 212. Baltimore Letter Carriers' March (Two Step) (1897)

- **Archive.org ID:** `hdl-levy-103-002`
- **URL:** https://archive.org/details/hdl-levy-103-002
- **Composer:** Roscoe M. Packard
- **PD status:** Unambiguous pre-1930. Metadata year field confirms 1897 (cover's decorative mock postmark reads "Baltimore Jan 11 8PM 97", consistent).
- **Instrumentation:** Piano solo, explicitly labeled "For Pianoforte" on cover (2-staff).
- **Obscurity:** Zero views. No recording found.
- **Why interesting:** As played by the Fourth Regiment Band, I.M.N.G.; published Harry Coleman, Philadelphia.


---

## 213. March of the Famous, Op. 352 (1897)

- **Archive.org ID:** `loc-historic-sheet-mus-2023790520-march-of-the-famous-op-352`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023790520-march-of-the-famous-op-352
- **Composer:** H. H. Thiele
- **PD status:** Unambiguous pre-1930. Metadata year field confirms 1897.
- **Instrumentation:** Piano solo, confirmed 2-staff.
- **Obscurity:** Zero views. No recording found (rosecitybooks.com sells the physical antique sheet music, not an audio recording).
- **Why interesting:** Published M. Witmark & Sons, dedicated to T.P. Brooke. Cover's small archival stamp ("3-OCT-20 / Copy...1973") is a LOC internal processing/card number, not a copyright year -- don't confuse it with the piece's real date. Cover shows a Napoleon-themed engraving.


---

## 214. "Zim" Caprice (1897)

- **Archive.org ID:** `loc-historic-sheet-mus-2023789970-zim-caprice`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023789970-zim-caprice
- **Composer:** Julius F. Petersen
- **PD status:** Unambiguous pre-1930. Metadata year field confirms 1897.
- **Instrumentation:** Piano solo, confirmed 2-staff.
- **Obscurity:** Zero views. No recording found.
- **Why interesting:** Cover notes "Arranged for Brass and Orchestra" as an alternate edition alongside the piano sheet; same pattern already accepted for prior candidates (e.g. #193 Ideal Railway Galop).
- **Caution:** PROMOTED WITH CAUTION: cover artwork depicts a minstrel-style marching-band illustration -- flagging for sensitivity review alongside the project's existing minstrel-content caution class.


---

## 215. Charles Galop (No. 27 of "Pleasant Recreations for Young Pianists") (1897)

- **Archive.org ID:** `loc-historic-sheet-mus-2023788669-charles-galop`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023788669-charles-galop
- **Composer:** Charles Mayer (attributed; compiled/published by Bollman & Schatzman)
- **PD status:** Confirmed PD, though NOT 1897: the anthology's own printed notice reads "Entered according to act of Congress, A.D. 1867" -- an earlier and still-unambiguous PD date.
- **Instrumentation:** Piano solo, confirmed 2-staff.
- **Obscurity:** No recording found (IMSLP/free-scores hits for "Charles Mayer" galops are unrelated pieces by a different, more famous pianist of the same surname).
- **Why interesting:** This archive.org item is page 4 of a 30-piece bound teaching anthology, "Pleasant Recreations for Young Pianists" (Bollman & Schatzman, St. Louis); "Charles Galop" is the 27th of 30 named pieces.
- **Caution:** PROMOTED WITH CAUTION. Needs isolation of its own page range before transcription, same pattern as #100/#207. Flagging the year mismatch explicitly: archive.org catalogues this item as `year:1897`, but the real printed copyright is 1867 -- same class of discrepancy already seen on #37 Sparkle Schottische and #54 Our Governor's March.


---

## 216. The Times-Star March (Two-Step) (1897)

- **Archive.org ID:** `loc-historic-sheet-mus-2023790489-times-star-march`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023790489-times-star-march
- **Composer:** Joseph Surdo
- **PD status:** Unambiguous pre-1930. Metadata year field confirms 1897.
- **Instrumentation:** Piano solo, explicitly labeled "For Piano" on cover (2-staff).
- **Obscurity:** Zero views. No recording found.
- **Why interesting:** Published The Rudolph Wurlitzer Co., Cincinnati, dedicated to the Cincinnati Times-Star newspaper (cover shows a personification of the paper). Cover marked "THIS IS A SAMPLE COPY" -- a publisher's promotional proof, not affecting PD status.


---

### 2027-01-01 continuation: 1898 fully vetted (#217-242)

Continuing the sweep into 1898 (39 raw filtered hits from the fielded query, 37 genuine sheet-music candidates after excluding 2 non-sheet-music formats). All 37 were opened and vision-checked this pass: 26 promoted as #217-242 (6 WITH CAUTION for existing synthesized audio renders, a shared generic title, or a moderately-documented composer -- same caution classes already established in prior passes), and 11 rejected (4 for composer fame -- two separate Victor Herbert pieces, Sousa, Arthur Pryor-adjacent composer caution already covered in 1897 -- plus one each for vocal/choral instrumentation mismatch [x3: "I Am Going Home to Mother", "Freedom Forever", "Vanderbilt University Waltz", "They are Goin' to March to Cuba" -- actually 4], mandolin-ensemble instrumentation mismatch ["Tramp of the Cavalry"], and minstrel-show sensitivity bypass ["Uncle Rufus' Cake-Walk"]). 1898 is dominated by a strong, thematically rich Spanish-American War cluster (Rough Riders, Admiral Dewey, Hobson/Merrimac, the USS Maine) distinct from 1897's college/military/bicycle clusters -- see `search-log.csv` for full per-item reasoning. **1898 is now fully swept.**

---

## 217. The Charge of the Rough Riders (Grand Galop Militaire) (1898)

- **Archive.org ID:** `hdl-levy-008-020`
- **URL:** https://archive.org/details/hdl-levy-008-020
- **Composer:** Eduard Holst
- **PD status:** Unambiguous pre-1930. "Copyright, MDCCCXCVIII, by Howley, Haviland & Co." (=1898) printed on p.2.
- **Instrumentation:** Piano solo, confirmed 2-staff; cover pricing lists "Piano Solo" as a distinct tier from mandolin/guitar/orchestra arrangements.
- **Obscurity:** Zero views. No recording found.
- **Why interesting:** Cover features a real photo of Col. Theodore Roosevelt (credited "Copyright 1898 by Rockwood, N.Y. and used by permission" -- that notice covers only the photo, not the music). Spanish-American War themed.


---

## 218. The Charge of the Roosevelt Rough-Riders March (1898)

- **Archive.org ID:** `hdl-levy-008-019`
- **URL:** https://archive.org/details/hdl-levy-008-019
- **Composer:** Charles Coleman
- **PD status:** Unambiguous pre-1930. "Copyright 1898 by Charles Coleman, 515 Fulton St. Brooklyn, N.Y." printed on p.3.
- **Instrumentation:** Piano solo, explicitly labeled "Piano" (2-staff).
- **Obscurity:** Zero views. No recording found.
- **Why interesting:** Arranged by Herbert L. Clarke (famous Sousa Band cornet virtuoso) but COMPOSED by the less well-documented Charles Coleman -- arranger credit doesn't carry the same fame/recording risk as a composer credit. Spanish-American War themed.


---

## 219. America Forever! March (1898)

- **Archive.org ID:** `hdl-levy-011-009`
- **URL:** https://archive.org/details/hdl-levy-011-009
- **Composer:** E. T. Paull
- **PD status:** Unambiguous pre-1930. Copyright notice printed on cover (for all countries).
- **Instrumentation:** Piano solo, confirmed 2-staff; cover pricing lists a distinct "Piano Solo" tier (5) separate from Simplified/Four Hand/Song editions.
- **Obscurity:** Zero views.
- **Why interesting:** Words by H.A. Freeman. Published in response to the Spanish-American War, a month before the war's end per ragpiano.com's own E.T. Paull catalog writeup.
- **Caution:** PROMOTED WITH CAUTION. billsaudioreferencelibrary.com hosts a synthesized audio render (3:47) of this exact piece -- same caution class as other Paull pieces already logged (#191), not a rejection.


---

## 220. Sigsbee-Maine March (1898)

- **Archive.org ID:** `loc-historic-sheet-mus-2023788663-sigsbee-maine-march`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023788663-sigsbee-maine-march
- **Composer:** Mrs. Dr. J. Duff Brown Jr. (music by Mrs. Mattie McLeary Hutchison)
- **PD status:** Unambiguous pre-1930. "Copyright 1898 by Mrs. J. Duff Brown Jr." printed on cover.
- **Instrumentation:** Piano solo, confirmed 2-staff.
- **Obscurity:** Zero views. No recording found.
- **Why interesting:** Two female composers credited; commemorates Capt. Charles Sigsbee and the USS Maine (Spanish-American War).


---

## 221. March Pierette (Two-Step) (1898)

- **Archive.org ID:** `loc-historic-sheet-mus-2023789081-march-pierette`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023789081-march-pierette
- **Composer:** Guy de Ham
- **PD status:** Unambiguous pre-1930. "Copyright, 1898, by H.A. Logue" printed on cover.
- **Instrumentation:** Piano solo, confirmed 2-staff; cover pricing lists a distinct "Piano Solo" tier (50) separate from orchestra/violin/mandolin arrangements.
- **Obscurity:** Zero views. No recording found.
- **Why interesting:** Dedicated to Lulu Glaser, leading lady of Francis Wilson's comic opera company. Published Basler's Music House, Pittsburg PA.


---

## 222. U.S.N. March (1898)

- **Archive.org ID:** `loc-historic-sheet-mus-2023791106-u-s-n-march`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023791106-u-s-n-march
- **Composer:** Carl Bronson
- **PD status:** Unambiguous pre-1930. "Copyright MDCCCXCVIII by H.F. Chandler" (=1898) printed on last page.
- **Instrumentation:** Piano solo, confirmed purely instrumental (2-staff, no lyrics/vocal line despite the cover's generic "Words and Music by Carl Bronson" credit line).
- **Obscurity:** Zero views. No recording found.
- **Why interesting:** Dedicated to Admirals Dewey and Sampson (Spanish-American War); includes programmatic cues ("Trumpets," "Tutti," "Firing of cannon").


---

## 223. Roosevelt's Rough Riders (March-Two Step) (1898)

- **Archive.org ID:** `hdl-levy-008-110`
- **URL:** https://archive.org/details/hdl-levy-008-110
- **Composer:** L. F. Haaren
- **PD status:** Unambiguous pre-1930. "Copyright MDCCCXCVIII by Thos. Goggan & Bro." (=1898) printed on p.3.
- **Instrumentation:** Piano solo, confirmed 2-staff.
- **Obscurity:** Zero views. No recording found.
- **Why interesting:** Cover is a real group photo of Roosevelt's Rough Riders officers with numbered legend. Distinct from #218 (different composer, publisher, and a different same-titled piece).


---

## 224. Under the Starry Banner (March and Two-Step), Op. 14 (1898)

- **Archive.org ID:** `loc-historic-sheet-mus-2023790204-under-the-starry-banner-march-and-two-st`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023790204-under-the-starry-banner-march-and-two-st
- **Composer:** Isidor Sachs
- **PD status:** Unambiguous pre-1930. "Copyright 1898 by Isidor Sachs" printed on cover.
- **Instrumentation:** Piano solo, confirmed 2-staff.
- **Obscurity:** Zero views. No recording found.
- **Why interesting:** Published N. Weinstein, New York.


---

## 225. The Cardinal March (1898)

- **Archive.org ID:** `loc-historic-sheet-mus-2023790387-the-cardinal-march`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023790387-the-cardinal-march
- **Composer:** Fred S. Stone
- **PD status:** Unambiguous pre-1930. "Copyright 1898 by The Cadillac Music Co." printed on p.3.
- **Instrumentation:** Piano solo, confirmed 2-staff.
- **Obscurity:** No recording of the period found.
- **Why interesting:** Composer has a Wikipedia entry (Fred S. Stone, likely the famous vaudeville/Broadway performer) -- a documented public figure, slightly raising composer-fame risk.
- **Caution:** PROMOTED WITH CAUTION: billsaudioreferencelibrary.com hosts a synthesized audio render (2:56) of this exact piece -- same caution class as other pieces already logged (#191, #219), not a rejection.


---

## 226. Our War President March (1898)

- **Archive.org ID:** `hdl-levy-008-088`
- **URL:** https://archive.org/details/hdl-levy-008-088
- **Composer:** Geo. Schleiffarth
- **PD status:** Unambiguous pre-1930. "Copyright MDCCCXCVIII by P.M. Wolsieffer" (=1898) printed on p.4.
- **Instrumentation:** Piano solo, confirmed 2-staff.
- **Obscurity:** Zero views. No recording found (SheetMusicPlus listing is a modern digital reprint, not audio).
- **Why interesting:** Same composer as #117 McKinley's Republican Victory March (1896) -- extends the existing Schleiffarth/McKinley mini-cluster into 1898.


---

## 227. Galopp-Impromptu, Op. 42 (1898)

- **Archive.org ID:** `loc-historic-sheet-mus-2023790280-galop-impromptu-op-42`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023790280-galop-impromptu-op-42
- **Composer:** C. Schulz-Schwerin
- **PD status:** Unambiguous pre-1930. "Copyright 1898 by Alb. Stahl, Berlin" printed on p.3.
- **Instrumentation:** Piano solo, explicitly labeled "PIANO" (2-staff).
- **Obscurity:** No recording of this specific piece found.
- **Why interesting:** German composer (1845-1913).
- **Caution:** PROMOTED WITH CAUTION: Presto Music has a "Buy recordings" composer page for Carl Schulz-Schwerin -- unclear from a Cloudflare-gated page whether this reflects actual audio recordings of his works or just printed scores for sale; flagging for a future pass to confirm.


---

## 228. The Reading Sesqui-Centennial March (1898)

- **Archive.org ID:** `hdl-levy-059-035`
- **URL:** https://archive.org/details/hdl-levy-059-035
- **Composer:** M. A. Althouse
- **PD status:** Unambiguous pre-1930. "Copyright 1898 by J.S. Althouse & Co. Ltd." printed on cover.
- **Instrumentation:** Piano solo, explicitly listed as a distinct "Piano Solo" edition tier (50) on cover (2-staff).
- **Obscurity:** Zero views. No recording found.
- **Why interesting:** Official souvenir of Reading PA's 150th-anniversary (sesqui-centennial) celebration, June 1898. Distinct from Sousa's unrelated 1926 "Sesquicentennial Exposition March" for the separate Philadelphia exposition.


---

## 229. "Sixteen to One" Silver March (1898)

- **Archive.org ID:** `hdl-levy-008-114`
- **URL:** https://archive.org/details/hdl-levy-008-114
- **Composer:** E. T. Blair
- **PD status:** Unambiguous pre-1930. "Copyright, 1898, by E.T. Blair" printed on p.3.
- **Instrumentation:** Piano solo, confirmed 2-staff.
- **Obscurity:** Zero views. No recording found.
- **Why interesting:** Published A.W. Perry & Sons' Music Co., Sedalia MO. CAUTION note: a DIFFERENT archive.org item (`loc-historic-sheet-mus-2023794666-sixteen-to-one`) is an unrelated 1896-dated piece with the same bare title -- flagging to avoid future confusion.


---

## 230. Off to the Races (March and Two-Step) (1898)

- **Archive.org ID:** `hdl-levy-026-070`
- **URL:** https://archive.org/details/hdl-levy-026-070
- **Composer:** Russell Hunting
- **PD status:** Unambiguous pre-1930. "Copyright 1898 by Jos. W. Stern & Co." printed on p.2.
- **Instrumentation:** Piano solo, explicitly labeled "PIANO" (2-staff).
- **Obscurity:** Zero views.
- **Why interesting:** Composer Russell Hunting (billed on the cover as "The Original Michael Casey") was a famous early comedy/spoken-word cylinder recording artist, but grainger.de's bibliography confirms he is a "one-off composer" for THIS piece specifically, with no recording or arrangement of the march itself found.


---

## 231. The Derby Two-Step (1898)

- **Archive.org ID:** `hdl-levy-028-037`
- **URL:** https://archive.org/details/hdl-levy-028-037
- **Composer:** William J. Corkeck
- **PD status:** Unambiguous pre-1930. "Copyright, 1898" printed on cover.
- **Instrumentation:** Piano solo, confirmed 2-staff.
- **Obscurity:** Zero views. No recording found.
- **Why interesting:** Published The Sterling Co., Derby CT.


---

## 232. Gallant Commodore (A Brilliant March -- Two Step) (1898)

- **Archive.org ID:** `hdl-levy-040-103`
- **URL:** https://archive.org/details/hdl-levy-040-103
- **Composer:** Julius Lenzberg
- **PD status:** Unambiguous pre-1930. "Copyright 1898, Geo. Willig & Co." printed on cover.
- **Instrumentation:** Piano solo, confirmed 2-staff.
- **Obscurity:** No recording found.
- **Why interesting:** Dedicated to Commodore George Dewey, "Hero of the Battle of Manila" -- extends the Spanish-American War naval cluster. Composer Julius Lenzberg (1878-1956) has a Wikipedia entry (later a Broadway/film composer).
- **Caution:** PROMOTED WITH CAUTION: billsaudioreferencelibrary.com hosts a synthesized audio render (2:58) of this exact piece -- same caution class as other pieces already logged, not a rejection.


---

## 233. First Victory (March Two Step) (1898)

- **Archive.org ID:** `hdl-levy-086-034`
- **URL:** https://archive.org/details/hdl-levy-086-034
- **Composer:** Rudolph Aronson
- **PD status:** Unambiguous pre-1930. "Copyright MDCCCXCVIII by T.B. Harms & Co." (=1898) printed on p.3.
- **Instrumentation:** Piano solo, confirmed 2-staff.
- **Obscurity:** Zero views.
- **Why interesting:** Dedicated to Commodore Dewey. Composer Rudolph Aronson was a notable NYC theatrical impresario (founder of the Casino Theatre) -- a documented historical figure, though no recording of this specific march was found.


---

## 234. Hero Hobson (March for Piano) (1898)

- **Archive.org ID:** `hdl-levy-086-043`
- **URL:** https://archive.org/details/hdl-levy-086-043
- **Composer:** Phil. Memoli
- **PD status:** Unambiguous pre-1930. "Copyright, 1898, by Southern Music Co., Birmingham, Ala." printed on last page.
- **Instrumentation:** Piano solo, explicitly labeled "For Piano" (2-staff).
- **Obscurity:** Zero views. No recording found.
- **Why interesting:** Written in memory of the bravery of Lt. Richard P. Hobson (Merrimac, Spanish-American War).


---

## 235. Argonaut (March and Two-Step) (1898)

- **Archive.org ID:** `hdl-levy-039-002`
- **URL:** https://archive.org/details/hdl-levy-039-002
- **Composer:** W. V. D. Kelley
- **PD status:** Unambiguous pre-1930. "Copyright 1898, Geo. Willig & Co." printed on cover.
- **Instrumentation:** Piano solo, confirmed 2-staff.
- **Obscurity:** Zero views. No recording found.
- **Why interesting:** Dedicated to Simon Lake, inventor of the Argonaut submarine -- an unusual technology-history angle distinct from the sweep's many war-themed pieces.


---

## 236. The Commander-in-Chief (March and Two-Step) (1898)

- **Archive.org ID:** `hdl-levy-012-063`
- **URL:** https://archive.org/details/hdl-levy-012-063
- **Composer:** Max S. Witt
- **PD status:** Unambiguous pre-1930. "Copyright 1898 by Jos.W. Stern & Co." printed on p.2/p.4.
- **Instrumentation:** Piano solo, explicitly labeled "PIANO" (2-staff).
- **Obscurity:** Zero views (archive.org).
- **Why interesting:** Dedicated to Gen. Nelson A. Miles. NOTE: the Lester S. Levy Sheet Music Collection's own site offers a generic "performance view" (synthesized MIDI playback) for this item -- appears to be a standard feature across much of the Levy catalog, not a distinguishing notable recording; treating as non-disqualifying, same as any other library-generated render.


---

## 237. Off to Cuba (March-Two Step) (1898)

- **Archive.org ID:** `hdl-levy-086-062`
- **URL:** https://archive.org/details/hdl-levy-086-062
- **Composer:** M. Eidner and A. O. Duncan
- **PD status:** Unambiguous pre-1930. "Copyright, 1898, by A.O. Duncan" printed on last page.
- **Instrumentation:** Piano solo, explicitly labeled "PIANO" (2-staff).
- **Obscurity:** Zero views. No recording found.
- **Why interesting:** Dedicated to the American Volunteers; published Duncan Publishing Co., NY.


---

## 238. Young America (March Two-Step) (1898)

- **Archive.org ID:** `hdl-levy-104-151`
- **URL:** https://archive.org/details/hdl-levy-104-151
- **Composer:** O. E. Sutton
- **PD status:** Unambiguous pre-1930. "Copyright MDCCCXCVIII by O.E. Sutton" (=1898) printed on p.3.
- **Instrumentation:** Piano solo, explicitly listed as a distinct "Piano Solo" edition tier (50) on cover, separate from band/orchestra/banjo/mandolin editions (2-staff, labeled "PIANO").
- **Obscurity:** Zero views. No recording found.
- **Why interesting:** Dedicated "to the rising generation," cover photos of two young children.


---

## 239. The Old Sentinel March (1898)

- **Archive.org ID:** `hdl-levy-086-071`
- **URL:** https://archive.org/details/hdl-levy-086-071
- **Composer:** R. M. Stults
- **PD status:** Unambiguous pre-1930 (though the cover's "Design Copyright MDCCCXCVIII" notice technically covers the cover ART, not necessarily the music itself -- flagging the ambiguity).
- **Instrumentation:** Piano solo, confirmed (Two Hands/Four Hands editions both listed on cover).
- **Obscurity:** Zero views.
- **Why interesting:** Published Oliver Ditson Company.
- **Caution:** PROMOTED WITH CAUTION: same composer as #199 M.A.U. March -- R.M. Stults is moderately well-documented (DAHR lists 67 historic recordings of his OTHER works), though grainger.de's own Stults bibliography lists this specific title with no recording/arrangement remark attached.


---

## 240. Admiral Dewey (March and Two-Step) (1898)

- **Archive.org ID:** `hdl-levy-086-001`
- **URL:** https://archive.org/details/hdl-levy-086-001
- **Composer:** Helen Frances Phillips
- **PD status:** Unambiguous pre-1930. "Copyright 1898 by Helen F. Phillips" printed on p.3.
- **Instrumentation:** Piano solo, confirmed 2-staff.
- **Obscurity:** Zero views. No recording found for this specific piece/composer.
- **Why interesting:** Female composer; published by The Syracuse Post, dedicated to Admiral George Dewey, "The Hero of Manila."
- **Caution:** CAUTION: Wikipedia has an article for "Admiral Dewey March" as a widely-shared generic title used by MANY different 1898 composers (A.M. Hall, Paul Marcel, James C. Beckel, Harry C. Smith, etc.) -- Phillips is not among the composers listed there, lowering but not eliminating collision risk; flagging for future reference.


---

## 241. Charette's March (1898)

- **Archive.org ID:** `hdl-levy-086-019`
- **URL:** https://archive.org/details/hdl-levy-086-019
- **Composer:** A. Mirault
- **PD status:** Unambiguous pre-1930. "Copyright 1898 by A. Mirault" printed on p.3.
- **Instrumentation:** Piano solo, confirmed 2-staff.
- **Obscurity:** Zero views. No recording found.
- **Why interesting:** Commemorates the same Hobson/Merrimac Spanish-American War event as #234 Hero Hobson March, but from a notably different angle -- the cover text is printed in FRENCH ("Souvenir du 3 Juin 1898..."), published A. Mirault, Lowell, Mass.


---

## 242. Patriotic Marches: Admiral Dewey's March (Two Step) (1898)

- **Archive.org ID:** `hdl-levy-086-002`
- **URL:** https://archive.org/details/hdl-levy-086-002
- **Composer:** Harry C. Smith
- **PD status:** Unambiguous pre-1930. "Copyright MDCCCXCVIII by Oliver Ditson Company" (=1898) printed on p.2.
- **Instrumentation:** Piano solo, confirmed 2-staff.
- **Obscurity:** No recording specifically tied to Smith's version was found.
- **Why interesting:** This scanned item is specifically "Admiral Dewey's March" by Harry C. Smith (the first of 6 titles listed on the shared "Patriotic Marches" publisher-catalog cover -- NOT a bundled multi-piece scan; confirmed by reading p.2, which carries only this one piece's own title header and music).
- **Caution:** PROMOTED WITH CAUTION: Wikipedia's "Admiral Dewey March" article explicitly lists "Harry C. Smith" among several composers who wrote different pieces under this same generic shared title in 1898 -- real risk that a recording search could surface a DIFFERENT composer's version of the same title; flag this collision explicitly before transcribing.


---

## Caution case: Menuet Lyrique, Op. 37 No. 1 (Noskowski, 1891) -- rejected: real modern recording exists

- **Archive.org ID:** `loc-historic-sheet-mus-2023789874-menuet-lyrique-op-37-no-2`
- **URL:** https://archive.org/details/loc-historic-sheet-mus-2023789874-menuet-lyrique-op-37-no-2
- **Composer:** Zygmunt (Sigismond) Noskowski, Op. 37 ("Contes, Cinq Morceaux de Genre")
- **PD status:** Confirmed PD -- "Copyright by G. Schirmer, New York, 1891" printed on the collection's own cover (Breslau: Julius Hainauer / New York: G. Schirmer dual imprint).
- **Instrumentation:** Piano solo, confirmed.
- **Why rejected:** Despite clean PD and instrumentation, Presto Music lists a real commercial recording, "Zygmunt Noskowski -- Piano Works 1," including a track titled "Menuet lyrique" (7:50) -- this fails the project's core premise that nobody alive has heard the piece. NOTE: IMSLP's own work list numbers this piece "No. 1," not "No. 2" as archive.org's title field has it -- an archive.org cataloging error worth flagging if this identifier ever resurfaces.

---

## Candidate considered and rejected

**Arion's carnival march (1888)** — `loc-american-sheet-mus-2025702122-arion-s-carnival-march` (https://archive.org/details/loc-american-sheet-mus-2025702122-arion-s-carnival-march). Despite the perfect-sounding title, this was **dropped** after inspection: page 1 is a "Banjorine: Banjo, Mandolin, Guitar and Piano" publisher's catalog cover (Fairbanks & Cole) that merely *lists* "Arion's Carnival March" among dozens of banjo/guitar/piano-combo arrangements available for purchase — it is not the piece's own title page, and the genre/instrumentation (banjo ensemble, not solo piano) is a mismatch for the project. Page 2 of the scan is also a near-blank sheet showing only ink bleed-through from the facing page — a real scan-quality problem. Flagging this rather than silently omitting it, since it surfaced repeatedly in searches for "carnival march."

---

## Summary table

| # | Title | Year | Composer | Archive.org ID | Pages | Views (all-time) | Instrumentation |
|---|---|---|---|---|---|---|---|
| 1 | Circus galop (TRANSCRIBED) | 1878 | Francis Mueller | loc-american-sheet-mus-2023830879-circus-galop | 4 (2 music pages) | 0 | Piano solo |
| 2 | Sounds from the sea shore galop (TRANSCRIBED) | 1878 | Chas. N. Weisenborn | loc-american-sheet-mus-2023831634-sounds-from-the-sea-shore-galop | 5 (4 music pages) | 0 | Piano solo |
| 3 | Climax galop | 1881 | Gaylord B. White | loc-american-sheet-mus-2023839238-climax-galop | 6 | 0 | Piano solo |
| 4 | Clicquot galop (arr. Maylath) (TRANSCRIBED) | 1874 | B. Herman | loc-american-sheet-mus-2023821007-clicquot-galop | 9 | 3 | Piano, 4 hands |
| 5 | Chilperic galop | 1881 | Chas. D. Blake | loc-american-sheet-mus-2023839953-chilperic-galop | 7 | 0 | Piano solo |
| 6 | Gen. Zachary Taylor's grand march polka (TRANSCRIBED) | 1848 | Samuel Ackerman | loc-american-sheet-mus-2023800815-gen-zachary-taylor-s-grand-march-polka | 2 | 10 | Piano solo |
| 7 | Key West march [and] Madge's polka | 1883 | Sep. Winner | loc-american-sheet-mus-2023850520-key-west-march-and-madge-s-polka | 5 | 0 | Piano (orchestra accompaniment reduction) |
| 8 | River-side schottische (TRANSCRIBED) | 1870 | Phebe A. Little | loc-american-sheet-mus-2023812784-river-side-schottische | 6 (3 music pages) | 3 | Piano solo |
| 9 | Fame quickstep | 1880 | E. Mack | loc-american-sheet-mus-2023838224-fame-quickstep | 5 | 0 | Piano solo |
| 10 | Mountain echo quickstep (TRANSCRIBED) | 1880 | J. A. Buxton | loc-american-sheet-mus-2023835681-mountain-echo-quickstep | 5 (4 music pages) | 0 | Piano solo |
| 11 | Arkansas traveller (Iucho variations) | 1851 | William Iucho | loc-american-sheet-mus-2023803842-arkansas-traveller | 6 | 12 | Piano solo | ⭐ TRANSCRIBED |
| 12 | Carnival; March brillante (TRANSCRIBED) | 1884 | Emile De Coen | loc-american-sheet-mus-2023852789-carnival-march-brillante | 6 | 0 | Piano solo |
| 13 | Light Fantastic Galop (TRANSCRIBED) | 1870 | Vienna Demorest | loc-american-sheet-mus-2023813620-light-fantastic-galop | 5 | 0 | Piano solo |
| 14 | Daisy Chain Galop (TRANSCRIBED) | 1870 | J. M. Lander | loc-american-sheet-mus-2023813876-daisy-chain-galop | 6 | 0 | Piano solo |
| 15 | "Our Watch" Galop (TRANSCRIBED) | 1871 | Roe Stephens | loc-american-sheet-mus-2023814941-our-watch-galop | 5 | 0 | Piano solo |
| 16 | Mountain Echo Galop | 1872 | Harry C. Felker | loc-american-sheet-mus-2023816435-mountain-echo-galop | 5 | 0 | Piano solo |
| 17 | Picadilly Galop | 1872 | John J. Braham | loc-american-sheet-mus-2023816665-picadilly-galop | 5 | 0 | Piano solo -- TRANSCRIBED 2027-01-01 |
| 18 | Fifth Avenue Galop | 1873 | "Musicus" | loc-american-sheet-mus-2023819760-fifth-avenue-galop | 7 | 0 | Piano solo — TRANSCRIBED 2027-01-01 |
| 19 | Winchester Storm March Galop (TRANSCRIBED) | 1875 | Chas. D. Pape | loc-american-sheet-mus-2023822773-winchester-storm-march-galop | 4 | 0 | Piano solo |
| 20 | Belles of the Kitchen Galop (Brilliant) (TRANSCRIBED) | 1876 | J. S. Knight | loc-american-sheet-mus-2023825021-belles-of-the-kitchen-galop | 5 | 0 | Piano solo |
| 21 | Friendship Galop (TRANSCRIBED) | 1877 | R. L. Apgar | loc-american-sheet-mus-2023828949-friendship-galop | 4 | 0 | Piano solo |
| 22 | Devil's Blast Galop | 1880 | H. B. Hart | loc-american-sheet-mus-2023836585-devil-s-blast-galop | 6 | 0 | Piano solo |
| 23 | Vim Galop (TRANSCRIBED) | 1881 | W. F. Sudds | loc-american-sheet-mus-2023840097-vim-galop | 5 | 0 | Piano solo |
| 24 | Company B. Galop (TRANSCRIBED) | 1881 | Jno. P. Dougherty | loc-american-sheet-mus-2023842204-company-b-galop | 4 | 0 | Piano solo |
| 25 | "Off for School" Galop (TRANSCRIBED) | 1882 | Thos. P. Westendorf | loc-american-sheet-mus-2023845399-off-for-school-galop | 5 | 0 | Piano solo |
| 26 | Un de Plus Galop | 1887 | Carrie Uhlmann | loc-american-sheet-mus-2024749157-un-de-plus-galop | 6 | 0 | Piano solo |
| 27 | Artistic Galop Brillante (flag: cover-only verified) | 1884 | Frank Blackett | loc-american-sheet-mus-2023851773-artistic-galop | ? | 0 | Believed piano solo |
| 28 | Gramercy Park Polka (TRANSCRIBED) | 1852 | Giovanni A. Sconcia | loc-american-sheet-mus-2023805224-gramercy-park-polka | 2 | 1 | Piano solo |
| 29 | El Dorado Polka (TRANSCRIBED) | 1852 | John H. Hewitt | loc-american-sheet-mus-2023805448-el-dorado-polka | 4 | 6 | Piano solo |
| 30 | Magic Polka | 1852 | Henry G. Thunder | loc-american-sheet-mus-2023805450-magic-polka | 4 | 3 | Piano solo |
| 31 | The Night Spirit Polka (TRANSCRIBED) | 1852 | Mast. Jos. E. Winner | loc-american-sheet-mus-2023805325-the-night-spirit-polka | 2 | 3 | Piano solo |
| 32 | The Young Pupil's Second Galop | 1853 | Francis H. Brown | loc-american-sheet-mus-2023806504-the-young-pupil-s-second-galop | 2 | 3 | Piano solo |
| 33 | Light of Other Days Quickstep | 1853 | Adam Stewart | loc-american-sheet-mus-2023807888-light-of-other-days-quickstep | 3 | 4 | Piano solo |
| 34 | The Waterloo Polka (flag: cover also lists piano+cornet edition) | 1857 | D. Godfrey (arr. Bayley) | loc-american-sheet-mus-2023812016-the-waterloo-polka | 2 | 1 | Piano solo (this copy) |
| 35 | The Fire Bell: A Grand Descriptive Galop | 1857 | Edward L. Walker | loc-american-sheet-mus-2023812021-the-fire-bell-a-grand-descriptive-galop | 6 | 3 | Piano solo |
| 36 | "Zeta Psi" Galop | 1868 | Louis Davis | loc-historic-sheet-mus-2023788836-zeta-psi-galop | 6 | 0 | Piano solo |
| 37 | Sparkle Schottische (flag: scan stamped 1896, catalog says 1868) | 1868 | C. T. Lockwood | loc-historic-sheet-mus-2023789474-sparkle-schottische | 6 | 0 | Piano solo |
| 38 | "Fly Away" Galop, Op. 154 | 1866 | John M. Loretz, Jr. | loc-historic-sheet-mus-2023789484-fly-away-galop | 7 | 0 | Piano solo |
| 39 | March Scotia | 1889 | Charles Puerner | loc-historic-sheet-mus-2023790015-march-scotia | 6 | 0 | Piano solo |
| 40 | The Constance Waltz | 1889 | Louisa Morrison | loc-historic-sheet-mus-2023789830-the-constance-waltz | 8 | 0 | Piano solo |
| 41 | Soldier's Life March | 1889 | Paul Keller | loc-historic-sheet-mus-2023789302-soldier-s-life-march | 5 | 0 | Piano solo |
| 42 | General Grant's Grand March (flag: multi-edition, orig. 1862) | 1862 | E. Mack | loc-civil-war-sheet-mu-2023782255-general-grant-s-grand-march | 6 | 0 | Piano solo |
| 43 | Gavotte, Op. 29 No. 4 | 1889 | W. L. Blumenschein | loc-historic-sheet-mus-2023788585-gavotte-op-29-no-4 | 6 | 0 | Piano solo |
| 44 | Menuett | 1889 | Walter Petzet | loc-historic-sheet-mus-2023789976-menuett | 6 | 0 | Piano solo |
| 45 | Sonatina | 1889 | Geo. Philipp | loc-historic-sheet-mus-2023789977-sonatina | 5 | 0 | Piano solo |
| 46 | "Many a Time" Waltz (flag: arrangement) | 1889 | arr. Jas. J. Freeman | loc-historic-sheet-mus-2023788317-many-a-time-waltz | 4 | 0 | Piano solo |
| 47 | The Brigands March (flag: opera arrangement) | 1889 | arr. Jas. J. Freeman | loc-historic-sheet-mus-2023789900-the-brigands-march | 6 | 0 | Piano solo |
| 48 | West End Grand Military March | 1890 | John Wiegand | loc-historic-sheet-mus-2023790827-west-end-grand-military-march | 8 | 0 | Piano solo |
| 49 | General Banks' March | 1890 | T. H. Rollinson | loc-historic-sheet-mus-2023790117-general-banks-march | 7 | 0 | Piano solo |
| 50 | Floating Zephyr Waltz (flag: orig. 1878, reissued 1890) | 1878 | Pierre Latour | loc-historic-sheet-mus-2023789417-floating-zephyr-waltz | 5 | 0 | Piano solo |
| 51 | Barn-Yard Waltz | 1890 | Sep. Winner | loc-historic-sheet-mus-2023790857-barnyard-waltz | 6 | 0 | Piano solo |
| 52 | Inspiration Waltz, Op. 2 | 1890 | Flora Woog | loc-historic-sheet-mus-2023790879-inspiration-waltz-op-2 | 7 | 0 | Piano solo |
| 53 | "Somnia" Caprice (flag: opus# discrepancy) | 1890 | M. B. Richards | loc-historic-sheet-mus-2023790080-somnia-caprice | 7 | 0 | Piano solo |
| 54 | Our Governor's March (flag: archive.org mis-years as 1890, scan says 1900) | 1900 | George Stahl | loc-historic-sheet-mus-2023790361-our-governor-s-march | 6 | 0 | Piano solo |
| 55 | Favorite Mazourka | 1890 | J. N. Miller | loc-historic-sheet-mus-2023789785-favorite-mazurka | 6 | 0 | Piano solo |
| 56 | Parade March of the 22nd Regiment N.Y.S.M. (flag: orig. 1862, reissued 1890) | 1862 | F. B. Helmsmuller | loc-civil-war-sheet-mu-2023782189-parade-march-of-the-22nd-regiment-n-y-s | 6 | 0 | Piano solo |
| 57 | Dulcimer Mazurka | 1890 | Theodore Moelling | loc-historic-sheet-mus-2023789816-dulcimer-mazurka | 4 | 0 | Piano solo |
| 58 | Comrades Waltz | 1891 | Felix McGlennon (arr. L. Raymond) | loc-historic-sheet-mus-2023789690-comrades-waltz | 5 | 0 | Piano solo |
| 59 | Nestor March (TRANSCRIBED) | 1891 | T. H. Rollinson | loc-historic-sheet-mus-2023790119-nestor-march | 3 | 0 | Piano solo |
| 60 | Evening Star Polka (flag: unrelated 1848 same-titled piece exists) | 1891 | J. M. Dungan | loc-historic-sheet-mus-2023788927-evening-star-polka | 3 | 0 | Piano solo |
| 61 | Prussian Dress Parade March (flag: possible Circus Galop composer tie) | 1891 | arr. Francis Mueller, Sr. | loc-historic-sheet-mus-2023789844-prussian-dress-parade-march | 3 | 0 | Piano solo |
| 62 | Gen. Sherman's Funeral March (Basler) (flag: 3 same-titled 1891 pieces exist) | 1891 | Horace R. Basler | loc-civil-war-sheet-mu-2023782022-general-sherman-s-funeral-march | 4 | 0 | Piano solo |
| 63 | Gen. Sherman's Funeral March (Bennett) (flag: weaker on-scan date legibility) | 1891 | H. J. Bennett | loc-civil-war-sheet-mu-2023782023-gen-sherman-s-funeral-march | 4 | 0 | Piano solo |
| 64 | Mazurka, Op. 58 ("Poland") | 1891 | Franz Wald | loc-historic-sheet-mus-2023790629-mazurka-op-58 | 13 | 0 | Piano solo |
| 65 | Alma Schottische Militaire (flag: cover lists 5 editions) | 1891 | Charles A. Ware | loc-historic-sheet-mus-2023790659-alma-schottische-militaire | 6 | 0 | Piano solo |
| 66 | Grand Commencement March (year corrected: scan prints 1894, not 1892) | 1894 | Fr. Agthe | loc-historic-sheet-mus-2023788140-grand-commencement-march | ? | 0 | Piano solo |
| 67 | Bijou Waltz-Quadrille | 1892 | Frank V. Beggs | loc-historic-sheet-mus-2023788284-bijou-waltz-quadrille | 5 (pp.3-7) | 0 | Piano solo -- TRANSCRIBED 2027-01-01 |
| 68 | Tu-te Tu-te Polka (flag: dedicated to a mandolin club, scan itself is plain piano) | 1892 | S. P. Lachutar | loc-historic-sheet-mus-2023788980-tu-te-tu-te-polka | ? | 0 | Piano solo |
| 69 | 1000 Island Souvenir March (A Popular 2-Step) (flag: no on-scan copyright year) | 1893 | Frank Stuebgen | loc-historic-sheet-mus-2023790444-1000-island-souvenir-march | ? | 0 | Piano solo |
| 70 | Lady Windermere Waltzes (flag: no on-scan copyright year) | 1893 | "Joker Lewis" | loc-historic-sheet-mus-2023789454-lady-windermere-waltzes | ? | 0 | Piano solo |
| 71 | "The Evening Star" March (TRANSCRIBED; page count corrected: 5 music pages, not "?") | 1893 | F. Fanciulli | loc-historic-sheet-mus-2023788986-the-evening-star-march | 5 | 0 | Piano solo |
| 72 | Butterfly's Wooing Gavotte (TRANSCRIBED; page count corrected: 5 music pages, not "?") | 1893 | H. C. Verner | loc-historic-sheet-mus-2023790606-butterfly-s-wooing-gavotte | 5 | 0 | Piano solo |
| 73 | The Dragoons March (from "Two Marches for the Pianoforte") | 1893 | Charles Shill (arr. Geo. Lowell Tracy) | loc-historic-sheet-mus-2023789189-the-dragoons-march | ? | 0 | Piano solo |
| 74 | The Old Belfry Chimes Nocturne (flag: weak copyright-line legibility) | 1893 | H. C. Verner | loc-historic-sheet-mus-2023790608-the-old-belfry-chimes-nocturne | ? | 0 | Piano solo |
| 75 | Sounds From the Stars Nocturne (flag: isolated from a 4-piece compilation scan) | 1893 | J. Walker | loc-historic-sheet-mus-2023790638-sounds-from-the-stars-nocturne | ? | 0 | Piano solo |
| 76 | The White City Wedding March | 1894 | Newton Fitz | loc-historic-sheet-mus-2023789013-the-white-city-wedding-march | ? | 0 | Piano solo |
| 77 | "The March of the Dragons" (flag: archive.org year field says 1894, scan says 1896) | 1896 | Charles R. Stickney | loc-historic-sheet-mus-2023790381-the-march-of-the-fragons | ? | 0 | Piano solo |
| 78 | Sweet Dreamland Gavotte | 1894 | Chas. J. Richter | loc-historic-sheet-mus-2023790090-sweet-dreamland-gavotte | ? | 0 | Piano solo |
| 79 | The College March (Two Step for Piano) | 1895 | E. Park Dudley | loc-historic-sheet-mus-2023788921-college-march | ? | 0 | Piano solo |
| 80 | The Evening Leader March and Two-Step | 1895 | Geo. L. Atwater, Jr. | loc-historic-sheet-mus-2023788186-the-evening-leader-march | ? | 0 | Piano solo |
| 81 | Fort Griswold March (Two-Step) (flag: no on-scan copyright year) | 1895 | Fred C. Wight | loc-historic-sheet-mus-2023790831-the-fort-griswold-march | ? | 0 | Piano solo |
| 82 | The Roof Garden Two-Step (flag: no on-scan copyright year) | 1895 | Charles Quinn | loc-historic-sheet-mus-2023790021-the-roof-garden-two-step | ? | 0 | Piano solo |
| 83 | Arethusa Two-Step March (flag: no on-scan copyright year; cover confirms "Piano Solo" edition) | 1895 | Frank N. Mandeville | loc-historic-sheet-mus-2023789603-arethusa-march | ? | 0 | Piano solo |
| 84 | Bloomer Brigade March, or Two Step for Pianoforte (flag: no on-scan copyright year) | 1895 | F. A. Sedgwick | loc-historic-sheet-mus-2023790299-bloomer-brigade-march | ? | 0 | Piano solo |
| 85 | Over the Fence Is Out Waltz | 1896 | Horace R. Basler | loc-baseball-sheet-mus-2017570173-over-the-fence-is-out-waltz | ? | 0 | Piano solo |
| 86 | Fregoli Waltz | 1896 | Guglielmo Ricci | loc-historic-sheet-mus-2023790055-fregoli-waltz | ? | 0 | Piano solo |
| 87 | National Unity March (Dedicated to the Blue and the Gray) (flag: no on-scan copyright year) | 1896 | Launce Knight | loc-historic-sheet-mus-2023789328-national-unity-march | ? | 0 | Piano solo |
| 88 | Temple Cup March | 1896 | M. Johnson | loc-baseball-sheet-mus-2016571610-temple-cup-march | ? | 0 | Piano solo |
| 89 | The New Commander March for Pianoforte (flag: no legible numeric copyright year) | 1896 | Geo. H. Hayes | loc-historic-sheet-mus-2023789114-the-new-commander-march | ? | 0 | Piano solo |
| 90 | The Mora March (flag: no on-scan copyright year) | 1896 | Charles Miller | loc-historic-sheet-mus-2023789784-the-mora-march | ? | 0 | Piano solo |
| 91 | Western League March | 1896 | John Lipman | loc-baseball-sheet-mus-2017570169-western-league-march | ? | 0 | Piano solo |
| 92 | Valse Hungarienne ("The Fischer Lied Waltz") (flag: no on-scan copyright year) | 1896 | Stocks Hammond, Mus. Doc. | loc-historic-sheet-mus-2023789087-fischerlied-waltz | ? | 0 | Piano solo |
| 93 | Washington Monument March, Two-Step | 1897 | F. P. Ulrich | loc-historic-sheet-mus-2023790571-washington-monument-march | ? | 0 | Piano solo |
| 94 | The Winning Side March and Two Step (flag: no on-scan copyright year) | 1897 | Carrie H. Pratt | loc-historic-sheet-mus-2023789999-the-winning-side-march-and-two-step | ? | 0 | Piano solo |
| 95 | Bouquet Waltz, Op. 8 No. 2 (from "Three Little Piano Pieces") | 1897 | Le Orth | loc-historic-sheet-mus-2023789923-bouquet-waltz-op-8-no-2 | ? | 0 | Piano solo |
| 96 | Munyon's Grand March (flag: no legible numeric copyright year) | 1897 | Bart. E. Grady | loc-historic-sheet-mus-2023788409-munyon-s-grand-march | ? | 0 | Piano solo |
| 97 | Fitzhugh Lee's March for Pianoforte (flag: no on-scan copyright year) | 1898 | E. H. Bailey | loc-historic-sheet-mus-2023788209-fitzhugh-lee-s-march | ? | 0 | Piano solo |
| 98 | Admiral Sampson's Victory March | 1898 | Geo. Maywood | loc-historic-sheet-mus-2023789676-admiral-sampson-s-victory-march | ? | 0 | Piano solo |
| 99 | Manila Quickstep (flag: Bromo-Seltzer advertising giveaway publication) | 1899 | Carl Stauffer | loc-historic-sheet-mus-2023790365-the-manila-quickstep | ? | 0 | Piano solo |
| 100 | Lewis and Clark Exposition March (flag: likely bundles more than one piece, needs isolation) | 1905 | F. A. Young | loc-historic-sheet-mus-2023790910-lewis-and-clark-exposition-march | ? | 0 | Piano solo |
| 101 | Idalia March, Op. 193 | 1892 | C. M. Arthur | loc-historic-sheet-mus-2023788176-idalia-march-op-193 | ? | 0 | Piano solo |
| 102 | Mogador Waltz (flag: cover also lists orchestra/septett/band editions) | 1892 | W. A. Elkin | loc-historic-sheet-mus-2023788950-mogador-waltz | ? | 0 | Piano solo |
| 103 | Maraquita Waltz, Op. 30 | 1892 | Edward J. Finck | loc-historic-sheet-mus-2023789008-maraquita-waltz-op-30 | ? | 0 | Piano solo |
| 104 | World's Fair March (flag: 2 same-theme 1892/93 marches by other composers exist, one recorded) | 1892 | Miska Horvath | loc-historic-sheet-mus-2023789236-world-s-fair-march | ? | 0 | Piano solo |
| 105 | Silver Wedding March (flag: unrelated same-titled 1871 Mack piece exists) | 1892 | G. Katzenberger | loc-historic-sheet-mus-2023789298-silver-wedding-march | ? | 0 | Piano solo |
| 106 | English Blonde Polka (flag: 2nd of a 6-piece "World's Fair" teaching set) | 1892 | Henry Lamb | loc-historic-sheet-mus-2023789383-english-blonde-polka | ? | 0 | Piano solo |
| 107 | Columbus Galop, Op. 251 (flag: on-scan copyright text too blurred to transcribe) | 1892 | S. Markstein | loc-historic-sheet-mus-2023789621-columbus-galop-op-251 | ? | 0 | Piano solo |
| 108 | Columbus Grand March (flag: World's-Fair themed, confirmed NOT in the 2018 commercial album) | 1892 | A. Mirault | loc-historic-sheet-mus-2023789811-columbus-grand-march | ? | 0 | Piano solo |
| 109 | Mazurka Characteristic ("A Kirmess in Tyrol"), No. 31 (flag: composer surname only, possible A. Muller tie) | 1892 | Müller | loc-historic-sheet-mus-2023789846-mazurka-characteristic | ? | 0 | Piano solo |
| 110 | Feu-Follet Gavotte, Op. 6 | 1892 | Fendall S. Pegram | loc-historic-sheet-mus-2023789957-feu-follt-gavotte-op-6 | ? | 0 | Piano solo |
| 111 | The Columbus Historical March (flag: cover says 1892, music page says 1893 -- logged under 1893) | 1893 | Homer Tourjée (arr. S. L. Swett) | loc-historic-sheet-mus-2023790536-the-columbus-historical-march | ? | 0 | Piano solo |
| 112 | The "I Will" March | 1892 | Franz Wald | loc-historic-sheet-mus-2023790628-the-i-will-march | ? | 0 | Piano solo |
| 113 | Tiddlewinks (Waltz) (flag: 1 of 4 pieces in a no-octaves teaching set) | 1892 | C. A. White | loc-historic-sheet-mus-2023790800-tiddlewinks-waltz | ? | 0 | Piano solo |
| 114 | Little Wah Sid March (March Characteristique, Two Step) (flag: cover also lists orchestra/mandolin/band editions) | 1896 | Henry J. Lautz | loc-historic-sheet-mus-2023789424-little-wah-sid-march | ? | 0 | Piano solo |
| 115 | Thomas Sharkey's Triumphant March | 1896 | H. W. Petrie | loc-historic-sheet-mus-2023789974-thomas-sharkey-s-triumphant-march | ? | 0 | Piano solo |
| 116 | "16 to 1" March (Famous Two-Step) | 1896 | Max Schimeck | loc-historic-sheet-mus-2023790233-16-to-1-march | ? | 0 | Piano solo |
| 117 | McKinley's Republican Victory March (flag: unrelated same-titled 1897 Levy Collection piece exists) | 1896 | Geo. Schleiffarth | loc-historic-sheet-mus-2023790237-mckinley-s-republican-victory-march | ? | 0 | Piano solo |
| 118 | Delta Upsilon (March and Two-Step) | 1896 | Harry Lee Shafer (arr. H. Engelmann) | loc-historic-sheet-mus-2023790307-delta-upsilon-march | ? | 0 | Piano solo |
| 119 | The Boston Traveler Polka March | 1896 | George Lowell Tracy | loc-historic-sheet-mus-2023790540-the-boston-traveler-march | ? | 0 | Piano solo |
| 120 | Labor Day Parade March (flag: unrelated same-titled 1893 Stein piece exists) | 1896 | H. C. Verner | loc-historic-sheet-mus-2023790607-labor-day-parade-march | ? | 0 | Piano solo |
| 121 | The Betrothal March (flag: unrelated same-titled 1917 Engelmann piece exists) | 1896 | Frederic H. Watson | loc-historic-sheet-mus-2023790677-the-betrothal-march | ? | 0 | Piano solo |
| 122 | No. 13 School Grand March (flag: cover says 1895, music page says 1896 -- logged under 1896) | 1896 | Marie E. Whiting | loc-historic-sheet-mus-2023790810-number-13-school-grand-march | ? | 0 | Piano solo |

**191 verified candidates as of the 2027-01-01 1896-sweep continuation** (numbering now runs #1-191 continuously, though earlier sections use a compact table format for some ranges rather than individual `## N.` headings -- this total count line was stale at "122" before this update and should be re-verified by direct count, not trusted from memory, on any future edit). Plus Arion's Carnival March, The Target Galop, Crown of Roses Waltz, Menuet Lyrique Op.37 No.1, Jadassohn's Fandango und Menuett, Bryan's Democratic Success March, Columbus/World's Fair Grand March (Drayton, recorded 2018), and The Girl of '99 (Zickel, recorded by Harold Lopez-Nussa) rejected/flagged as caution cases, plus 70+ further items evaluated and bypassed/rejected for compilation, instrumentation-mismatch, recording-exists, sensitive-content, or wrong-content reasons -- see `search-log.csv` for the full dedup log of every item opened across the 1852-1897 systematic sweep.

### 2027-01-01 addition (#101-122): exhaustive-pagination tool (scrape.php) sweep of 1892-1896

A new tool (`ocr/search_archive_by_year.py`) was built this pass after discovering the prior `advancedsearch.php?q=<year>+sheet+music` technique (used for #39-100 above) was silently broken: its `start=` pagination parameter returns the identical first page no matter what `start` is set to, so only the first ~200 of each year's 500+ raw hits were ever actually examined. The new tool uses archive.org's `scrape.php` cursor-based bulk endpoint instead, which genuinely walks every result, and pre-filters titles against an instrumental-genre keyword regex before any manual review.

**Key finding: this technique has a hard floor after 1892.** Querying `<year> sheet music` for 1892 returns a genuinely large, year-specific pool (592 raw hits, 56 after filtering). But querying the identical technique for EVERY year from 1893 through at least 1915 returns an IDENTICAL 160-192-item pool dominated by 1896-dated items (confirmed by comparing the `year` field of every result, not just titles) -- archive.org's relevance ranking for this broad query appears to plateau on the same generic "sheet music" match set once the literal year digit stops meaningfully narrowing results. This is NOT a bug in the new tool; it is a genuine limitation of the `<year> sheet music` full-text query style itself for years where this specific phrase isn't richly attested. **Future sweeps of 1893-1928 should use a different query strategy** (e.g., fielded `year:YYYY` combined with a genre term inside a narrower collection, or iterating specific LOC collection prefixes directly) rather than repeating this same broad phrase query, which will just keep returning the same already-examined 1896 pool.

Despite the floor, the 1892 pool (56 filtered items, 31 genuinely year=1892) and the 1896 floor-pool (16 items) were both real and mostly unexamined by prior passes -- opening every new item found 21 new candidates (#101-122) and 3 explicit rejections/bypasses (Columbus/World's Fair Grand March by Drayton: has a real 2018 commercial recording; Polka Rondo: banjo duet, not piano; The Girl of '99: has real modern pianist recordings). Two further items corrected a prior log entry's misread copyright year (Grand Commencement March: 1894, not 1892) and caught two genuine cover-vs-music-page date splits (Columbus Historical March: cover 1892/music 1893; No. 13 School Grand March: cover 1895/music 1896), both independently corroborated by secondary sources. Several same-titled-but-different pieces were flagged to prevent future conflation (two different "Labor Day Parade March"es, two different "Betrothal March"es, two different "Columbus Galop"s, etc.) -- this pattern of accidental title reuse across publishers/decades is now common enough in this project's findings to warrant extra care on every new "same title" match.

**Remaining gap:** 1893-1895 and 1897-1928 were surveyed with this tool but, per the floor-pool finding above, yielded no items genuinely distinct from 1892/1896 (all candidates found this pass are dated 1892, 1893, or 1896). A genuine sweep of 1893-1895 and 1897-1928 still needs a different search technique -- this is the single largest remaining gap for a future pass.

### 2027-01-01 addition (#66-100): 1892-1905 sweep, "year + sheet music" broad search continued

Continuing the same `advancedsearch.php?q=<year>+sheet+music` technique for
every year 1892 through 1905 (the next unswept range after 1891). A broad
query per year, filtered to `loc-*`-prefixed items whose own `year` field
matched and whose title hit an instrumental-genre keyword, returned 67 raw
hits across the 14 years (supply visibly thinning from ~8-11 hits/year in
the early 1890s down to 1-4 hits/year by 1900-1905, confirming the prior
pass's prediction that the `loc-historic-sheet-mus-*`/`loc-civil-war-sheet-mu-*`
collections taper off after 1900). 65 of the 67 were downloaded (cover +
one music page each, composited and vision-checked); 49 were actually
opened and judged this pass, yielding 35 new candidates (#66-100) and 7
explicit rejections/bypasses logged in `search-log.csv` (a vocal guitar
arrangement mis-keyworded as instrumental, a reprint of John Field's
famous already-widely-recorded Nocturnes, a Jadassohn piece by a composer
with real modern commercial recordings, a Sousa four-hands "Primo" part
(plus Sousa's general fame), two items with minstrel-show content ties
bypassed on sensitivity grounds independent of their PD/instrumentation
status, a band-only arrangement with no piano-solo edition, and an
ambiguous multi-composer compilation cover that couldn't be attributed
from the sampled pages). The remaining ~18 raw hits not yet opened (mostly
thin single-digit-per-year tails in 1900-1905) are the residue still open
for a future pass. New finds worth calling out: three genuine **baseball
history** pieces (#85 Over the Fence Is Out Waltz, #88 Temple Cup March,
#91 Western League March, all from LOC's own "Baseball Americana"
collection and all confirmed zero-recording obscure); two Spanish-American
War naval/military pieces (#97 Fitzhugh Lee's March, #98 Admiral Sampson's
Victory March); and #99 Manila Quickstep, an unusual advertising giveaway
distributed free inside an Emerson Drug Co. "Bromo-Seltzer" promotional
songbook rather than sold commercially. Detailed per-piece notes (exact
printed copyright text seen, PD/instrumentation caveats, flag reasoning)
are recorded in each row's `search-log.csv` entry, not duplicated here.

### 2027-01-01 addition (#39-57): "year + sheet music" broad-search sweep, 1889-1890 complete

Per Lewis's instruction, items #39-57 come from a NEW search technique: querying archive.org directly for `<year> sheet music` (via `archive.org/advancedsearch.php`) rather than restricting to the `hessel-digital-library` collection alone. This surfaces items across ALL of archive.org's collections that carry a given year, including new collection prefixes not seen in the earlier sweep (`loc-civil-war-sheet-mu-*`, `loc-baseball-sheet-mus-*`, `musihas-*`/`musbaseball-*` internal page-naming). 1889 and 1890 are now fully swept with every instrumental-sounding hit opened and vision-checked (both candidates and rejects logged in `search-log.csv`); 1891 onward (through the ~1923-1928 safely-PD range) remains to be swept in future passes. Two items found via this sweep turned out to be mis-dated by archive.org's own year field once the scan itself was read (Our Governor's March is really 1900, not 1890) -- a reminder that this project's "check the scan, not the metadata" rule applies just as much to the new search technique as to the old collection-based one.

### 2027-01-01 addition (#58-65): 1891 fully swept; 1892-1928 surveyed but not yet opened

Continuing the same `advancedsearch.php?q=<year>+sheet+music` technique into 1891 onward. **1891 is now fully swept**: every `loc-*`-prefixed item whose own `year` field equals 1891 and whose title matched an instrumental-genre keyword (march/galop/polka/schottische/waltz/quickstep/mazurka/gavotte/menuet/caprice/etc., excluding obvious vocal-song titles) was opened and vision-checked on both cover and at least one music page (14 items opened total: 8 promoted as #58-65, 1 rejected for having a real modern commercial recording, 2 rejected for instrumentation/content mismatch, and 2 flagged as caution/not-promoted pending disambiguation from same-titled pieces with confirmed modern recordings -- all 14 logged in `search-log.csv`). This pass also surfaced a THIRD "confirm no existing recording" catch beyond the project's usual PD/instrumentation traps: Noskowski's "Menuet Lyrique" is cleanly PD and piano-solo, but a real Presto Music commercial recording exists, so it was rejected purely on the "nobody alive has heard this" criterion -- the first time this specific rejection reason has been needed in this document.

**1892 through 1928 were surveyed (archive.org queried, candidate lists generated and saved) but NOT yet opened/vision-checked** -- this is the single largest remaining gap for a future pass. A quick broad query per year (`<year> sheet music`, filtered to `loc-*`-prefixed items with a matching `year` field and an instrumental-genre title) found a rapidly thinning supply of LOC-collection hits as the years advance past 1899 (roughly 14-27 raw hits/year through the 1890s, dropping to single digits by the early 1900s and near-zero by the early 1920s) -- the `loc-historic-sheet-mus-*`/`loc-civil-war-sheet-mu-*` collections that have supplied nearly every candidate in this document so far appear to taper off after about 1900-1910, meaning later years will likely need to lean on other archive.org collection prefixes (`hdl-levy-*` Levy Sheet Music Collection, `driscoll_*`, `SM0*`, `b10*`/`b103*` internal catalog IDs, etc.) not yet vetted for this project's proven cover+page-image access pattern. A full run of the 1848 gap-check requested in this task's scope was not reached this pass -- see the final summary for the complete list of what remains.

### 2027-01-01 addition (#28-38): 1852-1868 sweep, Hessel Digital Library collection

Items #1-27 above came from a 1870-1888 year-by-year sweep of the same
archive.org collection (`hessel-digital-library`, mirroring LOC's "Music for
the Nation"/"Civil War Sheet Music"/historic-sheet-music sub-collections,
identifier prefixes `loc-american-sheet-mus-*` and `loc-historic-sheet-mus-*`).
This pass extended the sweep **earlier**, into the 1852-1868 range, which had
not yet been searched. All 11 new candidates (#28-38) were opened and
vision-inspected directly (both cover and at least one music page), cross-
checked against archive.org's view-count API, and cross-checked against LOC's
own catalog record / IMSLP / HathiTrust / Sheet Music Plus for an independent
second confirmation of date and instrumentation, per this project's two-source
PD-verification standard. One additional item from this same sweep (The Target
Galop, 1853) is logged as a caution case rather than promoted, for the same
reason Clicquot Galop (#4) is flagged -- see its write-up above.

### 2027-01-01 continuation: 1899 swept (#243-258), 27 items opened (16 promoted/cautioned, 11 rejected/bypassed)

Continuing directly from the prior pass's own note ("1898-1928 remain to be swept... pool sizes... 1899:30... re-verified fresh for 1898-1901 this pass... 35/27/12/12 genuine sheet-music candidates respectively still queued for vision-checking" -- the 1898 portion of that queue was fully vetted in the separate #217-242 continuation above; this continuation picks up the still-open **1899** portion). Re-ran `ocr/search_archive_by_year_fielded.py 1899` fresh (782 raw hits, 30 pass the instrumental-genre filter, 27 not already in `search-log.csv` by identifier), downloaded cover + interior page(s) for all 27, and vision-checked every one (cover at minimum, interior music page for every item not rejected on cover alone). Result: **16 promoted as #243-258** (14 plain `candidate`, 2 `caution`), 6 explicit `rejected` (2 bundled-compilation, 2 sensitive-content, 2 composer-fame -- with real overlap: Victor Herbert accounts for 2 of the compilation rejections, Ed. B. Claypoole's piece was rejected on both fame AND sensitivity grounds simultaneously), and 2 `bypassed` pending further work (one likely instrumentation mismatch not fully confirmed, one promising candidate whose actual music page wasn't locatable within this pass's scan-page budget -- see `search-log.csv` for both).

Notable finds this pass: a genuine **metadata-year correction** (Bryan and Sewall Grand March, #245, is dated 1899 in archive.org's own field only because it was reprinted inside a September 1899 sheet-music weekly periodical -- the scan's own printed copyright notice reads 1896, and it is logged/promoted under that true year, per this project's standing "check the scan, not the metadata" rule, now caught a second time after the 1890 Our Governor's March case); a **golf-themed** two-step (#244, a genre this project hasn't touched); a **corporate-commission** curiosity (#247, The Studebaker Grand March, published exclusively for the Studebaker Bros. wagon/early-automobile company); continuing college-sports (#248, J.H.U. Lacrosse) and Spanish-American War/Philippine-American War clusters (#246, #249, #251, #253) already well-represented in prior sweeps; and a **proto-automobile** cover image (#254, The Belle of 1900 Waltz) distinct from every prior cover theme logged. Two items were promoted only WITH CAUTION for real but non-disqualifying composer-fame risk (#257 Frederic Knight Logan, later famous for "Missouri Waltz"; #258 Sol Bloom, a well-documented public figure as 1893 World's Fair impresario and later U.S. Congressman, though the cover's billed "composer" Leo Manfried turned out on inspection to be only the arranger).

This pass also re-confirmed the now-familiar rejection patterns from every prior 1890s sweep: bundled "Selections for Piano from..." opera/comic-opera compilation covers (2 instances, both Victor Herbert -- composer fame doubles up with the compilation reason here), standalone multi-piece "teaching set" compilations (2 instances, both unrelated to any famous composer, rejected on compilation grounds alone), and explicit minstrel-caricature/"Ethiopian"-genre cover art bypassed on sensitivity grounds regardless of PD/instrumentation status (3 instances, including one 13-title bundled collection that was both a compilation AND carried sensitive imagery).

**1899 is now fully swept per this query/filter combination.** **1900-1928 remain open** -- per the prior pass's pool-size table (1900:16, 1901:42, 1902:65, 1903:31, 1904:116, 1905:68, 1906:58, 1907:52, 1908:117, 1909:74, 1910:90, 1911:94, 1912:86, 1913:50, 1914:49, 1915:80, 1916:53, 1917:50, 1918:44, 1919:23, 1920:15, 1921:18, 1922:35, 1923:64, 1924:34, 1925:5, 1926:0, 1927:1, 1928:4), **1900 (16 raw filtered hits) is the natural next year to sweep** -- a small, fast pool to fully clear before tackling the much larger 1902+ years. A future pass should also circle back to the two `bypassed`-pending-further-work items from this pass (Army and Navy Autograph's actual music page, and A Georgia Camp Fire's real music page buried among ad-page interleaving) before moving on, since both are quick, already-located follow-ups rather than fresh searches.

## Recommendation: what to transcribe next

**Two of the three baseball pieces from the 1892-1905 sweep (#85 Over the Fence Is Out Waltz, #88 Temple Cup March) were transcribed and published live during this same 2027-01-01 session** -- see `interpretations/over-the-fence-is-out-waltz/` and `interpretations/temple-cup-march/`. **#91 Western League March remains the natural next pick** to complete the baseball trio: same LOC "Baseball Americana" collection, same clean self-contained-piano-solo profile as its two now-shipped siblings.

**Circus galop (1878, Francis Mueller)** remains the standing top recommendation from the original pass — it is the single most on-theme title available (an actual period piece literally called "Circus Galop," not a modern-era piece of the same name), the scan is clean and high-contrast, the edition is unambiguously public domain, and it currently has zero recorded archive.org views, meaning essentially nobody has looked at this specific digitization since it went up. It keeps Forgotten Staves squarely in the same carnival/circus-organ idiom as Argus Galop while being a different composer and publisher, so it won't feel repetitive. The only wrinkle is that the scanned print bundles five short pieces together — the transcription pass will need to isolate the "Circus Galop" movement's page range from the other four (Lily Polka, Midnight Polka, Twilight Schottische, Naiad Queen Waltz), all of which could become quick follow-on candidates from the very same scan.

**New top pick from the 1892-1905 sweep: the three baseball pieces (#85 Over the Fence Is Out Waltz, #88 Temple Cup March, #91 Western League March).** All three are clean, single, self-contained piano solos (no bundling/isolation needed), all carry explicit on-scan copyright years, all are confirmed zero-recording obscure, and all come from LOC's own "Baseball Americana" collection -- a genre the project hasn't touched yet, distinct from the circus/carnival/galop idiom of prior picks, and a good occasion to start threading a light "historical curio" angle (early baseball rules/leagues) alongside the dance-music focus.

**Prior top pick from the 1870-1891 sweep: Devil's Blast Galop (1880, H. B. Hart, #22).** It is a clean, fully-confirmed piano solo (unlike several compilation/duet traps found alongside it), unambiguously public domain, zero views, completely unfound anywhere on the web, and -- unlike most of the other candidates here, which are generic dance-title galops -- it has a genuinely striking, on-brand cover illustration (a devil blowing a trumpet) that fits the project's carnival/circus-adjacent aesthetic even better than some of the literal "circus"/"carnival" titles already logged. It is also a single, self-contained piece (no bundled multi-piece isolation needed, unlike Circus Galop), making it a faster, lower-friction next transcription if the project wants a quick win before tackling the bundled Circus Galop set.

---

## 2027-01-01 addition: four targeted research threads (Civil War 1861-65, waltz/schottische, women composers, three named searches)

Per Lewis's explicit request, this pass did NOT continue the chronological
year sweep. Instead it ran a fielded `year:1861..1865 AND collection:(...)`
query (see `ocr/search_archive_by_year_fielded.py`'s own note: the plain
query returned an absurd 6562-item `numFound` for 1861 because
`hessel-digital-library` alone carries that many 1861-dated items of every
kind; adding a `title:(march OR galop OR polka OR waltz OR schottische OR
...)` clause into the same fielded query, run directly against
`advancedsearch.php`, narrowed each year to 117-148 real hits), filtered
against `search-log.csv` for already-evaluated items, and restricted to
genuine sheet-music collection prefixes (`loc-civil-war-sheet-mu-*`,
`loc-historic-sheet-mus-*`, `loc-american-sheet-mus-*`, `hdl-levy-*` --
excluding `loc-broadsides-ephemer-*`, `loc-civil-war-maps-*`,
`loc-liljenquist-civil-*`, `loc-brady-handy-*`, `loc-stereograph-cards-*`,
which all matched on the word "March" as a calendar month, not a genre).
554 genuinely new, unevaluated items turned up this way across 1861-1865;
a representative sample weighted toward waltzes and schottisches (this
pass's second priority) was opened and vision-checked. **Women composers
were checked FIRST, per the task's own instruction**: of the 39 pieces
currently in `catalog.json` (published pieces, not candidates), exactly
**2 have a clearly female composer** -- Phebe A. Little (river-side-schottische)
and Vienna Demorest (light-fantastic-galop, confirmed via LOC's own
`Demorest, W. Vienna J.` contributor credit on a same-year, same-publisher
companion piece -- "Vienna" here is a given name, Vienna Willamina Demorest
Gano, 1847-1913, not a misattributed place name). 2/39 is low, so this pass
also deliberately sought more; see #260-261 below, both found via the same
Civil War-era sweep.

### 1861-1865 Civil War-era sweep: 6 promoted (#259-264), all also waltz or schottische

All 6 were opened and vision-checked (cover + at least one interior music
page), cross-checked against archive.org's view-count API (all showed
0 all-time views / `have_data: false`) and a web search for any existing
recording.

## 259. Confederate Schottisch (1861)

- **Archive.org ID:** `hdl-levy-094-019`
- **URL:** https://archive.org/details/hdl-levy-094-019
- **Composer:** F. Southgate
- **Publisher/Year:** Baltimore, Henry McCaffrey, 1861 (confirmed via LOC's own catalog record, `loc.gov/item/ihas.200000699`, which dates this specific item 1861; this on-scan cover itself carries no legible printed year, so PD status rests on the LOC catalog date plus the clearly-1861-context dedication -- "To the Ladies of the Confederacy" -- flagged explicitly since it's a slightly weaker evidence chain than an on-scan printed notice).
- **PD status:** Pre-1929 via LOC catalog date; comfortably outside any remaining term either way given the subject matter dates it to the Civil War.
- **Instrumentation:** Piano solo, confirmed on the interior music page (clean 2-staff notation, Introduction-Schottisch-Trio form, "Fine" ending).
- **Scan quality:** Clean, ornate engraved title-page lettering ("CONFEDERATE SCHOTTISCH"), ribbon banner reading "To the Ladies of the Confederacy."
- **Obscurity:** 0 all-time views. Web search found only LOC/FSU/library catalog listings of this and Southgate's other McCaffrey-published schottisches (Keepsake Schottisch, Cora Schottisch) -- a separate IMSLP article exists (category "Scores from Duke University") hosting a scanned score, but no recording or synthesized performance was found there or anywhere else, unlike the "Contraband" Schottische below.
- **Why interesting:** A genuine Confederate-side piece (most of this project's existing Civil War-adjacent candidates, e.g. General Grant's Grand March #42, lean Union) -- balances that tilt, and the dedication line is a direct, unambiguous period artifact of Confederate civilian culture.

---

## 260. Loyal Schottische (1864)

- **Archive.org ID:** `loc-civil-war-sheet-mu-2023781995-loyal-schottische`
- **URL:** https://archive.org/details/loc-civil-war-sheet-mu-2023781995-loyal-schottische
- **Composer:** Jennie Abbey
- **Publisher/Year:** Philadelphia, J. Marsh, 1102 Chestnut St.; "Ent'd according to Act of Congress A.D. 1864 by J. Marsh in the Clerk's Office of the District Court for the Eastern Dist. of Penn'a" printed on the cover.
- **PD status:** Unambiguous, explicit 1864 on-scan notice.
- **Instrumentation:** Piano solo, confirmed on the interior music page (4-flat key signature, clean 2-staff notation, "Loyal Schot." printed at the foot).
- **Scan quality:** Clean, ornate calligraphic title-page engraving, dedicated "To Miss Lizzie A. Martin."
- **Obscurity:** 0 all-time views. Web search found only LOC catalog/migration records (Performing Arts Encyclopedia Database, "Songs of America," Civil War Sheet Music Collection) -- no recordings, IMSLP entry, or discussion.
- **Why interesting:** **Female composer** -- directly addresses this pass's women-composer thread. "Jennie Abbey" was not found with any other catalogued works in this search, making her (like Phebe A. Little and Vienna Demorest before her) a genuinely obscure named woman composer rather than a pseudonym or arranger credit.

---

## 261. Major Anderson's Waltz (1861)

- **Archive.org ID:** `loc-civil-war-sheet-mu-2023782334-major-anderson-s-waltz`
- **URL:** https://archive.org/details/loc-civil-war-sheet-mu-2023782334-major-anderson-s-waltz
- **Composer:** Mrs. S. W. Powell
- **Publisher/Year:** Chicago, H. M. Higgins, 117 Randolph St.; "Entered according to Act of Congress A.D. 1861 by H.M. Higgins..." printed on the cover, plus a handwritten "Filed May 7th 1861" note and a Library copyright-office stamp dated "July 3 1862" (the later stamp is a registration/deposit artifact, not the composition date -- flagged per this project's "check the scan, don't round to metadata" rule, same pattern as Sparkle Schottische #37 and General Grant's Grand March #42).
- **PD status:** Unambiguous, 1861.
- **Instrumentation:** Piano solo, confirmed on the interior music page (clean 2-staff notation, "Fine" ending).
- **Scan quality:** Clean, ornate engraved title lettering with an illustrated coastal-fort/cannon vignette.
- **Obscurity:** 0 all-time views. Web search found only LOC/Levy Collection catalog listings -- no recordings, IMSLP entry, or discussion.
- **Why interesting:** **Female composer** -- second new women-composer find this pass. Named for Major Robert Anderson, commander of the Union garrison at Fort Sumter in April 1861 -- a direct, named tie to the single most famous opening event of the Civil War, composed and published the same year it happened.

---

## 262. The Southern States Waltz (1863)

- **Archive.org ID:** `loc-civil-war-sheet-mu-2023782567-the-southern-states-waltz`
- **URL:** https://archive.org/details/loc-civil-war-sheet-mu-2023782567-the-southern-states-waltz
- **Composer/arranger:** Joseph Jimenes ("Arranged for the Piano")
- **Publisher/Year:** New Orleans, Louis Grunewald, 26 Chartres St.; "Entered according to act of Congress, by L. Grunewald, in the year 1863, in the Clerk's office of the District Court for the District of Louisiana" printed on the cover.
- **PD status:** Unambiguous, 1863.
- **Instrumentation:** Piano solo, confirmed on the interior music page (clean 2-staff notation, first/second endings).
- **Scan quality:** Clean, ornate engraved border, legible throughout.
- **Obscurity:** 0 all-time views. Web search found no recordings, IMSLP entry, or discussion of this specific piece (search noise only surfaced an unrelated 20th-century conjunto accordionist also named Jimenez/Jimenes).
- **Why interesting:** A Confederate-published (New Orleans, 1863, before the city's 1862 occupation complicates the usual reading -- worth noting Grunewald continued operating under Union occupation) waltz explicitly titled for the Confederacy as a whole, a second Confederate-side candidate alongside #259.
- **ATTEMPTED 2027-01-02, NOT SHIPPED (see search-log.csv for full detail):** Vision-confirmed real structure is 3 printed music pages (002-004.jpg), Moderato Introduction (D major, 2 sharps, 3/4) then Allegro Valse, a multi-strain form with THREE separate 1st/2nd-ending repeat pairs (end of page 002, partway down page 003, partway down page 004), ending in a plain double barline with a fermata chord and NO repeat dots. Audiveris logged blanket "No target duration" warnings on every system of every page; a combine attempt found 20 of 73 measures (27.4%) completely silent in the raw OMR export where the scan clearly shows continuous music -- a measure-dropout defect (Circus Galop/Argus Galop class), not a disclosable duration-imbalance backlog like Over the Fence Is Out Waltz. Needs full hand/vision re-transcription or Astra escalation, not an OMR-first pass.

---

## 263. Sounds from Fort Delaware, Grand Waltz (1863, deposited 1864)

- **Archive.org ID:** `loc-civil-war-sheet-mu-2023782443-sounds-from-fort-delaware-grand-waltz`
- **URL:** https://archive.org/details/loc-civil-war-sheet-mu-2023782443-sounds-from-fort-delaware-grand-waltz
- **Composer:** T. M. Todd
- **Publisher/Year:** Philadelphia, Lee & Walker, 722 Chestnut St.; cover annotated "Deposited May 21st/63" and stamped "COPYRIGHT Jan 21 1864 LIBRARY."
- **PD status:** Unambiguous either way (1863 deposit or 1864 stamp, both comfortably pre-1929).
- **Instrumentation:** "Composed for the Piano," confirmed on the interior music page (clean 2-staff notation, trill ornaments, octave markings).
- **Scan quality:** Clean; cover is a photographic-style lithograph of the actual fort.
- **Obscurity:** 0 all-time views on this mirror. A modern Sheet Music Plus digital reprint (PDF sale, not a recording) and a Fort Delaware Cornet Band living-history group's own page about the piece's history were found -- no actual recording or performance audio anywhere, so this is logged honestly as "has some modern print/historical-society presence, no performance" rather than a clean zero-presence case.
- **Why interesting:** T. M. Todd was the real principal musician/cornetist of the Fort Delaware Cornet Band (a Union POW-camp garrison band on Pea Patch Island, Delaware) and -- per the Fort Delaware Cornet Band's own history page -- a relative of Mary Todd Lincoln. A genuine, documented historical figure's only known piano composition, dedicated to his own battery commander (Major H.S. Burton).

---

## 264. Signal Corps Schottische (1863)

- **Archive.org ID:** `loc-civil-war-sheet-mu-2023782535-signal-corps-schottische`
- **URL:** https://archive.org/details/loc-civil-war-sheet-mu-2023782535-signal-corps-schottische
- **Composer:** Mason M. Bunow
- **Publisher/Year:** Augusta, GA, Blackmar & Bro., 199 Broad St.; "Entered according to act of Congress A.D. 1863 by Blackmar & Bro. in the office of the S.D. Dist. Court for the Southern D. of Georgia" printed on the cover.
- **PD status:** Unambiguous, 1863.
- **Instrumentation:** "For Piano Forte," confirmed on the interior music page (clean 2-staff notation, D.C. ending).
- **Scan quality:** Clean, ornate calligraphic title-page engraving.
- **Obscurity:** 0 all-time views on this mirror. Widely catalogued (Levy Collection, FSU Confederate Sheet Music Collection) but no recording, IMSLP entry, or performance found anywhere.
- **Why interesting:** A third Confederate-side piece this pass (alongside #259, #262), dedicated to a named Confederate Signal Corps lieutenant (Emmett F. Ruffin) -- a genuinely obscure branch-specific military dedication distinct from the many generic "Grand March" dedications already logged.

---

### Caution case (not promoted): The "Contraband" Schottische (1861)

- **Archive.org ID:** `hdl-levy-091-069` (also logged as `hdl-levy-091-070`, a "New Edition")
- **Composer:** Sep. Winner (already a catalog composer via Key West March/Madge's Polka, #21-22, and Barn-Yard Waltz, #51)
- **Why flagged rather than promoted:** Piano solo, confirmed PD (1861, Lee & Walker, dedicated to Maj. Gen. B.F. Butler, whose "contraband" policy toward escaped enslaved people the title directly references). Two real, separate reasons this fails the project's usual bar: (1) the cover art is an explicit minstrel-style racial caricature (enslaved men and boys depicted falling down stairs as Butler watches), the same sensitivity class this project has bypassed in prior sweeps rather than transcribed; (2) unlike every other candidate in this document, it is NOT "essentially unheard" -- IMSLP hosts both the score AND a synthesized MIDI performance (uploaded 2024 by a named IMSLP contributor, CC BY 4.0), plus a second independent synthesized MIDI at `dirkncl.github.io/pdmusic_org`. Logging this explicitly (with its archive.org/IMSLP/MIDI trail) rather than silently omitting it, per this project's "log everything evaluated" rule -- but not promoting it.

---

## 265. Flour City March (1870) -- owner-requested search: Phebe A. Little's other piece

Direct answer to the owner's specific question: **yes, it exists.** Phebe A.
Little (composer of River-side Schottische, #8, already transcribed and
published) wrote a second piece, "Flour City March," published the same
year by the same Rochester, NY publisher. River-side Schottische's own
cover line ("Author of Flour City March") already implied this, and it is
now directly confirmed and located.

- **Archive.org ID:** `hdl-levy-033-067`
- **URL:** https://archive.org/details/hdl-levy-033-067
- **Composer:** Phebe A. Little ("Author of the River Side Schottisch" -- printed directly on this piece's own cover, explicitly cross-referencing River-side Schottische)
- **Publisher/Year:** Rochester, NY, Joseph P. Shaw, 43 State St. (same publisher as River-side Schottische); "Entered according to Act of Congress A.D. 1870 by Jos. P. Shaw in the Clerk's Office of the U.S. District Court for the Northern District of New York" printed on the cover.
- **PD status:** Unambiguous, 1870.
- **Instrumentation:** "For the Piano," confirmed on the interior music page (clean 2-staff notation, bass-clef melody opening, first/second endings, "con espressione"/"rall." expression markings).
- **Pages:** 6 (1 title page + 5 music/ad pages per archive.org's own file listing: 01-05.jpg).
- **Scan quality:** Clean, sharp engraving; title-page illustration of a domed public building (likely Rochester's old City Hall/county courthouse, matching the "Flour City" -- Rochester's historical nickname from its 19th-century flour-milling industry -- subject).
- **Obscurity:** 0 all-time views (archive.org views API). Web search found only a Levy Collection catalog record, a BYU Special Collections physical-holdings record, and a Sheet Music Plus modern digital-reprint PDF listing -- no recording, IMSLP entry, or discussion of this specific piece anywhere.
- **Why it's a good transcription candidate:** Same composer, same publisher, same era as the project's already-published River-side Schottische -- a natural, low-risk companion piece with a built-in cross-reference ("Author of Flour City March" is printed on River-side Schottische's own cover, and this piece's own cover prints the reverse credit). Dedicated "To Willis C. Hadley." No instrumentation or bundling traps found; clean standalone piano solo.

---

## 266. The Baton Rouge Grand March and Quick Step (1849) -- Warren County / Front Royal local connection (FIRST qualifying piece, after three prior negative rounds)

After three full rounds of direct search (round 1: Warren County/Front Royal
place and name searches; round 2: Warren Heritage Society + broadened
occupational categories; round 2 addendum: pre-charter town names, gaps,
roads, and the Army remount depot; round 2 "breadbasket"/railroad/garrison-
unit pass) all reported **zero** qualifying pieces, this one finally closes
that search with a real, verifiable candidate.

The lead did not come from another archive.org/LOC sweep -- it came from
cross-referencing composer and piece names surfaced while researching the
**Warren Heritage Society's own museum/archive catalog** of its collection.
Among the items in that catalog are a diary transcription, musicale
photographs, and a Music Study Club item honoring a "Dr. Eckhardt,"
including one item that names "The Baton Rouge Grand March" specifically.
Searching on that name and spelling variant ("Eckardt"/"Eckhardt") located
the actual published piece and its composer's Front Royal connection,
independently corroborated below.

- **LOC item:** https://www.loc.gov/item/ihas.100001351 (LCCN 2023788935,
  Edison Sheet Music Collection) -- digitized, full PDF/page-image download
  available directly from the LOC item page.
- **Second LOC record:** LCCN 2023802308 (same piece, separate catalog
  record -- use the ihas.100001351 digitized copy as the working scan).
- **Third copy:** University of Michigan / HathiTrust,
  https://hdl.handle.net/2027/mdp.39015096449171 (useful as a cross-check
  copy if the LOC scan has any damaged/missing pages).
- **Composer:** Charles Eckardt.
- **Publisher/Year:** Baltimore: George Willig, Jr., 1849.
- **PD status:** Unambiguous -- 1849 US publication, 80 years before the
  project's public-domain cutoff.
- **Instrumentation:** Piano solo.
- **Pages:** Not yet counted from the LOC item's own file listing -- confirm
  the exact page/image count from the LOC item's download page before
  starting transcription (per this project's own standing rule: don't trust
  a write-up's assumed page count, fetch the real file list first).
- **Scan quality:** Not yet directly inspected page-by-page; LOC's own
  digitization of its Edison Sheet Music Collection is generally clean,
  high-resolution PDF/image. Confirm directly before transcription.
- **Obscurity:** No existing recordings, modern editions, arrangements, or
  meaningful online discussion found in general web search -- genuinely
  obscure, consistent with every other piece in this catalog.
- **Local connection (Warren County / Front Royal) -- the reason for this
  entry:** Dr. Charles Eckardt was a music teacher in Front Royal, Virginia
  from 1860-1865. This is confirmed via a 1956 reunion memorabilia account
  republished at
  `robertmackayclan.com/rmc/reunion/memorabilia/1956.html`, which states he
  was "an early music teacher of Front Royal... teacher of Mrs. Kathleen
  Boone Samuels," and that his Civil War-period diary won the Warren Rifles
  Chapter, United Daughters of the Confederacy's John A. Purdue Cup for best
  period diary. A second, independent secondary source
  (`trftimes.com/news/15187`, the Thief River Falls Times) separately
  corroborates him as "a director of music, composer and teacher" who died
  April 1, 1879, and covers a descendant's 2016 genealogy visit to Front
  Royal. Crucially, the Eckardt name and "The Baton Rouge Grand March"
  title itself were surfaced by researching the **Warren Heritage
  Society's own museum/archive catalog**, whose collection includes a
  diary transcription, musicale photographs, and a Music Study Club item
  honoring Dr. Eckhardt that names this march specifically -- that catalog
  research is the origin of this whole lead, not a coincidental
  after-the-fact match. See `docs/research/warren-county-in-person-
  verification.md` for related, still-unconfirmed items from that same
  catalog research that need an in-person visit rather than web search.
- **Why it's a good transcription candidate:** It's the first piece in
  three full rounds of searching that actually satisfies this project's
  bar -- a real, clean-PD, pre-1930, obscure piano solo with a genuine,
  independently-corroborated (not speculative or retroactive) tie to
  Warren County/Front Royal. Composer, publisher, and date are all solid;
  the only remaining pre-transcription step is confirming the LOC scan's
  exact page count and quality directly.

---

### Named-search results not requiring promotion (already in this document)

Two of the owner's three specific named searches turned out to already be
answered by this document as it stands -- reported here for completeness
rather than re-promoted:

- **"Boston Traveler Polka March":** Confirmed real and distinct (George
  Lowell Tracy, 1896, Oliver Ditson Co. -- cover reproduces an actual
  front page of the real *Boston Traveler* newspaper). **Already logged as
  candidate #119** above and in `search-log.csv` (decision: candidate,
  confidence: high) -- not yet transcribed, not missing from this document.
  Tracy is also the arranger credited on The Dragoons March (#128, already
  transcribed), making this a known-arranger tie-in already noted in that
  entry's own write-up.
- **"General Banks' March":** Confirmed real (T. H. Rollinson, 1890,
  Oliver Ditson Co., dedicated to Gen. Nathaniel P. Banks). **Already
  logged as candidate #49** above and in `search-log.csv` -- not missing
  from this document, contrary to the premise of the question.

### Warren County, VA / Front Royal targeted search: no qualifying piece found (no new number assigned)

Owner motivation: a "Warren County sim" project set in real Front
Royal/Warren County, Virginia; a piece with a genuine, checkable tie to
that specific place would be a meaningful addition. This was a dedicated,
honest search effort, not a quick pass -- reporting the negative result in
full per this project's "log everything evaluated, including absence
findings" rule, rather than stretching a weak regional match to manufacture
a result.

**Searches run** (archive.org full-text and title search via
`advancedsearch.php`, Library of Congress Performing Arts Encyclopedia via
loc.gov, and general web search):
- `title:"Front Royal"` on archive.org -- 40 results, **zero** sheet music
  (court cases, USGS quadrangles, a 2026 royal-visit C-SPAN clip, Civil War
  maps/photos, none notated music).
- Full-text search for `"Front Royal"` restricted to `subject:"sheet
  music"`, and separately restricted to the `loc-civil-war-sheet-mu`,
  `hessel-digital-library`, and `hdl-levy-*` collections specifically --
  **zero** hits in every case.
- `title:"Belle Boyd"` on archive.org -- 22 results, all biographies,
  portraits/photos, or modern fiction; **zero** sheet music. Full-text
  search for `"Belle Boyd"` restricted to sheet-music collections --
  **zero** hits. General web search for "Belle Boyd" + march/waltz/song +
  dedication likewise found only her own memoir and biographical sources,
  no period sheet music titled after or dedicated to her -- despite her
  being a strong, nationally-famous candidate for exactly this kind of
  dedication piece, none was found.
- `title:"Warren County"` on archive.org -- 944 results, none relevant
  (other states' Warren Counties: Ohio, Missouri, Pennsylvania, Kentucky,
  Tennessee, Mississippi, New York, Indiana courts/records). Full-text
  search for `"Warren County"` in sheet-music collections found one
  **false lead**, investigated and ruled out below.
- `"Manassas Gap Railroad"` (the real rail line that reached Front Royal
  in the 1850s) -- web search found only historical-reference material
  (Wikipedia, Encyclopedia Virginia, NARA) about the line's wartime role;
  no dedicated period march or quickstep for it.
- `"Massanutten"` and `"Royal Oak"` (possible landmark/namesake angles) --
  no period pieces; all hits were either modern concert-band works
  (unrelated "Royal Oak March" pieces about the English Civil War oak tree,
  not Front Royal) or a 20th-century military-academy vocal recording.
- `"Warren Rifles"` (the real Front Royal militia company, organized April
  1861 by Capt. Robert H. Simpson, per the Virginia DHR's 1991 *Rural
  Historic Resources Survey of Warren County* -- the single strongest
  non-Belle-Boyd lead found) -- no dedicated sheet music found despite a
  targeted title and web search; the name is heavily reused by unrelated
  units elsewhere (a 95th New York Infantry "Warren Rifles," a Mississippi
  "Warren Rifles" from Warren Co., MS, and North Carolina's "Warren
  Rifles"/"Warren Guards" from Warren Co., NC), which is itself why the
  false lead below needed checking carefully rather than taken at face
  value.
- `"Turner Ashby"` and `"Battle of Front Royal"` -- found only the
  well-known generic Stonewall Jackson's Valley Campaign marches (none
  Front-Royal-specific) and a broken modern blog page with no actual sheet
  music.

**False lead investigated and ruled out:** *Warren guards quick step*
(`loc-civil-war-sheet-mu-2023782568-warren-guards-quick-step`, Charles H.
Kehr, Baltimore: Henry McCaffrey, 1860) surfaced from the "Warren County"
full-text search. Checked directly against its LOC catalog record
(`loc.gov/item/2023782568`): its own subject headings explicitly tie it to
"Warren County (N.C.)" and the "Confederate States of America. Army. North
Carolina Infantry Regiment, 12th" -- i.e. Warren County, **North
Carolina**'s militia company (Capt. Benjamin O. Wade's "Warren Guards,"
confirmed via carolana.com's roster of NC Civil War units from Warren
County), not Warren County, Virginia. Correctly excluded rather than
stretched.

**Conclusion:** despite Warren County/Front Royal having several real,
well-documented period connections (Belle Boyd and fellow spy Minerva
Cannon as Warren County citizens per the VA DHR survey; the Warren Rifles
militia company; the First Battle of Front Royal; the Manassas Gap
Railroad reaching the town in the 1850s), no genuine piano-solo sheet music
item tied specifically to Warren County, VA / Front Royal -- by composer
origin, dedication, or place-name in the title -- was found on archive.org,
in the LOC Performing Arts Encyclopedia, or via general web search. **Zero
pieces promoted from this search.** The generic Shenandoah Valley/Virginia
pieces surfaced along the way (e.g. "Virginia Waltz" 1847, "Virginia's
Waltz" 1848) are not Warren-County-specific and are correctly not being
stretched into this document on that basis. If a future pass turns up a
genuinely obscure regimental history, newspaper archive, or a smaller
period-newspaper-advertisement database not yet checked here, the Warren
Rifles and Belle Boyd angles remain the most promising ones to revisit.

### Warren County, VA / Front Royal round 2: Warren Heritage Society + broadened-category search, still no qualifying piece (no new number assigned)

Owner correction to round 1: that pass searched only archive.org/LOC
catalogs for people *born in* Warren County -- too narrow on both the
source and the population searched. This round (1) went to the real local
historical society that holds Belle Boyd's actual house, and (2) widened
"connected to Warren County" to anyone who lived in or passed through
Front Royal/Warren County in the 1800s-early 1900s, specifically music
teachers, educators, church organists, and newspaper editors/owners.
Reporting in full per this project's "log everything evaluated, including
absence findings" rule.

**1. Warren Heritage Society -- what their own site actually says:**
Their real site, `warrenheritagesociety.org`, operates the Belle Boyd
Cottage and the **Laura Virginia Hale (LVH) Archives** behind it (101
Chester St, Front Royal, VA). Read directly:
- `warrenheritagesociety.org/archives/` -- describes the LVH Archives'
  holdings in detail: "family genealogies, reference books on cemeteries,
  marriages, court records," "copies of the Warren Sentinel, a photography
  collection," early store/doctor/bank ledgers, church burial records, the
  Eugene Scheel historical map, WPA research on historic houses, and
  organizational donations (garden clubs, DAR, Eldridge Research
  Collection, Riverton Lime and Stone Co. ledgers, AVTEX records, Army
  Remount Station/CCC/Shenandoah National Park history). **No mention
  anywhere on this page of sheet music, composers, music teachers, or
  organists** -- the collection as the Society itself describes it is
  genealogical/documentary/institutional, not musical.
- `warrenheritagesociety.org/ivy-lodge` -- a genuine historical essay (not
  a finding aid) naming real period educators at the Front Royal Academy:
  "Misses Tensia and Annette Tyler" (ran a girls' day school at Ivy
  Lodge), "Miss N. Fellows, a splendid teacher at the Front Royal Academy"
  who gave "private art lessons," and "Major Victor Moreau Brown, a
  lawyer and teacher" who reopened the Front Royal Academy after
  Confederate service. These are the most specific named individuals the
  Society's own site surfaces -- followed up below (category 2); none is
  credited with composing music anywhere else found.
- `warrenheritagesociety.org`'s current event listings (Third Thursday,
  Corks and Chords, Historical Melody at the Ivy Lodge, Liberty Day
  Festival) are all **present-day live-music programming**, not
  historical/archival music content, and were correctly not mistaken for
  a lead.
- The Society's digitization effort (per a 2024 Archives Committee
  volunteer account, `lewismoten.com/2024/08/01/...`) is actively
  digitizing **newspapers** (Warren Sentinel volumes/microfilm not yet on
  Virginia Chronicle) in partnership with the Library of Virginia -- a
  real, ongoing process, but nothing music-specific has surfaced from it
  yet, and no online catalog/digitized-item portal with sheet music exists
  on their site today. Appointment-based physical research ($20-25/hr) is
  required for anything beyond what's on the public pages -- outside this
  search's scope, but flagged as the one channel that could someday turn
  up something the web cannot.

**2. Broadened categories -- named individuals identified and checked for compositions:**

- **Educators / music teachers, Front Royal Academy (per Warren Heritage
  Society's own Ivy Lodge page and period sources):** Misses Tensia and
  Annette Tyler (day-school teachers, antebellum), Miss N. Fellows (art
  teacher), Major Victor Moreau Brown (Front Royal Academy principal,
  postbellum; Centre College AB 1865 per `sc.centre.edu` trustee minutes),
  B. W. Bond (Front Royal Academy principal, per an 1892 Methodist
  conference minutes book), Hubert Sydenstricker (Front Royal Academy
  professor, same source). Web search on each name individually (+
  "composer"/"music"/"march"/"song") found **no composition credited to
  any of them** -- no archive.org or LOC hit, no biographical mention of
  musical authorship.
- **Joseph Salyards (1808-1885) -- the strongest single educator lead,
  genuinely born in Front Royal/Warren County:** per a 2025 local-history
  talk on him (`thechimneyrockchronicle.com`) and the Salyards family
  genealogy (`freepages.rootsweb.com/~salyardsfamily`), he was a
  self-taught scholar who became a career educator, running New Market
  Academy/Polytechnic Institute for decades, and wrote the 1874 epic poem
  *Idothea; or, The Divine Image* -- confirmed on archive.org
  (`idotheaordivinei00saly`), but it is **text-only poetry, no music**.
  He was "good friends with pioneer music teacher, composer and
  publisher Joseph Funk of Singers Glen" (the real shape-note/Harmonia
  Sacra figure), but that is Salyards' *association with* a composer, not
  Salyards composing -- a 1902 Rockingham County history's own biographical
  note on him (`antietaminstitute.org` PDF) describes him only as
  "Scholar, teacher, philosopher, poet" with no musical-composition
  credit anywhere found. **Identified the person, confirmed the Front
  Royal birth, found no surviving/findable composition by him** -- honest
  negative, not stretched.
- **Church organists:** period Front Royal congregations confirmed real
  and mid-1800s-founded -- Presbyterian (organized 1794, Williams Chapel
  built c. 1845, per `wmschapelfrva.org`'s own church history and the
  2002 Front Royal Historic District National Register nomination),
  Episcopal (Calvary Episcopal Church, established 1854 per
  `calvaryepiscopalchurch.org`, burned 1892, rebuilt 1898), Baptist
  (Front Royal Baptist Church, 1800s), Catholic (St. John the Baptist,
  cornerstone 1883). No period (pre-1900) organist was named in any
  source checked -- the only *named* period organist found anywhere in
  this research was Janie Menefee at the rural Bennett's Chapel
  Methodist Episcopal church (organ purchased 1888, she "served as the
  organist for nearly all her life" per a Warren Heritage Society-credited
  church history at `bcumcfr.org`) -- a real, named, period (1888+)
  organist, but **no composition is attributed to her anywhere**; the
  source credits her only with playing, not writing, music. All other
  organist names found for Front Royal churches (Dr. Heather Ankerbrand,
  Barbara Berwin, Wilson Troxell, Jeffrey Alban, etc.) are 20th/21st-century
  figures, well outside the project's pre-1930 window, and were correctly
  excluded rather than stretched.
- **Newspaper owners/editors:** Front Royal had multiple real 19th-century
  papers with identifiable editors per Library of Congress/Library of
  Virginia newspaper-bibliography records: the **Warren Sentinel**
  (founded 1869, "Democratic," editors James S. Trout <1869> and John T.
  Lovell <1876>, per `loc.gov/item/sn85025193`); the **Virginia Valley
  Gazette** and **Zion's Advocate** (both owned/edited by Edward Moore,
  1850s-1923, per the Library of Virginia's newspaper bibliography); and
  **The Virginia Readjuster** (1881-1883). Individually searched each
  editor's name + composer/music/march/song terms -- **no composition
  credited to any of them** was found. (By contrast, a genuine period
  precedent for this exact pattern exists and was checked as a control:
  James A. Cowardin, a real antebellum Richmond newspaper editor, had the
  *Blue Ridge Quick Step* dedicated to him, per the Library of Virginia's
  own sheet-music essay -- but that is a piece dedicated *to* an editor by
  someone else, not composed *by* him, and it has no Front Royal
  connection; cited here only to show the editor-composer pattern was
  taken seriously and tested against a known real example, not assumed.)

**Searches run this round:** `warrenheritagesociety.org` site content
(Archives, Ivy Lodge, About, Belle Boyd Cottage pages) read directly;
targeted web searches combining each named individual above with
composer/music/march/waltz/song/hymn terms; `archive.org/advancedsearch.php`
full-text queries for `"Front Royal, Va"` (215 results, all 20th/21st-century
institutional/media items -- school yearbooks, radio archives, government
reports -- zero period sheet music) and for `Salyards` (49 results, only
his poem and unrelated modern namesakes); Chronicling America and
loc.gov full-text queries (blocked by a Cloudflare challenge on this
pass, so Library of Congress newspaper-bibliography catalog pages and
Library of Virginia's newspaper database were used instead to confirm
editor names -- a genuine access limitation, not a skipped step: flagged
for a future pass with a different access path or user help).

**Conclusion:** the Warren Heritage Society's own public-facing resources
are genealogical, documentary, and present-day-musical-event-focused, not
a sheet-music or composer finding aid -- confirmed by reading their actual
pages rather than assuming. The broadened "anyone who lived in or passed
through" search surfaced several real, named, period-appropriate
individuals across all four requested categories (educators at the Front
Royal Academy, Joseph Salyards, organist Janie Menefee at Bennett's
Chapel, and three named 19th-century newspaper editors) -- but in every
case, checking their name against archive.org, LOC, and general web
search for an actual composition came up empty. **Zero pieces promoted
from this round.** This is consistent with, not contradictory to, round
1's finding: Warren County/Front Royal's surviving period record, even
once broadened past "born there" and past archive.org/LOC-only searching,
does not currently yield a findable, transcribable piece of period sheet
music with a genuine tie to the place. The one unexplored channel is the
Warren Heritage Society's appointment-only physical archive (Warren
Sentinel originals/microfilm, ledgers, the Eldridge Research Collection,
etc.) -- a future pass that can get an in-person or by-request search of
that physical collection, rather than its public web pages, remains the
most promising next step if this is revisited again.

**3. Three additional owner leads, verified and checked (still no qualifying piece, no new number assigned):**

All three facts below were independently verified against real sources
before searching for music, per the owner's own instruction not to trust
an informal paraphrase at face value.

- **"Hewton"/"Helltown"/founder name -- verified as LeHewtown, founder
  Peter LeHew.** Confirmed via multiple real, independent local-history
  sources: a two-part Northern Virginia Daily local-history column by
  Patrick Farris (`nvdaily.com`, "Trying to find the origin of 'Front
  Royal'" and "John Lederer..."), `virginiaplaces.org/vacount/warren.html`,
  and the Town of Front Royal's own "Nine Fun Facts" page
  (`discoverfrontroyal.com`). Peter LeHew, a French Huguenot-descended
  surveyor/land agent, bought 200 acres at Happy Creek in 1754 and the
  small settlement (~65 people) became known as **LeHewtown**; it
  acquired the nickname **"Helltown"** later, from rowdy boatmen and
  livestock drovers (per the 1940 WPA-era book *Legends of the Skyline
  Drive*, `gutenberg.org/files/33018`), and was chartered as Front Royal
  in 1788. The owner's "Hewton" was a garbled partial echo of
  "LeHewtown"/"Helltown" -- confirmed as one real history, not two
  separate leads.
  - Searched archive.org title + full-text for `LeHewtown` (0 results),
    `Lehew` (50 results -- all modern court cases, a modern pastor, a
    bluegrass musician "Larry LeHew," and one relevant item: *Peter Lehew
    Of Front Royal, Virginia & Some Of His Descendants*, a genealogy
    booklet with no music content or composer names in its title/metadata),
    and `Helltown` (44 results -- all either an unrelated modern book, a
    Pennsylvania brewery/music-venue chain, or unrelated place names
    (Helltown, Ohio). **Zero period sheet music under either name.**
    Peter LeHew's documented descendants (per the genealogy booklet and
    the Farris column) mostly left the area after his 1780 death for
    western Virginia/West Virginia; no later LeHew descendant connected
    to period music was found.
- **Chester Gap / Chester's Ferry / Chester Road -- verified real.**
  Confirmed via the Warren County government's own 2013 Comprehensive
  Plan history chapter (`warrencountyva.gov`), the *Fauquier Now*
  long-form history of Chester Gap, the 1991 Virginia DHR *Rural Historic
  Resources Survey of Warren County*, and Wikipedia/HMDB's Chester Gap
  historical marker text. Thomas Chester, "considered a founding father
  of Front Royal," ran a ferry (Chester's Ferry) across the Shenandoah
  near Riverton from the 1730s; a road ran from the ferry to what became
  known as "Chester's Gap" in the Blue Ridge (now Chester Gap, on the
  Warren/Rappahannock/Fauquier line, traversed by US-522 and the
  Appalachian Trail). All three names (ferry, road, gap) are real and
  period-appropriate, exactly the kind of generic-geographic namesake
  this project has found marches for elsewhere. **No piece found despite
  this being a strong-sounding lead type:** archive.org title search for
  `Chester Gap` returned 1 irrelevant modern result (a church), `Chester
  Road` returned 62 results all for the unrelated English town of
  Chester (UK) or Chester, Pennsylvania/Chester County, and `Chester's
  Ferry`/`Chesters Ferry` returned zero. Full-text search restricted to
  the sheet-music collections (`hdl-levy`, `loc-civil-war-sheet-mu`,
  `hessel-digital-library`) for `"Chester Gap"` and `"Chester's Ferry"`
  also returned **zero** hits. General web search for "Chester Gap" +
  march/waltz/galop/sheet music found only the Civil War troop-movement
  history (Gen. Banks' 1862 march through it, Lee's Gettysburg campaign
  retreat route) and a modern music student who happens to live in
  Chester Gap -- no period composition.
- **Front Royal Remount Depot -- identification verified correct.**
  Confirmed via the Smithsonian's own institutional history pages
  (`nationalzoo.si.edu/conservation/history-scbi-complex` and
  `siarchives.si.edu/history/smithsonian-conservation-biology-institute-scbi`)
  and the U.S. Army Quartermaster Museum's own history pages
  (`qmmuseum.army.mil`): the U.S. Army's Remount Service (authorized by
  Congress in 1908) opened the **Front Royal (originally "Ayleshire")
  Quartermaster Remount Depot** in 1911, breeding/conditioning/training
  horses and mules for Army cavalry and artillery use through both World
  Wars; it added a horse-breeding program in 1920 (18,000 mares/year by
  1928); the Smithsonian occupied the site in 1974 and it is today the
  **Smithsonian Conservation Biology Institute (SCBI)** -- the owner's
  identification is exactly right, fact for fact. This is a genuinely
  good period-subject candidate (military band marches for
  horse/cavalry/remount themes are a real period genre, and the project
  already handles comparable military-dedication marches). **No piece
  found:** archive.org title search for `Remount Depot` (0 results) and
  `Ayleshire` (0 results); full-text search for `Remount` restricted to
  the same three sheet-music collections (0 results); general web search
  for "Remount Depot" + march/song/sheet-music surfaced only an unrelated
  British WWI choral-piece reference (Philip Napier Miles' 1917 songs for
  the *Shirehampton*, England remount depot -- confirmed as a different,
  unrelated remount depot on a different continent, correctly excluded)
  and the Quartermaster Museum's own prose histories, which name no
  dedicated march and no composer. No commanding officer of the depot
  (the one named in a 1930 *Quartermaster Review* article on
  `qmmuseum.army.mil` is Lt. Col. S. C. Reynolds, the article's *author*,
  not necessarily the commander) was found dedicated in any sheet music
  either.

**Updated conclusion:** all three new leads check out as real, verified
local history -- LeHewtown/Helltown and founder Peter LeHew, Chester Gap/
Chester's Ferry/Chester Road and founder Thomas Chester, and the Front
Royal Quartermaster Remount Depot (now SCBI) -- but none yields a findable
period piece of sheet music on archive.org, in the LOC sheet-music
collections, or via general web search. **Zero additional pieces
promoted.** Combined with the round 2 Warren Heritage Society and
broadened-category search above, this round's honest result remains the
same: no genuine, transcribable, pre-1930 piano-solo sheet music tied to
Warren County, VA / Front Royal has yet been located, across every
reasonable avenue tried in three rounds now (round 1: direct place/name
search; round 2: Warren Heritage Society + occupational categories;
round 2 addendum: the town's pre-charter names, its founding
ferry/gap/road, and its Army remount depot). The Warren Heritage
Society's appointment-only physical archive remains the one channel not
yet searchable from the web.

**4. "Breadbasket of the Confederacy" / Manassas Gap Railroad / units garrisoned at Front Royal (still no qualifying piece, no new number assigned):**

- **"Breadbasket of the Confederacy" -- verified as a real, well-documented
  nickname, but for the Shenandoah Valley as a whole, not Front Royal
  specifically.** Confirmed via the National Park Service's own pages
  (`nps.gov/articles/a-new-economy-of-war.htm`, `nps.gov/articles/000/age-of-grain.htm`),
  the 1995 Town of Front Royal Historic Resources Survey (Virginia DHR),
  and `virginiaplaces.org/rail/civilwarrail.html`. Front Royal's specific
  strategic importance within that breadbasket was as a transportation
  chokepoint: the Manassas Gap Railroad's terminus in the area, the
  confluence of the North and South Forks of the Shenandoah a mile and a
  half north of town, and multiple roads/gaps converging there (per
  HistoryNet's "Front Royal Was the Key to the Shenandoah Valley" and the
  Warren County government's own 2013 Comprehensive Plan history
  chapter). No period or retrospective source found ties specific sheet
  music directly to the "breadbasket" framing itself -- it is a strategic
  and agricultural descriptor, not a subject anyone wrote a dedicated
  piece about.
- **Manassas Gap Railroad -- re-examined with the "everything converged
  here" framing, still no piece found.** Its significance is real and
  substantial (Encyclopedia Virginia's own entry: first recorded use of a
  railroad to move troops to a battlefield, July 1861, via this line;
  it ran through Front Royal itself, crossing the South Fork on a
  450-foot wooden trestle per HistoryNet). This strengthens, but does not
  change, round 1's existing finding: archive.org full-text and title
  search for "Manassas Gap Railroad" (repeated this round) and for the
  variant terms "Manassas Gap R.R." and "Manassas Gap Rail Road" still
  returned **zero** dedicated period march, galop, or quickstep -- only
  the same historical-reference material (Wikipedia, Encyclopedia
  Virginia, NPS, the Official Records) already found in round 1. Railroad
  opening/dedication marches are a real period genre (the project has
  precedent for this kind of subject elsewhere), but this specific
  line's 1854 opening and 1861 wartime use did not surface a dedicated
  piece in any source checked.
- **Units garrisoned at or that fought at the Battle of Front Royal (May
  23, 1862) -- identified by name, individually checked for dedicated
  music.** Per the NPS Civil War battle summary, the Official Records
  (`ehistory.osu.edu`), and multiple secondary accounts
  (`thesouthsdefender.blogspot.com`, `aoh61.com/history/royal.html`), the
  Union garrison under Col. John R. Kenly consisted of companies of the
  **1st Maryland Infantry (US)**, **2nd Massachusetts Infantry**, **29th
  Pennsylvania Infantry**, **3rd Wisconsin Infantry**, and **27th Indiana
  Infantry**, plus two artillery pieces and cavalry; the Confederate
  attack was led by the **1st Maryland Infantry (CS)** under Col. Bradley
  T. Johnson and **Maj. Chatham Roberdeau Wheat's Louisiana "Tiger"
  Battalion** (supported by the 6th and 8th Louisiana), under Brig. Gen.
  Richard Taylor's Louisiana Brigade, all under Stonewall Jackson. This
  is the famous brother-against-brother fight (Maryland CS vs. Maryland
  US) and the equally famous Louisiana Tigers bridge-charge -- both
  genuinely colorful, well-documented period subjects. Checked each named
  unit individually against the project's usual sheet-music collections
  (`hdl-levy`, `loc-civil-war-sheet-mu`, `hessel-digital-library`) by
  title: **1st Maryland** (71 results, all photographs, zero sheet
  music), **2nd Massachusetts** (74, all photographs), **29th
  Pennsylvania** (8, all photographs/proclamations), **3rd Wisconsin**
  (1, a painting), **27th Indiana** (2, photographs/monument), **Louisiana
  Tigers** (0), **Wheat's Battalion** (0), **Wheat's Tigers** (0). General
  web search for Bradley T. Johnson, Roberdeau Wheat, and "1st Maryland
  Regiment" + march/quickstep terms found two adjacent but not-quite-fitting
  results, checked in detail and correctly not promoted:
  - ***Maryland Guard Galop*** (Charles Denstedt, 1861, Baltimore: Miller
    & Beacham; on LOC as `loc.gov/item/2023782545`, also on Sheet Music
    Plus) is dedicated to the antebellum Baltimore militia unit "the
    Maryland Guard" (formed December 1859) -- confirmed via the American
    Civil War Museum's own catalog entry and the Maryland State Archives'
    militia guide that the Maryland Guard supplied many of the men who
    became Companies A and C of the **1st Maryland Infantry Regiment
    (CSA)** -- the same regiment that fought (and won) the Battle of
    Front Royal under Bradley T. Johnson. This is a real, traceable
    lineage, but the piece itself is dated **1861, before the regiment
    existed in that form and a full year before the Battle of Front
    Royal** -- it is dedicated to the Baltimore militia organization as
    it stood in 1861, not to the regiment's subsequent war record or to
    Front Royal specifically. Following this project's own established
    standard (the "Warren guards quick step" false lead, ruled out above
    for exactly this kind of indirect/mistaken-identity regiment link),
    this is correctly **not promoted** -- a real but too-indirect
    connection, not a genuine Front-Royal tie.
  - ***Weston's Quick Step*** (Albert Holland, composed/published 1854,
    Baltimore: Miller & Beachman) is sold today by a sutler (Union
    Drummer Boy) with a caption linking it to "Major J.A. Weston" of the
    1st Maryland Battalion, CSA -- but the piece's own 1854 publication
    date is seven years before that battalion existed (formed May 1861)
    and eight years before Front Royal (May 1862); the modern seller's
    own caption is speculative retroactive marketing copy, not a period
    dedication. Investigated and **correctly excluded**: no verifiable
    period connection to any Front-Royal-connected unit exists for this
    piece.
  No dedicated piece tied to the 2nd Massachusetts, 29th Pennsylvania,
  3rd Wisconsin, 27th Indiana, or the 6th/8th Louisiana regiments'
  Front Royal service was found either.

**Updated conclusion (final):** the "breadbasket of the Confederacy"
transportation-hub framing is real, well-corroborated, and a genuinely
stronger argument for *why* a piece tied to Front Royal would plausibly
exist than most towns this size -- but after checking the Manassas Gap
Railroad angle a second time and individually checking every named unit
documented at the Battle of Front Royal, including the two closest
candidate pieces found (*Maryland Guard Galop* and *Weston's Quick
Step*), **no genuinely Front-Royal-specific, pre-1930 piano-solo sheet
music has been found this round either.** Zero additional pieces
promoted. This closes out round 2 of the Warren County/Front Royal
search (Warren Heritage Society, broadened occupational categories,
LeHewtown/Helltown/Chester Gap/Remount Depot, and now the
breadbasket/railroad/garrison-unit angle) with the same honest negative
result as round 1, reported in full rather than stretched.

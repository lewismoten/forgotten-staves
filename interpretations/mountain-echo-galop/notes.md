# Mountain Echo Galop (1872)

Harry C. Felker's "Mountain Echo Galop," published in Philadelphia by J. E.
Winner in 1872 and dedicated "TO HARRY J. HARP." A short piano solo galop
built around a genuinely demonstrative feature: printed "ECHO." cues (11 of
them) where a loud phrase is immediately answered at a softer dynamic,
usually an octave higher -- a call-and-response effect baked directly into
the score rather than left to a performer's taste.

**Not to be confused with** the already-published "Mountain Echo Quickstep"
(1880, J. A. Buxton, John Church & Co., Cincinnati) -- same generic
"Mountain Echo" title theme, otherwise an unrelated piece: different
composer, publisher, year, key, and music. Both are independently obscure
archive.org finds that happen to share a title word.

## Form

Introduction (4 measures, 1 sharp/G major) leads into a continuous Galop
built from several ~16-measure strains, each closing with a genuine
backward repeat sign and 1st/2nd alternate endings. The strains alternate
between G major and C major. There is no Trio, D.C., D.S., or Coda heading
anywhere in the piece -- it plays straight through to "Fine." at the bottom
of the third music page. See `provenance.json`'s `human_review.repeat_structure`
for the exact measure numbers.

## Transcription

Audiveris's own OMR read the piece's 3 music pages with very uneven
reliability: page 1 (of music) came out relatively clean, but pages 2 and 3
both logged "No target duration for measures" warnings on every single
system -- this project's documented signal that the underlying OMR read
itself can't be trusted as a patchable starting point. Rather than work
through that page by page, the whole piece was escalated to a full manual
re-transcription directly from the scans by a local AI review pass
("Astra," via `codex exec`), delivered as a rebuildable kit
(`external-review/run.py` + `requirements.txt` + `ASTRA_REVIEW.md`).

That kit was independently rebuilt twice (fresh venvs) and its outputs
confirmed byte-identical (sha256) both times; its single highest-value
claim -- a real repeat barline with dots right before a 1st/2nd-ending
bracket on page 3/p.5 -- was independently confirmed by zooming into the
actual scan image. This project's own automated duration/timing/zero-note
checks were also run against the final score: the 9 flagged/zero-attack
measures all turned out to be the same documented split-pickup pattern (a
1.75-beat closing phrase paired with a genuine 0.25-beat pickup measure
that completes the repeat), not real errors -- zero unexplained duration
discrepancies remain.

The few things NOT independently re-verified beyond that are disclosed
honestly in `provenance.json`: three repeat-start measures have no explicit
printed forward-repeat dot and were read editorially (documented, not
silently assumed), and a handful of slur-span/faint-attack readings are
carried forward as the reviewer's own lower-confidence calls.

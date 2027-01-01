# "The Evening Star" March (F. Fanciulli, 1893)

A piano march by Francesco Fanciulli, Leader of the U.S. Marine Band (John
Philip Sousa's immediate successor in that post), published in 1893 by Hugo
Worch & Co. of Washington, D.C. The cover is itself a small novelty: it's
drawn as a mock newspaper front page of "The Evening Star" (a real, long-
running Washington D.C. evening paper), dated "Thursday, August 3, 1893,"
with fake headlines woven around an illustration of the paper's actual
building and a portrait of Fanciulli captioned "THE NEW LEADER" -- a playful
nod to the piece's dedication, most likely tied to Fanciulli's then-recent
appointment as Marine Band leader. The back of the title page lists other
marches by Fanciulli "in preparation" (several named for U.S. Navy cruisers
and battleships of the era) plus two already-published companion marches.

Musically it's a standard period march/two-step in F major, 2/4: an
espressivo opening strain with a first/second-ending repeat, a brisker
"brillante" passage also repeated, a Trio with a cue-size "Variante" line
marked "Clarinets" (a smaller-notation alternate/obbligato melody printed
above the main staff), a chromatically dense interlude on the fourth music
page leading into a "Bugles" call, and a final D.C. with no printed Fine --
so exactly where the performance should stop on its return is an editorial
call (documented in `provenance.json`), not a printed instruction.

## Transcription process

Audiveris's OMR read was unreliable (blanket "No target duration for
measures" warnings on every system) on 3 of this piece's 5 music pages, so
this piece was escalated immediately to an independent AI review ("Astra,"
via local `codex exec -s workspace-write`, no OMR used at all for the final
output) rather than hand-patched. The reviewer's full reasoning, every
editorial choice, and a detailed table of uncertain/disputed readings are in
`external-review/astra-review-README.md`. This project independently
rebuilt the reviewer's kit in a fresh Python venv (sha256-identical output),
and spot-checked its single highest-value claim -- that the F-major key
signature never changes anywhere in the piece, even across the densely
chromatic fourth music page -- directly against the real scan image, which
confirmed it.

Only 4 of 148 measures (2.7%) fail this project's own automated duration-
balance check, and all four are documented, intentional short
pickup/ending-bracket measures at section and repeat boundaries, not
transcription errors. See `provenance.json` for the full verification
record, including the open editorial question around the unmarked D.C.
return point and five supplied accidentals on the chromatic fourth page
that the reviewer flags as its least certain readings.

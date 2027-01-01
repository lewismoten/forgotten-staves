# Over the Fence Is Out Waltz

**Composer:** Horace R. Basler · **Published:** 1896 · **Instrumentation:** piano solo

From LOC's "Baseball Americana" collection, titled after an early baseball
scoring rule (a ball hit over the outfield fence counted as an out, not a
home run, under some 1880s-90s park ground rules). Composer Horace R.
Basler was also a music publisher/engraver/printer -- his own imprint
appears on this same scan's advertisement pages for two of his other
pieces.

No recording, transcription, or modern performance of this piece exists
as far as this project could determine; archive.org records zero views.

## Transcription notes -- ships with known issues

Audiveris OMR ran cleanly on all 3 music pages (no blanket per-system
warnings), but its own combine hallucinated inconsistent, non-printed
key-signature drift page to page, and this project's duration-balance
check flagged a real, substantial 27 of 93 measures (29%, concentrated
entirely in the bass staff).

A local AI reviewer (Astra) was asked for an independent re-transcription.
Its delivered kit rebuilt byte-for-byte identical in a fresh venv and
claimed 0 duration imbalances -- but its central claim (a 5-section key
modulation scheme: B-flat -> F -> B-flat -> E-flat -> B-flat major) did
**not** hold up against the real scan: zoomed crops of every system on all
3 pages show a constant 2-flat (B-flat major) key signature throughout,
with no other flat count anywhere. That claim was rejected rather than
merged (the same "claim fails direct scan spot-check" outcome already
documented for mountain-echo-quickstep in this project).

This piece therefore ships as the plain Audiveris-OMR-derived
transcription, with a correctly scan-verified constant B-flat major key
signature, but its known 29% duration-imbalance backlog in the bass staff
disclosed honestly rather than hidden. `midi_integrity_check.py` passes
(no stuck or runaway notes), but the rhythm/pitch content in the bass
staff has real, undiagnosed defects in roughly a third of its measures --
treat playback accordingly.

The shipped MIDI plays the piece straight through once; the printed
1st/2nd-ending repeat is not expanded (music21's repeat-expansion raised
an error on the reassembled 3-page structure, so repeat barlines were
stripped before MIDI export rather than risk a corrupted/crashing output).

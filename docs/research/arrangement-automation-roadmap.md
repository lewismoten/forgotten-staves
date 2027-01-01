# Roadmap: automated cross-instrument arrangement

Not built yet. Captured here so the idea and its real constraints aren't
lost before someone picks it up. Written 2027-01-02 in response to the
project owner's observation that the same transcribed piece needs to
sound right on several very different target instruments (Barrelwright's
DIY barrel organ, county-sim's steamboat calliope, a church pipe organ),
and that getting there probably needs automated *arrangement*, not just
the suitability *scoring* already built in `organ-suitability.md`.

## Why scoring alone isn't enough

`organ-suitability.md` answers "how well does this piece already fit
instrument X" with real numbers (melodic/harmonic pitch coverage for the
barrel organ, best-fit-key diatonic percentage for the calliope,
character fit for the church organ). That's useful for picking which of
the 39+ pieces to bring into Barrelwright or the sim as-is. It does NOT
answer "how do I take a piece that doesn't fit and make it fit" -- that's
a genuinely different, harder problem: arrangement, not analysis.

## A gap the scoring passes didn't cover: polyphony limits

Every suitability pass so far scored *pitch* fit (is this note's pitch
class in the target scale). None of them checked *polyphony* -- how many
distinct pipes sound at once. The barrel organ has exactly 20 pipes, the
calliope exactly 31. A chord voiced across more simultaneous distinct
pitches than the instrument has pipes for that register literally cannot
be played, no matter how good the pitch-class fit is. Any real arranger
needs to solve for this too, not just key/scale fit.

## What an arranger would actually need to do, per target

**Barrel organ** (Barrelwright's fixed 20-note, all-natural A3-F6 scale,
no per-note dynamics, no sustain pedal, ~20-pipe polyphony ceiling):
1. Transposition search: find the key that maximizes in-scale coverage
   (the same metric `organ-suitability.md` already computes -- reuse it
   as the arranger's objective function, don't reinvent it).
2. Note substitution for anything still out-of-scale after the best
   transposition: nearest in-scale scale-degree substitution, not a
   silent drop -- this is literally what human barrel-organ arrangers did
   historically when adapting piano scores.
3. Texture thinning when a chord needs more simultaneous pipes than the
   register has available.
4. Sustain emulation: anything relying on a held note or pedal becomes a
   **repeated-note tremolo** -- pipes can't sustain, but a fast re-strike
   of the same pipe approximates it, a real period technique, not an
   invented one.

**Steamboat calliope** (county-sim, 31 pipes, diatonic-major -- possibly
minor, unconfirmed -- scale, transposable tonic, no dynamics/sustain,
~31-pipe polyphony ceiling, ~4.4 octave range): same substitution/tremolo
logic as the barrel organ, but the binding constraint is staying diatonic
to ONE key for the whole piece rather than matching fixed pitch classes --
a piece with real modulations either needs a full re-harmonization pass
or gets split into per-section best-fit transpositions (probably sounds
worse, needs evaluation either way).

**Church pipe organ** (effectively unconstrained: full chromatic range,
real sustain, multiple manuals + pedalboard, expression pedals): the
opposite problem from the other two -- not simplification, enrichment.
Needs: (a) pedal-line extraction -- take the existing left-hand/bass part
and simplify it into something playable on a pedalboard (wide leaps and
fast passages in the original bass line need smoothing), (b) stop/
registration suggestions per voice (which rank/manual each line should
sit on), (c) optional legato-phrasing cleanup since organ playing
technique differs from piano articulation.

## Where this would live

Probably a new module in `@avioweave/midi-player` (already the shared
MIDI infrastructure both Forgotten Staves and the sim-adjacent projects
depend on) or a new sibling package -- call it an "arranger": takes a
MusicXML/parsed-song plus a target-instrument profile (scale, polyphony
ceiling, sustain capability, transposability) and returns a transformed
arrangement, scored against the same fit metrics `organ-suitability.md`
already computes so the improvement is measurable, not just asserted.

## Honest open questions, not yet answered

- Does the calliope support a minor-mode tonic, or major only? (Flagged
  in the calliope suitability task, not yet confirmed from
  `county-sim`'s own source.)
- Is automatic re-harmonization (for a piece that modulates, targeting
  the calliope) worth attempting at all, or is "pick the best single
  section, accept imperfect coverage elsewhere" the more honest approach?
- Tremolo-for-sustain is a real technique, but has its own limits (how
  fast can a given pipe practically re-strike) that would need real
  mechanical research, not just a MIDI-side assumption.
- This is explicitly "eventually" work per the project owner (2027-01-02)
  -- not scoped as an active task. Revisit once the barrel-organ build
  itself needs real pieces arranged, not just picked.

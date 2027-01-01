# Butterfly's Wooing Gavotte (H. C. Verner, 1893)

An obscure 1893 piano gavotte by H. C. Verner, published by The S.
Brainard's Sons Co. (New York/Chicago) and dedicated "To Amy Leslie,
Chicago." The cover carries ornate floral/butterfly lettering; the title
page lists Verner as the author of several other period salon pieces
("Moonlight on the Waves," "In Dreamland," "Gavotte Pascarelle," "Jolly
Bachelor's Polka") -- the same composer already represented in this
project's candidate research by "Prussian Dress Parade March."

## Form

A five-page, 111-measure piano gavotte that wanders through a surprising
amount of key territory for a short salon piece: it opens in A-flat major
(Moderato), settles briefly into a Tempo di Gavotte section with a printed
repeat (mm. 13-20), drops to E-flat major for a marcato melody carried in
the LEFT hand ("melodia marcato," printed on the lower staff, mm. 21-36),
returns to A-flat, then an Animato section modulates to D-flat major
(mm. 45-81) before a final run of short A-flat/D-flat alternations closes
the piece quietly (pp, final double bar at m. 111).

## Known issues

See `provenance.json`'s `known_uncertain_spots` for the full list. The
most notable: Audiveris's OMR read of this piece failed blanket-wide
(every system of every page logged a rhythm-confidence warning), so the
entire piece was hand-transcribed via an independent AI review (Astra /
`codex exec`) rather than patched measure-by-measure from OMR output.
That hand transcription was itself caught disagreeing with a direct scan
zoom on the opening key signature (3 vs. 4 flats) during verification;
the discrepancy is resolved in favor of 4 flats on internal musical
evidence (repeated unmarked D-flat notes) but is disclosed as the
transcription's single lowest-confidence claim. It affects only the
displayed key signature, not the audio -- every note's actual pitch is
encoded explicitly regardless of which key signature glyph is shown.

All four of the project's automated diagnostics (`check_measure_durations.py`,
`timing_check.py`, `score_check.py`, `zero_note_scan.py`) report a clean
result against the shipped MusicXML (0 flagged measures out of 111).

## Automated-transcription disclaimer

Like every piece in this project, this transcription is OMR/AI-assisted
and known to contain errors. It's a good first listen and a head start
toward a correct, hand-verified edition -- not a finished substitute for
one.

# Devil's Blast Galop (H. B. Hart, 1880)

A short, striking piano galop published in New York by R. A. Saalfield in
1880, dedicated "To Miss Mamie Peck." The cover is the real draw before you
even hear a note of it: a devil blowing a trumpet-banner reading "The
Devil's Blast," in the same carnival/circus-adjacent visual register as
this project's existing Circus Galop and Argus Galop. Nothing about H. B.
Hart or this specific piece turned up anywhere in a web search, on IMSLP,
or on Mutopia -- as far as this project could determine, it hasn't been
heard since 1880.

Unlike Argus Galop and Circus Galop, this piece has no Trio, no "Fine," and
no "D.C. al Fine" marking anywhere across its 3 music pages -- it plays
through once, start to finish, as a single continuous galop. It opens in G
major (1 sharp), modulates briefly to A major (3 sharps) for most of its
middle page, then returns to G major before the end.

This was a rougher OMR pass than Argus/Circus Galop. Audiveris logged
almost no rhythm warnings on the opening page, but essentially gave up on
confident rhythm reconstruction for the remaining two-thirds of the piece
(blanket "No target duration for measures" warnings on every single system
of pages 2 and 3 of the music) -- confirmed independently by this project's
own measure-duration-balance check, which flags 81% of the piece's measures
on those two pages. See `provenance.json`'s `known_uncertain_spots` for the
full honest accounting; this is the roughest transcription shipped by this
project so far, and that's stated plainly rather than rounded up.

On the brighter side: this piece is also the first to trip, and get fixed
by, the project's mandatory zero-note-measure scan. Audiveris silently
replaced 3 measures' real note content with empty rests or nothing at all
(2 on the opening page's melody, 1 in the bass partway down) -- all 3 were
caught by the automated check, confirmed as genuine dropouts by zooming
into the actual scan, and hand-transcribed back in rather than shipped as
silent measures. See `provenance.json`'s `zero_note_measure_check` for the
full writeup of what was wrong and what replaced it.

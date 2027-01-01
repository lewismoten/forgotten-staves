# Forgotten Staves

Reading old, public-domain sheet music off scanned pages and turning it
back into sound — MIDI you can actually listen to, played through a web
player that synthesizes the notes itself (browsers stopped playing MIDI
files natively years ago, so "a web player" here means a real in-browser
synthesizer, not a `<embed>` tag).

The point isn't completeness — it's finding pieces **nobody alive has
heard played**: obscure sheet music scanned into Internet Archive and
sitting there as page images, never transcribed, never digitized as
sound. A human (Lewis) reviews anything this pipeline produces before it's
called a finished transcription; nothing here claims machine-OCR output
is automatically correct.

## Why this exists

This started as a side effect of the [Barrelwright](https://github.com/lewismoten/barrelwright)
barrel-organ project, which needed public-domain accompaniment tunes. It
quickly became clear that the *real* bottleneck for "interesting old
music nobody's heard" isn't a shortage of scanned sheet music — Internet
Archive has enormous amounts of it — it's that almost none of it has ever
been transcribed into something you can actually play back and evaluate.
So: a dedicated pipeline, separate from Barrelwright, that can (eventually)
feed candidates back into it or into anything else that wants real,
cited, honestly-labeled old music.

## How it works (current state — see `docs/progress.md` for what's
actually built vs. still just a plan)

1. **Find** — search Internet Archive for public-domain (pre-1929, or
   otherwise confirmed PD) sheet music collections, prioritizing obscure
   pieces over famous ones already well-documented elsewhere (Mutopia,
   IMSLP already cover a lot of the famous repertoire — see
   [Barrelwright's accompaniment catalog](https://github.com/lewismoten/barrelwright/blob/master/accompaniments/catalog.json)
   for what's already sourced from there).
2. **OCR** — run optical music recognition (OMR, not text OCR — sheet
   music has its own recognition tools, see `docs/research/`) against the
   scanned page images to get a first-pass note/rhythm transcription.
3. **Interpret** — a human reviews the OMR output against the actual
   scanned pages and corrects it. This step is mandatory, not optional:
   OMR error rates on period scans are real, and this project does not
   publish an unreviewed machine guess as a transcription.
4. **Store** — the reviewed transcription becomes a MIDI file plus a
   provenance record (source, scan URL, OMR tool + version, what was
   corrected and why, PD basis).
5. **Play** — the web player loads that MIDI and synthesizes it with a
   real (if simple) software instrument, so anyone can listen without
   downloading anything or owning a MIDI-capable device.

## IP policy

Every piece processed here must have a documented, checkable
public-domain basis (pre-1929 publication is the bright-line US rule;
anything newer needs an actual researched basis, not an assumption).
Nothing in this repo derives from, traces, or reproduces any paid,
proprietary, or access-restricted transcription or edition — only
freely-accessible scans (Internet Archive, IMSLP's own public scans,
etc.) and this project's own OCR + human-reviewed work. See
`docs/research/sources.md` for the full citation trail, matching the
standard already established in the Barrelwright project.

## Structure

- `docs/pipeline-guide.md` — **start here if you're running this
  pipeline** (finding candidates, transcribing, verifying accuracy,
  improving a bad transcription, publishing). Written for an AI agent or
  a human picking up the work without a person re-explaining it each time.
- `docs/` — research, architecture decisions, progress tracking (same
  honesty conventions as the Barrelwright project: done/design-only/
  unverified, called out plainly, not blurred together).
- `ocr/` — OMR pipeline scripts: fetch a scan, run recognition, emit a
  draft transcription for human review.
- `interpretations/` — one directory per piece: the reviewed MIDI, a
  provenance/sources record, and notes on what the human reviewer
  corrected.
- `player/` — the web player: loads a MIDI file, synthesizes playback in
  the browser (no native MIDI playback assumed), shows the score
  metadata and provenance alongside the audio.

## License

MIT — see `LICENSE`.

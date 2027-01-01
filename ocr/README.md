# `ocr/` — OMR pipeline notes

This project's first pass (see `docs/progress.md`) ran Audiveris directly
from the command line rather than through a wrapper script:

```sh
Audiveris -batch -export -output <dir> -- 002.jpg 003.jpg 004.jpg 005.jpg
```

Audiveris 5.7.0 was installed from its own GitHub release
(`Audiveris-5.7.0-ubuntu24.04-x86_64.deb`,
https://github.com/Audiveris/audiveris/releases/tag/5.7.0) via
`apt install ./audiveris.deb`, landing at `/opt/audiveris`.

The resulting per-page MusicXML (`.mxl`) exports were combined into one
continuous score and exported to MIDI with `music21`
(`pip install music21`) in a short, single-use Python script (not checked
in here — it was a few lines combining measures from each page's part into
one `Score`/`Part`, normalizing key/time signature, and calling
`Score.write('midi', ...)`).

**Not yet built**: a reusable `fetch → OMR → draft-for-review` script that
takes an Internet Archive identifier and page range and produces a draft
transcription automatically. This pass did every step by hand for one
piece; see `docs/progress.md` for what's still a gap versus what's real.
See `docs/research/omr-tool-choice.md` for why Audiveris was chosen over
other OMR tools.

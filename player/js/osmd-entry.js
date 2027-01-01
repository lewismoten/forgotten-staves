// Head-start integration: OpenSheetMusicDisplay (OSMD), the real npm
// package (BSD-3-Clause -- confirmed via `npm view opensheetmusicdisplay
// license` before adding it as a dependency; chosen over Verovio
// specifically to avoid Verovio's LGPL, per the user's explicit
// preference for a fully permissive license even though LGPL doesn't
// actually require exposing consuming code).
//
// This is the esbuild entry point; build with `npm run build:osmd`
// (esbuild --global-name=OSMDVendor), which assigns this module's
// exports to window.OSMDVendor itself -- do NOT also assign
// `window.OSMDVendor = ...` by hand in here, for the same reason
// midi-player-entry.js documents: esbuild's --global-name wrapper does
// `var OSMDVendor = (iife result)` *after* the module body runs, which
// would silently clobber a manual assignment back to undefined.
//
// OSMD is used here for VISUAL rendering only (real paginated, justified,
// beamed, 8.5x11-style sheet music from MusicXML). Audio playback stays on
// @avioweave/midi-player + WebAudio, wired to transcription.mid
// separately in main.js -- OSMD's own playback engine is not used.
export { OpenSheetMusicDisplay } from 'opensheetmusicdisplay';

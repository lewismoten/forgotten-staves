// Head-start integration: use the real @avioweave/midi-player npm package
// (published 2027-01-01) instead of Forgotten Staves' own from-scratch
// midi-parser.js/synth.js. This file is the esbuild entry point; build with
// `npm run build:player` (esbuild --global-name=AvioweaveMidiPlayer), which
// assigns this module's exports to window.AvioweaveMidiPlayer itself -- do
// NOT also assign `window.AvioweaveMidiPlayer = ...` by hand in here, since
// esbuild's --global-name wrapper does `var AvioweaveMidiPlayer = (iife
// result)` *after* the module body runs, which would silently clobber a
// manual assignment back to undefined (this bit us once; verified in a
// headless browser before shipping).
export { parseMidiFile, scheduleSong, startSongScheduler } from '@avioweave/midi-player';

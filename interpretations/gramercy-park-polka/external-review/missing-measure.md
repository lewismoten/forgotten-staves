# Missing measure: printed bar 17 (page 1, system 3, bar 6)

**Verdict: yes, a real printed bar is missing from the shipped MusicXML.**

## Where it is

- Scan: `scans/001.jpg`, third system, the **last bar on the right**. It comes right after the thick `:||` repeat barline and the key change back to 3 flats.
- Approximate pixel box in the full-resolution scan: x 4044–4820, y 4452–5392.
- Crop: `out/evidence/p1-sys3-bar6-missing-m17.jpg`. The whole system is in `out/evidence/p1-sys3-full-6-bars.jpg`.

Page 1 system 3 holds six bars: 12, 13, 14, 15, 16 (in Bb, ending `:||`) and then 17 (in Eb). The shipped file stops that system after bar 16. Its "measure 17" (`C5+G5, F5 …`) is really printed bar 18, the first bar of system 4. Everything after that in the shipped file is one number low (shipped m.N = printed m.N+1 for N ≥ 17). That's why the shipped file has 48 measures and the geometric bar-counter finds 49.

## Content (2/4, Eb major, 3 flats)

Printed bar 17 is a note-for-note copy of bars 1, 5 and 21. It's the return of the opening phrase.

### Treble (G clef)
| # | Pitch(es) | Duration | Notes |
|---|-----------|----------|-------|
| 1 | F#4 | 16th | printed sharp |
| 2 | G4 | 16th | |
| 3 | Bb4 | 16th | |
| 4 | Eb5 | 16th | all four beamed with a double beam |
| 5 | Bb4 + G5 | 8th | |
| 6 | B♮4 + G5 | 8th | printed natural on the B; 5 and 6 beamed together |

Total: 4 × 16th + 2 × 8th = 2/4.

### Bass (F clef)
| # | Pitch(es) | Duration | Notes |
|---|-----------|----------|-------|
| 1 | Eb2 + Eb3 | 8th | Eb2 sits on the first ledger line below the staff |
| 2 | G3 + Bb3 + Eb4 | 8th | Eb4 is on the second ledger line above |
| 3 | G3 + Bb3 + Eb4 | 8th | notes 1–3 beamed together |
| 4 | rest | 8th | |

Total: 4 × 8th = 2/4.

In the raw OMR (`omr/001.musicxml`) this bar is missing from page 1 as well (Audiveris's page 1 export has only 23 measures), so the gap started at the Audiveris stage, not in the combine script. The bar is included as measure 17 in `out/gramercy-park-polka-fixed.musicxml`.

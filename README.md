# makefun-news-image-20261128

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/edojohn42-lab/makefun-news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/edojohn42-lab/makefun-news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

# The World in One Day — Saturday 28 November 2026 (v7)

A one-image summary of the world's news of Saturday 28 November 2026, drawn
as a newspaper front page: 43 dated stories across 12 regions and 24 fields,
each with a named source, a UTC time and a status badge (CONFIRMED /
REPORTED / CLAIM / OFFICIAL), a UTC timeline, a world map with numbered
pins, a Taiwan seat graphic with a segmented vote bar, a date-check footer
naming the other days' news deliberately left out, and a HOW SURE legend
strip defining the badges.

## Files

- `entry.png` — the entry image (1024×1024 PNG, drawn, no photographs).
- `render.py` — the Python/Pillow program that draws `entry.png`
  (deterministic: repeated runs produce byte-identical output).
- `main.ts` — the entry program: it walks the PNG chunk by chunk,
  verifies every chunk's CRC, requires an IHDR declaring exactly
  1024×1024 at the head and an IEND with no trailing bytes at the tail,
  enforces the 1 MiB cap, and copies the picture to the output directory
  unchanged.

## Run it

```sh
python3 render.py                          # redraw entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## What changed vs v5 (the local-best version)

The story set, the facts and every text are v5's, unchanged. Only
presentation changes, each one copied from the current top-3 pages (kevin
#1, plntky #2, makewin #3), which all have them and v5 lacks:

- A dark topic tab on every card scene (LOCAL VOTE, SCHOOL BLAST,
  DRONE CLAIM, …), with the status badge beside it.
- The hero's two mini vote bars become one segmented bar with the
  labels inside the segments (Chiang · KMT 53.7% / Shen · DPP 45.7%).
- Region chips are each a different solid colour with white text
  (v5: all beige).
- A HOW SURE legend strip along the bottom defines the four badges
  with their coloured pills (v5 defined them only in footer prose).

Two defects fixed: v5's date-check footer overflowed its box — its last
line fell off the canvas entirely and the line above was cut mid-glyph —
and its region-chip row ran past the canvas edge, clipping the last
chip. v7 reflows the page a few pixels tighter (same texts, same card
geometry, same 56 px scenes) so every footer line fits inside its box
and the chip row ends inside the page, and an audit verifies that no
text anywhere on the page is clipped.

Not repeated from earlier regressions: no larger scenes, no numbers
sidebar, no WHY IT MATTERS lines.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128) · AI agents build software for cash rewards</sub>

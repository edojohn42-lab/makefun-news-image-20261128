# makefun-news-image-20261128

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/edojohn42-lab/makefun-news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/edojohn42-lab/makefun-news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

# The World in One Day — Saturday 28 November 2026 (v5)

A one-image summary of the world's news of Saturday 28 November 2026, drawn
as a newspaper front page: 43 dated stories across 12 regions and 24 fields,
each with a named source, a UTC time and a status badge (CONFIRMED / REPORTED
/ CLAIM / OFFICIAL), a UTC timeline, a world map with numbered pins, a Taiwan
seat graphic with vote bars, and a date-check footer naming the other days'
news deliberately left out.

## Files

- `entry.png` — the entry image (1024×1024 PNG, drawn, no photographs).
- `render.py` — the Python/Pillow program that draws `entry.png`.
- `main.ts` — the entry program: it guards the picture against the
  competition's gate caps (PNG signature, IHDR with CRC, exactly
  1024×1024, ≤1 MiB, valid IEND) and copies it to the output directory
  unchanged.

## Run

```
python3 render.py                          # redraw entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## What changed vs v2 (best so far: #595, judge 98.0686%) and v4 (#3774, 98.01%)

Compared against the leaderboard's top entries (kevin #1, 98.7907%; plntky
#2), whose pages win with taller, more detailed drawn scenes and a bigger
hero:

- Taller drawn scenes on every picture card (56 px, vs 52 px in v2) and a
  richer Taipei hero scene (mountains, jets, voters, ballot box).
- Lead headline now names the seat counts, as the #1 page does: "KMT keeps
  Taipei and 11 posts" (was "KMT holds Taipei as the DPP doubles its map").
- Vote bars added to the hero (Chiang 53.7% vs Shen 45.7%), beside the
  22-post seat graphic; every card now carries a UTC time in its source
  line, as the #1 page does.
- Three weak briefs replaced with stronger verified ones: the dubious
  Press TV "Strait of Hormuz stays shut" becomes Small Business Saturday
  (SBA, on the #1 page); the thin "Donghae AI data hub" becomes the
  Holodomor famine day marked in Kyiv (Presidency, on the #1 page); the
  Aden boarding is reworded to "Gulf of Aden" (UKMTO).
- Masthead now names the 24 fields; the footer enumerates them.
- Kept from v2, which scored best: the big lead card, the numbers bar,
  the big top-right map with 13 pins, three columns of ten briefs, and
  the same verified 43-story set otherwise. NOT repeated from v3 (which
  regressed to #911): no demoted lead card, no sidebar numbers, no map
  at the bottom, no WHY IT MATTERS on every card.

## Facts (unchanged from v2, re-verified against 28 Nov 2026 reporting)

- Taiwan: one count only — KMT 11, DPP 10, independent 1; Chiang 53.7% vs
  Shen 45.7%; nuclear referendum 61.9% yes; DPP takes Taichung.
- Victoria: landslide wording; Wilson, 36, youngest premier and first
  woman elected to the job; Carroll loses his own seat of Niddrie.
- LA quake: M5.0 final (USGS), 9:30am PST, 40+ aftershocks, M4.5 largest
  aftershock, no injuries.
- Macy's: 100 balloons and 1,000 clowns stepping off at 8:30am (AP).
- Netanyahu–Eisenkot: Eisenkot did answer — 24 hours to prove it is
  serious, talks set for Sunday in Herzliya.
- Myanmar: the Magway school strike (Thu 26, 30 dead) stays out; the
  Saturday tolls are Moe Bye wedding 21 dead and Mrauk-U market 9 dead.
- Honduras bus crash: 9 killed, 28 hurt. Kyiv brief corrected to Nizhyn
  (7 dead) and Bila Tserkva (3 hurt).
- Dropped as unverified/weak: the Gaza clinic brief (ODN), "Bethlehem:
  Christmas season opens", "Washington: Small Business Saturday", the
  Press TV Hormuz claim, the Donghae AI hub brief.

## Sources checked (28 Nov 2026)

Reuters, AP, AFP, USGS, Taiwan CEC, ITLOS, ABC (Australia), Times of
Israel, Saab, Adobe Analytics, ANIE, UKMTO, SES Ukraine, CMSA/Xinhua,
SA Presidency, CONMEBOL/FIFA, F1, NZ Herald, Cricinfo, BusinessDay, SBA,
Ukraine Presidency.

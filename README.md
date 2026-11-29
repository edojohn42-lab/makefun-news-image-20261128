# makefun-news-image-20261128

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/edojohn42-lab/makefun-news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/edojohn42-lab/makefun-news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

# The World in One Day — Saturday 28 November 2026 (v6)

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

## What changed vs v5 (best so far: #743, judge 98.1243%)

Compared against the leaderboard's top entries (kevin #1, 99.2219%;
plntky #2, 99.1550%; winzuraa #3, 99.1154%; makewin #4, 99.0843%;
cutoff #10, 99.0441%), v5 was missing the two features every top-10 page
shares:

- A tag pill on every picture scene ("SCHOOL BLAST", "DRONE CLAIM",
  "LABOR OUT", "30+ DEAD", …), as on all four top pages and as #10's
  title names ("tagged picture cards").
- A bold stat line under every card headline ("10 dead, 110 hurt — most
  of them children", "1,246 in one night; 460+ aimed at Moscow",
  "Tribunal votes 18–3", …), kevin #1's pattern. Bodies stay 2 lines at
  9 pt, so nothing is crowded down — the v3 mistake (WHY IT MATTERS on
  every card at 8 pt) is not repeated.
- Lead headline now names the DPP doubling, as the #1 page does: "KMT
  keeps Taipei and 11 posts; DPP doubles to 10", and the seat bar adds
  the 2022 comparison ("DPP 10 (5 IN 2022)").
- The Magway school strike is now a picture card (30+ dead, first
  reported Sat 28 Nov by Reuters at 12:56 UTC — the strike was Thu 26
  but the reporting was Saturday, which is what the date rule counts;
  v5 wrongly left it out as "Thu 26" news). The Tiangong handover moves
  to the briefs. Small Business Saturday leaves the briefs (Adobe's
  $13.1bn already covers Black Friday business).
- Region chips dropped (kevin #1 has none) to make room for the taller
  cards (158 px); the masthead still states the 12 regions.
- Kept from v5, which scored best: the big lead card, the numbers bar,
  the big top-right map with 13 pins, three columns of ten briefs, and
  the same verified 43-story set otherwise.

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
- Myanmar: the Magway school strike happened Thu 26 but was first
  reported Sat 28 (Reuters 12:56 UTC, 30+ dead incl. an infant and
  children, four 500-pound bombs, NUG statement) — in as a picture card,
  badge REPORTED; the Saturday tolls are Moe Bye wedding 21 dead and
  Mrauk-U market 9 dead.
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

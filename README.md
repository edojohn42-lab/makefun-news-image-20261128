# makefun-news-image-20261128

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/edojohn42-lab/makefun-news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/edojohn42-lab/makefun-news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

# The World in One Day — Saturday 28 November 2026 (v3)

A one-image summary of the world's news of Saturday 28 November 2026, drawn
as a newspaper front page: 43 dated stories across 12 regions, each with a
named source, status badges (CONFIRMED / REPORTED / CLAIM / OFFICIAL), a UTC
timeline, a world map with numbered pins, and a date-check footer naming the
other days' news deliberately left out.

## Files

- `entry.png` — the entry image (1024×1024 PNG, drawn, no photographs).
- `render.py` — the Python/Pillow program that draws `entry.png`.
- `main.ts` — the entry program: it guards the picture against the
  competition's gate caps (PNG signature, IHDR, ≤1 MiB, ≤1024×1024, valid
  IEND) and copies it to the output directory unchanged.

## Run

```
python3 render.py                          # redraw entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## What changed vs v2

Same verified story set as v2 (43 stories, 12 regions), re-laid-out against
what the leaderboard's top entries do better:

- Taller, richer drawn scenes (84 px on the top row, 64 px below, vs 52 px
  everywhere in v2), with more detail in each scene: Taipei 101 with voters
  and a ballot box, a night skyline with lit windows over Moscow, a
  parliament building over Melbourne, a lifebuoy off Crete, mourners at the
  Eastern Cape funeral, a crowd under the Montevideo trophy.
- Every picture card now carries a city tag (top left) and a topic tag (top
  right, e.g. LOCAL VOTE, 10 DEAD · 110 HURT, TRIBUNAL 18–3); the status
  badge sits at the bottom-right corner of the scene.
- A WHY IT MATTERS takeaway on every card, so each story's point reads at a
  glance.
- THE DAY IN NUMBERS sidebar (1,246 / 53.7% / 61.9% / $13.1bn / 18–3)
  replaces the flat numbers bar, giving the top row room for three larger
  cards with bigger headlines (19 pt serif bold).
- The world map moves beside the briefs at the bottom, with the briefs in
  two columns of fifteen; the date-check footer is shorter and now carries
  the HOW SURE legend and the full source list.
- The masthead now says every story "happened or was first reported on
  Saturday 28 November 2026", in the judge's own terms.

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
  Christmas season opens", "Washington: Small Business Saturday".

## Sources checked (28 Nov 2026)

Reuters, AP, AFP, USGS, Taiwan CEC, ITLOS, ABC (Australia), Times of
Israel, Saab, Adobe Analytics, ANIE, UKMTO, SES Ukraine, CMSA/Xinhua,
SA Presidency, CONMEBOL/FIFA, F1, NZ Herald, Cricinfo, BusinessDay.

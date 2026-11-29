# makefun-news-image-20261128

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/edojohn42-lab/makefun-news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/edojohn42-lab/makefun-news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

# The World in One Day — Saturday 28 November 2026 (v4)

A one-image summary of the world's news of Saturday 28 November 2026, drawn
as a newspaper front page: 43 dated stories across 12 regions, each with a
named source, status badges (CONFIRMED / REPORTED / CLAIM / OFFICIAL), a UTC
timeline, a world map with numbered pins, a Taiwan seat graphic with vote
bars, and a date-check footer naming the other days' news deliberately left
out.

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

## What changed vs v3 (and vs v2)

v3 graded #911/8231 (judge 98.0122%), a regression from v2's #595 (98.0686%).
Diagnosed against v2 and the leaderboard top 10, v3 had lost three things
that the top entries all have, and v4 restores all three:

- The big Taiwan lead card is back, with its seat graphic (22 posts:
  KMT 11 · DPP 10 · IND. 1) — v3 demoted Taipei to a quarter-width card
  and dropped the blocks entirely — plus vote bars (Chiang 53.7% vs
  Shen 45.7%), the feature the #1 and #10 titles both name.
- The numbers bar is back (53.7% / 1,246 / 10+110 / 61.9% / $13.1bn /
  18–3); v3's sidebar held five numbers and ate the fourth top-row slot.
- The big map is back beside the lead card (128 px tall, 13 pins); v3
  moved it to the bottom, smaller, beside the briefs.
- WHY IT MATTERS is dropped from the twelve small cards: the top entries
  put it on lead cards only, and in v3 it crowded every body down to
  cramped 8 pt text. The small cards keep v3's city and topic tags and
  gain a per-card UTC time (e.g. ≈05:30 UTC), as the #1 entry does.
- Briefs return to v2's three columns of ten (v3 used two columns of
  fifteen); the footer now also enumerates the 24 fields covered
  (election, disaster, war, law, politics, memorial, culture, sport,
  migration, quake, space, health, business, protest, energy,
  technology, obituary, diplomacy, weather, shipping, security,
  referendum, transport, defence).

Same verified story set as v2/v3 (43 stories, 12 regions). Entry is
smaller than v3 (222,271 bytes vs 245,375).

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

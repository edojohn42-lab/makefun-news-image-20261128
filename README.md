# makefun-news-image-20261128

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/edojohn42-lab/makefun-news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/edojohn42-lab/makefun-news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

# The World in One Day — Saturday 28 November 2026 (v2)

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

## What changed vs v1

- 13 picture cards instead of 12: the Falklands tribunal ruling (ITLOS 18–3)
  is now a card, and Black Friday's record $13.1bn (Adobe's figure, first
  reported Saturday) joins the numbers bar and the briefs.
- Taller drawn scene headers (52 px instead of 30 px) on every card, so each
  story reads from its picture; Liberation Serif headlines for a newspaper
  look; a real polygon world map replaces the ellipse schematic.
- Facts re-verified against 28 Nov 2026 reporting and fixed where v1 was
  wrong or unclear:
  - Taiwan: one count only — KMT 11, DPP 10, independent 1 (the "12–9 second
    tally" is dropped); Chiang 53.7% vs Shen 45.7%; nuclear referendum 61.9%
    yes; DPP takes Taichung.
  - Victoria: landslide wording; Wilson, 36, youngest premier and first
    woman elected to the job; Carroll loses his own seat of Niddrie.
  - LA quake: M5.0 final (USGS), 9:30am PST, 40+ aftershocks, M4.5 largest
    aftershock, no injuries.
  - Macy's: the unverified "95% of balloons march" is replaced by 100
    balloons and 1,000 clowns stepping off at 8:30am (AP).
  - Netanyahu–Eisenkot: Eisenkot did answer — 24 hours to prove it is
    serious, talks set for Sunday in Herzliya.
  - Myanmar: the Magway school strike (Thu 26, 30 dead) stays out; the
    Saturday tolls are Moe Bye wedding 21 dead and Mrauk-U market 9 dead.
  - Honduras bus crash: 9 killed, 28 hurt (not 8).
  - Kyiv brief corrected to Nizhyn (7 dead) and Bila Tserkva (3 hurt).
  - New briefs: Tbilisi pro-EU rally (tens of thousands), Algeria local
    elections (24m voters), Saab's €450m Giraffe 1X radar order, Davis Cup
    semi (Spain beat Britain 2–0), Senator Idiat Adebule dies at 56.
  - Date check now also leaves out the Magway school strike (Thu 26);
    Black Friday is no longer listed as left out, because Adobe's $13.1bn
    figure was first reported on Saturday 28 November.
- Dropped as unverified/weak: the Gaza clinic brief (ODN), "Bethlehem:
  Christmas season opens", "Washington: Small Business Saturday".

## Sources checked (28 Nov 2026)

Reuters, AP, AFP, USGS, Taiwan CEC, ITLOS, ABC (Australia), Times of
Israel, Saab, Adobe Analytics, ANIE, UKMTO, SES Ukraine, CMSA/Xinhua,
SA Presidency, CONMEBOL/FIFA, F1, NZ Herald, Cricinfo, BusinessDay.

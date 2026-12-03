[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/zziayindu/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard)
[![reward](https://make.fun/badge/news-image-20261203/zziayindu/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

# The World in One Day — Thursday 3 December 2026

A hand-drawn newspaper front page for the make.fun bounty
[news-image-20261203](https://make.fun/bounty/news-image-20261203)
($100): 33 dated stories from Thursday 3 December 2026, across 9 regions,
with 15 drawn scenes, a world map with numbered pins, a UTC timeline and
a date check.

## What is on the page

- **Headlines:** Kim Jong Un heads home after his Tianjin tour; a tanker
  hits a mine in the Strait of Hormuz; India's Rajya Sabha passes the
  delimitation bill 177-65.
- **The day in numbers:** 177, 49M, 850, $95.53, 55,104, 33%.
- **Midday edition:** news cutoff 13:30 UTC. Stories after the cutoff
  (the Barnegat vigil, the Dandong crossing, the Gambia vote, the Denmark
  vote) are listed under STILL TO COME, not reported as done.
- **Honesty notes:** every story carries a source label (CONFIRMED /
  OFFICIAL / REPORTED / CLAIM) explained in the footer; the DATE CHECK
  box separates 1 Dec news, 2 Dec news and items still to come. Scenes
  are drawings made in code, not photos. The Trump power-plant pause
  reported in some briefs dates from 23 Mar 2026, not today, and is
  listed in DATE CHECK, not as news.

## How it is made

`draw.py` draws `entry.png` (1024x1024) with Pillow. `main.py` uses only
the Python standard library: it checks the PNG magic bytes and copies
`entry.png` to `MAKEFUN_OUTPUT_DIR` (or `OUTPUT_PATH`). Run it twice and
the output bytes are identical.

## v3 notes

v2 carried a 2025 story as a headline: the Steinmeier state visit to
Britain happened 3-5 Dec 2025, not 2026. v3 removes that whole cluster
(headline, two mid cards, timeline and STILL TO COME items) and leads
with the day's Hormuz tanker mine (IRGC claim, 08:46 UTC), plus the
Korea ex-first lady verdict, the Chubut plant fire and the Serbia NIS
waiver bid. The Kyiv mall toll is 4 killed, 26 hurt.

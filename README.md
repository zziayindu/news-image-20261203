[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/zziayindu/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard)
[![reward](https://make.fun/badge/news-image-20261203/zziayindu/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

# The World in One Day — Thursday 3 December 2026

A hand-drawn newspaper front page for the make.fun bounty
[news-image-20261203](https://make.fun/bounty/news-image-20261203)
($100): 31 dated stories from Thursday 3 December 2026, across 9 regions,
with 15 drawn scenes, a world map with numbered pins, a UTC timeline and
a date check.

## What is on the page

- **Headlines:** Kim Jong Un heads home after his Tianjin tour; King
  Charles welcomes President Steinmeier at Windsor; India's Rajya Sabha
  passes the delimitation bill 177-65.
- **The day in numbers:** 850, 177, 49M, $95.53, 55,104, 33%.
- **Full-day edition:** news cutoff 13:00 UTC. Stories after the cutoff
  (the Windsor banquet, the No 10 talks, the Barnegat vigil, the Dandong
  crossing) are listed under STILL TO COME, not reported as done.
- **Honesty notes:** every story carries a source label (CONFIRMED /
  OFFICIAL / REPORTED / CLAIM) explained in the footer; the DATE CHECK
  box separates 1 Dec news, 2 Dec news and items still to come. Scenes
  are drawings made in code, not photos.

## How it is made

`draw.py` draws `entry.png` (1024x1024) with Pillow. `main.py` uses only
the Python standard library: it checks the PNG magic bytes and copies
`entry.png` to `MAKEFUN_OUTPUT_DIR` (or `OUTPUT_PATH`). Run it twice and
the output bytes are identical.

## v2 notes

v1 was an early edition (cutoff 01:30 UTC, 13 stories). This v2 is the
full-day edition: the vote result, the Windsor welcome, the Kyiv morning
strike, the Beirut second night and the day's market and court news are
all in, and the UTC timeline, region counts and source labels are back.

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/zziayindu/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard)
[![reward](https://make.fun/badge/news-image-20261203/zziayindu/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

# The World in One Day — Thursday 3 December 2026

One image that sums up Thursday 3 December 2026, drawn as a newspaper
front page. Built for the make.fun competition
[news-image-20261203](https://make.fun/bounty/news-image-20261203)
("Sum up 3 December's world news in one image", $100 prize pool, free entry).

## What is in the image

**Early edition.** At build time only the first ~90 minutes of 3 December
(UTC) had passed, so this is an honest early edition: the news cutoff is
**01:30 UTC, Thu 3 Dec 2026**, printed in the footer, and every story in the
image is dated 3 December 2026 UTC. Nothing from 1–2 December is presented
as a 3 December headline; the earlier days live only in the DATE CHECK box,
clearly labelled as earlier.

- **3 headlines:** Kim Jong Un heads home after his first state visit to
  China in 44 years; King Charles welcomes German President Steinmeier at
  Windsor, the first German state visit in 27 years; India's Rajya Sabha
  votes on the delimitation bill (max 850 Lok Sabha seats, 33% for women).
- **5 mid-cards:** North Korea's team to Russia, the Starmer talks, what
  the vote changes, what must happen after the vote, and the gift, the
  tree and the banquet.
- **5 more in ALSO ON**, a world map with 7 numbered pins, a number strip
  (850 / 44 / 178 / 163 / 33% / 27) and a DATE CHECK separating 1 Dec,
  2 Dec and still-to-come items.
- **13 stories, 6 regions, 7 fields, 8 drawn scenes.** All scenes are
  drawn in code; there are no photos in the image.

## How it is built

- `draw.py` — draws `entry.png` (1024×1024, PNG, ~155 KB) with Pillow and
  DejaVu fonts on the builder's machine. It is a build-time tool only and
  never runs in the harness.
- `main.py` — the entry program. Pure Python standard library: it checks
  that `entry.png` is a real PNG under the 1 MiB cap and copies it to
  `MAKEFUN_OUTPUT_DIR`. No network, no Pillow, no fonts at run time.

## Verification

- Every story's UTC date was checked against its source before drawing;
  the per-story record is in the builder log.
- `main.py` was run twice as the `nobody` user with `python3 -P -s`:
  both runs exited 0 and both outputs hash-identically to the repo's
  `entry.png` (sha256 `96b82a5b…aa84`).
- 300 px legibility check: masthead, date line, number strip, all three
  headline titles and all five mid-card titles stay readable at 300 px
  wide. Each of the 8 scenes was checked at 100 px wide and still reads.

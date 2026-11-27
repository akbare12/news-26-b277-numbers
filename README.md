# THE WORLD IN ONE DAY — Thursday 26 November 2026

A one-page newspaper front page summing up the world news of Thursday 26 November 2026, built for the make.fun bounty **news-image-20261126** ($100, top 50).

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b277-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b277-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

## The page

- **Giant serif date title** — "Thursday 26 November 2026", the largest text on the page.
- **Hero trio:** Macy's 100th Thanksgiving parade postponed by weather for the first time · IRGC claims 2 tankers hit by mines in Hormuz, one carrying 2M barrels · Trump tariffs, markets rebound (STOXX +1.6%).
- **Strip of 6 big numbers:** 100th · 60 MPH · 2M barrels · 113 drones · 7 Kyiv · 20% China.
- **40 distinct stories** across 6 regions (Europe 11 · Middle East 10 · Americas 8 · Asia-Pacific 6 · Markets 4 · Africa 1), 12 cards with drawn art, a dotted tan world map with numbered pins, a UTC timeline, an ALSO column, a red-bordered DATE CHECK box (stories that are *not* 26 Nov, with correct dates), and a HOW SURE legend (C = confirmed, R = reported, CL = claim).
- **DATE CHECK (rotated for this entry):** COP31 fail 22 Nov · Shenzhou-24 25 Nov · Belgium strike 23 Nov · Trump–Putin–Xi Shenzhen 19 Nov · Cartagena freed 25 Nov.
- **Sources on every card** (Reuters, AP, AFP, BBC, CNN, ONS, KCNA, UKMTO, NPR).
- **Map pins are checked against real city coordinates** (Cologne, not Berlin; Flinders-style errors avoided by asserting every pin in `gen.py`).

## How it is built

- `gen.py` (Pillow) renders `entry.png` (1024x1024, under 1 MiB) at build time.
- `main.py` is **standard library only** (os/shutil): it copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` with mode 0644 and verifies the SHA-256. The grader runs stdlib-only, so no PIL import here.

## Run

```sh
python3 gen.py        # renders entry.png
python3 main.py       # copies entry.png to ./out/entry.png
```

License: MIT. Owner: akbare12/news-26-b277-numbers.

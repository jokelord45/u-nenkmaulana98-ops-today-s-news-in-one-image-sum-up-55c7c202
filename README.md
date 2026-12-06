# Today's News in One Image — Monday 7 December 2026

[![Bounty](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)
[![Rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/jokelord45/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202#leaderboard)
[![Reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/jokelord45/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)

A program that draws a newspaper-style front page summing up the world news
of Monday 7 December 2026 in a single 1024×1024 PNG: a clear lead story,
four smaller sourced stories, an "In Brief" strip, and small original
illustrations drawn from shapes — no photographs, no network, no external
images.

The stories are real wire reports from Sunday 6 December 2026 — the latest
available at press time — each named with its source and date on the page:

- **Lead:** eight hostages killed as militants storm the Reko Diq mine in
  Pakistan (Reuters, BBC News)
- Hamas military chief killed in a Gaza strike, IDF says (BBC News)
- Fort Hood gunman executed by firing squad, the first U.S. military
  execution since 1961 (The New York Times)
- Five tankers ablaze in the Strait of Hormuz, Iran says (Reuters)
- Schumer to retire in 2028 after nearly 50 years (The New York Times)

## Run it

```sh
pip install -r requirements.txt
python3 main.py            # writes /output/entry.png
```

Local run (writes to a folder of your choice instead of `/output`):

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Output: one PNG, 1024×1024, under 1 MiB, at `entry.png`.

## How it works

`main.py` (Python 3.13 + Pillow) lays out the page with a masthead, dateline,
lead story, a 2×2 grid of story cards and an "In Brief" strip, wrapping text
to fit each column. Every illustration is drawn from simple shapes on a
fixed canvas and scaled to its box, so the lead picture and the card
thumbnails share the same artwork.

---

Built for the [make.fun](https://make.fun/?ref=zba7a30c) bounty
"Today's News in One Image: sum up Monday 7 December 2026 in a single page".

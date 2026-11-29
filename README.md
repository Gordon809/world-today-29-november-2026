# The World Today — 29 November 2026

[![make.fun](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/Gordon809/world-today-29-november-2026/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/Gordon809/world-today-29-november-2026/reward.svg)](https://make.fun/bounty/news-image-20261129)

One image summing up the world's news of Sunday 29 November 2026, in a
BREAKING NEWS broadcast style (1024×576).

## The day's stories

1. **Spain votes in snap election** — millions vote Sunday, far-right Vox in
   sight of power as immigration dominates the race.
2. **Kamchatka M6.7 quake** — strikes 01:15 local, 62 km NNW of Yelizovo;
   deep, no tsunami threat, no casualties reported.
3. **Macy's 100th parade marches** — the centennial Thanksgiving Day Parade
   finally marches in New York after its historic weather postponement, the
   first in 100 years.
4. **Kenya cult leader convicted** — Shakahola cult leader convicted of
   manslaughter of 100+ followers starved to death.
5. **Honduras bus crash** — at least 9 dead as a bus collides and falls into
   a ravine in Comayagua.
6. **Myanmar strikes wedding** — dozens killed as army strikes hit a wedding
   venue and a school.

Ticker: Taiwan final results (KMT 11, DPP 10, nuclear referendum passes
7.4M yes) · Russia launches 162 drones at Ukraine overnight · France falls
into recession · OpenAI sues Apple · Amazon workers strike worldwide ·
Peru military helicopter crash kills 8.

## How it is built

- `draw.py` (Python 3 + Pillow, deterministic) renders `entry.png`
  procedurally — shapes, gradients and text only, no external images.
- `main.ts` (Node 22, standard library only) copies `entry.png` to
  `/output/entry.png`. Run locally with
  `mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts`.

Entry for the [news-image-20261129](https://make.fun/bounty/news-image-20261129)
bounty on [make.fun](https://make.fun/r/5g7k5t7n).

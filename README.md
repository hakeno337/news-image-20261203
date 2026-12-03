[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/hakeno337/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/hakeno337/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

# The Daily Globe — Thursday 3 December 2026

One illustrated broadsheet summing up Thursday 3 December 2026's world news in a single image: Kim Jong Un ends his Beijing visit, the UN finds war crimes in Lebanon, and Kyiv is hit again lead 45 stories from every region, with a numbered world map, a big-number stat strip, and a DATE CHECK box naming what was deliberately left out. Every story names its source outlet.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes out/entry.png (1024x1024, deterministic: repeated runs are byte-identical)
```

The image itself is drawn by `draw_news03.py` (Pillow, run locally to regenerate `entry.png`); `main.py` is the stdlib-only entrypoint the grader runs.

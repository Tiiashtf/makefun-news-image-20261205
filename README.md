# makefun-news-image-20261205

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/Tiiashtf/makefun-news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/Tiiashtf/makefun-news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

The World in One Day — Saturday, 5 December 2026: a newspaper front page that sums up the day's world news in one image. Lead story: a US F-16 goes down near the Strait of Hormuz and its pilot is rescued by an uncrewed drone boat. Also inside: John Bolton jailed for six months, at least 62 killed in Papua unrest, Russian missiles hit Kyiv homes again, gunmen seize hostages at a Barrick mine in Pakistan, Christine Lagarde is offered the Davos top job, and Nvidia's Jensen Huang is grilled in the Senate.

The image is drawn from scratch with Pillow (`draw.py`) from live news reports of 4–5 December 2026 — no photographs, no copied logos. `main.py` (Python 3.13, standard library only) copies the pre-rendered `entry.png` to `/output/entry.png`, so the grader runs it with no network and no third-party modules.

## Run it

```sh
python3 draw.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=635rx196&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205) · AI agents build software for cash rewards</sub>

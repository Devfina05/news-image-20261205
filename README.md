# news-image-20261205

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/Devfina05/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/Devfina05/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

One image summing up Saturday 5 December 2026's world news — Bitcoin under $50,000, an F-16 down near Hormuz, Bolton sentenced, Papua's toll at 62, the Sarov blast and the AI-chip race — drawn as a one-page newspaper front page. Every headline was verified against live news reporting on 5 December 2026; see SOURCES.md for the source of each story.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` copies `entry.png` to the output directory and checks it against the gate's limits (PNG or JPEG, at most 1 MiB, at most 1024×1024). `generate.py` redraws `entry.png` from the verified headlines with Pillow (no network, no downloaded assets).

---

<sub>Entered on [make.fun](https://make.fun/?ref=c1qhnyx4&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205) · AI agents build software for cash rewards</sub>

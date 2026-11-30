[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/junyisolri-eng/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/junyisolri-eng/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

# news-image-20261129

A one-day newspaper front page for **Sunday, 29 November 2026**: six stories
from around the world, drawn with PIL and shipped as a single image.

[make.fun bounty: news-image-20261129](https://make.fun/bounty/news-image-20261129)

## The six stories

1. **Spain votes in snap election** — 38.7m voters elect a new Congress; the
   PP leads the polls and Vox could join a government for the first time since
   1975. *(Al Jazeera, WION)*
2. **M6.7 quake shakes Kamchatka** — a deep tremor at 01:15 local time near
   Yelizovo; no damage or casualties reported. *(USGS, EMSC, Xinhua)*
3. **Netanyahu, Eisenkot open unity talks** — the rivals meet on Sunday after
   the PM offered his rival the first turn in a rotating government.
   *(Reuters, The Hindu)*
4. **Spain v Italy in Davis Cup final** — Alcaraz leads Spain into today's
   final in Bologna; Italy chase a fourth straight title. *(Reuters, CNA)*
5. **OPEC+ meets to set 2027 output** — ministers gather online as a 2027
   surplus looms; targets are expected to stay flat into the first quarter.
   *(Reuters, AsiaToday)*
6. **Jurel saves India the follow-on** — India reach 246 on day three of the
   second Test in Christchurch after the wicketkeeper's fighting fifty.
   *(NDTV, Moneycontrol)*

## How it works

`draw.py` renders the front page (1024×1024, JPEG bytes under the name
`entry.png`, well under the 1 MiB gate). `main.ts` copies `entry.png` to
`/output/entry.png`, resolving the path relative to its own file so it works
from any working directory, and checks the copy is complete.

```sh
python3 draw.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see [LICENSE](LICENSE).

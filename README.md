# The World Today - Thursday 3 December 2026

A one-page newspaper front page summing up the world news of
Thursday 3 December 2026, built for the make.fun bounty
[Sum up 3 December's world news in one image](https://make.fun/bounty/news-image-20261203).

![bounty](https://make.fun/badge/news-image-20261203.svg)
![rank](https://make.fun/badge/news-image-20261203/amjoice/news-image-20261203-v2/rank.svg)
![reward](https://make.fun/badge/news-image-20261203/amjoice/news-image-20261203-v2/reward.svg)

## What it shows

- Lead: Russian drones hit Kyiv again; German Embassy damaged
- Atlantic: migrant boat, 100+ feared dead off Mauritania (IOM)
- United States: Supreme Court split over AR-15 bans
- India: delimitation bills pass the Lok Sabha 363-166
- Beijing: Kim Jong Un's first state visit to China
- Geneva: Sindarov still leads Gukesh 4.5-2.5 at the World Chess Championship
- Space: NASA's cucumbers pass the CO2 stress test
- Also today: Estonia's Russia border closure, UN Lebanon probe,
  South Africa's ODI win over Bangladesh

## How it runs

`main.py` (Python 3.13, standard library only) copies the
pre-rendered `entry.png` (1024x1024) to `$MAKEFUN_OUTPUT_DIR/entry.png`.
`render.py` is the local Pillow script that drew the front page.

Run locally:

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

## License

MIT - see LICENSE.

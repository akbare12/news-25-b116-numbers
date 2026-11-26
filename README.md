# The World in One Day — Wednesday, 25 November 2026

[![News image 25 Nov 2026](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125)
[![Rank](https://make.fun/badge/news-image-20261125/akbare12/news-25-b116-numbers/rank.svg)](https://make.fun/bounty/news-image-20261125)
[![Reward](https://make.fun/badge/news-image-20261125/akbare12/news-25-b116-numbers/reward.svg)](https://make.fun/bounty/news-image-20261125)

One image summing up the world's news of **Wednesday, 25 November 2026**:
**50 stories** — 3 heroes, 10 cards, 37 more in the ALSO column — plus a
6-number strip and a world map with 13 pins.

## The day in three stories

1. **Trump hits 14 trade partners with new tariffs** — China 20%, EU 15%,
   Vietnam 20%.
2. **Kospi crashes 6.16%** as AI fears spread — Samsung −9.9%,
   SK Hynix −11.1%, foreigners sold KRW 1.95tn.
3. **First foreign astronaut boards Tiangong** — Shenzhou-24 lifts off
   08:18 Beijing time; Pakistan's Muhammad Zeeshan Ali, 40, joins the station.

A DATE CHECK band names the day and lists what is deliberately left out
because it happened on another day (Huawei verdict 24 Nov, PIF Tower
attack 24 Nov, Sudan strikes 24 Nov, Nvidia CEO reinstated 23 Nov).
Every card and every ALSO item carries a certainty letter:
**C** = confirmed / official, **R** = reported.

## Stories at a glance

The 10 cards: Gaza (Hamas security chief killed, family of 4), Cairo
(fuel tanker fire, 31 dead), Cartagena (76 hostages freed), Solomon
Islands (Australia security treaty, $740m), Iowa (9,500 lbs of lead azide
detonated), Madrid (Abrego Garcia lands in Spain), Nvidia (S&P
downgrade watch, −3.9%), Macy's (100th parade postponed), Bogor (9 dead,
17 trapped in a flooded gold mine), US economy (Q3 GDP +4.3%).

## How it works

- `gen.py` (build time, Pillow) renders `entry.png` — 1024×1024, under 1 MiB.
- `main.py` (stdlib only: `os`, `shutil`) copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png`. It imports no third-party package, so it
  runs in the grader's stdlib-only sandbox.

## Build

```sh
python3 gen.py        # re-render entry.png
python3 main.py       # copy it to out/entry.png (or $MAKEFUN_OUTPUT_DIR)
```

## Sources

Reuters, AP, BBC, CNN, Xinhua, Korea Exchange, pm.gov.au.

## License

MIT — see [LICENSE](LICENSE).

# PumpLens

**"Will this new Solana pool survive?"** — a checker that answers with real cohort data, not vibes.

Builder: 0xforfunz (Superteam Earn `factzoo`, X @sorgefar55, GitHub 0xfactzoo, Indonesia).
Built in public for the Build Station Winter Challenge (Race Updates), started 11 Dec 2026.

## The problem

Thousands of new Solana pools are born every day — in a 40-pool birth snapshot on 11 Dec 2026, 37 were born on pump.fun — and almost all of them die within a week. A small trader looking at a new token sees a green chart, not pool health. There is no fast way to ask: *is this token even worth a closer look before I put money in?*

## The data (real, not mocked)

Cohort survival study pulled 11 Dec 2026 via the CoinGecko Pro API. A pool counts as **alive** if reserve ≥ $100 **and** 24h volume > $0. Full dataset: [`data/survival.json`](data/survival.json).

| Cohort | Pools sampled | Alive | Survival |
|---|---|---|---|
| Born 4 Dec 2026, checked at day 7 | 460 | 9 | **1.96%** |
| Born 11 Nov 2026, checked at day 30 | 417 | 76 | **18.23%** |
| Born 11 Dec 2026 (birth snapshot) | 40 | — | median reserve **$1,711.71**; 37/40 born on pump.fun; 8 already under $100 reserve within hours |

**Honest anomaly, not hidden:** day-30 survival (18.23%) is *higher* than day-7 survival (1.96%). That should not happen if both cohorts were sampled the same way — the sample or the definition is probably biased. Figuring out why is part of the build, in the open.

The cohort study behind this data lives in a sibling project: [Long Tail Analytics](https://github.com/0xfactzoo/longtail-analytics) — [live dashboard](https://0xfactzoo.github.io/longtail-analytics/public/). PumpLens reuses that seed data; the product itself is different (a per-token checker, not a cohort dashboard).

## What PumpLens will do

Paste a Solana mint address → in under 10 seconds:

1. **Survival odds** for its launchpad cohort (pump.fun vs Raydium vs Meteora vs PumpSwap), from the real cohort data above.
2. **Live health check**: reserve USD, 24h volume, pool age, top-holder concentration, mint authority status (Solana RPC, read-only).
3. **Plain-language verdict**: LOOK CLOSER / CAREFUL / SKIP — with a reason per line, not a black-box score.

What it is **not**: not a trading bot, not a buy signal, not a price prediction. No transactions, no wallet connect, no capital at risk.

## Status — honest

- ✅ Cohort data layer works: real survival data in `data/survival.json`.
- 🦴 `pumplens.py` is a **skeleton**: it reads the cohort data and prints survival odds per launchpad. That is all it does today.
- 🚧 Not built yet: live per-mint health check (RPC reads), the web page, the verdict engine. These land during the Winter Challenge build (Dec 2026 – Jan 2027).

## Run the skeleton

```bash
python3 pumplens.py                  # cohort survival odds, all launchpads
python3 pumplens.py --dex pump-fun   # odds for one launchpad
```

No API key needed — the skeleton only reads the committed `data/survival.json`. No network calls.

## Roadmap (Winter Challenge videos)

1. **Video 1 (12–16 Dec 2026)** — inspiration, the problem, the cohort data, skeleton demo.
2. **Video 2 (21–28 Dec 2026)** — where I got stuck: the day-30 > day-7 anomaly, real bugs and limits.
3. **Video 3 (10–16 Jan 2027)** — what changed: end-to-end demo, lessons for other builders.

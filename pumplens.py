#!/usr/bin/env python3
"""PumpLens — SKELETON (Winter Challenge build, started 11 Dec 2026).

What this does today, and only this:
  reads the committed cohort dataset (data/survival.json) and prints
  pool survival odds per launchpad/DEX.

What this does NOT do yet (planned, not built):
  - live per-mint health check (reserve, volume, holders, mint authority)
  - plain-language verdict for a specific token
  - any network call, any API key, any transaction

Usage:
  python3 pumplens.py                  # odds for all launchpads
  python3 pumplens.py --dex pump-fun   # odds for one launchpad
"""

import argparse
import json
import sys
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / "data" / "survival.json"


def load_cohorts() -> dict:
    if not DATA_FILE.exists():
        sys.exit(f"dataset not found: {DATA_FILE}")
    with DATA_FILE.open(encoding="utf-8") as fh:
        return json.load(fh)["cohorts"]


def print_cohort(name: str, cohort: dict, dex_filter: str | None) -> None:
    print(f"\n== {name} ==")
    print(cohort["definition"])
    if "summary" in cohort:  # birth snapshot, no survival measured yet
        s = cohort["summary"]
        print(f"  pools sampled : {s['n_pools']}")
        print(f"  median reserve: ${s['median_reserve_usd']:,.2f}")
        print(f"  reserve < $100: {s['reserve_lt_100_usd']}")
        print("  born on       : " + ", ".join(
            f"{dex} {n}" for dex, n in sorted(
                s["dex_distribution"].items(), key=lambda kv: -kv[1])))
        print(f"  survival      : {cohort.get('survival_note', 'not measured yet')}")
        return
    pct_key = "survival_day7_pct" if "survival_day7_pct" in cohort else "survival_day30_pct"
    print(f"  pools sampled : {cohort['n_pools']}")
    print(f"  still alive   : {cohort['n_alive']}  ({cohort[pct_key]:.2f}%)")
    per_dex = cohort.get("per_dex", {})
    rows = [(dex, d) for dex, d in per_dex.items()
            if dex_filter is None or dex == dex_filter]
    if dex_filter and not rows:
        print(f"  (no pools from '{dex_filter}' in this cohort)")
        return
    print("  by launchpad (alive / sampled = survival):")
    for dex, d in sorted(rows, key=lambda kv: -kv[1]["n_pools"]):
        print(f"    {dex:<18} {d['alive']:>3} / {d['n_pools']:<3} = {d['survival_pct']:.2f}%")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="PumpLens skeleton: cohort survival odds from data/survival.json")
    parser.add_argument("--dex", metavar="NAME",
                        help="only show odds for this launchpad (e.g. pump-fun)")
    parser.add_argument("mint", nargs="?", metavar="MINT",
                        help="token mint address (live check not built yet)")
    args = parser.parse_args()

    print("PumpLens — will this new Solana pool survive?")
    print("(skeleton: cohort odds only; live per-mint check is not built yet)")
    if args.mint:
        print(f"\nmint {args.mint}: live health check not implemented yet — "
              "showing cohort odds instead.")

    for name, cohort in load_cohorts().items():
        print_cohort(name, cohort, args.dex)

    print("\nAlive = reserve >= $100 AND 24h volume > $0. "
          "Odds are cohort base rates, not a buy signal.")


if __name__ == "__main__":
    main()

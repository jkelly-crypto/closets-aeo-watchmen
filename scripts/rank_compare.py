#!/usr/bin/env python3
"""Compare two rank snapshots for money keywords. Flags drops only if a threshold is set.

Input CSV columns: keyword, position   (blank position means not ranking)
Usage: rank_compare.py this_week.csv last_week.csv [--thresholds config/rankings_thresholds.json]
A drop is position_this - position_last (bigger number = worse).
The threshold is money_keyword_big_move.value[BRAND] (CBD 12, CW 14), approved 2026-12-11.
Pass --brand CBD or CW. Without it, or if the value is null, crossed is null.
"""
import argparse, csv, json, sys

def load(p):
    d = {}
    with open(p, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            v = r["position"].strip()
            d[r["keyword"].strip().lower()] = int(float(v)) if v else None
    return d

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("this_week"); ap.add_argument("last_week")
    ap.add_argument("--thresholds", default="config/rankings_thresholds.json")
    ap.add_argument("--brand", choices=["CBD", "CW"])
    a = ap.parse_args()
    now, prev = load(a.this_week), load(a.last_week)
    try:
        thr = json.load(open(a.thresholds))["money_keyword_big_move"]["value"][a.brand]
    except (OSError, KeyError, TypeError):
        thr = None
    rows = []
    for k in sorted(set(now) | set(prev)):
        p0, p1 = prev.get(k), now.get(k)
        change = (p1 - p0) if (p0 is not None and p1 is not None) else None
        state = None
        if p0 is not None and p1 is None: state = "dropped_out"
        elif p0 is None and p1 is not None: state = "entered"
        crossed = None if thr is None else (change is not None and change >= thr)
        rows.append({"keyword": k, "last": p0, "this": p1, "change": change, "state": state, "threshold_crossed": crossed})
    json.dump({"threshold": thr, "rows": rows}, sys.stdout, indent=2); print()

if __name__ == "__main__":
    main()

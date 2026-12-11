#!/usr/bin/env python3
"""How much does a metric normally move week to week?

Input CSV columns: key, week, value   (key = keyword, page or brand; week sorts as text, e.g. 2026-11-29)
Usage: noise.py series.csv [outliers.csv]
Optional outliers.csv (columns key, week, ...) lists points to leave out. They are reported, not used.
Output: per key and overall, mean and 90th percentile of the absolute week to week change.
Blank values are skipped. No value is filled in.
"""
import csv, json, sys, statistics
from collections import defaultdict

def pct(vals, q):
    s = sorted(vals)
    if not s: return None
    i = min(len(s) - 1, int(round(q * (len(s) - 1))))
    return s[i]

def main():
    series = defaultdict(list)
    out = set()
    if len(sys.argv) > 2:
        with open(sys.argv[2], newline="", encoding="utf-8") as f:
            out = {(r["key"], r["week"]) for r in csv.DictReader(f)}
    skipped = []
    with open(sys.argv[1], newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["value"].strip() != "":
                if (r["key"], r["week"]) in out:
                    skipped.append([r["key"], r["week"], r["value"]]); continue
                series[r["key"]].append((r["week"], float(r["value"])))
    per_key, allc = {}, []
    for k, pts in series.items():
        pts.sort()
        ch = [abs(b[1] - a[1]) for a, b in zip(pts, pts[1:])]
        allc += ch
        per_key[k] = {"weeks": len(pts), "mean_abs_change": round(statistics.mean(ch), 4) if ch else None,
                      "p90_abs_change": pct(ch, 0.9)}
    json.dump({"outliers_left_out": skipped, "overall": {"changes": len(allc),
                           "mean_abs_change": round(statistics.mean(allc), 4) if allc else None,
                           "p90_abs_change": pct(allc, 0.9)},
               "per_key": per_key}, sys.stdout, indent=2); print()

if __name__ == "__main__":
    main()

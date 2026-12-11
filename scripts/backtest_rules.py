#!/usr/bin/env python3
"""Backtest the SEO Watchmen money keyword rules on weekly rank history.

Usage: backtest_rules.py rank_weekly.csv BRAND [top10_keywords.txt]
Input CSV: key, week, value (blank value = not in tracked range).
Rules:
  big_move      one week worse by >= BIG (CBD 12, CW 14). Needs a number in both weeks.
  page_one_exit was in the top 10, then below 10 (or not ranked) for 2 weeks running.
  smoothed_drop 2-week median worse than the 8-week median by more than the keyword's own
                90th percentile weekly move. Needs 6 or more numbers in the 8-week window.
  group_drop    average change of the brand's top 10 keywords that rank in both weeks.
                Threshold shown is above its own 90th percentile (in-sample).
Nulls are never filled in. Output is JSON on stdout.
"""
import csv, json, sys, statistics
from collections import defaultdict

def pct(v, q):
    s = sorted(v); return s[min(len(s) - 1, int(round(q * (len(s) - 1))))] if s else None

def main():
    path, brand = sys.argv[1], sys.argv[2]
    BIG = 12 if brand == "CBD" else 14
    top10 = [l.strip() for l in open(sys.argv[3])] if len(sys.argv) > 3 else None
    S = defaultdict(dict); weeks = set()
    for r in csv.DictReader(open(path)):
        weeks.add(r["week"]); S[r["key"]][r["week"]] = float(r["value"]) if r["value"].strip() else None
    W = sorted(weeks); out = {"brand": brand, "weeks": W, "windows": {}, "fires": defaultdict(list)}
    own_p90 = {}
    for k, v in S.items():
        ch = [abs(v[b] - v[a]) for a, b in zip(W, W[1:]) if v.get(a) is not None and v.get(b) is not None]
        own_p90[k] = pct(ch, 0.9)
    # big move
    n = 0
    for k, v in S.items():
        for a, b in zip(W, W[1:]):
            if v.get(a) is not None and v.get(b) is not None:
                n += 1
                if v[b] - v[a] >= BIG: out["fires"]["big_move"].append([k, b, v[a], v[b]])
    out["windows"]["big_move"] = n
    # page one exit
    n = 0
    for k, v in S.items():
        for i in range(2, len(W)):
            prior = v.get(W[i - 2]); p1, p2 = v.get(W[i - 1]), v.get(W[i])
            if prior is None or prior > 10: continue
            n += 1
            if (p1 is None or p1 > 10) and (p2 is None or p2 > 10):
                out["fires"]["page_one_exit"].append([k, W[i], prior, p1, p2])
    out["windows"]["page_one_exit"] = n
    # smoothed drop
    n = 0
    for k, v in S.items():
        if own_p90[k] is None: continue
        for i in range(5, len(W)):
            win = [v.get(w) for w in W[max(0, i - 7):i + 1]]
            nums = [x for x in win if x is not None]
            rec = [v.get(W[i - 1]), v.get(W[i])]
            if len(nums) < 6 or None in rec: continue
            n += 1
            diff = statistics.median(rec) - statistics.median(nums)
            if diff > own_p90[k]:
                out["fires"]["smoothed_drop"].append([k, W[i], statistics.median(rec), statistics.median(nums), own_p90[k]])
    out["windows"]["smoothed_drop"] = n
    # group drop
    keys = [k for k in (top10 or S.keys()) if k in S]
    gch = []
    for a, b in zip(W, W[1:]):
        pairs = [S[k][b] - S[k][a] for k in keys if S[k].get(a) is not None and S[k].get(b) is not None]
        gch.append({"week": b, "pairs": len(pairs), "avg_change": round(statistics.mean(pairs), 2) if pairs else None})
    vals = [abs(g["avg_change"]) for g in gch if g["avg_change"] is not None and g["pairs"] >= 3]
    out["group"] = {"keywords_used": keys, "weekly": gch, "weeks_with_3plus_pairs": len(vals),
                    "mean_abs": round(statistics.mean(vals), 2) if vals else None, "p90_abs": pct(vals, 0.9)}
    p90 = out["group"]["p90_abs"]
    out["fires"]["group_drop"] = [[g["week"], g["avg_change"]] for g in gch if g["avg_change"] is not None and g["pairs"] >= 3 and p90 is not None and g["avg_change"] > p90]
    out["windows"]["group_drop"] = len(vals)
    out["fires"] = dict(out["fires"]); out["keyword_p90_weekly_move"] = own_p90
    json.dump(out, sys.stdout, indent=1); print()

if __name__ == "__main__": main()

#!/usr/bin/env python3
"""Share of impressions from queries of N or more words (house cut-off: 7) (default 7), per brand file.

Input CSV columns: query, impressions, clicks, page   (page is optional)
Usage: long_query_share.py queries.csv [--min-words 8]
Prints JSON. Never estimates: an empty file gives nulls.
"""
import argparse, csv, json, sys
from collections import defaultdict

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv_path")
    ap.add_argument("--min-words", type=int, default=7)
    a = ap.parse_args()
    tot = long = n = nlong = 0
    pages = defaultdict(int)
    with open(a.csv_path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            imp = int(float(r["impressions"] or 0))
            words = len(r["query"].split())
            tot += imp; n += 1
            if words >= a.min_words:
                long += imp; nlong += 1
                if r.get("page"):
                    pages[r["page"]] += imp
    out = {
        "min_words": a.min_words,
        "queries": n, "long_queries": nlong,
        "impressions": tot, "long_impressions": long,
        "long_share_pct": round(100 * long / tot, 4) if tot else None,
        "top_landing_pages": sorted(pages.items(), key=lambda kv: -kv[1])[:10],
        "note": "Search Console hides anonymous queries. Share is of the visible queries only.",
    }
    json.dump(out, sys.stdout, indent=2); print()

if __name__ == "__main__":
    main()

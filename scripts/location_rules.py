#!/usr/bin/env python3
"""Apply the approved location and money page click rules for one week.

Usage: location_rules.py WEEK   (WEEK is the Sunday, e.g. 2026-11-29)
Reads memory/rankings/weekly/<WEEK>-location-input-cw.csv, -cbd.csv and -daily-totals.csv
(built from scripts/bq_weekly_pull.py queries). Writes <WEEK>-location.json and .csv.

Rule (James, 2026-12-11): 2-week clicks 35% or more below the 8-week average.
  last2 = mean weekly clicks of the last 2 weeks. avg8 = mean weekly clicks of the
  8 weeks before them. Weeks with no rows count as 0 clicks.
Floor: a page on its own only if avg8 >= 20 clicks a week. Pages under it are pooled per
  brand and the same rule is applied to the pooled total.
No threshold is changed here. Values come from config/rankings_thresholds.json.
"""
import csv, json, sys, os
week = sys.argv[1]
W = "memory/rankings/weekly/"
T = json.load(open("config/rankings_thresholds.json"))
DROP = T["location_page_clicks_drop"]["value"]["CBD"]          # 0.35
FLOOR = T["location_page_impressions_floor"]["value"]["floor_clicks_per_week"]  # 20
CWMONEY = T["cw_money_page_clicks_drop"]["value"]["CW"]        # 0.35
pc = lambda a, b: None if not a else (b - a) / a
rows, sig = [], []

# CBD
cbd = list(csv.DictReader(open(W + f"{week}-location-input-cbd.csv")))
clk = [int(r["clk"]) for r in cbd]
avg8, last2 = sum(clk[:8]) / 8, sum(clk[8:]) / 2
ch = pc(avg8, last2)
rows.append(["CBD", "https://www.closetsbydesign.com/locations", "location", avg8, last2, ch, avg8 >= FLOOR, ch <= -DROP])
sig.append({"signal": "CBD /locations clicks, 2-week vs 8-week average", "value": round(last2, 2), "previous": round(avg8, 2),
            "change": round(ch, 4), "source": "BigQuery api_exports.gsc_cbd_data_export, partition date 2026-09-27 to 2026-12-05",
            "threshold_crossed": bool(ch <= -DROP and avg8 >= FLOOR), "route": "needs_james",
            "note": f"Position {cbd[-1]['pos'][:4]} in the week vs {cbd[-2]['pos'][:4]} the week before. Impressions leave out queries over 30 words."})

# CW
cw = list(csv.DictReader(open(W + f"{week}-location-input-cw.csv")))
pool_a = pool_l = 0.0
show_a = show_l = 0.0
for r in cw:
    a, l = float(r["avg8"]), float(r["last2"])
    if r["kind"] == "near_summary":
        pool_a += a; pool_l += l
        rows.append(["CW", f"near pages (pooled, {r['weeks_with_data']} pages)", "location", a, l, pc(a, l), False, None]); continue
    ch = pc(a, l)
    if r["group"] == "money":
        crossed = ch is not None and ch <= -CWMONEY
        rows.append(["CW", r["key"], "money", a, l, ch, None, crossed])
        sig.append({"signal": f"CW money page clicks: {r['key'].split('.com')[1]}", "value": l, "previous": a, "change": None if ch is None else round(ch, 4),
                    "source": "BigQuery api_exports.gsc_data_export", "threshold_crossed": crossed, "route": "needs_james",
                    "note": "Under 12 clicks a week. A 35% move is 1 to 3 clicks."})
    else:
        if a >= FLOOR:
            crossed = ch <= -DROP
            rows.append(["CW", r["key"], "location", a, l, ch, True, crossed])
        else:
            pool_a += a; pool_l += l; show_a += a; show_l += l
            rows.append(["CW", r["key"], "location (pooled, under floor)", a, l, ch, False, None])
pch = pc(pool_a, pool_l)
sig.append({"signal": "CW location pages pooled (4 showrooms + near pages), 2-week vs 8-week clicks", "value": round(pool_l, 2), "previous": round(pool_a, 2),
            "change": round(pch, 4), "source": "BigQuery api_exports.gsc_data_export", "threshold_crossed": bool(pch <= -DROP), "route": "needs_james",
            "note": "Distorted. Near pages only have rows from 2026-11-01 (53 pages, 2 to 5 weeks each), so their 8-week average is low and the pool grows as pages appear."})
sch = pc(show_a, show_l)
sig.append({"signal": "CW 4 showroom pages only, 2-week vs 8-week clicks (watch item, not a rule)", "value": round(show_l, 2), "previous": round(show_a, 2),
            "change": round(sch, 4), "source": "BigQuery api_exports.gsc_data_export", "threshold_crossed": None, "route": "digest_only",
            "note": "Hayward has no impressions in the last 2 weeks (last rows week of 2026-11-15). Las Vegas position 29.3 in the week vs 12.2 on 2026-11-01."})

# site totals (context only)
tot = list(csv.DictReader(open(W + f"{week}-daily-totals.csv")))
for site in ("CBD", "CW"):
    c = [int(r["clk"]) for r in tot if r["site"] == site]
    a, l = sum(c[:8]) / 8, sum(c[8:]) / 2
    sig.append({"signal": f"{site} total clicks (all pages), 2-week vs 8-week average", "value": round(l, 1), "previous": round(a, 1),
                "change": round(pc(a, l), 4), "source": "BigQuery api_exports.gsc_daily_totals", "threshold_crossed": None, "route": "digest_only",
                "note": "Context only. No rule covers site totals." + (" CBD totals step up in the week of 2026-10-18 and sit near the end of the known BigQuery gap (Sep to Oct 20). Cause not known." if site == "CBD" else "")})

json.dump(sig, open(W + f"{week}-location.json", "w"), indent=1)
with open(W + f"{week}-location.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["brand", "page", "group", "avg8_clicks", "last2_clicks", "change", "above_floor", "crossed"])
    for r in rows: w.writerow([round(x, 4) if isinstance(x, float) else x for x in r])
for s in sig: print(s["signal"], "|", s["value"], "vs", s["previous"], "|", s["change"], "| crossed:", s["threshold_crossed"])

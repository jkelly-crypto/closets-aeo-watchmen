#!/usr/bin/env python3
"""Weekly BigQuery pull for SEO Watchmen (read-only).

Two commands:

  sql  --week 2026-11-29 [--weeks 10]
      Print the queries for one run. Every query filters on the `date`
      partition column. The week is the Sunday that starts it.

  log  --purpose ... --tables ... --filter ... --bytes N
      Append one row to memory/rankings/baseline/bigquery_log.csv.

This script does not talk to BigQuery. In the Watchmen sessions the only
BigQuery access is the connector tool (execute_sql_readonly). The `bq` CLI has
no credentials there. Run each printed query with the tool, dry run first, then
log the bytes billed with the `log` command.

Rules built in (set by James, 2026-12-11):
  - Filter on the date partition in every query. Never scan a whole table.
  - Impressions leave out queries over 30 words. Clicks keep them (they are 0).
  - Country filter is lowercase ISO-3: usa.
  - Position is impression weighted.
  - The CBD branded filter from AEO Watchmen is NOT used. On hold until AEO
    Watchmen confirms its fix. CBD numbers carry no brand split.
"""
import argparse
import csv
import datetime as dt
import os
import sys

PROJECT = "closet-world-marketing-data"
LOG = os.path.join(os.path.dirname(__file__), "..", "memory", "rankings", "baseline", "bigquery_log.csv")
LOG_HEADER = ["date", "purpose", "tables", "partition_filter", "bytes_billed"]

# impressions count only for queries of 30 words or fewer
SHORT = "ARRAY_LENGTH(SPLIT(TRIM(query), ' ')) <= 30"
IMP = f"SUM(IF({SHORT}, impressions, 0))"
POS = (f"SAFE_DIVIDE(SUM(IF({SHORT}, position * impressions, 0)), "
       f"SUM(IF({SHORT}, impressions, 0)))")
OVER30 = f"COUNTIF(NOT ({SHORT}))"

CW_LOCATION = r"r'^https?://(www\.)?closetworld\.com/(locations/(las-vegas|hayward|whittier|vista)/?|near/)'"
CBD_LOCATION = r"r'^https?://(www\.)?closetsbydesign\.com/locations/?(\?.*)?$'"


def window(week_sunday, weeks):
    end = week_sunday + dt.timedelta(days=6)
    start = week_sunday - dt.timedelta(days=7 * (weeks - 1))
    return start.isoformat(), end.isoformat()


def queries(week_sunday, weeks):
    start, end = window(week_sunday, weeks)
    part = f"date BETWEEN '{start}' AND '{end}'"
    q = {}
    q["cw_location_pages_weekly"] = {
        "tables": "api_exports.gsc_data_export", "filter": part,
        "sql": f"""SELECT DATE_TRUNC(date, WEEK(SUNDAY)) AS week, page,
  SUM(clicks) AS clk, {IMP} AS imp, {POS} AS pos, {OVER30} AS over30_rows
FROM `{PROJECT}.api_exports.gsc_data_export`
WHERE {part} AND country = 'usa' AND REGEXP_CONTAINS(page, {CW_LOCATION})
GROUP BY week, page ORDER BY page, week"""}
    q["cbd_location_pages_weekly"] = {
        "tables": "api_exports.gsc_cbd_data_export", "filter": part,
        "sql": f"""SELECT DATE_TRUNC(date, WEEK(SUNDAY)) AS week, page,
  SUM(clicks) AS clk, {IMP} AS imp, {POS} AS pos, {OVER30} AS over30_rows
FROM `{PROJECT}.api_exports.gsc_cbd_data_export`
WHERE {part} AND country = 'usa' AND REGEXP_CONTAINS(page, {CBD_LOCATION})
GROUP BY week, page ORDER BY page, week"""}
    q["daily_totals_weekly"] = {
        "tables": "api_exports.gsc_daily_totals", "filter": part,
        "sql": f"""SELECT DATE_TRUNC(date, WEEK(SUNDAY)) AS week, site,
  SUM(clicks) AS clk, SUM(impressions) AS imp, COUNT(*) AS days
FROM `{PROJECT}.api_exports.gsc_daily_totals`
WHERE {part}
GROUP BY week, site ORDER BY site, week"""}
    q["cbd_franchise_hosts_weekly"] = {
        "tables": "api_exports.gsc_cbd_domain_data_export", "filter": part,
        "sql": f"""SELECT DATE_TRUNC(date, WEEK(SUNDAY)) AS week,
  IF(REGEXP_CONTAINS(page, r'^https?://(www\\.)?closetsbydesign\\.com/'), 'www', 'franchise_subdomain') AS host_type,
  COUNT(DISTINCT NET.HOST(page)) AS hosts, SUM(clicks) AS clk
FROM `{PROJECT}.api_exports.gsc_cbd_domain_data_export`
WHERE {part} AND country = 'usa'
GROUP BY week, host_type ORDER BY week, host_type"""}
    return q


def cmd_sql(a):
    wk = dt.date.fromisoformat(a.week)
    if wk.weekday() != 6:
        sys.exit(f"{a.week} is not a Sunday. The week is named by its Sunday.")
    for name, v in queries(wk, a.weeks).items():
        print(f"-- {name}\n-- tables: {v['tables']}\n-- partition filter: {v['filter']}\n{v['sql']};\n")


def cmd_log(a):
    new = not os.path.exists(LOG)
    with open(LOG, "a", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(LOG_HEADER)
        w.writerow([dt.date.today().isoformat(), a.purpose, a.tables, a.filter, a.bytes])
    print("logged", a.bytes, "bytes")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    x = s.add_parser("sql"); x.add_argument("--week", required=True); x.add_argument("--weeks", type=int, default=10); x.set_defaults(f=cmd_sql)
    y = s.add_parser("log")
    for k in ("purpose", "tables", "filter"):
        y.add_argument("--" + k, required=True)
    y.add_argument("--bytes", type=int, required=True); y.set_defaults(f=cmd_log)
    a = p.parse_args(); a.f(a)

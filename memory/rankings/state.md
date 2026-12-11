# SEO Watchmen state

Updated 2026-12-11. Phase 2. Stop 1 and Stop 2 approved by James on 2026-12-11. First live run done by hand for the week 2026-11-29 to 2026-12-05. No schedule exists. Do not create one without James.

- Two layers: money keywords and location pages. Long queries and Profound are AEO Watchmen.
- Weekly steps: `ops/weekly_rankings.md`. Thresholds, with routes: `config/rankings_thresholds.json`.
- Budget caps per run: Semrush 2,500 units, Ahrefs 4,000. Monthly Semrush pull of about 4,200 approved on top. Stop and ask if a run would go over.
- Units per call: `memory/rankings/units_log.csv`. BigQuery bytes: `memory/rankings/baseline/bigquery_log.csv`.
- Search Console source: BigQuery primary for both brands, Ahrefs GSC fallback. Impressions leave out queries over 30 words.
- Latest digest: `reports/weekly/2026-11-29-rankings.md`. Dry run kept at `reports/setup/2026-11-29-rankings-dry-run.md`.
- Latest Sleuth: `reports/investigations/2026-12-11-cbd-total-clicks-sleuth-2.md` (no cause stands).

## Holds

- CBD branded filter: do not reuse AEO Watchmen's filter until AEO Watchmen confirms its fix. Run the Sleuth on total CBD clicks meanwhile. No CBD non-brand baseline.
- Google core update dates: the December 2026 update is logged as pending in `events.md`. Read status.search.google.com each week (blocked in this session). If it cannot be read, take the dates from AEO Watchmen platform signals. Never fill a date from memory.

## Waiting on James

- CBD Search Console property history and any CBD release near Nov 2025.
- Reconnect CW Search Console in Ahrefs (BigQuery is primary meanwhile).
- Dates not set: CW template release (117 pages), CBD /our-locations/ launch.
- CW group drop: how many CW keywords must rank in both weeks before it is computed.
- Confirm the CBD "top 5 money keywords" list used for routing (ranks 1 to 5 of the CBD money list).
- Confirm the "2-week vs 8-week" definition (the 8 weeks before the last 2).
- Lift or keep the CBD branded filter hold.

## Not built yet

- No schedule. Weekly runs are by hand.
- BigQuery pull is a script that writes the SQL (`scripts/bq_weekly_pull.py`). Queries run through the connector tool, because `bq` has no credentials here.
- Location swarm agents have no BigQuery tool. The location file comes from `scripts/location_rules.py` on BigQuery pulls.
- Index and canonical rule waits for the first finished Ahrefs crawl.
- Smoothed drop starts after 12 weeks. New domain in top 3 starts after 4 weekly SERP pulls (pull 1 stored).
- Push needs the plain command `git push -u origin claude/tender-ramanujan-bdgwv0` and James's permission. The classifier denied it twice before it was allowed.

# SEO Watchmen state

Updated 2026-12-11. Phase: Stop 2b (BigQuery source, CBD investigation) waiting for James.

- Two layers: money keywords and location pages. Long queries and Profound are AEO Watchmen.
- Baseline cap 20,000 units across Ahrefs and Semrush. About 2,900 used.
- Report: `reports/setup/2026-12-11-stop2.md`. Dry run digest: `reports/weekly/2026-11-29-rankings.md`.
- Rules proposed and backtested, all values null.
- Waiting on James: approve rules (the 6 Rank Tracker keywords were added 2026-12-11: CW 104, CBD 146; first data arrives with the next Ahrefs update), reconnect CW Search Console.
- Commit prefix: `seo:`. Do not run `ops/weekly_rankings.md` until this file says Phase 2.
- Search Console source is now BigQuery for both brands (Ahrefs GSC is the fallback). Log bytes in `memory/rankings/baseline/bigquery_log.csv`.
- Impressions leave out queries over 30 words.
- Report: `reports/setup/2026-12-11-stop2b.md`. First investigation: `reports/investigations/2026-12-11-cbd-clicks-sleuth.md`.
- Tier 1 product keywords (20, both brands) take precedence. Waiting on James: where to track the untracked ones. Also confirm rebuilt CW money keywords, CW clicks rule (25 or 35 percent), Search Console property history, franchise consolidation date.
- Hold (James, 2026-12-11): do not reuse AEO Watchmen's CBD branded filter in SEO Watchmen until AEO Watchmen confirms its fix. Until then, CBD non-brand numbers use no branded filter and say so. Do not set a CBD non-brand clicks baseline from it.
- Pending event: Google December 2026 core update. Dates not logged yet. See events.md.

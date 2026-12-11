# Events that can move rankings

Append only. Every entry needs a source. The Sleuth tests this list as one possible cause. It is never the default answer.

| Date | Brand | Event | Source |
|---|---|---|---|
| To be set by James | CW | CW location pages move to new templates in one release (117 pages), date to be set by James. | James, handoff 2026-12-11 |
| 2026-11-02 | CW | Data gap: Search Console data in Ahrefs stops after 2026-11-01 (daily rows 100 to 145 clicks, contiguous to 2026-11-01, then none). A broken Ahrefs sync. James will reconnect it. CW layers 2 and 3 stay blank until it is back. | James, Stop 1 answers; Ahrefs gsc-performance-history checked 2026-12-11 |
| 2026-02-14 | CBD | Data gap in Ahrefs history endpoints only: daily history is contiguous 2025-08-01 to 2026-02-13, then none. Page and keyword endpoints still return later weeks, so weekly series are built with gsc-pages. | Ahrefs gsc-performance-history and gsc-pages checked 2026-12-11 |
| To be set by James | CBD | /our-locations/ goes live. Add it to the location tail and log the launch date here. | James, Stop 1 answers |
| 2026-12-10 | CW | Rank Tracker shows "custom walk in closets" 2 on 2026-12-03 and 28 on 2026-12-10. First treated as an outlier. Superseded on 2026-12-11: James said keep the data. See the unstable keyword entry below. | James, Stop 1 answers; Ahrefs Rank Tracker |
| 2026-11-12 to 2026-12-10 | CW | Unstable keyword: "custom walk in closets" ranks 2, 22, 36, 2, 28 (weeks of 11-12, 11-19, 11-26, 12-03, 12-10) on one URL, /products/walk-in-closets, and not at all on 10-22, 10-29, 11-05. No second CW page appears, so this is not a page swap. Data kept. | Ahrefs Rank Tracker rank-tracker-overview with url, checked 2026-12-11 |
| 2026-12-11 | CBD | Correction: Search Console has franchise subdomains. The BigQuery domain property (api_exports.gsc_cbd_domain_data_export) shows about 71 to 80 franchise hosts with about 3,000 to 6,400 clicks a month. The Stop 1 note 'none found' covered only the Ahrefs www property. | BigQuery, checked 2026-12-11 |
| 2026-12-11 | CBD | BigQuery gap: api_exports has no rows for Dec 2025 to Feb 2026, and Sep to Oct 20 2026 are missing or partial. Totals for those months cannot be read from BigQuery. | BigQuery gsc_daily_totals, checked 2026-12-11 |
| 2025-11-17 | CBD | Ahrefs shows average position moving from 13.2 (week of 2025-11-10) to 16.7 and then 21.5 by Dec. First sign of the click decline. Cause under investigation. | Ahrefs Search Console, checked 2026-12-11. See reports/investigations/ |
| 2026-11-06 | CW | CW /near/ page rows first appear in BigQuery (54 pages seen). Earlier weeks have none, so the near group has few weeks of history. | BigQuery gsc_data_export, checked 2026-12-11 |
| 2026-11-15 | CBD | Tracking tools start sending queries of 100 or more words (3,839 distinct in the week of 11-15, 0 clicks). Queries over 30 words are left out of impression metrics. | BigQuery gsc_cbd_data_export, checked 2026-12-11 |
| To be set | both | Google December 2026 core update. Start and end dates not logged yet. Search results dated about 2026-12-08 say Google pre-announced it on 2026-11-24 for sometime in December and has not started it. Not confirmed from a primary page: the Google Search Status Dashboard could not be opened from this network. When the rollout starts, log the start date. When Google marks it complete, log the end date. | Search result snippets only, seen 2026-12-11. Not opened. Check status.search.google.com. |

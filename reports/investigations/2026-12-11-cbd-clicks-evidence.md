# CBD clicks fell: evidence for the Sleuth

Date: 2026-12-11. Requested by James (not an automatic start, so it does not count toward the 2 a week limit).
Question: why did CBD Search Console clicks fall, and when did it start?

James's starting numbers, not reproduced yet:
- BigQuery non-branded clicks fell from 2,040 to 2,741 a month to 475 to 1,111 a month, from Feb 2026.
- Ahrefs total clicks fell from 11,270 (Jan) to 7,177 (Feb). Its history stops after Feb.

Every number below came from a connected tool. Nothing is estimated. Outside pages are blocked, so any test that needs a page is marked "couldn't test".

## Sources and coverage limits

| Source | What it is | Coverage | Gap |
|---|---|---|---|
| BigQuery `api_exports.gsc_daily_totals`, site CBD | Total clicks, matches the Search Console dashboard | 2025-07-02 to 2026-12-09 | No rows Dec 2025 to Feb 2026. Sep 2026 and Oct 2026 partial |
| BigQuery `api_exports.gsc_cbd_data_export` | Query and page rows, www property (URL prefix) | 2025-06-10 to 2026-12-09 | Same gaps. Anonymized queries are not in it |
| BigQuery `api_exports.gsc_cbd_domain_data_export` | Query rows, domain property (www plus franchise subdomains) | 2025-06-21 to 2026-12-09 | Same gaps |
| BigQuery native exports `searchconsole_cbd*` | Google bulk export | 2026-10-21 onward (domain: 2026-11-01) | Too short for this question |
| BigQuery GA4 `ga4_cbd_data_export`, `ga4_cbd_franchise_data_export` | Organic sessions | 2025-07 onward | None checked |
| Ahrefs Search Console (www property) | Weekly clicks and average position | History endpoint stops 2026-02-13. Page and keyword endpoints work | Conflicts with BigQuery months |

Bytes scanned for this work are in `memory/rankings/baseline/bigquery_log.csv`. All queries filtered on the date partition.

## Finding 1: BigQuery hides the start of the drop

Total CBD clicks by month (`gsc_daily_totals`):

| Month | Clicks |
|---|---|
| 2025-07 | 20,580 |
| 2025-08 | 22,297 |
| 2025-09 | 19,200 |
| 2025-10 | 18,706 |
| 2025-11 | 12,716 (data to about 11-22 only) |
| 2025-12 to 2026-02 | no rows |
| 2026-03 | 13,435 |
| 2026-04 | 13,866 |
| 2026-05 | 13,997 |
| 2026-06 | 15,550 |
| 2026-07 | 14,096 |
| 2026-08 | 13,639 |
| 2026-09 | 1,990 (gap) |
| 2026-10 | 7,800 (partial) |
| 2026-11 | 10,846 |

Totals sit near 19,000 to 22,000 a month before Nov 2025 and near 13,500 to 15,500 a month from Mar to Aug 2026. That is about 30 percent lower. The step happened inside the missing months.

Ahrefs weekly clicks (US, www) show where it started:
- About 2,150 a week in Oct and early Nov 2025.
- Average position went from 13.2 (week of 2025-11-10) to 16.7 (week of 11-17), then 19.5, then 21.5 through Dec.
- Weekly clicks about 1,500 to 1,750 in Dec. 2,576 in the week of 12-29. About 2,000 to 2,500 in Jan.
- 1,903 (week of 02-02) and 1,469 (week of 02-09).

Caution from the Skeptic: BigQuery clicks per day in Nov 2025 (578) were close to Oct (603), and Ahrefs weekly clicks (about 9,200 a month) do not reconcile with BigQuery (18,706 in Oct). Average position is weighted by impressions. So the mid Nov start is a low confidence reading. The click step down sits in the Dec to Feb gap.

## Finding 2: the non-brand fall is much bigger than the traffic fall

www export, non-brand clicks per month (my brand regex: `closets? by design|closetsbydesign|closets? by desing`):
- Jul to Nov 2025: 2,937 / 3,272 / 2,818 / 2,815 / 2,620.
- Mar to Nov 2026: 924 / 988 / 1,022 / 2,822 (June) / 828 / 800 / 661 / 589 / 785.

These do not match James's 2,040 to 2,741 and 475 to 1,111. The likely cause is a different brand filter or property. Not resolved. The June 2026 spike is unexplained.

Share of total clicks that the query export can see:

| Month | Export clicks over total clicks |
|---|---|
| 2025-07 | 47% |
| 2025-11 | 53% |
| 2026-03 | 33% |
| 2026-08 | 34% |
| 2026-11 | 34% |

The visible share fell. More clicks are in anonymized queries. A query-level non-brand count would fall even if clicks did not. This is partial evidence of a measurement effect.

GA4 organic sessions, CBD www:
- 2025-11: 11,118. 2025-12: 10,190. 2026-01: 13,624. 2026-02: 8,370 (19 days).
- 2026-05: 13,431. 2026-06: 15,013. 2026-07: 24,754 (engaged sessions only 7,177, looks like junk traffic).
- 2026-08: 10,184. 2026-09: 9,858. 2026-10: 9,206. 2026-11: 9,559.
- Franchise organic sessions are stable at about 4,000 to 4,900 a month (6,904 in Nov 2026).

GA4 organic is down 14 percent Nov 2025 to Nov 2026 (11,118 to 9,559). It is about 30 percent below Jan 2026 (13,624). GA4 for Jul to Oct 2025 was not pulled, so the pre-drop level is unknown. Corrected: an earlier draft said a flat 30 percent. The Search Console total clicks fall is about 30 percent. The non-brand query click fall is about 70 percent.

## Finding 3: domain property and franchise subdomains

Domain property (www plus franchise subdomains), clicks from non-www hosts: 6,376 (Jul 2025), 6,090, 5,176, 5,127, 3,378 (Nov 2025, 23 days), 4,679 (Mar 2026), 4,342, 4,270, 4,428, 4,629, 4,457 (Aug 2026), 3,026 (Nov 2026).
- www clicks in the domain property fell from 9,592 (Jul 2025) to 4,300 (Mar 2026).
- Franchise hosts seen: about 71 in 2025, about 80 in 2026. The count rose.
- The consolidation date is unknown. No file in this repo or tool shows it.

## Finding 4: Google updates (unverified)

Search snippets only. Pages were not opened, so these are not sources.
- December 2025 core update: reported as 2025-12-11 to 2025-12-29.
- November 2026 core update: reported as 2026-11-10 to 2026-11-24.
- The first CBD position drop (week of 2025-11-17) is before the December 2025 update.

## Finding 5: impressions are inflated by tracking tools (update 3)

CBD www export, queries over 30 words:

| Week starting | Distinct queries of 100 or more words | Impressions from queries over 30 words | All impressions | Clicks from queries over 30 words |
|---|---|---|---|---|
| 2026-10-25 | 1 | 8 | 162,571 | 0 |
| 2026-11-01 | 0 | 4 | 199,040 | 0 |
| 2026-11-08 | 1 | 13 | 195,627 | 0 |
| 2026-11-15 | 3,839 | 20,469 | 193,679 | 0 |
| 2026-11-22 | 3,971 | 12,778 | 178,284 | 0 |
| 2026-11-29 | 4,238 | 13,994 | 202,485 | 0 |
| 2026-12-06 (partial) | 2,734 | 4,109 | 111,010 | 0 |

Since 2026-10-15: 4,517 distinct queries of 100 or more words, 50,971 impressions, 0 clicks. This confirms James's count of about 3,800 starting mid Nov. The weekly share is about 6 to 11 percent of impressions. Rule from James: leave queries over 30 words out of impression metrics.

## Competing explanations for the Sleuth to test

The Lead must write at least three with a test that could disprove each. James asked for these three:
1. A Search Console property or tracking change.
2. The franchise site consolidation.
3. A Google update.

Also candidates from the data:
4. Ranking loss on www (position 13.2 to 21.5 from mid Nov 2025).
5. Seasonality (under 12 months of usable history, weak test).
6. Real traffic loss (GA4 organic about 30 percent down).

## Tests already run with tool data

| Hypothesis | Test | Result |
|---|---|---|
| Property or tracking change | Does the visible-query share of clicks shift? Do totals and exports diverge? | Visible share fell from about 50 percent to about 33 percent. Totals fell too, by about 30 percent. Partly a measurement effect, but totals also fell, so not the whole story |
| Franchise consolidation moved clicks | Did franchise host clicks rise as www fell? | Franchise clicks fell about 27 percent, www about 55 percent. Host count rose. Clicks did not move across. Not supported, but the consolidation date is unknown, so the test is weak |
| Google update | Did the drop start after 2025-12-11? | Position drop starts the week of 2025-11-17. Before the update. A later leg in Feb is after it. Update dates unverified |
| Ranking loss | Did average position worsen before clicks fell? | Yes, 13.2 to 21.5 from mid Nov 2025 |
| Seasonality | Same months last year | Couldn't test well. Data starts Jun to Jul 2025 |
| Real traffic loss | GA4 organic sessions | Down 14 percent Nov to Nov. Pre-drop months (Jul to Oct 2025) not pulled. Partly supported |

## Tests that need a page or more data

- Did the www pages change URL, canonical or template in Nov 2025? Couldn't test. Outside pages are blocked.
- Did Search Console property setup change? Couldn't test. No settings access.
- Anonymized query share before Oct 2026. Couldn't test. The native flag starts 2026-10-21.
- Ahrefs history after 2026-02-13. The endpoint is empty. Not a test, a gap.

## Assumptions

- Brand regex is mine. It differs from James's.
- Country filter on the query exports is `usa`. Daily totals have no country filter.
- Week is Sunday to Saturday.
- GA4 organic means `sessionDefaultChannelGroup` is Organic Search.

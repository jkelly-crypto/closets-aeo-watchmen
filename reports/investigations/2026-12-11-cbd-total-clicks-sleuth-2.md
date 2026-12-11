# CBD total clicks: Sleuth run 2

Date: 2026-12-11. Brand: CBD only. Draft for James. Nothing here is a fix.

This run follows James's Stop 2 answers (item 5): run the Sleuth on total CBD clicks, test whether the break starts on 2026-02-13, test the franchise idea from the data, and mark property history and releases near Nov 2025 "couldn't test yet". The CBD branded filter from AEO Watchmen is on hold, so no brand split is used anywhere.

The Sleuth Lead cannot dispatch Investigators in this environment (it has no way to call them). The main session ran the tests. The Skeptic review is appended at the end.

## What the data shows

Source for all rows: BigQuery `closet-world-marketing-data`, read-only, filtered on the date partition. Bytes are in `memory/rankings/baseline/bigquery_log.csv`.

| Measure | Value | Source table |
|---|---|---|
| Total CBD clicks, Nov 2025 vs Nov 2026, aligned weeks | -33.3%, -32.6%, -33.2% | gsc_daily_totals |
| Total CBD clicks, Jul 2025 vs Jul 2026, weekly mean | 4,930 to 3,229 (-34.5%) | gsc_daily_totals |
| Weekly mean Mar to Aug 2026 | 3,237, flat | gsc_daily_totals |
| Last 2 weeks (11-22, 11-29) vs Aug 2026 mean | 2,267 vs 3,083 (-26.5%) | gsc_daily_totals |
| Impressions, week of 2025-11-09 vs 2026-11-08 | 303,268 vs 253,476 | gsc_daily_totals |
| Click rate, same weeks, then week of 2026-11-29 | 1.33%, 1.07%, 0.80% | gsc_daily_totals |
| Short queries (30 words or fewer) average position, 11-01 to 11-29 | 9.03, 10.11, 10.86, 12.30, 12.66 | gsc_cbd_data_export |
| Long queries (over 30 words) average position, same weeks | 2.25 to 11.92, then 5.65, 6.34, 5.35 | gsc_cbd_data_export |
| www clicks Jul 2025 to Jul 2026 | -54.6% | gsc_cbd_domain_data_export |
| Franchise subdomain clicks Jul 2025 to Jul 2026 | -28.0% | gsc_cbd_domain_data_export |
| Franchise hosts with rows | 71 (Jun 2025) to 80 (Nov 2026) | gsc_cbd_domain_data_export |
| Ahrefs www property weekly clicks, weeks of 11-10, 11-17, 11-24 (2025) | 2,443, 2,144, 1,807 (-26.0%) | Ahrefs gsc-performance-history |
| Ahrefs average position, 2025-11-10 to 2025-12-08 | 15.0 to 22.1 | Ahrefs gsc-performance-history |

The query export holds about 31% of total clicks (719 of 2,353 in the week of 2026-11-29). The rest are anonymized queries. The www and franchise split above covers the exported part only.

## Explanations and tests

| # | Explanation | Test | Result |
|---|---|---|---|
| 1 | A Google ranking change cost CBD position | Position and click rate around the Nov 2026 window. Same for Nov 2025 | **Not disproved. Weak.** Short query position worsened by 3.6 from 11-01 to 11-29 (5 weekly points, impression weighted, 31% export only) and click rate fell from 1.07% to 0.80%. The Nov 2026 update start (2026-11-10) comes from search snippets only. The Nov 2025 step has no update date. This test could not fail on any position dip. It would fail if short query position returned to its 11-01 level while clicks stayed down, or if the update window were verified as not overlapping |
| 2 | Tracking tools with 100 word queries pulled the average position down | Split position by query length | **Disproved for Nov 2026, in the query export only.** Long queries rank better (about 5 to 6) and short queries slipped by themselves. It cannot explain Nov 2025: the tracking queries start in the week of 2026-11-15 |
| 3 | A property or data break explains the drop | Look for a step at 2026-02-13 | **Couldn't test.** BigQuery has no CBD rows from 2025-11-24 to 2026-02-28. Ahrefs history ends on 2026-02-13 and its last week is partial. A step on that day cannot be seen in either source. Ahrefs falling from the week of 2025-11-17 only shows Ahrefs has a decline earlier than that day. Next test: Ahrefs gsc-pages weekly totals on both sides of 2026-02-13 |
| 4 | Franchise consolidation moved clicks | www vs franchise clicks and host counts over time | **Cannot be ruled out.** The export holds about 31% of clicks, so anonymized clicks and whole hosts can move without showing. No consolidation date exists. In the exported part there is no shift into www: www fell more than franchise and its share fell from 60.8% (Jul 2025) to 49.4% (Jul 2026). That is as consistent with www pages being lost or redirected as with no consolidation. Franchise hosts with rows held at 71 to 80 (a count of hosts with rows, not live sites) |
| 5 | Seasonality | Year on year comparison | **Weak test, no conclusion.** The gap was -34.5% in July and about -33% in November. That looks like a level shift, not a seasonal swing, but only one earlier year exists and BigQuery has a hole from 2025-11-24 to 2026-02-28 |
| 6 | Fewer searches (demand) | Impressions | **Unclear.** Impressions fell 16.4% year on year (303,268 to 253,476) while clicks fell 32.6%. Inside Nov 2026 impressions rose 16.8% (253,476 to 295,961) while clicks fell. Tracking tool queries may inflate 2026 impressions from 2026-11-15, so the Nov 2026 rise and the click rate row are not safe to read as a demand finding |
| 7 | A CBD site release or property change near Nov 2025 | Needs James's release list and property history. `events.md` has no CBD release entry for Nov 2025 | **Couldn't test yet** |

## Two drops, two series, no overlap

1. Ahrefs www property: clicks and position fall from the week of 2025-11-17. This is Ahrefs only.
2. BigQuery totals: 2,672 (week of 11-01) to 2,353 (week of 11-29), -11.9%, with short query position slipping. This is BigQuery only. Clicks on the query export fell 7.6% over the same weeks.

BigQuery's weekly total was 3,805 before its winter gap and 2,750 to 3,100 after it. That is a level change across a three month hole, not a drop date.

## What is not explained

- BigQuery daily totals step up from 1,361 (week of 2026-10-11) to 1,996 and then 2,630 (weeks of 10-18 and 10-25). That is a data issue near the end of the known partial period (Sep to Oct 20), not a traffic gain. It is not explained. Weeks before 10-18 should not be used as a level.
- Ahrefs and BigQuery are different series (2,443 vs 4,026 for the same week, cause not known). No timing or level comparison is made across them.
- The Nov 2026 drop sits on a BigQuery series that was still settling after the Oct 18 and Oct 25 step. Read it as a lead, not a measured drop.

## Assumptions

1. The `gsc_daily_totals` CBD series is the site total. Its description says it matches the Search Console dashboard. Not checked against the UI.
2. Weeks are Sunday to Saturday. Weeks with fewer than 7 days are not used as levels.
3. The Nov 2026 core update dates come from search snippets and were not opened. The Search Status Dashboard is blocked from this session.
4. The Ahrefs www property and the BigQuery totals may not cover the same properties. Their levels differ (2,443 vs 4,026 for the same week) and are not compared as levels.

## Needs from James

- Search Console property history for CBD and any site release near Nov 2025 (test 7).
- Google update dates from the Search Status Dashboard (a person can open it, this session cannot).
- Lift of the CBD branded filter hold, once AEO Watchmen confirms its fix.

## Skeptic review (2026-12-11)

Verdict: weaken. Main fix: test 3 is relabeled "couldn't test", and cross-source timing and level comparisons are dropped. Other points applied above:

- Test 1 now says what would kill it, and that it is weak.
- Test 2 is limited to Nov 2026 and the query export.
- Test 4 says it cannot be ruled out.
- Test 5 and 6 are no longer called disproved or not supported.
- "Two drops" no longer claims a shared timeline.

Extra tests the Skeptic suggested, not run yet:

1. Ahrefs gsc-pages weekly totals on both sides of 2026-02-13 (same series).
2. A fixed set of stable queries and pages, position over time.
3. The same franchise hosts in GA4 and Search Console. GA4 is not connected.
4. An older year (Nov 2024) if any data exists.

**Result of this run: no cause stands.** Ranking change is the only explanation not disproved, and it is weak.

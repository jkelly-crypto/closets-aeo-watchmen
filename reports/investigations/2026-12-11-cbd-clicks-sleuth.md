# CBD clicks fell: Sleuth report

Date: 2026-12-11. Brand: CBD only. Asked by James (does not count toward the 2 a week limit). Draft for James.
Source of all numbers: `reports/investigations/2026-12-11-cbd-clicks-evidence.md` (the evidence file). I made no new tool calls and no new measurements.

## Signal

CBD Search Console clicks fell. Total clicks went from about 19,000 to 22,000 a month (Jul to Oct 2025) to about 13,500 to 15,500 a month (Mar to Aug 2026), about 30 percent lower. Ahrefs puts the start in the week of 2025-11-17, when average position went from 13.2 to 16.7, then 19.5, then 21.5 through Dec. BigQuery has no rows for Dec 2025 to Feb 2026, so it cannot show the start.

## How this was run

- I could not send Investigators or the Skeptic. My tools here do not include a way to launch other agents. So there were no Investigator runs and no Ahrefs or Semrush calls. Every test result below is read from the evidence file.
- The "Skeptic" section is my own self-review, not the Skeptic agent. It must be run before anyone relies on this. Nothing here counts as Skeptic-reviewed.

## Explanations and verdicts

Verdict words: disproved, not disproved, couldn't test. Not disproved is not confirmed.

| # | Explanation | Test that could kill it | Result (evidence file) | Verdict |
|---|---|---|---|---|
| a | Search Console property or tracking change | Kill it if total clicks, which do not depend on the query export, stay flat while only the query export falls. Also kill it if GA4 organic stays flat | Total clicks fell about 30 percent. GA4 organic is mixed (see Skeptic). Query-visible share of clicks fell from about 50 percent to about 33 percent, so the non-brand query count is inflated by a measurement effect | Disproved as the cause of the total fall. Not disproved as a cause of part of the non-brand fall. Property change history couldn't be tested (no settings access) |
| b | Franchise site consolidation | Kill it if the consolidation date is after Nov 2025, or if franchise clicks did not change when www fell | Date unknown. Franchise clicks fell about 27 percent (6,376 to 4,679) while www fell about 55 percent (9,592 to 4,300). Host count rose from about 71 to about 80. Clicks did not move across | Couldn't test (no date). The "clicks moved across" version is not supported. A "pages removed or redirected, clicks lost" version is not tested |
| c | Google update | Kill it if the position drop began before the update | Position drop began the week of 2025-11-17. The Dec 2025 update is reported as 2025-12-11 to 12-29. The Nov 2026 update (11-10 to 11-24) is too recent to explain a 2025 drop | Couldn't test, because the update dates came from search snippets, not opened pages. If the dates hold, it is disproved as the start. A later leg in Dec or Feb is not excluded |
| d | Ranking loss on www | Kill it if position did not worsen before clicks fell | Position went 13.2 to 21.5 from mid Nov 2025. Clicks fell after | Not disproved. This is a symptom. It names no cause |
| e | Real traffic loss | Kill it if GA4 organic sessions are flat | GA4 organic: Nov 2025 11,118, Dec 10,190, Jan 13,624, May 13,431, Jun 15,013, Aug 10,184, Sep 9,858, Oct 9,206, Nov 2026 9,559 | Not disproved, but the 30 percent claim is not shown by these months (see Skeptic) |
| f | Seasonality | Kill it if the same months last year show no dip | Data starts Jun to Jul 2025. There is no prior winter | Couldn't test |
| g | Event in `events.md` (site change, template release) | Kill it if no logged CBD event sits near Nov 2025 | `events.md` has no CBD event near Nov 2025. It has only the Ahrefs history gap from 2026-02-14 and an unset /our-locations/ launch date. A missing entry does not prove no change | Not disproved. Couldn't test the page side (URL, canonical, template) because outside pages are blocked |

## Skeptic (Lead self-review, not the agent)

1. The 30 percent GA4 claim is weak. Jan 2026 (13,624) and Jun 2026 (15,013) are above Nov 2025 (11,118). Jul 2026 (24,754) looks like junk traffic. Aug to Nov 2026 is about 9,200 to 10,200, which is about 14 percent under Nov 2025, and Nov 2025 was already inside the drop. I have no GA4 figure for Jul to Oct 2025, so a before and after GA4 comparison is not possible.
2. Ahrefs and BigQuery do not agree on level. Ahrefs weekly clicks in Feb 2026 (1,469 to 1,903) are far below one quarter of BigQuery's Mar 2026 month (13,435). Different property, country or definition is likely but unchecked. James's own Ahrefs figures (11,270 Jan, 7,177 Feb) also do not match the weekly series in the file. Not reconciled.
3. Test (a) used my brand regex, not James's. The non-brand numbers do not match James's. The June 2026 spike (2,822) is unexplained.
4. Test (b) is weak without the date. Clicks "not moving across" does not rule out consolidation. Lost or redirected pages would look the same.
5. The leading explanation names a symptom (ranking loss). It does not say why rank fell. Do not read it as a root cause.
6. The tracking-tool queries (100 or more words, 0 clicks, from mid Nov 2026) inflate impressions only. They have no clicks, so they do not explain a click fall. They start a year after the drop.

## What stands

- Known (measured): total CBD clicks are about 30 percent lower in Mar to Aug 2026 than in Jul to Oct 2025. Average position worsened from 13.2 to 21.5 starting the week of 2025-11-17. The visible-query share of clicks fell from about 50 to about 33 percent. Franchise organic sessions are stable. The 3,800 long tracking-tool queries start mid Nov 2026 and have 0 clicks.
- Likely: a real ranking loss on www began in mid Nov 2025. Confidence in "ranking loss began then" is moderate. Confidence in any cause is low. Part of the non-brand "70 percent" fall is a measurement effect, so do not quote it as a traffic fall.
- Not disproved, not confirmed: a site change on www near Nov 2025 (b or g). It fits the timing best because the Dec 2025 update came after the drop. It has no direct evidence.
- Couldn't test: Search Console property history, consolidation date, page URL, canonical or template changes, update dates, seasonality, anonymized share before Oct 2026, Ahrefs history after 2026-02-13.

## Assumptions

- The evidence file is correct as written. I did not rerun any query.
- Brand regex is the file's, not James's. Country filter `usa` on query exports. Weeks run Sunday to Saturday. GA4 organic is Organic Search channel.
- Update dates are unverified snippets and are used only as a conditional.
- "About 30 percent" is my rounding of midpoints of the monthly ranges in the file.
- Ahrefs weekly data is www property, US. BigQuery daily totals have no country filter.

## What James would need to give to settle it

1. Search Console property change history for CBD (properties added, removed, or switched, with dates).
2. The date of the franchise consolidation, and which www pages moved, redirected or were removed.
3. Any CBD site, template, URL or canonical release near Nov 2025, to log in `events.md`.
4. James's brand filter and property for the 2,040 to 2,741 and 475 to 1,111 figures.
5. Ahrefs and Search Console data for Dec 2025 to Feb 2026 (the BigQuery gap), or a reconnect of the export.
6. GA4 organic sessions for Jul to Oct 2025 for a fair before and after.
7. Permission to open the Google update pages, or James's own dates for the updates.

No fix is proposed. Any fix goes to James, who sends it to the CBD content engine.

## Skeptic review (run 2026-12-11, read only)

Verdict: weaken. No cause stands. Confidence in the mid Nov 2025 start is low.

1. The start rests on Ahrefs alone. BigQuery clicks per day: Oct 603, Nov (to about 11-22) 578. That is about 4 percent lower, not a drop. Ahrefs weekly clicks (about 9,200 a month) are far below BigQuery (18,706 for Oct). Not reconciled.
2. Average position is impression weighted. New long tail impressions can lower it with no rank loss. Test on a fixed set of stable queries and pages.
3. Google update: not excluded for the click step. The step sits in the Dec to Feb gap, and the Dec 2025 update window (12-11 to 12-29) is inside it. Update dates are snippets, not opened.
4. Property or tracking test could not fail on scope. The totals property is not stated, and www plus franchise hosts (15,968) does not equal total clicks (20,580) in Jul 2025.
5. Franchise: Search Console franchise clicks fell 27 percent while GA4 franchise sessions stayed at 4,000 to 4,900. That points to a measurement difference. Compare the same hosts in both sources.
6. The ranking loss explanation should not lead. No CBD release is logged, and "fits timing best" has no evidence.
7. GA4 falls from Jun 2026 (15,013) to Aug 2026 (10,184). No GA4 for Jul to Oct 2025. Seasonality is not excluded.
8. The 30 percent figure is a level change across a 3 month gap. It says nothing about timing or cause.

Open: when clicks really fell, which property the totals cover, and whether the position change is real.
Note: the Lead could not dispatch Investigators, so no new Ahrefs or Semrush tests ran. All results use the evidence file.

# SEO Watchmen: week of 2026-11-29 to 2026-12-05 (dry run)

Sample digest from the dry run of `ops/weekly_rankings.md`. All thresholds are still null, so nothing is marked as crossed. Backtest of the proposed rules is in the Stop 2 report. Sentinels and the Sleuth were not run. Numbers come from the baseline pulls.

## Needs you

1. **CW Search Console is down.** No data after 2026-11-01. CW location pages are blank. Source: Ahrefs gsc-performance-history, 2026-12-11.
2. **CBD `/locations` position slipped to 4.9** (3.7 the week before, 2.9 to 3.3 in October). Clicks rose to 109 from 81. Impressions 8,801. Source: Ahrefs gsc-pages. No threshold set, so this is a watch item.
3. **CBD near-me flag.** `/schedulerequests?m_code=` pages are the top pages for CBD near-me queries. They are not tracked in the location tail. Source: Ahrefs gsc-pages, 2026-10-01 to 2026-11-30.
4. **CBD money keyword moves.** "pantry design" 3 to 15 would trip the proposed big-move rule (12 positions). "closet builder" 1 to 11 (10 positions) would not. "custom closet companies" left the tracked range (was 8). The other proposed rules need more weeks than the baseline has. Source: Ahrefs Rank Tracker, 2026-12-05 vs 2026-11-28.
5. **Rules need your decision.** See `reports/setup/2026-12-11-stop2.md`.

## Layer 1: money keywords (movers only)

| Brand | Keyword | Last week | This week | Source |
|---|---|---|---|---|
| CBD | closet design | 17 | 4 | Ahrefs Rank Tracker |
| CBD | custom closets | 9 | 7 | Ahrefs Rank Tracker |
| CBD | custom closet systems | 14 | 10 | Ahrefs Rank Tracker |
| CBD | closet builder | 1 | 11 | Ahrefs Rank Tracker |
| CBD | pantry design | 3 | 15 | Ahrefs Rank Tracker |
| CW | custom closets (California, phone) | 26 (12-05) | 18 (12-11) | Semrush |
| CW | custom closets (Las Vegas, desktop) | 21 (12-05) | 9 (12-11) | Semrush |

CW "custom walk in closets" went 2 to 28 on the same URL. It is marked unstable and the data is kept. CW "custom closets" is not tracked in Ahrefs. Semrush is the source.

## Layer 2: location pages

| Brand | Page | Clicks | Impressions | Position |
|---|---|---|---|---|
| CBD | /locations | 109 (81 before) | 8,801 | 4.91 (3.73 before) |

CW: blank, Search Console is down.

Long-query share and Profound prompts belong to AEO Watchmen and are not in this digest.

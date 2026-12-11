# Behavior notes, Phase 1

Written 2026-12-11. Window 2025-08-01 to 2026-11-30.

## Bottom line

- No per-month query metrics were computed. This session had no code or shell tool, so the retrieved Search Console rows could not be summed or weighted. All metric cells are null. Nothing is estimated.
- CBD query rows were retrieved for all 16 months. CW has no query-level data from any connected tool.
- Outside research is blocked. No evidence rows.

## Method (for when the numbers are computed)

- Tool: Ahrefs `gsc-keywords` (project 8553153 for CBD), one call per calendar month, web search, country US, limit 10000.
- Month totals: Ahrefs `gsc-performance-history`, monthly, country US.
- Words: split the query on whitespace and count the pieces.
- Mean words: weighted by impressions.
- 7 plus share: impressions of queries with 7 or more words, divided by impressions of retrieved queries.
- Question share: impressions of queries whose first word is who, what, when, where, why, how, can, does, do, is, are, should, which or will.
- Coverage: impressions of retrieved queries divided by the month total. Anonymous share is 1 minus coverage. It is an upper bound on hidden queries.
- Branded-excluded cut: drop queries containing closets by design, closet by design, closetsbydesign, closet world, closetworld.

## Which months returned query data

| Month | CBD gsc-keywords | CW gsc-keywords |
|---|---|---|
| 2025-08 to 2026-11 (all 16) | Rows returned (each about 147k to 154k characters) | Not retried (failed 3 times for the Alpha: "No GSC data available") |

CBD month totals from the history endpoint exist only for 2025-08 to 2026-02. So coverage cannot be computed for 2026-03 to 2026-11 even after the rows are summed, unless another source gives the month total.

## Row cap warning

The size of each CBD pull suggests about 1000 rows, although limit 10000 was passed. Rows were not counted. If the cap is real, the retrieved queries are the top queries by impressions. Long queries sit in the tail, so a long-query share from these rows would be too low. Check the row count first when the numbers are computed.

## Month totals, US, web

CBD (history, 2025-08 to 2026-02 only): impressions 1,213,634; 789,984; 617,980; 681,299; 806,762; 921,210; 584,994. Clicks 12,680; 10,640; 9,942; 8,276; 7,698; 10,162; 6,529. Later months null.

CW (history, 2026-01 to 2026-11): impressions 117,804 (partial); 605,258; 625,906; 528,906; 530,556; 433,468; 354,962; 280,160; 267,258; 296,803; 11,894 (partial). Clicks 871; 4,895; 4,499; 4,840; 5,876; 5,350; 3,463; 2,881; 3,133; 3,110; 106. Earlier months null (no rows).

## Where the raw rows are

Raw CBD pulls are saved by the tool harness outside the repo, in `/root/.claude/projects/-home-user-closets-aeo-watchmen/f223b293-69f4-5df3-9a6b-217e06ae155d/tool-results/`. Month to file suffix, assuming results came back in call order:

2025-08 h1l0s5; 2025-09 3fxf2i; 2025-10 jbbc48; 2025-11 83uq62; 2025-12 sp07gr; 2026-01 ugtgo6; 2026-02 9z2wp1; 2026-03 d1a90j; 2026-04 3e8eyr; 2026-05 zqvwvw; 2026-06 hr3eta; 2026-07 utx2qc; 2026-08 lh9u24; 2026-09 uje0h8; 2026-10 mgiv6o; 2026-11 le3hfb.

Each file is one JSON array with one text field holding a `keywords` list. These files may be cleared. A session with a shell can compute from them or re-pull.

## AI referral traffic

- CBD: null. Profound referrals for www.closetsbydesign.com returned 403 (domain not allowed for this user). GA4 not connected.
- CW: null. Profound referrals for www.closetworld.com, Nov 2026, returned 0 rows. This is no data, not proof of no visits. GA4 not connected.

## Outside research

Each source tried once. All blocked. No search snippets used. Evidence cells blank.

| Source tried | Result |
|---|---|
| https://www.semrush.com/blog/semrush-ai-overviews-study/ | blocked: getaddrinfo ENOTFOUND www.semrush.com |
| https://backlinko.com/voice-search-stats | blocked: getaddrinfo ENOTFOUND backlinko.com |
| https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/ | blocked: getaddrinfo ENOTFOUND www.pewresearch.org |

These hosts need to be allowed in the session network settings. The URLs were guesses at likely pages, not confirmed to exist.

## CBD location pages

Only one /our-locations/ path appears in CBD gsc-pages for 2026-11 (US, web): /our-locations/southern-california, 263 impressions, 0 clicks. This is the last month with data. Earlier months were not checked.

## Prompt candidates

See `behavior_prompt_candidates.json`. 12 queries, not 40. Non-branded, 8 or more words, CBD only.

## Observations (counts only, not weighted metrics)

- In the retrieved rows, the only 8 plus word queries that keep appearing are "walk in closet designs for a master bedroom" and its small, modern and simple variants. Long conversational queries are rare in the top rows. This is not a share and says nothing about the tail.

## Assumptions

1. Tool results came back in call order, so month to file mapping holds.
2. Country US and search type web filters were applied by the tool as passed.
3. Each pull was about 1000 rows. Not verified.
4. Candidate queries come only from top retrieved rows.
5. Jan and Nov 2026 CW totals are partial because the history looks partial. Not confirmed by the tool.

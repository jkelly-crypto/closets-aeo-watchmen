# Connector and network check

Checked on 2026-12-11 by the Alpha before any pulls. Read-only calls only.

## Network

| Test page | Result |
|---|---|
| Competitor page (californiaclosets.com) | Failed. Proxy 403 (curl) and DNS failure (fetch agent) |
| Google support page (support.google.com) | Failed. Same |
| Perplexity page (perplexity.ai) | Failed. Same |
| Reddit thread (reddit.com) | Failed. Proxy 403 and fetch tool refused |

Result: 0 of 4 opened. Specialists cannot open outside pages. Rule in force: report it, leave the item blank, no snippet fallbacks.

## Connectors

| Connector | Status | What works | What does not |
|---|---|---|---|
| Ahrefs: Search Console | Partly | Project 8553153 (CBD): history endpoint returns 2025-08 to 2026-02 only. Query-level data returned for 2026-02 and 2026-10 | Project 9886515 (CW): history endpoint returns 2026-01 to 2026-11 (Jan and Nov look partial). Query-level data failed three times ("No GSC data available") for 2026-03, 2026-10 and 2026-01 to 2026-11. Not retried |
| Ahrefs: Brand Radar | Works | Custom report "CW/CBD Brand Monitoring" (7 prompts, US). Platforms on weekly: ChatGPT, Gemini, AI Overviews, AI Mode. Perplexity and Claude off. Competitors set: California Closets, Inspired Closets. Cited-domains read returned rows | Small sample. Cited-domain counts are low (top domain: 6 responses) |
| Ahrefs: SERP and Site Explorer | Available | Plan: Advanced. API units plentiful | Not yet used |
| Semrush | Works | Domain rank for closetworld.com returned (10 units). Organic data is Semrush's own estimate, not Search Console | No Search Console data. Not first-party |
| Supermetrics | Not usable | Discovery works | Trial expired. Search Console (GW) and GA4 (GAWA) both not authenticated |
| Profound | Works for citations and visibility | Org "Closet World". Category "Custom closets" with 100+ active prompts, US and California regions. Visibility report returned for Nov 2026 with CW, CBD and competitors | Referrals report returned 0 rows for www.closetworld.com in Nov 2026. Only www.closetworld.com is a tracked domain. CBD domain is not tracked for referrals |
| GA4 | Not connected | None | Supermetrics GA4 not authenticated. No other GA4 path found. AI referral traffic stays blank |

## Consequences for the baseline

- CBD query-level baseline can be attempted month by month. Months with no data stay blank.
- CW query-level baseline (words per query, 7 or more words, question share) is blank. No connected tool returns it.
- AI referral traffic is blank for both brands.
- AI citation data exists in Profound and Ahrefs Brand Radar. Profound has no CW and CBD history before its first tracked date, so the 16 month window does not apply to it.

## Addendum, later on 2026-12-11

The technical specialist opened one outside page, support.claude.com, through the fetch tool (summary only). So a few hosts are reachable. The four test hosts and the following all failed with DNS or proxy errors: developers.google.com, help.openai.com, platform.openai.com, docs.perplexity.ai, docs.anthropic.com, ai.google.dev, llmstxt.org, semrush.com, ahrefs.com, searchengineland.com, tryprofound.com, backlinko.com. WebSearch works for finding URLs only.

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

## BigQuery check (2026-12-11)

Found through James's Drive and Slack, then confirmed with read-only BigQuery queries. Type: `measured`.

- Source of the map: "BigQuery Data Map: GSC, GA4, Google Ads" by Timur Rakhmatullin, verified 2026-11-06 (Google Doc 1xsEyIRquoG0Cr29VkWYXTO_jfL4n-QizIGXdZQ4A7BA, opened 2026-12-11).
- Project: `closet-world-marketing-data`, location US. The BigQuery connector can list its 53 datasets and run read-only queries.

| Table | Brand | Grain | Dates confirmed by query | Rows |
|---|---|---|---|---|
| `api_exports.ga4_cw_data_export` | CW | date, source, medium, campaign, channel, landing page, device, city, region | 2024-10-07 to 2026-12-10 | 6,530,993 |
| `api_exports.ga4_cbd_data_export` | CBD | same | 2024-10-07 to 2026-12-10 | 7,005,893 |
| `api_exports.gsc_data_export` | CW | date, query, page, device, country | 2025-06-10 to 2026-12-09 | 1,474,644 |
| `api_exports.gsc_cbd_data_export` | CBD | same | 2025-06-10 to 2026-12-09 | 7,944,013 |
| `analytics_255110623` | CW | GA4 raw events | from 2026-10-19 (per the map, not queried) | |
| `analytics_267420842` | CBD | GA4 raw events | from 2026-10-19 (per the map, not queried) | |

What this changes:
- GA4 AI referrals can be measured for the whole baseline window (2025-08-01 to 2026-11-30) for both brands. AI sources seen in `sessionSource` include chatgpt.com, gemini.google.com, perplexity.ai, claude.ai, copilot.com and copilot.microsoft.com, plus untidy variants (chatgpt, perplexity, gemini, openai). Two values look like false matches and should be excluded: `yahoogemini` and a `*.chatgpt.site` subdomain. Session counts were not pulled yet.
- Search Console query data in BigQuery covers both brands with no 500-row cap, from 2025-06-10. That would fix the two biggest gaps: no CW query data and the capped CBD data. It is aggregated through the Search Console API, so anonymized queries are still missing.
- CLAUDE.md names Ahrefs, Semrush or Supermetrics as the Search Console sources. Using BigQuery for Search Console needs James's OK. GA4 "only if connected" is now met.
- Cost so far: four small queries, about 0.4 GB scanned in total.

## BigQuery made the source (2026-12-11)

James decided on 2026-12-11 that BigQuery is the Search Console source, and GA4 comes from the same project. CLAUDE.md now says so. The Phase 1 baseline was rebuilt from BigQuery. Ahrefs GSC, Semrush and Supermetrics are now fallback and cross-check only. Supermetrics is still expired.

- Total scanned for the rebuild: about 5 GB, read-only, totals only.
- The GA4 tables lack 2025-08, 2025-09 and 2026-03 for CBD, and are partial in 2025-10, 2026-02 and 2026-04.
- CW Search Console query rows start 2026-04-08, although the table's first date is 2025-06-10 for CBD.
- The rows above in the first table that say "Not connected" or "blank" for GA4 and CW query data are out of date.

# Current state

Last updated: 2026-12-11 (Phase 1, written by hand. The Keeper rewrites this file each week once Phase 2 starts.)

## Phase

Phase 1 research is complete in draft. Waiting on James to approve the brief, the watchlist and the thresholds. Phase 2 has not started.

## Changes on 2026-12-11 (James)

- Scope: this repo owns AEO and the infinite tail. Rankings and location pages moved to `closets-seo-watchmen`. Events live there too (`memory/events.md`).
- Competitors rebuilt from AI mentions and citations. Google top 10 kept as a cross-check column.
- Prompt panel listed: Profound 492 active prompts, Brand Radar 7. Eight additions proposed, not added.
- New Sentinel `conspiracy-cross-ai-search-watch-trickster`: up to 5 prompt proposals a week, added only with James's OK.

## Waiting on James

- Approve or change `research/brief.md`.
- Confirm `config/watchlist.json` (draft 2) and the IDs found.
- Decide on thresholds. All values in `config/thresholds.json` are still null. `research/proposed_thresholds.json` holds observed ranges only.
- Decide how to get CW query data and uncapped CBD query data. Supermetrics trial has expired.
- Decide whether to allow more network hosts for outside research.
- Approve or drop the 8 proposed prompt additions (`config/watchlist.json`, `prompts.proposed_additions_waiting_for_james`).
- BigQuery found: project closet-world-marketing-data. GA4 (CW 255110623, CBD 267420842) and uncapped Search Console exports confirmed readable. Decide whether BigQuery becomes the Search Console source for both brands.

## Picture per brand

CBD: Search Console query data capped at 500 queries a month. No clear trend in query length or question share over 2025-08 to 2026-11 once two spike queries are removed. Profound visibility 25.6% (rank 3 of the category, Nov 2026).
CW: no query-level data. Monthly impressions about 605k (Feb 2026) to 297k (Oct 2026). Profound visibility 8.9% (rank 10, Nov 2026).

## Tools

See `research/connector_check.md`. Not connected or not working: GA4, Supermetrics, Ahrefs Search Console query data for CW, Profound referrals and bots, outside web pages.

## Open questions

See `research/open_questions.md` (13 items).

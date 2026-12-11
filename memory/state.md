# Current state

Last updated: 2026-12-11 (Phase 1, written by hand. The Keeper rewrites this file each week once Phase 2 starts.)

## Phase

Phase 1 is complete, rebuilt from BigQuery. Waiting on James to approve the brief, the watchlist and the thresholds. Phase 2 has not started.

## Sources (decided by James, 2026-12-11)

- Search Console: BigQuery `closet-world-marketing-data`, `api_exports.gsc_data_export` (CW) and `gsc_cbd_data_export` (CBD).
- GA4: same project, `api_exports.ga4_cw_data_export` (CW, 255110623) and `ga4_cbd_data_export` (CBD, 267420842).
- Profound for AI visibility and citations. Ahrefs Brand Radar, Ahrefs GSC and Semrush as cross-checks.
- Query length is measured by clicks. Tracking-tool prompts, our own Profound panel included, appear in Search Console with 0 clicks.

## Waiting on James

- Approve or change `research/brief.md` (also in the doc https://claude.ai/artifact/T58LQKt3ZZb4q3ZwLHPQJF).
- Confirm `config/watchlist.json`: topics, prompts, competitor watch set.
- Approve or drop the 12 proposed prompt additions (`prompts.proposed_additions_waiting_for_james`).
- Decide on thresholds. All values in `config/thresholds.json` are null. `research/proposed_thresholds.json` holds observed ranges only.
- Approve the two no-number rules: platform change and competitor page change count as signals.
- Branded and non-branded tagging in Profound.
- More network hosts for outside research.

## Picture per brand

CBD: non-branded click-weighted mean words 2.55 to 2.68 (late 2025), 2.75 to 3.27 (2026). Long-query clicks 7 to 35 a month. Organic AI sessions 283 to 848 a month from May 2026, 41 to 77 conversions a month Aug to Nov 2026. Profound visibility 25.6% (Nov 2026).
CW: query data from 2026-04-08. Mean words 3.07 to 3.79 (May to Nov 2026), counts falling. Organic AI sessions 86 to 181 a month, flat. Profound visibility 8.9% (Nov 2026).

## Tools

See `research/connector_check.md`. Not working: Supermetrics (expired), Profound referrals and bots, outside web pages. closets-seo-watchmen is not attached to this session.

## Open questions

See `research/open_questions.md` (14 items).

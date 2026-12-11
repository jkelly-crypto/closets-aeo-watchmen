# Current state

Last updated: 2026-12-11 (written by hand. The Keeper rewrites this file each week once Phase 2 runs.)

## Phase

Phase 2 is set up and ready. James approved Phase 1 on 2026-12-11. The first weekly run has NOT happened. Start it only when James asks.

## Sources

- Search Console and GA4: BigQuery `closet-world-marketing-data` (see CLAUDE.md). Every query filters on the `date` partition. Bytes logged in `memory/bigquery_bytes.md`.
- Profound for AI visibility and citations, Ahrefs Brand Radar as a cross-check.
- Events: SEO Watchmen, `memory/rankings/events.md` on branch `claude/tender-ramanujan-bdgwv0`. Read only.
- Platform pages: 8 hosts allowed by James on 2026-12-11 (`platform_sources` in the watchlist). Microsoft Copilot has none.

## Decided by James on 2026-12-11

- Platform change documented on a dated page counts as a signal.
- A competitor page counts only when it enters or leaves the top cited pages for our topics. Top N not set (the Sentinel uses 20 until set).
- Numeric thresholds stay null until after 4 weekly runs. Long-query clicks and AI-referral sessions are judged on 4-week rolling totals.
- AI-referral conversions are consultation requests only. CW uses the `schedule` event. CBD has no clean event.
- 5 prompts added to Profound, tag `from-search-console`. All 497 prompts tagged `branded` (175) or `non-branded` (322).

## Waiting on James

- The 7 other proposed prompts (`config/watchlist.json`).
- A CBD consultation event, or a request to the GA4 owner to add one.
- Top N for the competitor rule.
- Whether to allow a host for Microsoft Copilot.
- The `parliament_trigger` rule (still null).
- The SEO Watchmen finding on the CBD click break (Jan to Feb 2026). Until then the long-query share rise is unexplained.

## Picture per brand

CBD: Profound visibility 25.6% all prompts, 25.8% non-branded (rank 3, Nov 2026). Organic AI sessions 283 to 848 a month from May 2026. Consultation requests from AI: not measurable yet.
CW: Profound visibility 8.9% all prompts, 8.8% non-branded (rank 11, Nov 2026). Organic AI sessions 86 to 181 a month. AI consultation requests (schedule): 4 (Oct 19 to 31), 9 (Nov), 1 (Dec 1 to 10).

## Watch out

- James changes the Profound panel directly at times (for example with Profound on a call). On 2026-12-11 he swapped 5 California prompts on purpose (see `research/panel/changes.md`). Prompts he adds arrive untagged: tag them branded or non-branded on the next run's check and log it.
- Profound returns the prompt's own id inside `tag_ids` for 55 prompts. It is not a real tag. Ignore it.

## Open questions

See `research/open_questions.md` (15 items).

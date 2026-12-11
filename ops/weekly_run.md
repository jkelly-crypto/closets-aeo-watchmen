# Weekly run

Written so a fresh session can follow it cold. Runs once a week from a scheduled task. This is Phase 2. James approved Phase 1 on 2026-12-11. Thresholds stay null until after 4 weekly runs. Start only when `memory/state.md` says Phase 2 and James asks for a run.

## Before you start

1. Read `CLAUDE.md` and follow its rules.
2. Read `memory/state.md` and the newest file in `reports/weekly/`.
3. Read `config/watchlist.json` and `config/thresholds.json`. If a threshold is null, signals for it carry `threshold_crossed: null`. Do not set it.
4. Read SEO Watchmen's events log for site and Google events in the last 7 days: `git fetch origin claude/tender-ramanujan-bdgwv0` then `git show FETCH_HEAD:memory/rankings/events.md`. Read only. Never edit, merge or check out that branch. If the fetch fails, say so in the summary. Do not keep an events log here.
5. Today's date is the run date. Use `YYYY-MM-DD` in every file name.
6. The run week is the last complete Sunday to Saturday week (James, 2026-12-11). Write its start and end dates into every Sentinel's prompt. The 4-week rolling window is that week and the 3 before it.

## Branch

Each weekly run starts in a fresh session and pushes to its own branch, named by the session. Do not look for or create a `weekly-log` branch. Never push to the default branch. Never force push. If a push fails, say so and stop.

Because each run starts fresh, everything the next run needs must be in the repo: `memory/state.md`, `memory/log.md` and the last report. A run on a new branch should first read the newest report and state on the default branch or on the branch James names in the task prompt, and say in its summary which branch it read them from.

## Steps

1. Confirm you are on the session's own branch and the working tree is clean.
2. Start the five Sentinels in parallel, each with a fresh context and none told what the others will write:
   - `conspiracy-cross-ai-search-watch-platform`
   - `conspiracy-cross-ai-search-watch-query-shape` (BigQuery Search Console and GA4: click-weighted query shape and organic AI referral sessions)
   - `conspiracy-cross-ai-search-watch-citations`
   - `conspiracy-cross-ai-search-watch-competitors`
   - `conspiracy-cross-ai-search-watch-trickster` (writes `memory/proposals/<date>-prompts.md` as well as its signal file)
   Each writes `memory/signals/<date>-<name>.json` with `{signal, value, previous, change, source, threshold_crossed}`.
3. Check that all five files exist. If a Sentinel failed, retry it once. If it fails twice, stop that Sentinel, note it as missing and carry on.
4. Start `conspiracy-cross-ai-search-watch-messenger`. It writes `memory/signals/<date>-merged.json` with only the signals that crossed a threshold or are new.
5. Start `pod-cross-seo-memory-keeper`. It appends to `memory/log.md` and rewrites `memory/state.md`.
6. Start `pod-cross-seo-memory-caller`. It writes `reports/weekly/<date>.md`, one page at most.
7. Check the `parliament_trigger` rule in `config/thresholds.json`. If it is met (a documented platform change to how sources are picked or answers shown; a threshold crossing on 2 or more models for 2 weeks, once thresholds are set; the first run of the month; or James asks) and no Parliament memo exists in `reports/decisions/` for this month, run `parliament-cross-aeo-strategy-evidence`, `-risk` and `-homeowner` once, in parallel, on the merged signals. The main session writes the memo to `reports/decisions/<date>-parliament.md`. It recommends only. James decides.
8. Append one line to `memory/bigquery_bytes.md`: date, bytes scanned per Sentinel, run total.
9. Commit with `weekly: <date>` and push the branch.
10. End with a 5-line summary for James: what ran, what was missing, what changed, the one action to consider, and what needs his decision.

## Rules that matter most here

- Read-only outside this repo. No website, CMS, ticket or setting changes.
- A Sentinel never reads another Sentinel's file.
- First-party numbers only from connected tools. Search Console and GA4 come from BigQuery, project `closet-world-marketing-data`, `SELECT` only, totals only, filtered on `date`, bytes scanned noted. Ahrefs GSC is a cross-check. If a tool is missing, leave the cell null and say so.
- Every BigQuery query filters on the `date` partition (or `_TABLE_SUFFIX` for raw GA4). Bytes scanned are logged per run.
- Long-query clicks and AI-referral sessions are judged on 4-week rolling totals, never one week.
- AI-referral conversions are consultation requests only: CW `schedule` event. CBD stays blank until James names an event.
- Query length is measured by clicks, not impressions. Tracking tools, including our own Profound panel, put long 0-click queries into Search Console.
- Prompts are proposed, never added. Only James adds a prompt to Profound or Brand Radar, or tells a session to.
- Do not create Jira tickets or send messages. The report is a draft for James.
- Every claim has a source URL, the date opened, and a type: measured, vendor claim or opinion.

## Quarterly

Rerun Phase 1 on `research/open_questions.md` only and update `research/brief.md`.

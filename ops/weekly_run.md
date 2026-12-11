# Weekly run

Written so a fresh session can follow it cold. Runs once a week from a scheduled task. This is Phase 2. James approved Phase 1 on 2026-12-11. Thresholds stay null until after 4 weekly runs. Start only when `memory/state.md` says Phase 2 and James asks for a run.

## Before you start

1. Read `CLAUDE.md` and follow its rules.
2. Read `memory/state.md` and the newest file in `reports/weekly/`.
3. Read `config/watchlist.json` and `config/thresholds.json`. If a threshold is null, signals for it carry `threshold_crossed: null`. Do not set it.
4. Read SEO Watchmen's events log for site and Google events in the run week and the 3 weeks before it: `git fetch origin claude/tender-ramanujan-bdgwv0` then `git show FETCH_HEAD:memory/rankings/events.md`. Read only. Never edit, merge or check out that branch. If the fetch fails, say so in the summary. Do not keep an events log here.
5. Today's date is the run date. Use `YYYY-MM-DD` in every file name.
6. The run week is the last complete Sunday to Saturday week (James, 2026-12-11). Write its start and end dates into every Sentinel's prompt, with the previous week and the two 4-week windows. All dates are inclusive. The 4-week rolling window is that week and the 3 before it. The Trickster reads the 28 days ending on the last day of the run week. Sentinels cannot read the events log, so put the relevant events in their prompts as context.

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
   Each writes `memory/signals/<date>-<name>.json` as `{_meta, signals: [{signal, value, previous, change, source, threshold_crossed}, ...]}`. Sentinels have no shell: they do not commit.
3. Check that all five files exist and parse as JSON. If a Sentinel failed, retry it once. If it fails twice, stop that Sentinel, note it as missing and carry on. Then the main session commits the signal and proposal files as `weekly: <date> sentinel signals` and pushes.
4. Start `conspiracy-cross-ai-search-watch-messenger`. It writes `memory/signals/<date>-merged.json` with only the signals that crossed a threshold or are new.
5. Check the `parliament_trigger` rule in `config/thresholds.json`. If it is met (a documented platform change to how sources are picked or answers shown; a threshold crossing on 2 or more models for 2 weeks, once thresholds are set; the first run of the month; or James asks) and no Parliament memo exists in `reports/decisions/` for this month, run `parliament-cross-aeo-strategy-evidence`, `-risk` and `-homeowner` once, in parallel, on the merged signals. The main session writes the memo to `reports/decisions/<date>-parliament.md`. It recommends only. James decides. A vote to change the strategy counts only if that member opened every deciding source itself (James, 2026-12-11). If it did not, the main session records the vote as `wait` and says why in the memo. Keep votes may rely on summaries.
6. Start `pod-cross-seo-memory-keeper`. It appends to `memory/log.md` and rewrites `memory/state.md`.
7. Start `pod-cross-seo-memory-caller`. It links the Parliament memo if one was written. It writes `reports/weekly/<date>.md`, one page at most.
8. Append one line to `memory/bigquery_bytes.md`: date, bytes scanned per Sentinel (from each file's `_meta.bytes_scanned`), run total.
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
- Google ranking updates (core, spam) and other site or Google events go to SEO Watchmen's `memory/rankings/events.md`. SEO Watchmen owns it. Never write them there or anywhere on this branch as an events log. The platform Sentinel may report them as platform items only.
- CBD branded queries use the corrected rule in `research/baseline.json` (`method.branded`), set 2026-12-11.

## Quarterly

Rerun Phase 1 on `research/open_questions.md` only and update `research/brief.md`.

## First run notes (2026-12-11)

The first run was done by hand on the week 2026-11-29 to 2026-12-05. What did not work, and what was done:

| Problem | Fixed? | What was done or what is needed |
|---|---|---|
| Agent files said "last 7 days", which does not match a run week that ends before the run date | Fixed | Agents now use the run week the main session gives. Step 6 says all dates are inclusive |
| Watchlist said the Trickster reads 7 days, its agent said 28 | Fixed | Both say 28 days ending on the last day of the run week |
| Signal file shapes differed (one object, array, `_meta` plus list) | Fixed | One shape for all: `{_meta, signals: [...]}`. Messenger reads it |
| Sentinels have no shell, so could not commit | Fixed | Step 3: the main session commits the signal files |
| Sentinels could not read the events log | Fixed | Step 6: events go into their prompts as context |
| Platform items after the run week would show as new next week | Fixed | Keeper lists every reported platform item in state.md |
| blog.google listing pages have no dates | Fixed | Platform agent uses the Search RSS feed |
| Profound ranks cited pages by share, not count | Fixed | Competitors agent pulls top 100 by share and re-sorts by count |
| Keeper ran before the Parliament memo existed, so state.md said the Parliament was not called | Fixed | Step order: Parliament (step 7) now runs before Keeper and Caller |
| Watchlist active prompt count said 492 | Fixed | Now 497 |
| Query-shape CBD null reason was out of date | Fixed | Now "waiting for James to confirm the thank-you filter" |
| www.perplexity.ai not allowed (perplexity.ai redirects there) | No | Needs James to allow the host |
| blogs.bing.com refused to the Sentinel's fetch tool, though the shell reaches it | No | Copilot changes not covered this week. Retry next week; if refused again, read it from the shell |
| Gemini and Claude release notes live on hosts not allowed (gemini.google, support.claude.com, docs.anthropic.com) | No | Needs James to decide on hosts |
| Microsoft Copilot returns no rows in Profound | No | Ask Profound. Copilot is blank until fixed |
| Branded prompts are mostly sentiment-only, so the branded split is empty | No | Turning on visibility for them is a panel write. James decides |
| Watchlist topic ids do not match Profound's 20 topics | No | Sentinels mapped by name and wrote the mapping into their files. James confirms a mapping |
| Ties at the top-20 cutoff | No | Agents used 1, 2, 2, 4 ranking, so a set can exceed 20. Needs James's rule |
| CBD brand rule in the baseline does not reproduce the baseline (1,137 vs 681 non-branded clicks, Nov) | No | Adding "closet by design" and "closetbydesign" gives 690. James confirms the rule; then rebuild the CBD baseline |
| Trickster: should own-brand queries be dropped? | No | James decides |
| CW consultation previous window has 20 of 28 days (raw GA4 starts 2026-10-19) | Not a fault | Like for like from the run of 2026-12-20 on |

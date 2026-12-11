# Weekly run

Written so a fresh session can follow it cold. Runs once a week from a scheduled task. This is Phase 2. Do not start it until James has approved the brief, the watchlist and the thresholds, and `memory/state.md` says Phase 2.

## Before you start

1. Read `CLAUDE.md` and follow its rules.
2. Read `memory/state.md` and the newest file in `reports/weekly/`.
3. Read `config/watchlist.json` and `config/thresholds.json`. If a threshold is null, signals for it carry `threshold_crossed: null`. Do not set it.
4. Today's date is the run date. Use `YYYY-MM-DD` in every file name.

## Branch

James's plan is a branch called `weekly-log`: fetch it, check it out, and create it from the default branch the first time.

Open point: the session rules for this repo only allow pushes to the session's own branch. Until James gives permission for `weekly-log`, work on the session branch and say so in the summary. Never push to the default branch. Never force push. If a push fails, say so and stop.

## Steps

1. Check out the branch above. Confirm the working tree is clean.
2. Start the four Sentinels in parallel, each with a fresh context and none told what the others will write:
   - `conspiracy-cross-ai-search-watch-platform`
   - `conspiracy-cross-ai-search-watch-query-shape`
   - `conspiracy-cross-ai-search-watch-citations`
   - `conspiracy-cross-ai-search-watch-competitors`
   Each writes `memory/signals/<date>-<name>.json` with `{signal, value, previous, change, source, threshold_crossed}`.
3. Check that all four files exist. If a Sentinel failed, retry it once. If it fails twice, stop that Sentinel, note it as missing and carry on.
4. Start `conspiracy-cross-ai-search-watch-messenger`. It writes `memory/signals/<date>-merged.json` with only the signals that crossed a threshold or are new.
5. Start `pod-cross-seo-memory-keeper`. It appends to `memory/log.md` and rewrites `memory/state.md`.
6. Start `pod-cross-seo-memory-caller`. It writes `reports/weekly/<date>.md`, one page at most.
7. If a kept signal matches the `parliament_trigger` rule that James wrote in `config/thresholds.json`, do not decide anything. Tell James and offer to run `parliament-cross-aeo-strategy-*` once.
8. Commit with `weekly: <date>` and push the branch.
9. End with a 5-line summary for James: what ran, what was missing, what changed, the one action to consider, and what needs his decision.

## Rules that matter most here

- Read-only outside this repo. No website, CMS, ticket or setting changes.
- A Sentinel never reads another Sentinel's file.
- First-party numbers only from connected tools. If a tool is missing, leave the cell null and say so.
- Do not create Jira tickets or send messages. The report is a draft for James.
- Every claim has a source URL, the date opened, and a type: measured, vendor claim or opinion.

## Quarterly

Rerun Phase 1 on `research/open_questions.md` only and update `research/brief.md`.

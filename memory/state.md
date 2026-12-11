# Current state

Last updated: 2026-12-11 by the Keeper (weekly run 1). Details and sources in `memory/log.md`.

## Phase

- Phase 2. First weekly run done by hand, supervised, on 2026-12-11 for run week 2026-11-29 to 2026-12-05.
- Last run: 2026-12-11. No schedule set. James sets it after reading the report (2026-12-11).
- Parliament: called 2026-12-11 for December (rules 1 and 3). All three members: keep the brief, wait. Memo: `reports/decisions/2026-12-11-parliament.md`. Next standing review: first run of January 2027, unless James calls it.

## Rules in force (config/thresholds.json)

- Numeric thresholds: null until after 4 weekly runs (James, 2026-12-11). Runs done: 1.
- Platform change on a dated page counts as a signal (James, 2026-12-11).
- Competitor page counts only when it enters or leaves the top cited pages. top_n 20 (James, 2026-12-11).
- parliament_trigger set (James, 2026-12-11), at most once a month unless James calls it.
- Conflict noted 2026-12-11: the hand-written state said top N and parliament_trigger were not set. The config says both were set on 2026-12-11. The config wins.

## Waiting on James (as of 2026-12-11)

1. CBD consultation filter. GA4ThankYouPage Nov 2026 by path: /thank-you 19,468; /schedulerequests 15,314; /tm 710; /thank-you-flow 575; / 473; /ahcc 345; others under 10. Strict /thank-you 19,468; with /thank-you-flow 20,043. CBD figure blank until he confirms.
2. Profound category at 497 of 500 prompts. Approved prompts 1, 5, 6, 7, 8 not added. James picks 3 or frees slots. Tag from-draft does not exist yet.
3. CBD brand rule: fixed 2026-12-11 at James's request (corrected rule in `research/baseline.json`, before and after in `research/notes/cbd_brand_rule_2026-12-11.md`). Nov 2026 non-branded clicks: 614 (stored 681, written rule 1,137). Open: is "clothes by design" (104 clicks) our brand? CW rule also corrected 2026-12-11 (`research/notes/cw_brand_rule_2026-12-11.md`).
4. Competitor tie rule at the top-20 cutoff, and the watchlist-to-Profound topic mapping (closet-cost, closet-vs-diy, local-near-me have no Profound topic).
5. Hosts: www.perplexity.ai; Gemini and Claude release-note hosts.
6. Trickster: should own-brand queries be dropped. 3 candidates in `memory/proposals/2026-12-11-prompts.md`.
7. Branded prompts are sentiment-only. Turning on visibility is a panel write.
8. Copilot returns no rows in Profound.
9. P01 checked 2026-12-11 (`research/notes/p01_ai_fields_check_2026-12-11.md`): no AI Overviews or AI Mode field in any BigQuery table; the Search Console API documents `scope=generativeAi` (AIO and AI Mode combined, clicks, impressions, CTR, from 2026-05-18) but no connected tool can call it. Nothing proposed yet.

## Picture per brand (run week 2026-11-29 to 2026-12-05 unless noted)

- CW: Profound visibility 8.9% all prompts (prev week 9.1%). Biggest move Perplexity API +3.1 pp to 21.5%; AI Mode -2.5 pp to 4.1%. closetworld.com/products/walk-in-closets left the walk-in top 20 (3 vs 5 citations). 4-week rolling (11-08 to 12-05 vs 10-11 to 11-07): organic AI sessions 163 (prev 92); AI consultation requests (schedule) 7 (prev 7, previous window 20 of 28 days); non-branded clicks 325 (prev 346, corrected brand rule 2026-12-11); 7+ word clicks 12 (prev 33); question clicks 19 (prev 57).
- CBD: Profound visibility 26.8% all prompts (prev week 32.1%). AI Mode -13.4 pp to 20.7%; Gemini -8.3 pp to 44.1%; Perplexity API -7.8 pp to 21.3%; AI Overviews +3.1 pp to 28.9%. firstcoast.closetsbydesign.com/home-offices entered the home-office top 20 (tied at cutoff). 4-week rolling: organic AI sessions 415 (prev 268); AI consultation requests blank; non-branded clicks 584 (prev 391), 7+ word clicks 10 (prev 21), question clicks 9 (prev 11), corrected brand rule 2026-12-11.
- Nov 2026 baseline for reference: CW 8.9% all prompts, rank 11; CBD 25.6%, rank 3 (Profound, Phase 1).

## Platform items already reported (do not mark new again)

Run week: P01 2026-12-01 Search Console AI clicks and CTR; P02 2026-12-01 Favorites merge; P03 2026-12-01 googsrc=ai-uk; P04 2026-12-02 AI optimization guide; P05 2026-12-04 supplier feature EEA; P06 2026-12-03 ecosystem carousel EEA; P07 2026-12-04 Favorites button markup; P08 2026-11-30 Search history AI training opt-out; P09 2026-12-02 Gemini 4 Live and Search Live; P10 2026-12-01 Google CTR and Preferred Sources claims; P11 2026-11-30 Gemini Black Friday prompts; P12 2026-11-30 ChatGPT live events; P13 2026-12-01 ChatGPT movies and gift cards; P14 2026-12-02 ChatGPT release notes 12-02 to 12-04.
After run week: A01 2026-12-08 December 2026 spam update (complete 12-09); A02 2026-12-09 Liz Reid 2026 search post; A03 2026-12-10 Search Live visual answers; A04 2026-12-10 UCP checkout in YouTube Ads; A05 2026-12-07 Search Central doc edits (also 12-09); A06 2026-12-11 GPT-6.3 Astra and notes 12-09, 12-10.
Before run week (context): C01 2026-11-24 December 2026 core update preannounced, no rollout as of 2026-12-11.

## Tools not connected or not returning data (2026-12-11)

- Microsoft Copilot: no Profound rows; no platform host.
- Perplexity web and Claude: not in the Profound panel. www.perplexity.ai and blogs.bing.com refused.
- Branded citation split empty; from-search-console prompts have no data yet (added 2026-12-11).
- Ahrefs GSC cross-check not used this run. CW Ahrefs sync stopped after 2026-11-01 (SEO Watchmen log).

## Open questions (status 2026-12-11, full list in `research/open_questions.md`)

- Q6 CBD click break Jan to Feb 2026: open, owned by SEO Watchmen. Long-query share rise stays unexplained.
- Q7 Long-query rise real or not: open. Needs more weekly runs.
- Q15 CBD consultation event: open, see waiting item 1.
- Q1 to Q4, Q12: open, partly blocked by hosts and panel gaps above.
- Q8, Q9, Q11, Q13, Q14: open, no change this run. Q10: CW gap holds on non-branded prompts (answered 2026-12-11); branded part open.

## Watch out

- James changes the Profound panel directly at times. New prompts arrive untagged. Tag on the next run's check and log it (2026-12-11).
- Profound puts the prompt's own id in `tag_ids` for 55 prompts. Not a real tag. Ignore it (2026-12-11).
- December 2026 core update may roll out next week (C01). Likely confounder.

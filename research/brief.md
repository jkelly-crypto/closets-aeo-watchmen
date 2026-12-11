# Conversational search brief for CW and CBD

Written 2026-12-11. Status: revised after the critic's review (`research/notes/critic.md`).

## Read this first

This brief rests on first-party data only. Outside pages could not be opened in this session. The one exception is a summary of a single vendor page. So there is no opened evidence here on how Google, ChatGPT, Perplexity or Claude choose sources, or on which content shapes get cited. Those parts are blank on purpose. Reading lists are in `research/notes/`.

The first-party data has three limits:
- CW has no query-level Search Console data through any connected tool.
- CBD query data is capped at 500 queries a month. The cap is hard, and the tool has no way to page past it.
- The AI visibility and citation figures come from Profound's own runs of a team-written prompt set. They are not real user behavior.

The main finding is about the evidence. We can see who is cited in one month of prompt runs. We cannot yet show that query behavior is changing, and the one apparent sign of it turned out to be a single odd query.

## What the data shows

All figures are measured and first-party. All are small samples. None is proof of cause.

1. **No clear trend in query length or question share for CBD.** In the top 500 CBD queries each month (US, web, non-branded), mean words per query ranged from 2.3 to 3.0 and question-form share from 0.0% to 2.5% over 16 months. An apparent jump to 7.5% and 9.9% in Oct and Nov 2026 came from one query, "how to organize media room", with 0 clicks. Without it and one other spike query, there is no rise. Queries of 7 or more words were 0.3% to 1.4% of impressions in every month. These are shares of the top 500 queries, which cover 20% to 37% of impressions where totals are known. Long queries are under-counted.
2. **Visibility in AI answers, one month.** In Profound for Nov 2026, California Closets scored 44.0%, Closet Factory 30.7%, Closets by Design 25.6% and Closet World 8.9%. The prompt set includes prompts that name Closets by Design, so part of the CW gap may be the prompt mix.
3. **Cited sources differ by platform (top 6 per model).** Google AI Overviews: YouTube 10.3%, Facebook 7.8%, Reddit 3.9%. Google AI Mode: google.com 15.0%, YouTube 5.7%, Facebook 4.2%. ChatGPT: Angi 9.3%, Home Depot 5.0%, Houzz 3.1%, HomeGuide 3.0%, Bob Vila 2.4%. CBD is in the top 6 on Gemini and Perplexity API. CW is in the top 6 on Perplexity API only. Neither is in the top 6 on ChatGPT, AI Overviews, AI Mode or Copilot.
4. **The top 20 cited pages.** Six are cost or "worth it" guides (6,625 citations). Five are competitor brand pages (5,228). Five are third-party best-company or best-system lists. Four are Home Depot or Lowe's service pages. No CW or CBD page is in the top 20. Both brands' domains are cited elsewhere, so this does not mean they are never cited. Page-level owned citations were not pulled. Pages were classed from URL and title, not opened.
5. **Rankings are out of scope here (changed 2026-12-11).** Google ranking for money keywords and location pages moves to the separate repo closets-seo-watchmen. The Google top 10 rows pulled for this brief are kept only as a cross-check column in `config/watchlist.json`. No ranking finding is made here.
6. **CW traffic data is unsettled.** Monthly Search Console impressions: about 118k in Jan 2026 (partial or late start), 605k in Feb, 297k in Oct (down 51% from Feb). The Jan to Feb jump may be a data artifact.

## What it may mean

- In this prompt set, cost guides and third-party lists are the most cited page types. The 492 tracked prompts do have 20 topics, but no tag says branded or non-branded. Topic-level numbers were not pulled for this brief.
- CBD shows more presence in AI answers than CW. Part of that may be the prompts.
- Measurement is the first problem. The weekly monitor cannot track what this project was started to track until query data is complete.

## Ranked recommendations

For James to decide. Nothing in this repo carries them out. Each says how the weekly monitor will measure it. Where it cannot yet, it says so.

1. **Fix the measurement.** Get Search Console query data for CW, and a way past the 500-query cap for CBD. Options to check: a renewed Supermetrics Search Console connection, a Search Console export, or a bulk export if one is enabled. None is verified. Effort: low to medium, owner James. Monitor: the query-shape Sentinel can then report real shares. Until then it can only report the capped CBD set.
2. **Tag the Profound prompts as branded or non-branded (topics already exist), then re-read the gaps.** Findings 2 and 4 depend on it. Effort: low (a Profound edit, done by James or the Profound owner, since the monitor is read-only). Monitor: visibility and citation share per topic, branded and non-branded.
3. **Check what CW and CBD already have, before building anything.** Do they have a cost page? Are they on the five third-party list pages? Pages cannot be opened here, so someone with access checks. Publishing prices may not fit a consultation-led sales model. That choice is James's. Effort: low. Monitor: citation of any cost page, and mentions of CW and CBD on the list sites.
4. **Audit presence by platform.** Google surfaces lean on YouTube, Facebook and Reddit. ChatGPT leans on Angi, Houzz, HomeGuide and Home Depot. List what the brands have in each place today. Propose tests only after that. Effort: medium. Monitor: citation share by model for owned domains. Domain data is top 6 per model, so it will miss smaller moves.
5. **Check AI crawler access for all major bots.** The only source opened is one vendor page, so this is a cheap check and not a finding. Needs someone with robots.txt and server log access. The Profound bots report failed for both domains (403 and 422), so the monitor cannot measure it yet.
6. **Decide whether to add Las Vegas, California and Claude coverage.** Profound has a California region. Las Vegas and Claude tracking are not confirmed. There is no evidence yet that they are needed. Effort: low.

## Not recommended yet

Anything on structured data, llms.txt, answer-first formatting, tables, length or freshness. There is no opened evidence either way. See the reading lists.

## Assumptions

- Search Console months were matched to files by call order. Six of 16 months (2025-08, 2026-02, 2026-03, 2026-07, 2026-10, 2026-11) were checked against independent probes and match at 91% to 95%. The other ten months are not checked.
- Question-form means the first word is who, what, when, where, why, how, can, does, do, is, are, should, which or will. Words are counted by splitting on whitespace.
- The 500-row set is ordered by clicks, so it favors queries that get clicks. Long queries are under-counted.
- The Profound prompt set is the team's own. Visibility and citation figures are Profound's synthetic runs, one month.
- Ahrefs SERP rows are partial and country-level.
- "Home Depot" and "The Home Depot" are listed separately by Profound and are probably one brand.
- The 16 month window (2025-08-01 to 2026-11-30) is not filled for CW at all, and not for CBD totals after Feb 2026.

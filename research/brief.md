# Conversational search brief for CW and CBD

Written 2026-12-11. Rebuilt the same day from BigQuery, which is now the Search Console and GA4 source (decided by James on 2026-12-11). Status: draft for James, revised after the critic's review (`research/notes/critic.md`).

## Read this first

The first-party data is now much better. BigQuery gives full query exports for both brands and GA4 for both brands. Outside pages still could not be opened in this session. So there is no opened evidence here on how Google, ChatGPT, Perplexity or Claude choose sources, or on which content shapes get cited. Those parts are blank on purpose. Reading lists are in `research/notes/`.

The limits that remain:
- CW query data starts on 2026-04-08. There are 7 full months, not 16.
- Query rows hold only 32% to 70% of each site's clicks. Google hides the rest as anonymized queries, and long queries are likely hidden more often, so long-query shares are understated.
- CBD query rows held 43% to 49% of clicks from Aug to Nov 2025 and 32% to 70% in 2026. There are no coverage figures for Dec 2025 to Feb 2026. Coverage moves a lot from month to month, and when the export changed is not known. Volumes before and after the turn of the year are not comparable.
- CBD GA4 has no rows for 2025-08, 2025-09 and 2026-03, and only 9, 19 and 5 days in 2025-10, 2026-02 and 2026-04.
- Monthly counts of long-query clicks are small: 7 to 57 a month.
- AI visibility and citation figures come from Profound's runs of a team-written prompt set. They are not real user behavior.

The main findings are two. The share of real clicks from long and question queries went up, but the count did not clearly go up, and the rise is unexplained until SEO Watchmen looks at a CBD click break in Feb 2026. And tracking tools now put fake long queries into Search Console, about 3,800 in the second half of Nov 2026 alone.

## What the data shows

All figures are measured and first-party unless marked. None is proof of cause.

1. **Long and question queries take a bigger share of non-branded clicks, but their count is not clearly rising.** Counting clicks only, not impressions:
   - CBD (corrected brand rule, 2026-12-11): mean words per non-branded click was 2.52 to 2.67 from Aug to Dec 2025 and 2.74 to 3.29 in 2026. The share of clicks from queries of 7 or more words rose from 0.35% to 0.61% (late 2025) to 0.86% to 4.86% (2026). Question share rose from 0.7% to 1.6% to a peak of 7.9% (Aug 2026), then fell back to 2.1% in Nov 2026.
   - CW (May to Nov 2026, 7 full months, corrected brand rule 2026-12-11): mean words 3.11 to 3.99, 7-plus share 2.9% to 6.1%, question share 5.0% to 8.7%. The months between moved up and down. Counts fell: 7-plus clicks from 57 to 21 and question clicks from 98 to 30, as non-branded clicks fell from about 2,000 to 347.
   - In counts, CBD long-query clicks were 7 to 16 a month in late 2025 and 10 to 35 a month in 2026. Question clicks were 13 to 55 a month, with a bump from Apr to Aug 2026 and no steady rise. CBD non-branded clicks in the export were 1,991 to 2,621 a month from Aug 2025 to Jan 2026, and 410 to 1,034 from Feb 2026, except Jun 2026 (2,581).
   - **The share rise is unexplained.** CBD clicks break between Jan and Feb 2026 in Ahrefs too: total clicks went from 11,270 (Jan) to 7,177 (Feb), and Ahrefs' Search Console history stops after Feb (SEO Watchmen events log, entry dated 2026-02-14). SEO Watchmen will investigate the break. Until it reports, this brief does not interpret the share rise.
2. **AI tracking tools, including our own, fill Search Console with fake long queries.** In a check of 60 random Profound panel prompts, 26 appear word for word in CW Search Console and 33 in CBD, all with 0 clicks, first seen in July 2026. Sentiment prompts that start "evaluate the ... company closets by design on ..." appear daily from July 2026. From 2026-11-17, 3,822 CBD queries of 101 to 165 words that start "i am a 45-54 year old female" add 31,410 impressions and 0 clicks. Any impression-based measure of query length after June 2026 is not usable. This is why this repo now measures by clicks.
3. **AI referral traffic is small, engaged, and mostly ChatGPT.** Organic sessions from AI assistants in GA4:
   - CBD: 0.017% to 0.023% of sessions in late 2025, then 0.038% to 0.129% in May to Nov 2026 (262 to 827 ChatGPT sessions a month). AI conversions 41 to 77 a month from Aug to Nov 2026 (**unverified**). CBD's `conversions` field equals one event, `GA4ThankYouPage`, which also fires on the `/schedulerequests` page itself (15,314 of 36,911 in Nov 2026). So it is not a count of consultation requests. CBD has no clean consultation event in GA4.
   - CW: flat at 0.034% to 0.083% (86 to 181 sessions a month). Consultation requests (the `schedule` event) from AI-referred sessions: 4 (2026-10-19 to 10-31), 9 (Nov), 1 (Dec 1 to 10), all from chatgpt.com. Raw GA4 events start 2026-10-19, so there is no earlier count.
   - Engaged session rate for AI visits was 49% to 77%, against 28% to 41% for all sessions, paid included. Organic search alone was not compared.
   - ChatGPT is 56% to 98% of AI sessions by month. Gemini and Perplexity matter more for CW in some months. Claude was 0 to 19 sessions a month.
   - CBD ran paid ChatGPT ads in Jun and Jul 2026 (713 and 1,826 sessions). These are excluded.
   - Google AI Overviews and AI Mode clicks arrive as google organic in GA4. They cannot be split out.
4. **Visibility in AI answers, one month.** In Profound for Nov 2026, California Closets scored 44.0%, Closet Factory 30.7%, Closets by Design 25.6% and Closet World 8.9%. On non-branded prompts only (322 prompts, tagged 2026-12-11) the picture is the same: California Closets 44.2%, Closet Factory 31.2%, Closets by Design 25.8% (rank 3), Closet World 8.8% (rank 11). So the CW gap is not the prompt mix. Branded prompts give too little visibility data to read (163 result rows against 13,540), because most are sentiment prompts.
5. **Cited sources differ by platform (top 6 per model, Nov 2026).** Google AI Overviews: YouTube 10.3%, Facebook 7.8%, Reddit 3.9%. Google AI Mode: google.com 15.0%, YouTube 5.7%, Facebook 4.2%. ChatGPT: Angi 9.3%, Home Depot 5.0%, Houzz 3.1%, HomeGuide 3.0%, Bob Vila 2.4%. CBD is in the top 6 on Gemini and Perplexity API. CW is in the top 6 on Perplexity API only.
6. **The top 20 cited pages.** Six are cost or "worth it" guides (6,625 citations). Five are competitor brand pages (5,228). Five are third-party best-company or best-system lists. Four are Home Depot or Lowe's service pages. No CW or CBD page is in the top 20. Pages were classed from URL and title, not opened.
7. **Real long questions people click on are practical.** The top clicked queries of 8 or more words that name no brand: "walk in closet designs for a master bedroom" (CBD, 100 clicks in 18 months), "how deep does a closet need to be to hang clothes" (CW, 10), "how to organize clothes in closet by category" (CBD, 10), "what is the standard size of a closet" (CW, 6), "how to organize a closet with sliding doors" (CW, 5) and "laundry room ideas with stackable washer and dryer" (CW, 4). CW counts cover 8 months only (from 2026-04-08). Most of these are not in the Profound panel. See `config/watchlist.json`, `prompts.B_from_search_console`.

Rankings are out of scope here. They belong to SEO Watchmen, which lives in this repo on branch `claude/tender-ramanujan-bdgwv0`.

## What it may mean

- The long-query share rise is unexplained until SEO Watchmen reports on the CBD click break.
- AI assistants send CBD a few hundred engaged visits a month. That is small next to Google, but worth watching. How many become consultation requests is not known for CBD.
- The Profound panel is mostly sales and brand questions. The real long queries that get clicks are practical how-to and sizing questions. The panel does not track them.
- Our own tracking tools now distort Search Console. Anyone reading impressions or average position for long queries needs to know that.

## Ranked recommendations

For James to decide. Nothing in this repo carries them out. Each says how the weekly monitor will measure it.

1. **Measure query shape by clicks, and filter tool prompts.** Use click-weighted mean words, 7-plus share and question share as the main signals. Report counts next to shares. Propose to James a note to other teams that long-query impressions after June 2026 include tracking-tool prompts. Effort: low, done in this repo. Monitor: the query-shape Sentinel.
2. **Track the real long questions in Profound.** Done 2026-12-11 with James's OK: 5 prompts added, tagged `from-search-console` (closet depth, standard size, sliding doors, stackable laundry, walk-in designs for a master bedroom). The other 7 proposals wait for James. These prompts will put tool impressions on the same queries in Search Console, so read those queries by clicks only. Monitor: visibility and citation share for the tag.
3. **Read the CW gap on non-branded prompts.** James approved the tags `branded` and `non-branded` on 2026-12-11. The split is in `research/panel/branded_split_2026-12-11.csv`. Monitor: visibility per brand on all, branded and non-branded prompts.
4. **Check what CW and CBD already have for the practical questions and for cost.** Is there a page that answers closet depth, closet sizes and walk-in designs for a master bedroom? Is there a cost page? Are the brands on the five third-party list pages? Pages cannot be opened here, so someone with access checks. Publishing prices may not fit a consultation-led sales model. That choice is James's. Effort: low. Monitor: citation of those pages.
5. **Watch AI referral traffic and consultation requests on 4-week rolling totals.** Keep paid ChatGPT traffic out. Weekly counts are too small to alert on. CW consultation requests come from the `schedule` event. CBD needs James to name a consultation event. Monitor: GA4 AI sessions and consultation requests per brand, 4-week rolling.
6. **Audit presence by platform (weaker: one month of team-written prompts).** Google surfaces lean on YouTube, Facebook and Reddit. ChatGPT leans on Angi, Houzz, HomeGuide and Home Depot. List what the brands have in each place today. Propose tests only after that. Effort: medium. Monitor: citation share by model for owned domains.
7. **Check AI crawler access for all major bots (weaker: no finding shows a crawler problem; this is a cheap check).** Needs someone with robots.txt and server log access. The Profound bots report failed for both domains, so the monitor cannot measure it yet.

## Not recommended yet

Anything on structured data, llms.txt, answer-first formatting, tables, length or freshness. There is no opened evidence either way. See the reading lists.

## Assumptions

- Words are tokens split on spaces. Question means the first word is how, what, which, who, where, when, why, is, are, can, do, does, did, should, will, would, could, was or were.
- Branded means, for CW (corrected 2026-12-11), "closet(s) world" with up to 2 typing errors in the first word and 1 in "world", joined or spaced (see `research/notes/cw_brand_rule_2026-12-11.md`), or, for CBD (corrected 2026-12-11), the whole word cbd or "closet(s) by design" with up to 2 typing errors in each word, joined or spaced (see `research/notes/cbd_brand_rule_2026-12-11.md`). Competitor names are not removed from non-branded.
- Search Console scope is country usa, all devices.
- Clicks are a proxy for real people. A tool that clicks would get through.
- The counts in finding 1 are derived from monthly shares and totals, rounded.
- AI sources in GA4 are matched by session source name. Organic means medium is not cpc, ppc, paid, display or cpm.
- The 60-prompt panel check is a sample. The full overlap was not measured.
- The Profound prompt set is the team's own. Visibility and citation figures are one month of Profound runs.
- "Home Depot" and "The Home Depot" are listed separately by Profound and are probably one brand.
- BigQuery queries for this rebuild scanned about 5 GB in total, read-only, totals only.

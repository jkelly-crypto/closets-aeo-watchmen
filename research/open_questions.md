# Open questions

What the evidence could not settle. Status as of 2026-12-11, after the BigQuery rebuild.

## Answered by the BigQuery rebuild

- Query data for CW and past the 500-row cap for CBD: answered. BigQuery has full exports for both brands.
- AI referral traffic: answered for clicks that GA4 can see. See `research/baseline.json`, `ga4_ai_referrals`.

## Blocked by access

1. How does each platform choose and cite sources, and what changed in the last 12 months? Needs Google, OpenAI, Perplexity and Anthropic documentation. Hosts were blocked by the session network. See the reading lists in `research/notes/platform.md`, `format.md` and `technical.md`.
2. What content shapes get cited (answer-first passages, tables, lists, length, freshness, original data)? Needs studies with stated methods. Blocked.
3. Do structured data, llms.txt, author and entity signals help? Is the May 2026 end of FAQ rich results confirmed? This date came from the project brief, not from a source opened here. Unverified.
4. Are AI crawlers reaching CW and CBD pages? Profound bots returned errors for both domains. Ahrefs bot analytics needs a project that was not found.
5. What site or Google events explain the moves? SEO Watchmen keeps the log in `memory/rankings/events.md` on branch `claude/tender-ramanujan-bdgwv0`. Read on 2026-12-11: it records Ahrefs sync gaps (CBD history stops 2026-02-13, CW stops 2026-11-01) and a pending CW template release. Nothing there explains the CBD click break yet.

## Not blocked, but not yet answered

6. Why do CBD clicks break between Jan and Feb 2026 (Ahrefs: 11,270 to 7,177 total clicks, per James)? SEO Watchmen owns this. Until it reports, the long-query share rise is unexplained.
7. Is the long-query share rise real behavior, or only fewer short-query clicks? Counts of long-query clicks are 7 to 57 a month. Needs a longer run of weekly data.
8. How much of the anonymized query share (30% to 68% of clicks) is long queries? Search Console does not say. No fix known.
9. How many Search Console queries come from tracking tools in total? The 60-prompt check is a sample. A full match of all 492 Profound prompts and of other tools' prompts was not run.
10. Answered 2026-12-11: the CW gap holds on non-branded prompts (CW 8.8%, CBD 25.8%, Nov 2026). Still open: why branded prompts return so little visibility data.
11. How do the California and Las Vegas markets differ in AI answers? Profound has a California region but Las Vegas prompts are not confirmed. James to say.
12. Does Claude cite CW or CBD at all? Profound does not track Claude and Brand Radar has it off. GA4 shows 0 to 19 Claude sessions a month.
13. Do CW and CBD have pages that answer the real long questions (closet depth, closet sizes, walk-in designs for a master bedroom) and a cost page? Not checked. Pages cannot be opened here.
14. Why is CBD GA4 missing 2025-08, 2025-09 and 2026-03 and partial in 2025-10, 2026-02 and 2026-04? Ask the BigQuery owner (Timur Rakhmatullin's data map lists the tables).
15. Which GA4 event is a CBD consultation request? `GA4ThankYouPage` fires on the scheduling page too. James to name one, or ask the GA4 owner to add one.

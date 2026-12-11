# Parliament memo 2026-12-11

Standing monthly review. Draft for James. The Parliament recommends only. James decides.

## Why it ran

- Rule 3: this is the first weekly run of December.
- Rule 1: platforms documented changes in the run week (2026-11-29 to 2026-12-05). The Messenger flagged 8 items. See `memory/signals/2026-12-11-merged.json`.
- This is the December run. The Parliament runs at most once a month unless James calls it.

## Question

Does anything in this week's signals change the strategy in `research/brief.md`?

## Votes

| Member | Verdict | Vote | Confidence |
|---|---|---|---|
| Evidence | Keep, plus one optional measurement change | Wait | Medium |
| Risk | Keep, plus the same measurement change | Wait | Medium |
| Homeowner | Keep | Wait | Medium |

All three answered alone. None saw the others' answers.

## Facts that decided it

1. Google's updated AI optimization guide says llms.txt, special markup, chunking and structured data are not required. It also says a page must be indexed and eligible for a snippet. This backs the brief's "Not recommended yet" list. Source: https://developers.google.com/search/docs/fundamentals/ai-optimization-guide, opened 2026-12-11, measured (documented). Merged item P04.
2. The other flagged platform changes do not change how US sources are picked for CW or CBD:
   - Favorites (P02) is aimed at publishers.
   - The supplier features (P05) and the ecosystem carousel (P06) are EEA only.
   - The ChatGPT items (P12, P13) are about events and movies.
3. This week's first-party moves are too weak to act on:
   - Long-query click counts are tiny. CW 7+ word clicks went from 33 to 12 on 4-week totals.
   - The CBD brand rule does not reproduce the baseline.
   - The CBD Google AI Mode drop (-13.4 pp) is one week of our own Profound prompts.
   - Thresholds are null.
   - Source: `memory/signals/2026-12-11-query-shape.json`, `memory/signals/2026-12-11-merged.json`.
4. A December core update was preannounced but has not rolled out yet. It will confound the next weeks (merged item C01).

## One measurement change for James to consider

Search Console now shows clicks and CTR for AI Overviews and AI Mode (P01). Source: https://developers.google.com/search/blog/2026/12/search-generative-ai-insights, opened 2026-12-11 by the evidence member.

The change: check whether the BigQuery Search Console export carries these fields. If it does, propose adding them under recommendation 5. This is a read-only check and can be undone. Evidence and risk both raised it.

## To watch

Search Live now shows visual answers with web links and local store lists (A03, dated 2026-12-10, after the run week). This fits how a homeowner asks by voice. No data yet.

## Recommendation

Keep the brief as it is. Look again after 4 weekly runs and after the core update rolls out.

## Limits

- The evidence member opened P01 and P04. The P02 to P13 and A03 items were read from the Messenger's summary, not opened by the Parliament.
- No rebuttal round was run.

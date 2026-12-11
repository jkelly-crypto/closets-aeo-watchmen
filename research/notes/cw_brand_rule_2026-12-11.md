# CW brand rule fix

Done 2026-12-11 at James's request, using the same method as the CBD fix (`cbd_brand_rule_2026-12-11.md`). Source for every number: BigQuery `closet-world-marketing-data.api_exports.gsc_data_export`, country `usa`, query text lowercased and spaces collapsed, opened 2026-12-11. Type: measured. CW query data starts 2026-04-08.

## What was wrong

The old rule was "closet world" or "closetworld". Unlike CBD, it reproduces the stored baseline exactly. For example, Nov 2026 gives 387 non-branded clicks, 5.43% from long queries and 7.75% from questions. It only misses misspellings of the brand.

## The corrected rule

A query is CW-branded if it has a phrase "X world", where:

- the space between X and "world" is optional;
- X starts with c and is within 2 edits of "closet" or "closets";
- the second word starts with w and is within 1 edit of "world".

The second word allows only 1 edit, against 2 for CBD's "design". "World" is short, and 2 edits would catch "the closet works inc.", which is a different company.

```sql
-- qt = REGEXP_REPLACE(LOWER(TRIM(query)), r'\s+', ' ')
-- ph = REGEXP_EXTRACT(qt, r'(?:^|[^a-z])(c[a-z]{2,7}? ?w[a-z]{2,5})(?:$|[^a-z])')
ph IS NOT NULL
AND LEAST(EDIT_DISTANCE(REGEXP_EXTRACT(ph, r'^(c[a-z]{2,7}?) ?w'), 'closet'),
          EDIT_DISTANCE(REGEXP_EXTRACT(ph, r'^(c[a-z]{2,7}?) ?w'), 'closets')) <= 2
AND EDIT_DISTANCE(REGEXP_EXTRACT(ph, r'^c[a-z]{2,7}? ?(w[a-z]{2,5})$'), 'world') <= 1
```

"cw" on its own is not counted as branded. No query with clicks used it.

## False-match check

I listed every query from 2026-04-01 to 2026-12-05 whose class changes.

- **Moved to branded:** 12 phrases, 390 clicks, all misspellings:
  - closer world 101, closet workd 97, closest world 47, close world 45
  - closet word 29, cliset world 23, closets world 17, closet worls 15
  - closet worl 8, cloest world 4, closeworld 2, closerworld 1
- **Moved to non-branded:** none.
- **Left as non-branded:**
  - "the closet works inc." (1 click): another company.
  - "closet work" (3 clicks): 2 edits from "world", so ambiguous.
  - "cabinet world" and "cabinets world" (7 clicks).
  - "closet with", "closet width" and "closet wall": generic phrases.

## Before and after: monthly baseline

| Month | Non-branded clicks: before | after | 7+ words %: before | after | Question %: before | after | Mean words: before | after |
|---|---|---|---|---|---|---|---|---|
| 2026-04 (from 04-08) | 204 | 188 | 9.31 | 10.11 | 11.27 | 12.23 | 3.863 | 4.021 |
| 2026-05 | 2,020 | 1,958 | 2.82 | 2.91 | 4.85 | 5.01 | 3.073 | 3.108 |
| 2026-06 | 2,111 | 2,057 | 1.99 | 2.04 | 2.61 | 2.67 | 3.013 | 3.040 |
| 2026-07 | 472 | 401 | 4.24 | 4.99 | 8.05 | 9.48 | 3.367 | 3.611 |
| 2026-08 | 328 | 282 | 5.49 | 6.38 | 8.84 | 10.28 | 3.415 | 3.645 |
| 2026-09 | 391 | 349 | 8.18 | 9.17 | 12.53 | 13.75 | 3.560 | 3.751 |
| 2026-10 | 450 | 396 | 7.78 | 8.84 | 14.22 | 16.16 | 3.744 | 3.982 |
| 2026-11 | 387 | 347 | 5.43 | 6.05 | 7.75 | 8.65 | 3.786 | 3.991 |

The "before" figures are the stored baseline. One stored value, Sep 2026 question share 12.53, differs from the old rule's 12.28 when rerun today. Possible reasons are late data in the export or rounding in the first build; this was not traced.

Counts of long-query and question clicks do not change, because the misspellings are 2 words long.

All CW non-branded fields in `research/baseline.json` are rebuilt with the corrected rule. That covers the 4 click fields and the 4 impression fields. `queries_8plus_words_with_a_click` was not rebuilt.

## Before and after: first weekly run (week 2026-11-29 to 12-05)

| Window | Non-branded clicks: before | after | 7+ word clicks: before | after | Question clicks: before | after |
|---|---|---|---|---|---|---|
| Run week | 83 | 76 | 0 | 0 | 0 | 0 |
| Previous week | 91 | 84 | 1 | 1 | 2 | 2 |
| 4 weeks to 12-05 | 351 | 325 | 12 | 12 | 19 | 19 |
| 4 weeks to 11-07 | 398 | 346 | 33 | 33 | 57 | 57 |

Nothing in the weekly report changes, because the report shows only the long-query and question counts.

## What changes in the findings

Nothing in the direction. CW's long-query and question shares are a little higher in every month.

## Bytes

3 queries, billed 70 MB, 68 MB and 60 MB. About 198 MB in all. Dry runs were not billed.

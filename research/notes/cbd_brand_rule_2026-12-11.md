# CBD brand rule fix

Done 2026-12-11 at James's request. Source for every number: BigQuery `closet-world-marketing-data.api_exports.gsc_cbd_data_export`, country `usa`, query text lowercased and spaces collapsed, opened 2026-12-11. Type: measured. SEO Watchmen will reuse this filter.

## What was wrong

Three CBD brand rules were in use, and none matched another:

1. **The written rule** in `research/baseline.json` and the brief: closets by design, closetsbydesign or cbd. The query-shape Sentinel used it.
2. **The stored click fields** in the baseline were built with a wider rule. It included "closet by design" but not the misspellings. That rule is not written down anywhere.
3. **The stored impression fields** match the corrected rule below almost exactly. For example, Sep 2025 mean words is 3.048 in both.

The written rule leaves brand queries in "non-branded". The biggest is the singular "closet by design", with 11,930 clicks from Aug 2025 to Dec 5 2026. After that comes a long tail of misspellings.

## The corrected rule

A query is CBD-branded if either:

- it has the whole word `cbd`, or
- it has a phrase "X by Y", where:
  - spaces between X, "by" and Y are optional, and "bt" counts as "by";
  - X starts with c and is within 2 edits of "closet" or "closets";
  - Y starts with d and is within 2 edits of "design".

BigQuery form, as used here:

```sql
-- qt = REGEXP_REPLACE(LOWER(TRIM(query)), r'\s+', ' ')
-- ph = REGEXP_EXTRACT(qt, r'(?:^|[^a-z])(c[a-z]{2,7}? ?b[yt] ?d[a-z]{3,6})(?:$|[^a-z])')
REGEXP_CONTAINS(qt, r'(^|[^a-z])cbd($|[^a-z])')
OR (ph IS NOT NULL
    AND LEAST(EDIT_DISTANCE(REGEXP_EXTRACT(ph, r'^(c[a-z]{2,7}?) ?b[yt]'), 'closet'),
              EDIT_DISTANCE(REGEXP_EXTRACT(ph, r'^(c[a-z]{2,7}?) ?b[yt]'), 'closets')) <= 2
    AND EDIT_DISTANCE(REGEXP_EXTRACT(ph, r'b[yt] ?(d[a-z]{3,6})$'), 'design') <= 2)
```

## False-match check

Over Aug 2025 to Dec 5 2026, I listed every query whose class changes.

- **Moved to branded:** 43 phrases with clicks. All are the brand or a misspelling of it:
  - "closet by design": 11,930 clicks.
  - "closetbydesign": 635.
  - "closests by design": 133.
  - "clisets by design": 118.
  - "closets by deaign": 118.
  - 38 more, each under 115 clicks.
- **Moved to non-branded:** none with clicks. Making `cbd` a whole word changed nothing.
- **Left as non-branded:**
  - "cabinets by design": another business, 1 click.
  - "custom by design": 22 clicks.
- **Borderline: "clothes by design"**, 104 clicks, 1 query. It is 3 edits from "closets", so the rule leaves it non-branded. It may be a misspelling of our brand. James decides.

## Before and after: monthly baseline

Non-branded clicks, and the shares of non-branded clicks from queries of 7 or more words and from questions.

| Month | Non-branded clicks: stored | written rule | corrected | 7+ words %: stored | corrected | Question %: stored | corrected |
|---|---|---|---|---|---|---|---|
| 2025-08 | 2,741 | 4,415 | 2,621 | 0.58 | 0.61 | 1.53 | 1.60 |
| 2025-09 | 2,376 | 3,711 | 2,253 | 0.51 | 0.53 | 1.14 | 1.20 |
| 2025-10 | 2,330 | 3,350 | 2,232 | 0.43 | 0.45 | 0.86 | 0.90 |
| 2025-11 | 2,123 | 2,950 | 2,064 | 0.42 | 0.44 | 0.80 | 0.82 |
| 2025-12 | 2,040 | 2,855 | 1,991 | 0.34 | 0.35 | 0.69 | 0.70 |
| 2026-01 | 2,507 | 3,471 | 2,429 | 0.84 | 0.86 | 1.00 | 1.03 |
| 2026-02 | 1,111 | 1,809 | 1,034 | 0.90 | 0.97 | 2.34 | 2.51 |
| 2026-03 | 748 | 1,310 | 696 | 1.87 | 2.01 | 3.74 | 4.02 |
| 2026-04 | 796 | 1,463 | 718 | 2.14 | 2.37 | 6.16 | 6.82 |
| 2026-05 | 820 | 1,490 | 749 | 2.80 | 3.07 | 6.10 | 6.68 |
| 2026-06 | 2,642 | 3,241 | 2,581 | 1.32 | 1.36 | 2.08 | 2.13 |
| 2026-07 | 670 | 1,294 | 604 | 3.58 | 3.97 | 5.67 | 6.29 |
| 2026-08 | 657 | 1,333 | 617 | 4.57 | 4.86 | 7.46 | 7.94 |
| 2026-09 | 554 | 1,188 | 504 | 3.07 | 3.37 | 5.23 | 5.75 |
| 2026-10 | 475 | 1,030 | 410 | 3.16 | 3.66 | 2.74 | 3.17 |
| 2026-11 | 681 | 1,137 | 614 | 2.64 | 2.93 | 2.06 | 2.12 |

Monthly counts with the corrected rule:

- **Clicks from queries of 7 or more words:** 7 to 16 a month in late 2025 and 10 to 35 in 2026. These are the same ranges as before.
- **Question clicks:** 13 to 55 a month. Also unchanged.

Only the shares move, because the misspelled brand queries are short and leave the denominator.

All CBD non-branded fields in `research/baseline.json` are rebuilt with the corrected rule. That covers the 4 click fields and the 4 impression fields. `queries_8plus_words_with_a_click` was not rebuilt.

## Before and after: first weekly run (week 2026-11-29 to 12-05)

| Window | Non-branded clicks: written | corrected | 7+ word clicks: written | corrected | Question clicks: written | corrected |
|---|---|---|---|---|---|---|
| Run week | 223 | 129 | 3 | 3 | 1 | 1 |
| Previous week | 268 | 166 | 2 | 2 | 4 | 4 |
| 4 weeks to 12-05 | 1,038 | 584 | 10 | 10 | 9 | 9 |
| 4 weeks to 11-07 | 926 | 391 | 22 | 21 | 15 | 11 |

The 4-week long-query clicks are 10 vs 21, not 10 vs 22, and question clicks are 9 vs 11, not 9 vs 15. The counts are still small.

## What changes in the findings

Nothing in the direction. The rise in CBD long-query and question share in 2026 is a little larger with the corrected rule. The brief still labels the rise unexplained, because of the CBD click break between Jan and Feb 2026 that SEO Watchmen is investigating.

## Not checked

- The CW rule (closet world or closetworld) was not tested for misspellings. The same method can be used on it.
- Search Console's own `brandedClassification` filter exists in the API from 2026-02-21. Google's API reference (https://developers.google.com/webmaster-tools/v1/searchanalytics/query, opened 2026-12-11) says it is "only for top-level properties with sufficient query and impression volume". No connected tool can call the API here, so it could not be used as a cross-check.

## Bytes

7 queries for this fix. Billed: 30 MB, 357 MB, 297 MB, 47 MB, 308 MB, 345 MB and 297 MB. About 1.68 GB in all. Dry runs were not billed.

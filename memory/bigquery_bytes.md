# BigQuery bytes scanned

One line per run. Append only.

| Date | Run | Bytes scanned | Note |
|---|---|---|---|
| 2026-12-11 | Phase 1 rebuild | about 5 GB | Baseline, all months |
| 2026-12-11 | Phase 1 fixes | about 5.0 GB | GA4 event check: 64 MB, 21 MB, 4.85 GB (event_params unnest on raw events, one month, both brands), 103 MB |
| 2026-12-11 | CBD thank-you path check (James's question) | 2.87 GB | GA4ThankYouPage by page path, CBD raw events, Nov 2026, event_params unnest |
| 2026-12-11 | Weekly run, week 2026-11-29 to 12-05 (first, by hand) | 455 MB processed, 477 MB billed | query-shape 359,866,732 processed / 381,681,664 billed (8 queries); trickster 94,083,454 / 95,420,416 (3 queries); dry runs 0 |
| 2026-12-11 | CBD brand rule fix and P01 check | about 1.70 GB billed | Brand rule: 7 queries, about 1.68 GB (30 MB, 357 MB, 297 MB, 47 MB, 308 MB, 345 MB, 297 MB). P01: 1 query on bulk export site tables, 21 MB. Dry runs 0 |
| 2026-12-11 | CW brand rule fix | about 198 MB billed | 3 queries: 70 MB, 68 MB, 60 MB. Dry runs 0 |

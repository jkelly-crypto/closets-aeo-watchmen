# BigQuery bytes scanned

One line per run. Append only.

| Date | Run | Bytes scanned | Note |
|---|---|---|---|
| 2026-12-11 | Phase 1 rebuild | about 5 GB | Baseline, all months |
| 2026-12-11 | Phase 1 fixes | about 5.0 GB | GA4 event check: 64 MB, 21 MB, 4.85 GB (event_params unnest on raw events, one month, both brands), 103 MB |

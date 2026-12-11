# P01 check: AI Overviews and AI Mode data in Search Console

Read-only check, approved by James on 2026-12-11. This note reports what exists and from which dates. It proposes nothing.

## What Google announced

| Date | What | Source (opened 2026-12-11) | Type |
|---|---|---|---|
| 2026-06-03 | Search generative AI performance reports in Search Console: impressions in generative AI features on Search (such as AI Overviews and AI Mode) and Discover. Rolled out to all sites worldwide by 2026-08-31 | https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports | measured (documented) |
| 2026-12-01 | Clicks and average CTR added to those reports. Also new: AI query groups with impression share in Search Console Insights (rolling out to a subset of properties first) | https://developers.google.com/search/blog/2026/12/search-generative-ai-insights | measured (documented) |

The reports treat "generative AI features" as one group. Neither post says AI Overviews and AI Mode can be split from each other.

## Search Console API

Source: https://developers.google.com/webmaster-tools/v1/searchanalytics/query, opened 2026-12-11. Type: measured (documented).

- **The `scope` parameter:**
  - `overall` is the default and includes generative AI features.
  - `generativeAi` returns performance in generative AI features only. It is supported for `type` `web`, `webMultimodal` and `discover`.
  - Data is available starting 2026-05-18.
- **Rows and metrics:** rows return clicks, impressions and CTR. Position is not returned when scope is `generativeAi`.
- **No split:** AI Overviews and AI Mode are one scope. There is no value for each.
- **`brandedClassification` filter:** BRANDED or NON_BRANDED. Data starts 2026-02-21, for top-level properties with enough volume. This is not about AI, but it bears on the brand rule (see `cbd_brand_rule_2026-12-11.md`).
- **The API can't be called from here:** no connected tool reaches it.
  - The Supermetrics Search Console source is not signed in, and the trial has expired (checked 2026-12-11).
  - The Ahrefs Search Console tools return Ahrefs' own sync, not the API's `scope` option.
  - So the reference above is documented, but not tested against our properties.

## BigQuery

Project `closet-world-marketing-data`. Schemas read and queries run on 2026-12-11.

| Table | AI field? | What it has |
|---|---|---|
| `api_exports.gsc_data_export` (CW) | No | date, query, page, device, country, clicks, impressions, ctr, position. The description says "GSC export via Search Console API". No scope or search type column, so it holds overall data |
| `api_exports.gsc_cbd_data_export` (CBD) | No | Same columns |
| `searchconsole_cw.searchdata_url_impression` and `searchdata_site_impression` (Google's bulk export) | No | 30 `is_*` search appearance flags (for example `is_review_snippet`, `is_video`). None is for AI Overviews or AI Mode. Data from 2026-10-21 to 2026-12-09 |
| `searchconsole_cbd.*` (bulk export) | No | Same schema, same dates |
| `gsc_cw.analytics` | No | An older sync, last changed 2025-05 |

`search_type` values in the bulk export, with clicks from 2026-10-21 to 2026-12-09:

| Value | CW clicks | CBD clicks | First seen |
|---|---|---|---|
| WEB | 5,395 | 9,248 | 2026-10-21 |
| IMAGE | 925 | 172 | 2026-10-21 |
| WEB_MULTIMODAL | 26 | 8 | 2026-11-15 |
| NEWS | 0 | 0 | CW 2026-11-04, CBD 2026-12-06 |

`WEB_MULTIMODAL` is not AI traffic. Google's API reference defines `webMultimodal` as results from Google Lens, Circle to Search on Android and image uploads.

Google's bulk export reference (https://support.google.com/webmasters/answer/12917991, opened 2026-12-11) lists `search_type` values and search appearance fields, and names no generative AI field.

## Answer

- **BigQuery:** none of our tables carries AI Overviews or AI Mode data, in the `api_exports` tables or in Google's bulk export.
- **The Search Console API:** it documents a `scope=generativeAi` option, with clicks, impressions and CTR from 2026-05-18. AI Overviews and AI Mode come as one combined figure.
- **Our access:** we have no connected way to call the API here, so it is untested on our properties.

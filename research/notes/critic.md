# Critic review, 2026-12-11

Read the first draft cold. Twelve objections, seven recommendations rated. Full report was returned to the Alpha. What was done:

| Objection | Severity | Action taken |
|---|---|---|
| Owned brands do have citations, brief said they own no cited page | high | Reworded to "no CW or CBD page in the top 20". Added owned citation counts |
| Gap by topic not supported, page types follow the prompt mix | high | Reworded. Prompt tagging moved to recommendation 2. Competitor pages (5,228) shown beside cost guides (6,625) |
| Question-form rise came from a few queries, set covers 20% to 37% | high | Confirmed. One 0-click query drove 88% and 94% of question-form impressions in Oct and Nov. Baseline recomputed without spike queries. Rise removed from the brief |
| Month mapping relied on call order | high | Probed four more months. Six of 16 now checked. Stated in assumptions |
| Visibility "favors big names" is overreach | medium | Retitled as one month of synthetic runs |
| Platform split overstated, CW and Gemini wrong, Reddit overstated | medium | Corrected |
| Local markets claim too strong | medium | Softened, CBD position 4 included |
| Contradiction on outside pages | low | Reconciled in the header and the connector check addendum |
| CW impressions drop and Jan to Feb jump omitted | medium | Added, rated weak |
| Thresholds unsupported and some numbers wrong | high | All numeric values set to null. Observed ranges listed as context |
| Evidence strength too generous, source_url not a URL | low | Profound and Ahrefs rows set to weak, with report and category IDs |
| FAQ rich results claim from memory | low | Marked unverified |

Recommendations: 1 kept (pagination checked, no offset exists). 2 and 3 weakened to a check before building. 4 weakened to an audit. 5 moved to position 2. 6 weakened. 7 weakened and widened to all bots.

Could not settle: whether the Oct and Nov 2026 CBD data is otherwise real (needs full queries), whether CW or CBD already have cost or list pages, whether the 500-row cap is hard (now confirmed hard for this tool).

## Second review, after the BigQuery rebuild (2026-12-11)

The critic read the rebuilt brief, evidence, baseline, watchlist prompts and proposed thresholds cold. Style passed. It found 16 problems in numbers and logic. All were applied.

1. CBD 2026 long-query clicks corrected to 10 to 35 a month (Feb 2026 was 10).
2. CBD non-branded click ranges corrected. Jan 2026 (2,507) and Jun 2026 (2,642) did not fit the old wording.
3. Coverage corrected to 32% to 70%. CBD Sep 2026 was 69.7%. No CBD coverage figures for Dec 2025 to Feb 2026, so the export change cannot be dated. Fixed in the brief, baseline, watchlist and open question 8.
4. Removed the claim that most of the share rise comes from fewer short-query clicks. Counts across the turn of the year are not comparable. Now listed as one of several possible causes.
5. CBD 7-plus share and mean words ranges corrected (0.84% to 4.57%, 2.75 to 3.27 in 2026).
6. CW range was lowest month against highest month. Now May against Nov 2026, with falling counts shown.
7. CBD AI conversions corrected to 41 to 77 (31 was May). Conversion definition marked as not checked.
8. "Thousands every month" replaced with about 3,800 persona queries in the second half of Nov 2026.
9. CBD question clicks corrected to 13 to 55, bump from Apr to Aug noted.
10. "Almost all ChatGPT" and "high quality" removed. ChatGPT is 56% to 98% by month. Engaged rate comparison now says it is against all sessions, paid included. CBD GA4 gaps added to the limits.
11. Recommendation 2 now warns that adding prompts puts tool impressions on the same queries.
12. Recommendation 3 now starts read-only from the panel CSV. Tagging in Profound is James's decision.
13. Recommendation 1 now proposes a note to other teams to James instead of telling them.
14. Finding 7 now says CW covers 8 months. Evidence row added for the sliding doors and laundry queries.
15. Watchlist: 5 new prompts a week is now "not yet shown to be possible".
16. Proposed thresholds context corrected (largest CBD move about 10%, CBD AI sessions 283 to 848).

Ranking changes: recommendations 6 and 7 marked weaker.

Could not settle: what counts as a GA4 conversion, which tool sends the persona queries, and whether the CBD click fall from Feb 2026 is a reporting change or a real drop.

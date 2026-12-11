# Log

Dated entries. Append only. Never edit or delete an entry.

## 2026-12-11

- Step 0: scaffold created. Draft watchlist written. All thresholds null.

## 2026-12-11 (later)

- Phase 1: network test, 0 of 4 pages opened. Connector check written to `research/connector_check.md`.
- Phase 1: four specialists run. Platform, format and technical returned blanks (outside pages blocked, and two were not given the Profound and Ahrefs tools). Behavior pulled 16 CBD months but had no code tool. Alpha computed the metrics.
- Phase 1: found that every CBD pull is hard-capped at 500 rows and that the Oct and Nov 2026 question-share jump came from one 0-click query. Baseline recomputed without it.
- Phase 1: critic reviewed the first brief. 12 objections. Brief, evidence, thresholds and open questions revised. Numeric thresholds withdrawn.
- Phase 1: brief put in a doc for James. Watchlist draft 2 written.

## 2026-12-11 (scope change)

- James set scope: AEO and the infinite tail only. Rankings, location pages and the events log go to `closets-seo-watchmen`.
- Competitors rebuilt from Profound mentions and citations (Nov 2026) with the Google top 10 as a cross-check.
- Read the full prompt panel: Profound 492 active prompts (earlier note said 100 or more, wrong), Brand Radar 7. Snapshot in `research/panel/`.
- Added the Trickster Sentinel. Updated Messenger, Caller, `ops/weekly_run.md` and `CLAUDE.md`.
- Brief edited: ranking finding removed, tagging recommendation corrected (topics exist, branded tag does not).

## 2026-12-11 (BigQuery)

- Found project closet-world-marketing-data via Timur's data map in Drive. Confirmed read access and date ranges for GA4 and Search Console exports. No baseline numbers pulled yet. Details in research/connector_check.md.

## 2026-12-11 (Phase 1 rebuilt from BigQuery)

- James made BigQuery the Search Console source. CLAUDE.md updated, GA4 from the same project.
- Baseline rebuilt from BigQuery for both brands. Old Ahrefs baseline kept in research/notes/. About 5 GB scanned in total, read-only.
- Found that tracking-tool prompts, including our Profound panel, appear in Search Console with 0 clicks. Query length now measured by clicks.
- Watchlist prompts B replaced with 10 real clicked long queries. 4 more prompt additions proposed (12 total).
- Brief, evidence, open questions and proposed thresholds rewritten. Query-shape and Trickster agents and the weekly run moved to BigQuery. Query-shape now also reports organic AI sessions from GA4.
- Critic reviewed the rebuild: 16 fixes, all applied (research/notes/critic.md).
- Brief doc refreshed. Phase 1 complete, waiting on James.

## 2026-12-11 (Phase 1 approved, Phase 2 set up)

- James approved Phase 1 with fixes. SEO Watchmen is branch claude/tender-ramanujan-bdgwv0 of this repo, not a separate repo. Events log read (read only).
- CBD click break Jan to Feb 2026 handed to SEO Watchmen. Long-query share rise labelled unexplained.
- GA4 conversions checked: CBD conversions equal GA4ThankYouPage, which also fires on /schedulerequests. CW conversions match no single event. AI conversions reported as consultation requests only (CW schedule). CBD 41 to 77 marked unverified.
- With James's OK: 5 prompts added to Profound (tag from-search-console); 497 prompts tagged branded or non-branded. The CW gap holds on non-branded prompts (8.8% vs CBD 25.8%, Nov 2026).
- James set the platform and competitor rules, kept thresholds null, chose 4-week rolling totals, and allowed 8 platform hosts (added to the Closets Watchmen environment).
- Sentinels, weekly run and CLAUDE.md updated. Phase 2 ready. First run not started.
- Panel swap noted: James swapped 5 California prompts on purpose during a call with Profound on 2026-12-11 (5 removed: financing, kids closet, master closet budget, master closet renovation cost, custom closet cost; 5 added: long-term reviews, built-in wardrobes, Orange County installers, what to check before signing, Sacramento own systems). The 5 added were tagged non-branded. Details in research/panel/changes.md.

## 2026-12-11 (weekly run 1, run week 2026-11-29 to 2026-12-05)

Source: `memory/signals/2026-12-11-merged.json` unless noted. Run by hand, supervised. Visibility values are run week vs previous week (2026-11-22 to 2026-11-28), percent, change in pp. Competitor values are Profound citation counts, run week vs previous week, top 20 (top_n 20, James, 2026-12-11).

### Run

- 2026-12-11: weekly run 1. Ran: platform, query-shape, citations, competitors, trickster Sentinels, then Messenger, then Keeper. Missing signal files: none. Kept 110 signals, dropped 135 (query-shape 42, citations 92, trickster 1). Missing data: Microsoft Copilot (no Profound rows either week); Perplexity web and Claude (not in the Profound panel); www.perplexity.ai and blogs.bing.com refused; no Copilot platform host; branded citation split empty; from-search-console prompts no data yet (added 2026-12-11); CBD consultation requests blank; topics closet-cost, closet-vs-diy, local-near-me have no Profound topic, not run; Ahrefs GSC cross-check not used. BigQuery (query-shape): 359,866,732 bytes processed, 381,681,664 billed. No weekly report or Parliament memo existed when the Keeper ran.
- 2026-12-11: conflict. `memory/state.md` (2026-12-11, by hand) said top N and `parliament_trigger` were not set. `config/thresholds.json` (_updated 2026-12-11) says top_n 20 and parliament_trigger set by James on 2026-12-11. State now follows the config.
- 2026-12-11: conflict. CBD brand rule written in `research/baseline.json` gives 1,137 non-branded clicks for Nov 2026; the baseline says 681. Adding "closet by design" and "closetbydesign" gives 690. Source: `memory/signals/2026-12-11-query-shape.json`. CBD query-shape figures this run use the written rule and are not comparable with the CBD baseline.
- 2026-12-11: Parliament. Rule (3) matches (first weekly run of December 2026). Rule (1) matches the flagged platform items P02, P04, P05, P06, P09, P12, P13 and A03. Messenger flagged only. Main session and James decide.

### Trickster

- 2026-12-11: new_prompt_candidates 3 (`memory/proposals/2026-12-11-prompts.md`). Panel at 497 of 500. Waiting on James.

### Platform items in the run week

- 2026-12-01 P01 Google AI Overviews and AI Mode: Search Console adds clicks and CTR to the Search generative AI report, plus AI query groups card (rolling out). measured. https://developers.google.com/search/blog/2026/12/search-generative-ai-insights (opened 2026-12-11)
- 2026-12-01 P02 Google AI Overviews and AI Mode: Preferred Sources and Discover Follows merge into Favorites; favorites more likely in Top Stories, AI Mode, AI Overviews. measured. Strategy flag rule (1). https://developers.google.com/search/docs/appearance/favorites (opened 2026-12-11)
- 2026-12-01 P03 Google AI Overviews and AI Mode: googsrc=ai-uk click parameter, UK only. measured. https://developers.google.com/search/docs/monitor-debug/identify-google-search-traffic (opened 2026-12-11)
- 2026-12-02 P04 Google AI Overviews and AI Mode: AI features doc redirects to the AI optimization guide; llms.txt, special markup, chunking and structured data not required. measured. Strategy flag rule (1). https://developers.google.com/search/docs/fundamentals/ai-optimization-guide (opened 2026-12-11)
- 2026-12-04 P05 Google AI Overviews and AI Mode: aggregator and supplier features in AI Mode and AI Overviews for EEA; South Africa hotels and flights 2026-12-02. measured. Strategy flag rule (1). https://developers.google.com/search/docs/appearance/supplier-feature (opened 2026-12-11)
- 2026-12-03 P06 Google AI Mode: ecosystem carousel for EEA users. measured. Strategy flag rule (1). https://developers.google.com/search/docs/appearance/ecosystem-carousel (opened 2026-12-11)
- 2026-12-04 P07 Google Search: Favorites data-label option and google-favorites-btn attribute. measured. https://developers.google.com/search/docs/appearance/favorites (opened 2026-12-11)
- 2026-11-30 P08 Google Search: setting to opt out of AI training on future Search, Maps, Shopping activity. measured. https://blog.google/products-and-platforms/products/search/search-services-history-controls/ (opened 2026-12-11)
- 2026-12-02 P09 Gemini and Search Live: Gemini 4 Live launched; Search Live rolling out on it. measured. Strategy flag rule (1). https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/ (opened 2026-12-11)
- 2026-12-01 P10 Google AI Overviews and AI Mode: 50% of sites with daily AI feature impressions get higher CTR there; Preferred Sources use grew 7x. vendor claim, no method. Not crossed. https://blog.google/products-and-platforms/products/search/discovery-updates-insights/ (opened 2026-12-11)
- 2026-11-30 P11 Gemini: over half of gift-idea prompts add details; price-cap prompts up 98% YoY. vendor claim, no method. Not crossed. https://blog.google/products-and-platforms/products/shopping/black-friday-trends-2026/ (opened 2026-12-11)
- 2026-11-30 P12 ChatGPT search: live events by city or venue with ticket links. measured. Strategy flag rule (1). https://help.openai.com/en/articles/6825453-chatgpt-release-notes (opened 2026-12-11)
- 2026-12-01 P13 ChatGPT search: nearby movies and showtimes, Fandango tickets; US digital gift cards. measured. Strategy flag rule (1). https://help.openai.com/en/articles/6825453-chatgpt-release-notes (opened 2026-12-11)
- 2026-12-02 P14 ChatGPT: release notes 2026-12-02 to 2026-12-04 (dots, mobile layout, 1Password, Salesforce, Tax Checkup and more). No search or citation change. measured. https://help.openai.com/en/articles/6825453-chatgpt-release-notes (opened 2026-12-11)

### Platform items outside the run week (reported, not kept as run-week signals)

- 2026-12-08 A01 Google Search: December 2026 spam update, complete 2026-12-09. measured. Not in the SEO Watchmen events log as passed. https://status.search.google.com/incidents/heo3hA3QQ3rnMjqxFW5z (opened 2026-12-11)
- 2026-12-09 A02 Google AI Mode and Search: Liz Reid post; AI Mode queries about 3x longer, 15+ word queries tripled. vendor claim, no method. https://blog.google/products-and-platforms/products/search/search-ai-transformation-2026/ (opened 2026-12-11)
- 2026-12-10 A03 Google Search Live: visual answers with web links and local store lists. measured. Strategy flag rule (1). https://blog.google/products-and-platforms/products/search/search-live-visual-responses-gemini-4-live/ (opened 2026-12-11)
- 2026-12-10 A04 Google AI Mode and Gemini: UCP checkout GA in YouTube Ads US. measured. https://blog.google/products-and-platforms/products/shopping/ucp-checkout-expansion/ (opened 2026-12-11)
- 2026-12-07 A05 Google Search: Search Central doc edits 2026-12-07 and 2026-12-09. measured. https://developers.google.com/search/updates (opened 2026-12-11)
- 2026-12-11 A06 ChatGPT: GPT-6.3 Astra rolling out; other notes 2026-12-09, 2026-12-10. measured. https://help.openai.com/en/articles/6825453-chatgpt-release-notes (opened 2026-12-11)
- 2026-11-24 C01 Google Search: December 2026 core update preannounced, no rollout as of 2026-12-11. measured. Not in the SEO Watchmen events log as passed. https://status.search.google.com/incidents/AXrqxXXdtSjj3672ux7X (opened 2026-12-11)

### AI visibility (Profound, run week vs previous week)

- 2026-12-11 visibility all prompts CW 8.934 (prev 9.087, -0.153)
- 2026-12-11 visibility all prompts CBD 26.788 (prev 32.081, -5.293)
- 2026-12-11 ChatGPT CW 6.171 (prev 6.015, +0.156)
- 2026-12-11 ChatGPT CBD 18.933 (prev 18.894, +0.039)
- 2026-12-11 Google AI Mode CW 4.146 (prev 6.635, -2.489)
- 2026-12-11 Google AI Mode CBD 20.728 (prev 34.165, -13.437). Largest CBD move
- 2026-12-11 Google AI Overviews CW 3.456 (prev 4.834, -1.378)
- 2026-12-11 Google AI Overviews CBD 28.905 (prev 25.855, +3.050)
- 2026-12-11 Gemini CW 9.417 (prev 9.562, -0.145)
- 2026-12-11 Gemini CBD 44.069 (prev 52.404, -8.335)
- 2026-12-11 Perplexity API CW 21.479 (prev 18.391, +3.088). Largest CW move
- 2026-12-11 Perplexity API CBD 21.303 (prev 29.089, -7.786)

### Top 20 cited pages that entered or left (Profound, citations this week / last week)

- 2026-12-11 category Custom closets: entered 1, left 1
- 2026-12-11 category Custom closets: entered oppeinhome.com/best-custom-closet-manufacturers (218 / 97)
- 2026-12-11 category Custom closets: left reddit.com/r/nova/comments/1azrwyu/... (151 / 182)
- 2026-12-11 topic custom-closets: entered oppeinhome.com/best-custom-closet-manufacturers (60 / 28)
- 2026-12-11 topic custom-closets: entered closetblueprint.com/best-closet-systems/ (46 / 31)
- 2026-12-11 topic custom-closets: entered reddit.com/r/nova/comments/1azrwyu/... (39 / 32)
- 2026-12-11 topic custom-closets: entered johnlouishome.com/blogs/material-quality-comparisons/walk-in-closet-organizers-with-drawers-shelves-cost-best-systems (39 / 10)
- 2026-12-11 topic custom-closets: left thespruce.com/best-closet-design-companies-5104867 (34 / 51)
- 2026-12-11 topic custom-closets: left reddit.com/r/cabinetry/comments/17gud5n/... (38 / 49)
- 2026-12-11 topic custom-closets: left youtube.com/watch?v=mt4s4fmJRmw (28 / 45)
- 2026-12-11 topic custom-closets: left woodworkingnetwork.com/closets/time-names-14-best-closet-systems-organization (24 / 37)
- 2026-12-11 topic walk-in-closet-design: entered baltimorecloset.com/guides/california-closets-vs-closets-by-design-vs-container-store (8 / not in top 50)
- 2026-12-11 topic walk-in-closet-design: entered stjamesclosets.com/services/walk-in-closet/ (7 / not in top 50)
- 2026-12-11 topic walk-in-closet-design: entered houzz.com/professionals/custom-closet-designers/... (6 / not in top 50)
- 2026-12-11 topic walk-in-closet-design: entered innovativehomestorage.com/walk-in-closets (6 / 3)
- 2026-12-11 topic walk-in-closet-design: entered topcustomclosetdesigners.com/ (5 / 3)
- 2026-12-11 topic walk-in-closet-design: entered facebook.com/groups/homedesign/posts/1734764517246394/ (5 / not in top 50)
- 2026-12-11 topic walk-in-closet-design: left costco.com/f/-/closet-factory-custom-home-organization (not in top 50 / 8)
- 2026-12-11 topic walk-in-closet-design: left bhg.com/best-closet-systems-11698865 (not in top 50 / 7)
- 2026-12-11 topic walk-in-closet-design: left bkciandre.com/top-15-custom-walkin-closet-companies-usa/ (3 / 6)
- 2026-12-11 topic walk-in-closet-design: left easyclosets.com/ (not in top 50 / 6)
- 2026-12-11 topic walk-in-closet-design: left closetworld.com/products/walk-in-closets (3 / 5). Owned (CW). Context: SEO Watchmen logs CW keyword "custom walk in closets" unstable 2026-11-12 to 2026-12-10. Not a cause
- 2026-12-11 topic walk-in-closet-design: left m.yelp.com/search?find_desc=Closet+Companies&find_loc=Los+Angeles%2C+CA (not in top 50 / 5)
- 2026-12-11 topic reach-in-closet: entered oppeinhome.com/best-wardrobe-companies (8 / 2)
- 2026-12-11 topic reach-in-closet: entered closetbuiltins.com/small-reach-in-closet-layout-ideas/ (8 / 5)
- 2026-12-11 topic reach-in-closet: entered californiaclosets.com/solutions/reach-in-closets/ (8 / 5)
- 2026-12-11 topic reach-in-closet: entered reddit.com/r/HomeImprovement/comments/o7niu0/... (8 / not in top 50)
- 2026-12-11 topic reach-in-closet: entered oppeinhome.com/best-custom-closet-manufacturers (7 / not in top 50)
- 2026-12-11 topic reach-in-closet: entered closetblueprint.com/reach-in-closet-ideas/ (7 / not in top 50)
- 2026-12-11 topic reach-in-closet: entered lifestoryresearch.com/2024-best-closet-design-system-ranking-review (5 / 3). Tied at cutoff
- 2026-12-11 topic reach-in-closet: entered spmakers.com/small-closet-organization-ideas/ (5 / not in top 50). Tied at cutoff
- 2026-12-11 topic reach-in-closet: entered distinctiveclosets.net/reach-in-closets (5 / 4). Tied at cutoff
- 2026-12-11 topic reach-in-closet: entered northlandclosets.com/reach-in-closets (5 / not in top 50). Tied at cutoff
- 2026-12-11 topic reach-in-closet: entered precisioncloset.com/comparing-closet-companies/ (5 / not in top 50). Tied at cutoff
- 2026-12-11 topic reach-in-closet: left woodclosets.com/post-organize-small-reach-in-closet.html (not in top 50 / 16)
- 2026-12-11 topic reach-in-closet: left bhg.com/best-closet-systems-11698865 (4 / 15)
- 2026-12-11 topic reach-in-closet: left reddit.com/r/nova/comments/1azrwyu/... (not in top 50 / 9)
- 2026-12-11 topic reach-in-closet: left youtube.com/watch?v=ZwHSeHnIkvY (4 / 7)
- 2026-12-11 topic reach-in-closet: left gecko-penguin-ma3a.squarespace.com/2026-americas-most-trusted-closet-system-brands (4 / 6). Tied at cutoff last week
- 2026-12-11 topic reach-in-closet: left tailoredcloset.com/blog/how-to-maximize-storage-in-a-reach-in-closet/ (not in top 50 / 6). Tied at cutoff last week
- 2026-12-11 topic reach-in-closet: left ikea.com/us/en/cat/reach-in-wardrobes-700441/ (not in top 50 / 6). Tied at cutoff last week
- 2026-12-11 topic reach-in-closet: left closetsplusfl.com/best-closet-company (4 / 6). Tied at cutoff last week
- 2026-12-11 topic garage-storage: entered aclosetgallery.com/custom-garage (26 / not in top 50)
- 2026-12-11 topic garage-storage: entered sandscabinets.com/do-garage-cabinets-have-an-impact-on-your-houses-marketability (26 / 22)
- 2026-12-11 topic garage-storage: entered theclosetrehab.com/blog/garage-cabinets-charger-door-clearance (25 / 22)
- 2026-12-11 topic garage-storage: left premiergarage.com/ (21 / 31)
- 2026-12-11 topic garage-storage: left garageexperts.com/garage-storage/garage-cabinets/ (21 / 28)
- 2026-12-11 topic garage-storage: left fixr.com/costs/garage-organizer-system (18 / 23)
- 2026-12-11 topic pantry: entered sbcanning.com/how-much-does-it-cost-to-build-a-kitchen-pantry (65 / 18)
- 2026-12-11 topic pantry: entered artofdrawers.com/solutions/pantry/ (27 / not in top 50)
- 2026-12-11 topic pantry: entered ikea.com/us/en/cat/pantry-cabinets-23609/ (22 / 15)
- 2026-12-11 topic pantry: entered containerstore.com/custom-spaces/living (21 / not in top 50)
- 2026-12-11 topic pantry: entered inspiredclosets.com/locations/los-angeles/pantry/ (21 / not in top 50)
- 2026-12-11 topic pantry: left angi.com/articles/professional-pantry-organizer.htm (16 / 27)
- 2026-12-11 topic pantry: left shelfgenie.com/solution-items/walk-in-pantry/ (17 / 24)
- 2026-12-11 topic pantry: left musiccitypantry.com/how-to-hire-a-pantry-designer-and-installer-nashville-tn/ (not in top 50 / 23)
- 2026-12-11 topic pantry: left theclosetcompany.com/pantry (16 / 23)
- 2026-12-11 topic pantry: left slideashelf.com/ (20 / 22)
- 2026-12-11 topic home-office: entered estimateelite.com/remodel-cost/built-in-shelving-and-bookcase-cost/ (19 / 6). Tied at cutoff
- 2026-12-11 topic home-office: entered cabinetnow.com/built-ins/home-offices/ (19 / 18). Tied at cutoff
- 2026-12-11 topic home-office: entered comfortconceptsqca.com/home-office-storage (19 / 18). Tied at cutoff
- 2026-12-11 topic home-office: entered customclosetflorida.com/home-office-built-ins/ (19 / 12). Tied at cutoff
- 2026-12-11 topic home-office: entered cabinetsbyalan.com/cost%20of%20custom%20builtins.html (18 / 17). Tied at cutoff
- 2026-12-11 topic home-office: entered carettaworkspace.com/ (18 / not in top 50). Tied at cutoff
- 2026-12-11 topic home-office: entered firstcoast.closetsbydesign.com/home-offices (18 / not in top 50). Owned (CBD franchise subdomain). Tied at cutoff
- 2026-12-11 topic home-office: left ikitchen.shop/blog/custom-closet-cost (not in top 50 / 23)
- 2026-12-11 topic home-office: left tailoredcloset.com/home-storage-solution/home-office/ (not in top 50 / 22)
- 2026-12-11 topic home-office: left element-decor.com/blogs/news/custom-built-in-bookshelves-cost-los-angeles (not in top 50 / 20)
- 2026-12-11 topic murphy-bed: entered closetfactory.com/wall-beds/murphy-beds/ (19 / 13)
- 2026-12-11 topic murphy-bed: entered homedepot.com/services/c/cost-install-murphy-bed/a237f04b5 (16 / 12)
- 2026-12-11 topic murphy-bed: entered resourcefurniture.com/collections/wall-beds (16 / 13)
- 2026-12-11 topic murphy-bed: entered murphybeddepot.com/ (15 / not in top 50)
- 2026-12-11 topic murphy-bed: left thespruce.com/best-murphy-beds-5210343 (not in top 50 / 18)
- 2026-12-11 topic murphy-bed: left wallbedsbywilding.com/professional-vs-diy-murphy-bed-installation/ (11 / 17)
- 2026-12-11 topic murphy-bed: left architecturaldigest.com/story/best-murphy-beds (13 / 16)
- 2026-12-11 topic murphy-bed: left cabinfield.com/blog/murphy-bed-pros-and-cons/ (14 / 15)
- 2026-12-11 topic laundry-room: entered aclosetgallery.com/laundry-room-organizers (13 / not in top 50)
- 2026-12-11 topic laundry-room: entered kraftmaid.com/kraftmaid/mudroom-laundry-room-ideas/ (13 / 12)
- 2026-12-11 topic laundry-room: entered beverlyhillselitecabinets.com/custom-laundry-room-cabinets (12 / 10). Tied at cutoff
- 2026-12-11 topic laundry-room: entered cabinetnow.com/built-ins/laundry-room/ (12 / not in top 50). Tied at cutoff
- 2026-12-11 topic laundry-room: left stor-x.com/custom-laundry-room-cabinets/ (not in top 50 / 17)
- 2026-12-11 topic laundry-room: left cliqstudios.com/laundry-room-remodel-cost (11 / 17)
- 2026-12-11 topic laundry-room: left facebook.com/fb-answers/which-laundry-room-cabinet-systems-hold-up-best-in-humid-conditions/ (10 / 13)

### Query shape and AI referrals, 4-week rolling totals (headline only)

Source: `memory/signals/2026-12-11-query-shape.json` (Messenger dropped these). Window 2026-11-08 to 2026-12-05 vs 2026-10-11 to 2026-11-07. BigQuery, usa. Thresholds null.

- 2026-12-11 CW non-branded clicks 351 (prev 398, -11.8%)
- 2026-12-11 CW non-branded clicks from 7+ word queries 12 (prev 33, -63.6%)
- 2026-12-11 CW non-branded question-form clicks 19 (prev 57, -66.7%)
- 2026-12-11 CBD non-branded clicks 1,038 (prev 926, +12.1%). Written brand rule, not comparable with baseline. Alt rule 644 (prev 463), context only
- 2026-12-11 CBD non-branded clicks from 7+ word queries 10 (prev 22, -54.5%). Written rule
- 2026-12-11 CBD non-branded question-form clicks 9 (prev 15, -40.0%). Written rule
- 2026-12-11 CW organic AI assistant sessions 163 (prev 92, +77.2%)
- 2026-12-11 CBD organic AI assistant sessions 415 (prev 268, +54.9%)
- 2026-12-11 CW consultation requests from AI-referred sessions (schedule) 7 (prev 7, 0). Previous window has 20 of 28 days (raw tables start 2026-10-19)
- 2026-12-11 CW consultation requests from AI-referred sessions, run week 2 (prev week 3)
- 2026-12-11 CBD consultation requests from AI-referred sessions: blank. Waiting on James to confirm the thank-you filter
- 2026-12-11: Parliament called for December (rules 1 and 3), after the Keeper ran. Evidence, risk and homeowner all voted keep the brief and wait. One optional measurement check: does the BigQuery Search Console export carry the new AI Overviews and AI Mode clicks and CTR. Memo: reports/decisions/2026-12-11-parliament.md. State line corrected by the main session.
- 2026-12-11: James accepted the December Parliament memo: keep the brief, look again after 4 weekly runs and after the core update rolls out.
- 2026-12-11: James set the Parliament vote rule: a change vote needs every deciding source opened by that member; keep votes may rely on the Messenger's summaries. Written to config/thresholds.json (parliament_trigger.vote_rule), the three Parliament agents and ops/weekly_run.md.
- 2026-12-11: James said SEO Watchmen will log the December core update in its own events log. Not logged here.
- 2026-12-11: P01 read-only check done (approved by James). No AI Overviews or AI Mode field in BigQuery (api_exports or the searchconsole_* bulk export, which has data from 2026-10-21). WEB_MULTIMODAL search type, first seen 2026-11-15, is Lens and Circle to Search, not AI. The Search Console API documents scope=generativeAi from 2026-05-18, AIO and AI Mode combined; no connected tool can call it (Supermetrics Search Console not signed in, trial expired). See research/notes/p01_ai_fields_check_2026-12-11.md.
- 2026-12-11: CBD brand rule corrected at James's request. Whole word cbd, or "closet(s) by design" with up to 2 edits per word. Nov 2026 CBD non-branded clicks: 614 (stored baseline 681, old written rule 1,137). All CBD non-branded baseline fields rebuilt; brief and evidence ranges updated; 4-week CBD figures in the 2026-12-11 report corrected (7+ word clicks 10 vs 21). See research/notes/cbd_brand_rule_2026-12-11.md.
- 2026-12-11: CW brand rule corrected at James's request, same method as CBD: "closet(s) world" with up to 2 edits in the first word and 1 in "world". 12 misspellings (390 clicks, Apr to Dec 5 2026) move to branded; none move the other way. Nov 2026 CW non-branded clicks: 347 (was 387). All CW non-branded baseline fields rebuilt; brief, evidence and state updated. Weekly report unchanged (counts same). See research/notes/cw_brand_rule_2026-12-11.md.

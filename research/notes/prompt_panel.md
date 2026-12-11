# Prompts already tracked

Read on 2026-12-11 with read-only tools. All counts are measured from the tools. Types: `measured`.

## Profound

Org Closet World, category Custom closets. Tools: `list_prompts`, `list_topics`, `list_tags`. Full list: `research/panel/profound_prompts_2026-12-11.csv`.

- 492 active prompts. Earlier notes said "100 or more". That was wrong. The first page held 100 and I did not page on.
- Regions: United States 404, California 88. No Las Vegas region.
- Every prompt runs on six models: ChatGPT, Google AI Mode, Google AI Overviews, Google Gemini, Microsoft Copilot, Perplexity API. Claude is not tracked.
- Analysis type: visibility only 175, sentiment only 170, both 147.
- Wording: median 11 words, range 5 to 21. So the panel is long phrases already, but they are team-written, not real user wording.
- 175 prompts name a brand. 134 of those are one template, "Evaluate the Custom closets company X on Y", used for sentiment. 317 are generic and do not name a brand.
- 20 topics. Largest: Closet Companies 55, Home Organization PR 48, Custom Closets 44, Closet World 39, Closet Design 38, Garage Storage 37, Home Office Storage 35, Storage Solutions 32, Pantry Storage 31. Smallest: Reach In Closets 3, Walk In Closets 3, Wardrobe Closets 3, Kids Closet 3.
- Tags: 324 prompts have none. 48 carry `stacker-2026` and `copy-321` (all in Home Organization PR). No tag says branded or non-branded.
- Prompt shapes (my rough sort by wording): find or compare a company 174, sentiment template 134, other 95, cost and value 50, how-to or planning 39.

What this means: the panel is strong on "which company" and "how much" questions. It is thin on how-to and planning questions, which are the kind real people type into Search Console and the kind AI answers cite pages for. It is not yet tagged branded or non-branded, so visibility numbers mix both.

## Ahrefs Brand Radar

Report "CW/CBD Brand Monitoring" (019e6bd1-b441-7882-98ee-2137223ccbc1), country us, created 2026-05-27. Tool: `management-brand-radar-prompts`.

1. What customization options do closet companies offer?
2. Modern closet design ideas
3. Is Closet World worth the price?
4. Compare California Closets vs Closets By Design
5. Closet installation financing options
6. Best closet solutions for small rooms
7. Average cost of a custom closet?

All 7 are 4 to 7 words. Three name a brand. None is tagged.

## Our draft panel against what is tracked

My judgement from word overlap and reading, not a tool result. Covered means the same question in other words. Partly means the same topic with a different question. Not tracked means nothing close.

| Source | Prompt | Status | Nearest tracked prompt |
|---|---|---|---|
| Draft A | Custom walk-in closet cost for a master bedroom | covered | How much does a custom master closet typically cost installed? |
| Draft A | Custom closet worth it vs DIY | covered | Is a custom closet worth the money compared to DIY shelving? |
| Draft A | Small walk-in layout for hanging space and shoes | partly | top rated solutions for hanging clothes in a small closet |
| Draft A | Reach-in with one rod and one shelf | partly | How do I maximize storage in a small reach-in closet? |
| Draft A | Hiring someone for garage cabinets | partly | find a contractor for garage flooring and cabinets together |
| Draft A | Family pantry with no walk-in space | partly | maximize storage in a narrow pantry |
| Draft A | Closet turned into a home office | covered | design home office built-ins for a closet conversion |
| Draft A | Wall bed in a guest room office | covered | add a wall bed and built-in desk to a spare room |
| Draft A | Best custom closet companies near me | covered | best custom master closet companies near me |
| Draft A | Project time from first visit to install | partly | only brand-named versions are tracked |
| Search Console | walk in closet designs for a master bedroom (and 3 near copies) | partly | best custom closet designs for a walk in closet |
| Search Console | how to organize clothes in closet by category | not tracked | none |
| Search Console | is it better to organize closet by color or style | not tracked | none |
| Search Console | best way to store out of season clothes | covered | How should I store out-of-season clothes? |
| Search Console | is it better to keep shoes in their boxes | not tracked | none |

## Proposed additions (James decides)

Eight prompts, listed in `config/watchlist.json` under `prompts.proposed_additions_waiting_for_james`. Three are not tracked, five are partly tracked. Each keeps the real query or the draft it came from. Adding them is a write to Profound. I have not done it. I have not checked the plan's prompt limit.

1. How do I organize clothes in a closet by category? (Closet Design)
2. Is it better to organize a closet by color or by style? (Closet Design)
3. Is it better to keep shoes in their boxes? (Closet Design)
4. What are good walk-in closet design ideas for a master bedroom? (Walk In Closets)
5. What is the best way to organize a reach-in closet that has only one rod and one shelf? (Reach In Closets)
6. What should I look for when I hire someone to put cabinets in my garage? (Garage Storage)
7. How do I design a pantry that works for a family of five without a walk-in space? (Pantry Storage)
8. How long does a custom closet project take from the first visit to installation? (Closet Installation Services)

Prompts 1 to 3 have very low impressions (2 to 225). They are in because they are real and nothing close is tracked.

Separate suggestion, also a write: tag the existing prompts branded or non-branded. It is already recommendation 2 in the brief.

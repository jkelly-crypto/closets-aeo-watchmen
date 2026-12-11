# First-party AI citation data (Alpha pulls)

Pulled by the Alpha on 2026-12-11 because the platform and format specialists were not given these tools in their sessions. All type `measured`, read-only.

Scope for every row: Profound, org Closet World, category "Custom closets" (100 or more active prompts, region United States; some prompts also tagged California), window 2026-11-01 to 2026-11-30 (inclusive), all seven models Profound tracks (ChatGPT, Google Gemini, Google AI Mode, Google AI Overviews, Microsoft Copilot, Perplexity, Perplexity API).

Caveats that apply to every row:
- The prompt set was written by the team. It includes brand questions such as questions that name Closets by Design. That raises the owned brands' visibility compared with a neutral set. Prompts have not yet been split into branded and non-branded.
- Results are one month. There is no trend yet.
- The domain-by-model pull returned the top 6 domains per model only, so a missing domain is not proof it was not cited.
- Profound lists "The Home Depot" and "Home Depot" as two entities in visibility. They are probably one brand.
- Citation share is Profound's own metric, averaged per model.

## Visibility, scope all, top 10 of the category (Nov 2026)

Tool: get_visibility_report, category 474d7ca3-cac3-4691-a0c5-9f64523ab747, start 2026-11-01, end 2026-11-30, scope all, limit 10.

| Rank | Brand | Visibility score | Share of voice | Average position |
|---|---|---|---|---|
| 1 | California Closets | 44.0% | 7.9% | 2.3 |
| 2 | Closet Factory | 30.7% | 5.7% | 2.9 |
| 3 | Closets by Design (owned) | 25.6% | 4.6% | 3.4 |
| 4 | The Container Store | 22.3% | 3.8% | 3.8 |
| 5 | Inspired Closets | 20.4% | 3.7% | 3.6 |
| 6 | IKEA | 18.6% | 3.2% | 3.4 |
| 7 | The Home Depot | 12.7% | 2.2% | 3.9 |
| 8 | Home Depot | 10.5% | 1.9% | 3.1 |
| 9 | ClosetMaid | 10.1% | 1.8% | 3.6 |
| 10 | Closet World (owned) | 8.9% | 1.8% | 3.5 |

## Cited domains by model (top 6 per model)

Tool: get_citations_report, entity domain, group_by model, metrics count and citation_share, limit 6.

Findings as returned:
- Closets by Design (closetsbydesign.com) is in the top 6 on Google Gemini (624 citations, 3.0% share) and Perplexity API (1,008, 2.5%).
- Closet World (closetworld.com) is in the top 6 on Perplexity API only (1,263, 3.1%).
- Neither owned domain is in the top 6 for ChatGPT, Google AI Overviews, Google AI Mode or Microsoft Copilot.
- californiaclosets.com is in the top 6 on six of seven models (3.2% to 4.8% share). closetfactory.com on three (AI Mode, Perplexity API, Gemini). inspiredclosets.com on Perplexity API.
- Non-brand domains in the top 6: google.com (AI Mode 15.0%, AI Overviews 3.8%), youtube.com (AI Overviews 10.3%, AI Mode 5.7%), facebook.com (AI Overviews 7.8%, AI Mode 4.2%), reddit.com (AI Overviews 3.9%), angi.com (ChatGPT 9.3%, Gemini 3.9%), homedepot.com (six models, 3.4% to 5.0%), houzz.com, homeguide.com, bobvila.com (ChatGPT), amazon.com, wayfair.com, walmart.com (Copilot), ikitchen.shop (Gemini 4.2%).
- The mix differs by model: Google surfaces lean on YouTube, Facebook and Reddit. ChatGPT leans on Angi, Home Depot, Houzz, HomeGuide and Bob Vila.

## Cited pages, all models (top 20 by count)

Tool: get_citations_report, entity page, limit 20.

- Cost guides: ikitchen.shop/blog/custom-closet-cost (1,471), angi.com cost article (1,215), homestorage.com custom closet cost guide (658), spacemanager.com cost guide (1,033), hannapel.com "are custom closet systems worth it 2026" (927), homedepot.com cost-install page (1,321).
- "Best closet design companies" lists: bobvila.com (1,477), thespruce.com (1,826), hgtv.com best closet systems (615), bhg.com best closet systems (935), oppeinhome.com best wardrobe companies (413).
- Service pages from big retailers: homedepot.com closet installation (1,788), pantry installation (883), home organization (668); lowes.com home organization installation (760).
- Competitor pages: californiaclosets.com home page (2,113) and home-office page (786), closetfactory.com home page (1,051), home-office page (727) and wall-beds page (551).
- No closetworld.com or closetsbydesign.com page is in the top 20 by count.

What this cannot show: page layout, length, tables or freshness. The pages were not opened. Only domain type, URL pattern and title words are visible.

## Ahrefs Brand Radar probe

Report 019e6bd1-b441-7882-98ee-2137223ccbc1 ("CW/CBD Brand Monitoring"): 7 prompts, US. Top cited domains returned: homedepot.com (6 responses), youtube.com (5), reddit.com (5), californiaclosets.com (4), facebook.com (3). The sample is tiny. Use Profound as the main source.

## Not available

- Profound referrals: 0 rows for www.closetworld.com in Nov 2026. CBD domain not tracked.
- Profound bots report: 422 for www.closetworld.com ("Organization ID is not accepted for this user") and 403 for www.closetsbydesign.com. Blank.
- Ahrefs bot analytics: not called (needs a Bot Analytics project that was not found).

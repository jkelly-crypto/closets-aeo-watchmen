# Format notes: what cited content looks like

Specialist: Format. Opened on 2026-12-11. Phase 1, Shrewdness.

## Result in one line

No evidence rows. Outside pages were blocked. The Profound and Ahrefs Brand Radar tools were not in this session's tool list, so no first-party pull was made. Every evidence cell is blank. Nothing was estimated.

## Outside pages tried (each once)

| Page | Result |
|---|---|
| https://www.tryprofound.com/blog | blocked. getaddrinfo ENOTFOUND www.tryprofound.com |
| https://ahrefs.com/blog/ai-overview-citations/ | blocked. getaddrinfo ENOTFOUND ahrefs.com |
| https://semrush.com/blog/content-optimization-ai-search-study | blocked. getaddrinfo ENOTFOUND semrush.com |
| https://searchengineland.com/ai-citations-favor-listicles-articles-product-pages-study-472364 | blocked. getaddrinfo ENOTFOUND searchengineland.com |

The error says the hosts must be added to the session's allowed network domains. No mirrors or archives were tried.

WebSearch ran once, to find URLs only. It returned results. Snippets were not used as evidence and no claim from them is recorded.

## First-party pulls

| Tool | Result |
|---|---|
| Profound get_citations_report (category Custom closets, entity=page, 2026-11-01 to 2026-11-30, by model) | not run. Tool not available in this specialist session. Cells blank |
| Ahrefs Brand Radar cited pages (report 019e6bd1-b441-7882-98ee-2137223ccbc1) | not run. Tool not available in this specialist session. Cells blank |
| CW and CBD cited pages by platform | blank. Same reason |

First-party table: empty. Rerun from a session that has the Profound and Ahrefs tools loaded, or let the Alpha run the two pulls and give the rows to this notes file.

## Reading list (unopened)

Pointers only. Not opened. Content is not stated here. URLs below came from one WebSearch result list on 2026-12-11, not from memory, but the pages were not opened, so label each `unopened`.

| Pointer | Question it answers | Check when opened |
|---|---|---|
| https://semrush.com/blog/content-optimization-ai-search-study | Which on-page features separate AI-cited URLs from other ranking URLs? | Method, sample size, control group, whether any local or home-services sites are in the sample |
| https://searchengineland.com/ai-citations-favor-listicles-articles-product-pages-study-472364 | Which page types (listicle, article, product page) are cited most? | Method, sample, platforms, industry mix |
| https://ahrefs.com/blog/chatgpts-most-cited-pages/ | What types of pages are among ChatGPT's most cited? | How pages were classified, sample size, whether it is large publishers only |
| https://stacker.com/blog/what-kind-of-content-does-ai-cite-4-formats-that-earn-citations | Which content formats earn citations? | Who ran it, sample, any commercial interest |
| https://neilpatel.com/marketing-stats/ai-citation-frequency-by-content-type/ | Do lists and guides get cited more than opinion pieces? | Prompt set, sample size, likely vendor claim |
| https://ahrefs.com/blog/ai-overview-citations/ | What do AI Overview citations look like? | Whether the URL exists. It was tried from memory and not opened |

Still needed, no URL found: studies on answer-first passages, passage length, page length, freshness, tables, question headings and statistics or quotes. Also any test on local or home-services sites.

## Questions for each reading item once opened

1. Is there a stated method and a sample size? If not, label `opinion`.
2. Was it correlation (features of cited pages) or a controlled test? Say which.
3. Large publishers, mixed web, or local home-services sites? Mark applies_to accordingly. A large-publisher result does not carry over to CW or CBD without saying so.
4. Which platforms and which dates?

## What the data cannot show

- Nothing about format, length, tables or freshness, because no page was opened and no pull ran.
- Nothing about which CW or CBD page types are cited.
- Even after the Profound and Ahrefs pulls: they give domain type, URL pattern and path words only. They cannot show layout, length, tables or answer-first structure.

## Assumptions

- The Profound and Ahrefs tools are missing from this session, not broken. I did not test for an error because there was no call to make.
- Search result titles are used only as pointers.
- The evidence CSV has a header and no rows on purpose.

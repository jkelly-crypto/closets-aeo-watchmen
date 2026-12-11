# Technical signals for AI answers: notes

Opened on 2026-12-11. Specialist: Technical. Read-only. No site, robots.txt, schema or CMS was touched.

## Fetch results

| URL | Result |
|---|---|
| developers.google.com (FAQ page, AI features page, 2023 blog post) | blocked. getaddrinfo ENOTFOUND developers.google.com |
| platform.openai.com/docs/bots | blocked. getaddrinfo ENOTFOUND |
| docs.perplexity.ai/guides/bots | blocked. getaddrinfo ENOTFOUND |
| llmstxt.org | blocked. getaddrinfo ENOTFOUND |
| support.claude.com article on Anthropic crawlers | OPENED. The fetch tool returned a summary of the page, not the full text. Treated as platform documentation, type `vendor claim` |

Hosts that need to be allowed in the session network settings: developers.google.com, platform.openai.com, docs.perplexity.ai, llmstxt.org.

## First-party data

| Source | Domain | Result |
|---|---|---|
| Profound get_bots_report | www.closetworld.com | Error 422: "Organization ID is not accepted for this user". Called once with org 38f2d984-47d9-44ee-ba31-eacdbc6f40bc. Not retried. Blank |
| Profound get_bots_report | www.closetsbydesign.com | Error 403: "Access to this domain is forbidden for the user". Called once. Blank |
| Ahrefs bot analytics | CW and CBD | Not called. The tools need a Bot Analytics project_id and none was given or found. Blank |

No bot crawl counts for either brand. Nothing estimated.

## Reading list (all unopened)

Pointers only. Content is not claimed. URLs below are from memory unless stated.

| URL | Question it answers | Expected type |
|---|---|---|
| https://developers.google.com/search/blog/2023/08/howto-faq-changes (unopened, from memory) | When were FAQ rich results reduced? | platform documentation |
| Google Search Central notice on the May 2026 FAQ end (no URL known) | Did FAQ rich results end in May 2026? Exact date | platform documentation |
| https://developers.google.com/search/docs/appearance/ai-features (unopened, from memory) | Does Google say structured data, llms.txt or special markup is needed for AI Overviews and AI Mode? | platform documentation |
| https://developers.google.com/search/docs/appearance/structured-data/search-gallery (unopened, from memory) | Which structured data features are retired or reduced? | platform documentation |
| https://platform.openai.com/docs/bots (unopened, from memory) | Roles of GPTBot, OAI-SearchBot, ChatGPT-User. Does blocking one affect search inclusion? | platform documentation |
| https://docs.perplexity.ai/guides/bots (unopened, from memory) | Roles of PerplexityBot and Perplexity-User | platform documentation |
| https://llmstxt.org/ (unopened, from memory) | What llms.txt proposes | vendor claim (proposal) |
| Any study testing llms.txt vs AI citations (no URL known) | Does llms.txt change citation rates? | measured test, needed |
| Any study testing schema markup vs AI citations (no URL known) | Does structured data raise AI citation or mention rates? | measured test, needed |
| Cloudflare or log-based crawler-to-referral reports (no URL known) | Crawl volume vs referral traffic by AI bot | measured |
| Google statement on llms.txt (no URL known) | Does Google say it does not use llms.txt? | platform documentation |

## Table: helps / no evidence / does not help / retired

| Helps | No evidence | Does not help | Retired |
|---|---|---|---|
| Letting search-type AI bots crawl the site. Claude-SearchBot and Claude-User fetch pages for search and user questions, and Anthropic says blocking them "may reduce" visibility. Source: support.claude.com page, opened 2026-12-11, platform statement only (`vendor claim`). Applies to both. Other platforms: unconfirmed, source blocked | Structured data and AI answers: unconfirmed, source blocked | llms.txt: unconfirmed, source blocked | FAQ rich results ended May 2026: unconfirmed, source blocked |
| Page speed and rendering: unconfirmed, source blocked | llms.txt: unconfirmed, source blocked | Blocking training bots to protect search visibility: the Anthropic page says ClaudeBot is for training and is separate from the search bot, so blocking ClaudeBot alone is described as affecting training only. `vendor claim`. Other platforms: unconfirmed, source blocked | Other retired features: unconfirmed, source blocked |
| | Entity and author signals: unconfirmed, source blocked | | |

Notes on the Anthropic row: the fetch tool gave a summary. It said ClaudeBot gathers content that may be used for training. Claude-User retrieves pages when a user asks a question. Claude-SearchBot crawls to improve search result relevance. I did not see the page text itself, so the wording above is the tool's summary.

## Assumptions

- The support.claude.com page opened even though the Alpha's check showed outside pages blocked. Other hosts failed on DNS.
- The fetch tool summarizes pages. A summary is weaker than reading the full page. Strength is `weak` for that reason.
- Profound org ID from the brief was used as given. The 422 means this session's user is not accepted for that org. I did not try other org IDs.
- Date window used for Profound: 2026-11-11 to 2026-12-10.
- Ahrefs bot analytics was skipped for lack of a project ID, not because the connector failed.
- No claim in the table comes from memory.

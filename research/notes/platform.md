# Platform notes: how AI surfaces pick and cite sources

Written 2026-12-11 by the Platform specialist. Window: last 12 months (2025-12-11 to 2026-12-11).

## Status

- Outside evidence: 0 pages opened. Every fetch failed.
- First-party evidence: 0 rows. The Profound and Ahrefs Brand Radar tools were not in this specialist's tool list, so no call was made. Nothing is estimated.
- Timeline of platform changes: empty. No dated change has a source I opened.
- Local and home-services evidence: none found.

## Fetch attempts (one try each, 2026-12-11)

| Platform | URL tried (from memory, a pointer only) | Result |
|---|---|---|
| Google AI Overviews and AI Mode | https://developers.google.com/search/docs/appearance/ai-features | blocked: getaddrinfo ENOTFOUND developers.google.com |
| ChatGPT search | https://help.openai.com/en/articles/9237897-chatgpt-search | blocked: getaddrinfo ENOTFOUND help.openai.com |
| Perplexity | https://docs.perplexity.ai/guides/search-guide | blocked: getaddrinfo ENOTFOUND docs.perplexity.ai |
| Claude | https://docs.anthropic.com/en/docs/agents-and-tools/tool-use/web-search-tool | blocked: getaddrinfo ENOTFOUND docs.anthropic.com |
| Gemini | https://ai.google.dev/gemini-api/docs/google-search | blocked: getaddrinfo ENOTFOUND ai.google.dev |

The error says these hosts are outside the session's allowed network domains. They would have to be allowed in the session's network settings. No mirrors or archives were tried.

## Reading list

All items are "unopened, from memory". They are pointers. None of their content is stated as a claim.

| Page or study | Why | Question it answers |
|---|---|---|
| Google Search Central, AI features and your website (URL above, unopened, from memory) | Google's own documentation | What makes a page eligible to be a link in AI Overviews and AI Mode? Is there any special markup or opt-in? |
| Google Search Central blog and Search Console help, AI Mode reporting (no URL, search needed) | First-party | Do AI Overviews and AI Mode clicks appear in Search Console, and how are they counted? |
| OpenAI help article, ChatGPT search (URL above, unopened, from memory) | OpenAI's own documentation | Which crawler and index feed ChatGPT search? How are sources chosen and shown? |
| OpenAI publisher and crawler documentation (no URL, search needed) | First-party | Which user agents matter, and how do sites allow or block them? |
| Perplexity docs and help center (URL above, unopened, from memory) | Perplexity's own documentation | How does Perplexity retrieve and rank sources and show citations? |
| Anthropic web search tool docs (URL above, unopened, from memory) | Anthropic's own documentation | How does Claude search and cite, and which crawler does it use? |
| Gemini API grounding docs (URL above, unopened, from memory) | Google's own documentation | How are grounding sources returned and shown in Gemini? |
| Any study with a stated method on citation overlap between AI surfaces and top organic results (needs a search to find) | Measured evidence | How often do cited pages also rank in the top 10, by platform? |
| Any study with a stated method on local and home-services queries in AI answers (needs a search to find) | Measured evidence | Do AI answers cite directories, review sites or brand sites for quote and consultation queries? |
| Platform release notes and announcement pages for each of the six surfaces | Dated first-party sources | Builds the 12-month timeline of changes |

## Timeline of documented changes

Empty. No source was opened.

## First-party findings (Profound and Ahrefs Brand Radar)

Not pulled. The tools were not available to this specialist. Parameters the Alpha gave, for whoever runs them:

- Profound: org 38f2d984-47d9-44ee-ba31-eacdbc6f40bc, category "Custom closets" (474d7ca3-cac3-4691-a0c5-9f64523ab747), get_citations_report grouped by model, domains and pages, 2026-11-01 to 2026-11-30 inclusive.
- Ahrefs Brand Radar: report 019e6bd1-b441-7882-98ee-2137223ccbc1.

| Question | Result | Sample size |
|---|---|---|
| (a) Top cited domains and page types by platform | blank | blank |
| (b) Difference by platform | blank | blank |
| (c) CW, CBD and competitor visibility by platform | blank | blank |

## Local and home-services evidence

None found. Nothing was opened.

## Assumptions

- Cross-checked the connector note: the network is blocked for outside pages. The five fetch errors match it.
- The Profound and Ahrefs tools were treated as unavailable because they were not in this specialist's tool list. This is a limit of this run, not a finding about the connectors. The Alpha's connector check says they work.
- URLs came from memory. They may be wrong or out of date.
- No search snippet was used. WebSearch was not used.

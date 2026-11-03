# Research 009 — Googlebot, robots.txt, HTTP Cache and Web Rendering Service (SCOPING)

Date: 2026-11-03
Status: primary-source review and implementation specification ONLY. No R009 implementation or tests have been added. Current tested baseline remains Research 008 (78 tests).
Objective: replace the simplified Research 008 access/fetch/render inputs with independently verifiable, documented behavior before reconstructing serving/query systems.

## Most consequential findings (as of 2026-11-03)

1. **Current Googlebot size limit:** 2 MB for supported resources other than PDFs, 64 MB for PDFs. The first chunk is passed to indexing/WRS as the full retrieved document. The byte cutoff applies to *uncompressed* data according to Googlebot's documentation; referenced CSS/JS are separately fetched and have their own limits. The older, widely quoted 15 MB Googlebot figure is not the applicable present-day Search Googlebot limit; 15 MB remains the default for other unspecified crawler clients. Sources: [Googlebot](https://developers.google.com/search/docs/crawling-indexing/googlebot) and [Inside Googlebot (March 2026)](https://developers.google.com/search/blog/2026/03/crawler-blog-post).
2. **robots.txt scope:** rules are keyed by scheme, host and port. The file has a 500 KiB effective size limit. Google selects the most specific applicable user-agent group and merges same-agent groups. Among matched rules, the longest matching rule wins; an equal-length conflict prefers Allow. Supports '*' and '$', with percent-encoding considerations. Source: [robots specification](https://developers.google.com/crawling/docs/robots-txt/robots-txt-spec).
3. **robots.txt failure policy:** 4xx other than 429 means no restrictions. On 5xx, crawling initially pauses for 12 hours; later the last good cached rules can be used for up to 30 days, with special fallback cases. Robots cache is normally up to 24 hours but can vary; avoid confusing these policies with ordinary page fetch 5xx. Source: [robots specification](https://developers.google.com/crawling/docs/robots-txt/robots-txt-spec).
4. **Crawler identity:** Googlebot Smartphone and Desktop use the same robots.txt product token, so they cannot be distinguished *through robots.txt*; user-agent headers do distinguish them. Mobile content is the primary indexing/ranking content. Sources: [Googlebot](https://developers.google.com/search/docs/crawling-indexing/googlebot), [mobile-first indexing](https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing).
5. **HTTP conditional fetch:** Google crawling supports ETag/If-None-Match and Last-Modified/If-Modified-Since, with ETag preferred where both validators exist. Not every request is conditional. 304 reuses previous document bytes, but indexing **may recalculate signals**. Sources: [crawler overview](https://developers.google.com/crawling/docs/crawlers-fetchers/overview-google-crawlers), [HTTP statuses](https://developers.google.com/crawling/docs/troubleshooting/http-status-codes).
6. **Rendering:** ordinary HTTP 200 responses are put in a rendering queue unless excluded by relevant robots indexing directives. Headless Chromium executes JS and parses resulting links. WRS doesn't persist cookies, localStorage or sessionStorage between loads; doesn't simulate click/type/swipe interactions. Critical resources blocked by robots can prevent content rendering. WRS may use cached JS/CSS unexpectedly; content-hashed filenames improve coherence. Sources: [JS SEO](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics), [JS troubleshooting](https://developers.google.com/search/docs/crawling-indexing/javascript/fix-search-javascript), [March 2026 Googlebot](https://developers.google.com/search/blog/2026/03/crawler-blog-post).
7. **Googlebot evidence should be verified:** source-IP ranges or reverse-and-forward DNS checks distinguish genuine Google crawlers from spoofed user-agents. Sources: [verify crawlers](https://developers.google.com/crawling/docs/crawlers-fetchers/verify-google-requests).
8. **Crawl, indexing and SERP inclusion are separate decisions.** None of the above proves current scheduling weights, actual WRS queue delay or ranking impact. Sources: [How Search Works](https://developers.google.com/search/docs/fundamentals/how-search-works), [crawl troubleshooting](https://developers.google.com/search/docs/crawling-indexing/troubleshoot-crawling-errors).

## Gap analysis against Research 008 code

| Current behavior in implementations/crawl_render_008.py | Why incomplete | R009 proposed component |
|---|---|---|
| robots_allowed boolean supplied by fixture | No robots file, UA selection, path match, caching or failure state | RobotsPolicyEngine with explicit response history |
| Arbitrary 200 fixture HTML | No byte cutoff and no separate request/response metadata | ByteLimitedFetch; explicit decompression/input bytes |
| status 304 directly preserves current view | No ETag/Last-Modified handshake or differentiated signal refresh | HTTPValidatorCache and document-versus-signal clock |
| rendered_html externally supplied | No WRS statelessness, JS/CSS dependency graph, interaction limitation | RenderingContract for supplied DOM + resource provenance; actual Chromium adapter optional |
| One site document representation | No Smartphone/desktop parity tests or content-selection policy | DeviceVariantModel and mobile-first choice |
| Synthetic demand and clock | No grounded Googlebot observation for recrawl intervals | ObservationValidation, never assert exact scheduling |
| Closed graph | Real externally linked documents absent | Keep explicit graph completeness warning |

## Planned interface boundaries

RobotsDecision(url, crawler_token, observed_robots_version, rule, allow, explanation).
FetchObservation(url, user_agent, status, request/response headers, uncompressed_bytes, timestamp, origin).
RenderedObservation(url, input_html_digest, device, resources, output_dom, errors, timestamp).
IndexObservation(url, source_fetch_id, source_render_id, selection_state, timestamp).

Keep a strict difference between (i) documented public behavior, (ii) local implementation choices, (iii) observed Googlebot evidence, and (iv) claims about secret Google mechanics.

## Proposed tests before R009 may be called implemented

- Robots rules: host/protocol/port isolation; most-specific UA; merged same-agent rules; long path match; Allow tie; wildcard '*' and '$'; percent-encoded UTF-8; 500 KiB cutoff.
- Robots status policy: 200, 404, 403, 429, 503; cache expiration; initial 5xx pause and fallback from last good version.
- Page fetch: 2 MB uncompressed truncated HTML and separate CSS/JS resource budgets; PDF special-case fixture.
- Caching: validator present/absent, 200 vs 304, ETag precedence and unchanged content with possible signal refresh.
- WRS contract: mobile-only critical text; script resource blocked; JS injected links; no persistent cookies/localStorage; user-interaction-dependent text not indexed.
- Real-log comparison: verified Googlebot UA/IP/DNS, timestamps, source page bytes, URL Inspection rendered DOM when available.

## Research integrity and deferred work

Do not say the project implements or predicts Googlebot's true recrawl scheduling, queue latency or modern rendering code. Do not add a full browser/runtime until the interfaces above and deterministic fixture tests are approved. Do not treat the old 15 MB limit or a fabricated robots cache lifetime as the current observed Googlebot behavior.

Research 010 should shift to query understanding and candidate retrieval from the processed index. See ROADMAP_v2.md.

# Research 008 — Crawling, Rendering & Index Freshness

Date: 2026-11-03
Status: source-grounded offline experiment integrated with Research 007, NOT Google production code.

## Research question

How does an indexing system behave when discovery, scheduling, HTTP retrieval, rendering and indexing have different clocks?

Our primary finding is methodological: a live web page and the latest document representation processed for a search index are not always the same version. We must model times independently.

## Evidence (official documentation)

- CRAWL-008-01: Google How Search Works: https://developers.google.com/search/docs/fundamentals/how-search-works . Google's three conceptual phases are crawling, indexing and serving; being crawled does not guarantee indexing.
- CRAWL-008-02: Crawl Budget: https://developers.google.com/crawling/docs/crawl-budget . Host capacity and crawl demand constrain crawl activity; popularity and staleness are considered. Real priority functions and numeric parameters are undisclosed.
- CRAWL-008-03: JavaScript SEO: https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics . Crawl and render queues are conceptually separate. Google renders HTTP 200 pages using Chromium unless excluded; rendered DOM can yield additional URLs.
- CRAWL-008-04: HTTP statuses: https://developers.google.com/crawling/docs/troubleshooting/http-status-codes . HTTP 304 can signal unchanged content; Google indexing may recalculate some signals even when content is reused.
- CRAWL-008-05: Troubleshooting crawling: https://developers.google.com/search/docs/crawling-indexing/troubleshoot-crawling-errors . Response speed, rendering effort, overload responses and prior content reuse matter.
- CRAWL-008-06: Noindex: https://developers.google.com/search/docs/crawling-indexing/block-indexing . Noindex requires fetching the directive; robots disallow can prevent it being seen.
- CRAWL-008-07: Robots: https://developers.google.com/search/docs/crawling-indexing/robots/intro . Robots disallow prevents content crawling but does not guarantee absence of a URL-only appearance in search.
- CRAWL-008-08: Request recrawl: https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl . An indexing request is not a guarantee of immediate crawling or indexing.

Evidence grade A means documented public behavior. It does not establish the exact internal scheduling implementation. Local deterministic tests have grade D-local; guessed coefficients have grade E.

## Offline architecture

URL discovered -> known URL ledger -> synthetic scheduling and per-host capacity -> simulated HTTP response -> render queue (for 200) -> supplied rendered HTML -> processed document corpus -> Research 007 fingerprints, duplicate grouping, canonical aliases, projected links, normalized PageRank proxy.

Distinct data include discovered_tick, last_fetched_tick, a render task's ready_tick, processed_tick, last processed document, cached 200 status and separate index_version.

The program performs ZERO actual HTTP requests and ZERO JavaScript execution. All HTTP statuses, HTML and rendered results are external fixtures.

## Invented parameters

| Setting | Default | Meaning |
|---|---:|---|
| fetch_budget | 4 | maximum fetches per arbitrary tick |
| host_capacity | 2 | maximum fetches per hostname per tick |
| render_capacity | 2 | maximum render task completions per tick |
| render_delay | 1 | abstract processing lag |
| base_recrawl | 3 | abstract delay between fetches |
| demand | 1 | supplied toy ordering priority |
| overload backoff | 2x | synthetic 503/429 slowdown |

A tick has NO real-world unit. Do not interpret it as hours or days of Googlebot latency. Budget and ranking formulas are illustrative and uncalibrated.

## Experiments and results

1. Raw HTML link discovery precedes rendering, while links present only in the supplied rendered version become known later.
2. A 200 response enters a separate render queue; the newest server version does not immediately appear in our processed index.
3. A newly robots-disallowed URL is not fetched; an old indexed representation can persist. This does not model URL-only search appearances.
4. Noindex in headers or raw HTML prevents the local render stage; a noindex directive supplied in rendered HTML takes effect only after render completion.
5. 304 reuses the previous processed representation in this experiment; if earlier rendering is still pending, a 304 does not invalidate it. Google may nevertheless recompute actual signals.
6. A new 404 excludes the URL from the local processed corpus only after a subsequent fetch.
7. Transient 503 causes toy backoff and preserves earlier processed content, with no prediction of real-world Google timeouts.
8. Permanent redirects discover destination URLs; synthetic canonical aliasing becomes possible after the destination has been processed.
9. A local generation marker discards a pending old render when a newer successful fetch already exists. This is a defensive engineering choice, not a disclosed Google rule.
10. Host capacity and global budget limit requests independently; a synthetic demand number orders due candidates.

The processed document corpus is rebuilt through Research 007, using existing code for primary-content fingerprinting, duplicate clustering, canonical aliasing and closed-graph PageRank.

## Verification

78/78 local Python unittest tests pass, including 17 new tests from Research 008. This validates the prototype's internal consistency, NOT accuracy of prediction of actual Google indexing.

## Known unknowns

- Real Googlebot scheduling and demand scores.
- Robots.txt parsing, rule caching, user-agent handling and robots fetch failure policy.
- Actual Chromium/WRS, JavaScript errors, resource loading and cache behavior.
- Conditional HTTP request negotiation; 304 may trigger real signal recalculations.
- Mobile-first rendering and device-specific content variations.
- Behavior of URL-only indexing, inclusion probability and SERP-serving latency.
- External validation against verified Googlebot logs and GSC data.

## Proposed next work

Research 009: robots, conditional HTTP requests, caching, verified Googlebot logs and mobile-first rendering. Keep model behavior separate from observational evidence.

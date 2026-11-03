# Research 009 — Googlebot Protocol, Robots, Conditional Fetch & Mobile Rendering Contract

**Date:** 2026-11-03  
**Status:** implemented and locally tested (107/107 total unit tests).  
**Scope:** deterministic offline contract backed by published behavior, **not a live Googlebot clone, an actual Chromium renderer, or Google's proprietary crawler internals**.

## Executive findings

Research 008 reduced robots access to a boolean and provided complete fetched/rendered documents as fixtures. Research 009 adds independently testable boundaries to those inputs:

1. **Robots policy:** per-origin grouping, Googlebot user-agent precedence, merged repeated groups, path matching, wildcard `*`, end anchor `$`, longest-rule preference and Allow on ties, with UTF-8 path normalization and a 500 KiB processing limit.
2. **Robots time/failure policy:** cache lifetime, status 4xx (except 429) treated as absent, transient 429/5xx, an initial 12-hour pause, and an explicit cached-or-open recovery hypothesis for the next 30 days.
3. **Conditional HTTP fetch:** ETag and Last-Modified validator bookkeeping; 304 reuses last fetched bytes while marking possible *signal refresh* separately from content refresh.
4. **Fetch size:** configured defaults representing Googlebot's 2 MB document limit and 64 MB PDF limit; byte truncation counts a caller-supplied HTTP-header size. **The interpretation as decimal MB and header accounting are implementation choices; not exact internal Google logic.** The source documents differ in whether they discuss headers versus uncompressed body bytes; preserve that ambiguity.
5. **Rendering contract:** choose the mobile versus desktop representation and accept external rendered HTML; explicitly flag blocked resource dependencies and interaction-dependent content. **No JS execution, Chromium, resource fetching or browser session emulation.**
6. **Bot identity:** a no-network helper can validate *supplied* reverse-DNS and forward-DNS results for Googlebot hostnames. This does not itself verify real traffic.
7. **Research 008 adapter:** transforms an explicit fetch record, robots decision and supplied mobile/desktop rendering into an R008 `ResponseFixture`, without altering the older scheduler or test baseline. A truncated fetch never injects an unverified full rendered HTML fixture.

## Primary sources (accessed 2026-11-03)

| Evidence ID | Primary source | Confirmed external behavior | Important boundary |
|---|---|---|---|
| R009-01 | [Google robots.txt specification](https://developers.google.com/crawling/docs/robots-txt/robots-txt-spec) | Parsing/scope/group precedence/rules/500 KiB | Our parser is a constrained subset, not full REP interoperability |
| R009-02 | [Google robots.txt specification](https://developers.google.com/crawling/docs/robots-txt/robots-txt-spec) | 4xx absent except 429; 5xx initial 12-hour stop; next 30 days last good version; usually 24-hour cache | Reattempt frequencies and full 30-day fallbacks not reconstructed |
| R009-03 | [Inside Googlebot, March 2026](https://developers.google.com/search/blog/2026/03/crawler-blog-post) | Googlebot 2 MB normal fetches, 64 MB PDFs; other crawler defaults differ | Numeric MB unit / wire-vs-entity byte accounting require additional tests |
| R009-04 | [Googlebot documentation](https://developers.google.com/search/docs/crawling-indexing/googlebot) | Per-resource size limits, uncompressed data cap, crawler variants | No actual HTTP library or asset fetches included |
| R009-05 | [HTTP response codes](https://developers.google.com/crawling/docs/troubleshooting/http-status-codes) | 304 not modified may still recalculate search signals | We only retain a boolean, not true Google signal refresh |
| R009-06 | [Crawling errors](https://developers.google.com/search/docs/crawling-indexing/troubleshoot-crawling-errors) | Conditional If-None-Match/If-Modified-Since not necessarily sent on every request | Request conditions are explicit fixture controls |
| R009-07 | [JavaScript SEO basics](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics) | WRS queues 200 documents for rendering, Chromium, raw and rendered links; some aggressive caching | No Chromium execution, caching of JS/CSS or concrete WRS latency |
| R009-08 | [JavaScript troubleshooting](https://developers.google.com/search/docs/crawling-indexing/javascript/fix-search-javascript) | Interaction-independent content and stateless rendering considerations | Represented only as observed fixture warnings |
| R009-09 | [Mobile-first indexing](https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing) | Mobile content primary for indexing/ranking | Mobile selected by model default; cannot generalize to every Google product |
| R009-10 | [Crawler verification](https://developers.google.com/crawling/docs/crawlers-fetchers/verify-google-requests) | Verify Googlebot IP via official IP ranges or reverse-forward DNS | Helper takes supplied DNS records; no live DNS or official IP lists |

## Implemented interfaces

`implementations/googlebot_contract_009.py`:

- `RobotPolicy.parse(content)` → typed groups/rules, 500 KiB cap and `RobotsDecision`.
- `RobotsPolicyStore.observe(url, RobotsFetch, at)` → time-indexed per-origin policy state.
- `RobotsPolicyStore.decision(url, at, agent, site_available)` → allow/block plus reason.
- `ConditionalFetchCache.request_headers(url, conditional)` → optional validator headers.
- `ConditionalFetchCache.receive(url, HTTPResponse, header_bytes)` → `FetchRecord` with content bytes, truncation and 304 reuse.
- `choose_rendered_document(DeviceVariant, device)` → provided rendered or raw HTML with explicit provenance and warnings.
- `verify_bot_fixture` → no-network reverse-forward DNS check.
- `feed_experiment_008` → opt-in translation to R008 fixture; does not alter the R008 scheduling model.

## Verification and known limitations

Test command from repo root:

```bash
python -m unittest discover -s tests -v
```

**107 tests pass:** 78 retained from R003–R008 and 29 new R009 tests. These verify code consistency, not parity with Google Search. They cover origin isolation, matching precedence, wildcard rules, UTF-8, robots size, 4xx/429/5xx policies, ETag/Last-Modified/304, bytes truncation, device selection, resource warnings, simulated bot identity, and adapter behavior.

Known unimplemented or approximate behavior:

- No full RFC 9309 parser. Not all percent-encoding edge cases, valid escape sequences or user-agent token forms are represented.
- The parser does not automatically fetch or follow robots.txt redirect chains, perform DNS, apply all variable Cache-Control semantics, or model retry schedules. We intentionally **fail closed** on unknown/expired robots policies; this is a local safety choice, *not* Google's promise.
- The Googlebot fetch limit is specified as `2_000_000` bytes, with a caller-supplied header byte budget; exact counting in Google's real transport is not verified by this implementation.
- `ConditionalFetchCache` stores only byte buffers and validators, not content negotiation, server timestamps, varying compression, range requests or actual caches of CSS/JS.
- WRS rendering does not happen: external rendered DOMs must be supplied. Blocked resources invalidate supplied rendering to avoid a misleading success claim, but this does not predict actual Google WRS failure behavior.
- A user-agent string is not proof of a Googlebot request. IP/DNS inputs are illustrative until checked against real, authorized logs.
- Real Googlebot's crawl rate, indexing delays, canonical selection and ranking are completely unknown to the R009 module.

## Recommended Research 010

Shift to **Query Understanding + Candidate Retrieval** using the canonical document snapshots from Research 007/008, establishing baseline lexical search and optionally semantic candidate generation. Keep indexing and retrieval separate and label BM25/ANN as research baselines, not Google's undisclosed production architecture.

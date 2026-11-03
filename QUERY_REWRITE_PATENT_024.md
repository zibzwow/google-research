# Research 024 — Authentic Google query rewriting patent and scope

## Provenance

[US7840547B1: Methods and systems for efficient query rewriting](https://patents.google.com/patent/US7840547B1/en)

- Inventors: Paul Tucker, Amit Singhal and Eric Jackson.
- Original and current assignee: **Google LLC**.
- Priority: **2004-03-31**; grant/publication of B1: **2010-11-23**.
- Status in patent catalog as checked 2026-11-03: **expired (lifetime)**, with expiry displayed in 2025.
- Product design: search engine backend query processing and latency, **not confirmation of today's consumer Google Web Search operation**.

## What exactly the historical proposal says

1. Analyze prior frequent queries and subqueries offline, rewrite them as candidate queries that can retrieve more useful results.
2. Cache original-to-rewritten-query mappings.
3. When a new user query arrives, check exact phrase, then shorter fragments in lookup tables.
4. Substitute rewritten query/subquery mapping if available; otherwise search original query.
5. The target improvement is reduced backend work versus on-the-fly double search.
6. Experimental options compare user response to original versus modified query results. This is a proposal, not modern click-based quality signal implementation.

The illustrative example rewrites fragments of `football coach training` to include `coaches`, `coaching`, `trained`. It does **not** imply all modern Google Search queries are rewritten this way.

## Connections to court evidence — careful

The [2024 opinion fact 30](https://caselaw.findlaw.com/court/us-dis-crt-dis-col/116454429.html) independently documents that Google Search query understanding includes spelling, synonyms, word-pair concepts, query clustering/segmentation and QBST, while fact 93 uses logs for reformulation. This corroborates the **class of query interpretation/reformulation**, NOT the patent's exact cache deployment, lookup threshold, or current code.

QBST fact 95 describes expected terms on relevant documents. **This is distinct** from expanding user text to search-backend text, and no evidence pins QBST to one candidate selection stage.

## Incorrect inferences explicitly rejected

- Query rewrite cache always active in November 2026.
- Every question gets two backend searches or exactly one.
- All Google query transformations come from a 2004 patent.
- QBST is a documented first-stage candidate filter.
- Phrase expansion is proof of an exact-match anchor or keyword density ranking bonus.
- A page absent from top10 has definitively low T* or Q*.

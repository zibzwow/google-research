# Google Search Reconstruction — Research Roadmap v2

Date: 2026-11-03
State: R001–R008 completed as research/prototypes; R009 scoping complete, NOT implemented. GitHub is the durable source of truth.

## Why change direction after R009?

The existing prototypes can simulate part of the URL → document representation → canonical identity → synthetic PageRank path. They cannot process a query, find matching candidates, or rank from the corpus with the actual systems Google describes. Further crawl refinements alone will not close that gap. Google divides Search into crawling, indexing and serving; we need to begin serving-side research after hardening the crawler boundary.

| Research | Priority | Output | Success test | Evidence boundary |
|---|---|---|---|---|
| 009 Googlebot, robots and WRS | P0 / next | rules parser, HTTP cache, fetch limits, mobile/WRS contract, verified log fixture | parity with documented Google examples and fixture suite; all previous 78 tests green | public behavior documented; live internals unknown |
| 010 Index representation + candidate retrieval | P0 / following | tokenize selected canonical content, query-to-document retrieval baseline (lexical + optional semantic candidates) | reproducible retrieval for 10–100 synthetic/consented documents, explicit recall@k; no claim of Google index structure | index and retrieval are acknowledged; concrete architecture largely hypothetical |
| 011 Query understanding | P0 | language, spelling, intent, entity/concept and context features; BERT/RankBrain/neural matching survey | explicit query benchmark for multilingual queries and ambiguity; ablation of features | Google acknowledges named AI systems, but not private implementations |
| 012 Relevance and ranking integration | P0 | combine R003 signal-trace with R004 link model and R010 retrieval; isolate T*/Q*/Navboost hypotheses | deterministic ranking and trace, sensitivity checks; no "exact Google" claim | known historical/top-level names do not imply 2026 weights |
| 013 Reranking, diversity, quality/spam | P1 | distinguish core ranking, demotions and SERP composition | isolated tests for site diversity and duplicate removal | active weights and thresholds not public |
| 014 Observational validation | Cross-cutting | time-stamped verified crawler logs + GSC + SERP comparisons with provenance | repeated controlled tests, explicit uncertainty & negative cases | correlation not causation; private datasets stay private |

## R009 target architecture

URL Discovery → RobotsPolicyEngine → HTTPFetchCache (byte limits) → WRSInputContract (mobile, resource graph, stateless) → RenderedDocument → Research 007 Indexing Lifecycle.

The old R008 sim remains as a reproducible baseline. New components must be narrowly testable and not silently mutate R004–R008 assumptions.

## R010 target architecture

CanonicalDocumentStore (from R007) → DocumentFeatureStore → QueryAnalyzer → CandidateRetriever → CandidateSet → R003 synthetic ranking stage → reranking. A lexical inverted-index baseline (e.g. BM25) is an engineering proxy, **not evidence Google uses BM25 with the same coefficients**. Semantic retrieval is a separate hypothesis layer.

## Next acceptance criteria

- Record original URLs and the last-verified date for every nontrivial assertion.
- Maintain evidence grades separately from whether a system is currently active.
- Keep zero unexpected changes to prior unit-test fixtures.
- Mark every constant as documented / experimentally estimated / arbitrary.
- Validate against exact documented examples before attempting Google SERP comparison.
- Don't publish raw private GSC, logs, server IPs, tracking IDs or proprietary business data.

## Key public sources

- https://developers.google.com/search/docs/fundamentals/how-search-works
- https://developers.google.com/search/docs/appearance/ranking-systems-guide
- https://developers.google.com/crawling/docs/robots-txt/robots-txt-spec
- https://developers.google.com/search/docs/crawling-indexing/googlebot
- https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics
- https://developers.google.com/search/blog/2026/03/crawler-blog-post

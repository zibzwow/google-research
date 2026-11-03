# Google Search pipeline: eligibility, retrieval, ranking and presentation

**Short answer:** the visible SERP is the result of multiple operations, not a published single additive score.

```text
crawl/render/index/identity -> query understanding -> candidate retrieval
          -> cheaper narrowing -> costly evaluation / reranking
          -> deduplication / diversity / alternate-URL presentation -> SERP
```

This is a **logical abstraction**, not the known current internal execution call graph.

## Strongest available evidence

- A court record and May 2024 DOJ exhibit describe a historical multi-stage Search funnel (see [R025](../RESEARCH_NOTE_025_CANDIDATE_FILTERING_SEMANTIC_RETRIEVAL.md)).
- Jeff Dean's Feb 2026 public interview describes starting with inexpensive screening to **illustratively** 30k documents before deeper ranking, not an official current size: https://www.latent.space/p/jeffdean
- Google Research's *Stochastic Retrieval-Conditioned Reranking* explores how final quality depends on early retrieval: https://research.google/pubs/stochastic-retrieval-conditioned-reranking/
- CMA 2025 describes user/query data being used for crawl and index management as well as query interpretation: https://assets.publishing.service.gov.uk/media/68e8b643cf65bd04bad76724/Final_decision_-_strategic_market_status_investigation_into_Google_s_general_search_services.pdf

## What the model does not say

- No formula for Google's 2026 IR, Q*, T*, PageRank or Navboost.
- No universal threshold of candidate count, retrieval score or domain authority.
- The same result URL can reflect both its underlying canonical document and a presentation-time alternate URL.

## SEO diagnosis

An absent URL can be (a) unprocessed/unindexed, (b) a duplicate/alternate, (c) missed by candidate retrieval, (d) cut by earlier ranking, (e) ranked poorly late, or (f) omitted in SERP composition. A live SERP snapshot does **not** identify the internal cause. Start with comparability, GSC and HTTP evidence, then intent/source mix, and only afterwards evaluate interventions.

Full analysis: [R026](../RESEARCH_NOTE_026_STAGE_ECONOMICS_USER_DATA.md).

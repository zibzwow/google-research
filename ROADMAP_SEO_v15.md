# Google Search Reverse Engineering — Research Roadmap v15 (after R021)

Updated: 2026-11-03.

## Program objective

Reverse-engineer **documented constraints and potentially testable mechanisms** of Google Web Search ranking for practical SEO; never claim recovery of the full confidential scoring equation or current feature weights from leaked names.

| Phase | Status | What is proven/produced |
|---|---|---|
| R001–R011 | Archived synthetic models | 187 historical local tests, not Google rank validation |
| R012–R015 | Complete | T*/Q*, link/PageRank, 2024 Content Warehouse, NSR/demotions |
| R016–R020 | Complete | published update studies + actual supplied SERP observations, not factor weights |
| **R021** | **Complete evidence audit** | 44 mathematical/architecture claims; log-linear **top-level** aggregation, Final IR debugging, dual-encoder RankEmbed, signal position bias, strict formula myth corrections |
| R022-A | Next public-source deep dive | Public engineering patents and US court exhibit appendices for transformations, signal curve fitting and ranking-score interpretability |
| R022-B | Next public-source deep dive | Model refresh windows, position bias and query-doc lookups, version distinctions |
| R023 | Later | Causal constraints for SEO actions and independent SERP cohorts if sound public data |

## Non-negotiable evidence barriers

1. `TopLevel = sum_i a_i log(raw_i)` is a **reported general property** of 2025 high-level signal aggregations, not live universal 2026 Google's whole formula.
2. Final IR numerical values, exact combiner and specific original coefficients are **redacted**.
3. Dot product RankEmbed is semantic modeling, not the total score.
4. Navboost interaction data are not equal to GSC CTR; position/exposure bias requires a separate discussion.
5. Site and page signals, canonicalization, twiddlers and SERP feature mix are distinct processes, not an algebraic single addition.
6. 2024 third-party `Full formula` article and toy `pencil` stage numbers were **not authenticated**.
7. Google Cloud custom rank expressions belong to Cloud Agent Search, not Web Search.
8. R021 does not involve private customer data, link manipulation, artificial clicks or code deployments.

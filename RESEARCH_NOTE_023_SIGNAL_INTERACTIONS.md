# Research 023 — Interaction of T*, Q*, Navboost, QBST, ML generalization and SERP selection

Date: **2026-11-03**. Research objective: reconstruct **structural constraints and signal relationships**, not invent precise Google Web Search 2026 coefficients.

**Primary evidence reviewed**: DOJ PXR0356, engineer H.J. Kim, Feb 18 2025 (PDF pages 1, 3, 4 visually checked); DOJ PXR0357, engineer P. Nayak, Jan 31 2025 (PDF pages 1–4 visually checked); United States v. Google August 5 2024 memorandum opinion findings 90–103 in a publicly reproduced court decision (original long 2024 PDF was accessible as text but a page-image screenshot of that copy failed, so factual claims below from the court are grounded in the matching HTML court reproduction); Google's public ranking systems guide last updated Dec 10 2025 and official How Search Works ranking explanation.

## Executive conclusions — what's substantively new

1. **Q* has a partly query-conditioned online aspect.** Kim says page/site quality is largely stable over many queries but can use query information when the search requests highly specialized technical material and a general high-quality site is not enough. Query-dependent Q* may need computation at query time, while some other signals are looked up in tables or conveniently kept in the index. It is inaccurate to model Q* as one static domain number.
2. **Historic behavioral signals and learned generalization coexist.** The 2024 court finds QBST memorizes important query words/word pairs and Navboost memorizes query-document interactions, while newer learned models generalize to cases with little click history. Critically, they **did not replace Navboost and QBST**; the court says they are balanced against existing signals. This is evidence of historically coexisting signal families, **not a disclosed fallback rule**.
3. **Inputs may have multiple conceptual routes.** Anchors point from source to target within T*; PageRank is explicitly an input to quality Q*. Both concern the link graph at different conceptual levels. Historical clicks C in T* and Navboost as its own memorized lookup may also involve overlapping behavioral information. **Do not assign these supposedly independent coefficients or assert the inputs are identical.** Their exact internal feature ancestry is unproven.
4. **Rank can change across queries even with unchanged numeric weights.** Google separately says factor importance depends on query nature and Kim says Q* sometimes changes at query time; yet the basic mathematics shows that changing just query-document relevance can invert two document ranks with fixed weights. Therefore actual SERP inversions do not identify whether feature values, weights, candidate eligibility, or rerank conditions changed.
5. **Visible SERP is not raw Final IR alone.** Nayak describes Twiddlers reranking selected results; Kim describes Tangram ranking different SERP features; Google documents page/site signals, deduplication and site diversity (generally two, exceptions possible). Different candidate sets, canonical identity and feature composition can produce the same visible rank.
6. **2024 lists are not automatically deployed 2026 features.** The court names MUM among language-capable generalization technologies, but Google's official systems guide explicitly says MUM **is not used for general ranking in Search**. We must distinguish product scope, dated testimony, proposed model capability and current public statements.

## 1. T* topicality, not a bag of independently additive SEO proxies

In PXR0356 p1, Kim identifies three core components:
- A: source-page to target-page links (Anchors)
- B: document body terms
- C: historical user behavior of click and returning to SERP
- T*: combined topicality/relevance relative to query

These are not definitions of Ahrefs referring domains, keyword density or GSC CTR. The same PDF (p3) explicitly says PageRank feeds page quality. This establishes more than generic 'links and content matter': it indicates **different possible paths from link information to a topical relevance representation versus a quality representation**.

A consultant formula `FinalIR = 0.3*Ahrefs_DR + 0.2*AnchorCount + 0.2*NavboostCTR` would be unsupported twice: the inputs aren't Google's latent features, and the same underlying information may influence more than one family.

## 2. Quality is both stable and conditional

PXR0356 p3–4 explicitly distinguishes broadly query-stable quality from quality that depends on a specific query and may be computed online. Example: general informational quality versus narrow/technical authority. This is a substantive interaction not reducible to a static domain-wide 'trust score'.

Research abstraction, NOT a documented formula:

```text
Q_effective(q,d) = F_quality(Q_baseline(d), Q_specialization(q,d), possibly other data)
```

We do **not** know whether an additive, multiplicative, selector, threshold or ranker model implements this. Google ranks predominantly at page level while using site-level signals/classifiers; neither the original paper nor public docs proves a single per-registered-domain quality scalar.

## 3. How data reach the search score

Kim p3 says some query-based signals are **computed when the query arrives**, with p4 clarifying separate side tables for others and convenient index storage for some. These statements are not contradictory: **online computation, lookup of precomputed query-document data and static indexed values can coexist**.

- Static-ish: precomputed content/page/site/graph measurements (conceptually; exact storage for each unknown).
- Lookup: historical query→document click tables (Navboost) with device/geo slices.
- Online: query-specific topicality and a conditional quality component.
- Learned: semantic query/document matching and predictions built by ML.

This is an analytical family classification. It is NOT a statement that every live Google 2026 feature has a single assigned mode.

## 4. Court 2024: interaction of memorization and generalization

The 2024 court opinion distinguishes:
- **QBST (fact 95)**: memorization of query-relevant terms and word pairs (not a simple keyword stuffing booster).
- **Navboost (fact 96)**: memorization of query-document clicked-result history.
- **Generalization (fact 97)**: newer learned language/meaning signals to improve coverage when click history is sparse.
- **Coexistence (fact 102)**: later ML signals **did not replace** QBST/Navboost, but were balanced against those and other signals.
- **Task-specific differences (fact 103)**: memorization approaches may outperform learned systems in some freshness aspects.
- **Upstream data impacts (facts 90–94)**: query/click data also influence crawl priorities, indexing, and query interpretation, so observed search outcomes may be affected before the ranking calculation.

One tempting guess is `if Navboost_clicks < 100 then RankEmbed else Navboost`. There is **no documentary evidence** of such a fixed switch or threshold. Generalization can be combined softly with memorized signals, and quality or relevancy may change without either missing or overriding the other.

Also, the court's 2024 reference to MUM as a language model cannot override current official Google Search Central statement that MUM is NOT used for general ranking.

## 5. Google 2025: learned and traditional signals combined

PXR0357 p2 says Google's BERT-based DeepRank-derived signals could be decomposed into traditional-looking components and that combining original/traditional and learned predictions improved performance. The same note describes RankEmbed as a dual encoder whose query and document embeddings can be compared using dot products. These are **historically documented model pathways**, not a known current Final IR combination.

Nayak p1–2 shows internal per-high-level score display and Final IR and describes log-linear high-level signal aggregation; this is compatible with many submodels and score transformations. He also says simplistic click prediction is both manipulable and a poor user-experience proxy and describes a position-bias correction problem whose solution details are redacted.

## 6. Different context means different kinds of change

Under the same query with different countries, devices, or user contexts, observed SERP differences could reflect:
- different candidate eligibility, canonical or result feature routing;
- query-dependent raw feature values, including user location/device historical lookups;
- different learned predictions;
- different feature emphasis or quality contextualization;
- post-ranking site diversity, dedup or vertical feature allocation.

**One movement cannot identify a particular internal path.** We model these as competing possible explanations rather than calling them hidden 'Google weights'.

## 7. Mathematical constraint: rank inversion does not identify dynamic weights

See `INTERACTION_IDENTIFIABILITY_023.md`: two documents A/B, constant quality values, and unchanged additive coefficients invert ranking between broad and technical queries solely because their query relevance values differ. This counterexample means query-specific rank reversals are **consistent with fixed weights**. Google also says relative factor emphasis *can* vary with query nature; that is a separate, independently supported claim.

If PageRank feeds Q*, estimating a generic 'PageRank bonus' plus a DR-based Q* coefficient risks double counting. This is an analytical warning, NOT proof Google never has separate PageRank-related terms. If historical clicks C and Navboost share data provenance, they may similarly be statistically dependent, but exact feature equality is unproven.

For a smooth conceptual F over two intermediary signals H1,H2, the chain rule has two influence paths for a common input. Its existence doesn't identify the paths' actual sizes from ranks. Current proprietary expressions remain unknown.

## 8. Search result ranking as a constrained presentation

The official guide (last updated Dec 10 2025) says:
- site-wide signals participate alongside primarily page-level ranking;
- deduplication can remove redundant displayed pages;
- site diversity generally caps a site's results around two but explicitly permits exceptions;
- MUM is not a general ranking system;
- spam detection and removal-driven demotions separately affect displayed results.

PXR0357 mentions Twiddlers on an already selected set and PXR0356 describes Tangram and separate ranking for Search features. Thus the organic top10 is not necessarily the simple top10 of an unconstrained static score over the entire Google index.

## 9. Evidence matrix and limits

- `INTERACTION_EVIDENCE_REGISTER_023.csv`: **50** grounded assertions with individual URLs, historical dates/locators, grade and explicit uncertainty.
- `SIGNAL_DEPENDENCY_EDGES_023.csv`: **24** direct, official and hypothesized edges; provenance and scope per edge.
- `SIGNAL_DEPENDENCY_MODEL_023.md`: diagram, explicit unknowns and caveats.
- `INTERACTION_IDENTIFIABILITY_023.md`: formal simple counterexample, double-counting risk and candidate gating.
- `FALSIFICATION_CHECKLIST_023.md`: what data can/cannot resolve mechanisms.
- `ROADMAP_SEO_v17.md`, `RESEARCH_ATLAS_v3.1.md`.

**No personal site metrics or uploaded user research data used in this study.** No executable reconstruction model, code changes, manufactured engagement or link activities. The previously reported 187 synthetic unit checks were not rerun.

Primary source links:
- https://www.justice.gov/atr/media/1398871/dl
- https://www.justice.gov/atr/media/1398866/dl
- https://caselaw.findlaw.com/court/us-dis-crt-dis-col/116454429.html
- https://law.justia.com/cases/federal/district-courts/district-of-columbia/dcdce/1:2020cv03010/223205/1436/
- https://developers.google.com/search/docs/appearance/ranking-systems-guide
- https://www.google.com/search/howsearchworks/how-search-works/ranking-results/

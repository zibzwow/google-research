# Research 021 — Google Search ranking formula: log-signal aggregation, RankEmbed, Final IR and identifiability

Date: **2026-11-03**.  
Goal: resume *independent forensic reconstruction of Google's ranking mechanism*, with NO user-specific SERP datasets, Ahrefs or GSC required. Desk research using original US DOJ engineering interview exhibits and the Sept 2 2025 court opinion, checked visually as PDFs, plus Google Search Central and a critical audit of misleading public "full Google formula" narratives.

## Summary: what we can and cannot reconstruct

**NEW strongest mathematical evidence:** Jan 31, 2025 Nayak call notes, PXR0357 **p.2**: the debugger's high-level signals are described as **linear combinations of logarithms of individual raw signals**, with signal effects designed to be monotonic. On **p.1–2** an internal debugger displays individual high-level values and a combined `Final IR` score for the 10 blue links. The actual numerical scoring vectors, feature identities and final combiner are **redacted or omitted**.

**NEW semantic signal:** PXR0357 **p.2** describes RankEmbed as **dual encoder** with query and document embeddings, compared using a **dot product** for semantic retrieval/ranking. Its resulting similarity signal is not the complete rank.

**NEW identifiability insight:** even a thousand exact SERP rank lists don't reveal the numerical Google score or weights uniquely: any strictly increasing transformation of one scoring function preserves all rank orders. Hidden candidate selection/re-ranking and unobserved raw signal values create additional non-identifiability. Ergo focusing on recovering a precise Google `w_links=0.37` or universal `DR` threshold is mathematically unjustified.

### Evidence-grounded components

| Component | Direct support | Boundary |
|---|---|---|
| Raw signals | **>100** and hierarchically aggregated, PXR0357 p.1 | No public complete list/weights |
| Top-level aggregation | **linear combination of log(raw signal)**, PXR0357 p.2 | Exact signs/normalization/thresholds hidden; notes historical |
| Final IR score | Internal debugging score for results, PXR0357 pp.1–2 | Exact final algebra and relation to every later stage hidden |
| T* | ABC Anchors/Body/Clicks, PXR0356 p.1 | T* weights and exact anchor text behavior hidden |
| Q* | Largely query-stable quality, sometimes query-conditioned, PXR0356 pp.3–4 | Not identical to siteAuthority/DR |
| Navboost | Query-document memorization by GEO/device using 13 prior months as of Jan 2025, PXR0357 pp.1,3 | CTR not direct signal proxy, 2026 window not known |
| RankEmbed | Dual-encoder query/doc dot product, PXR0357 p.2 | Current representation/model training unknown |
| PageRank | Historical input to page quality, PXR0356 p.3, supported official guide | No published modern formula |
| P* | Popularity signal with Chrome data, PXR0356 p.3; corroborated court 2025 pp.143–144 | Court specifically warns construction/importance not established |
| Twiddlers | Rerank already selected results, PXR0357 p.1 | Unknown order and exact adjustment |
| Tangram/Tetris | Search-feature composition with independent ranking, PXR0356 p.4 | Not interchangeable with blue-link Final IR |
| Spam/dedup/site diversity | Google first-party ranking systems guide | Eligibility/reordering not fully exposed |

## 1. Structural score model with explicit unknowns

A **minimal, defensible conceptual model** is:

```text
Candidates C(q) = Retrieve(Index, Rewrites(q), SemanticCandidates(q), ...)
TopLevel_j(q,d) ≈ Σ_i a_ji × log[ positive transformed raw_signal_ji(q,d) ]
BaseIR(q,d) = F(TopLevel_1(q,d), ... TopLevel_k(q,d))   [F unknown]
VisibleSERP(q,context) = Compose( ReRank(C(q), BaseIR, constraints, features),
                                 specialized verticals, context )
```

The **top-level log aggregation class** is based directly on PXR0357. `Retrieve`, `F`, `Compose` and `positive transformed` are *analytical placeholders*; no invented functional form for the proprietary combiner is implied. The live architecture may have other parallel stages and no evidence establishes this exact call order.

### Why `log` does not mean a specific SEO coefficient

A simplified `H=a ln(x)` has marginal derivative `dH/dx=a/x` for positive `x`. If a particular raw signal were such an `x`, doubling it from 100→200 and from 1000→2000 yields the same change `a ln(2)`. However, **nobody published** that x represents number of backlinks, Ahrefs DR, keyword repetition, words or Chrome sessions. Signals can be transformed, clipped or partitioned. Monotonicity at the feature aggregation level is not a proof that each observed SEO proxy improves the final rank.

### One more unknown: Final IR's precise location

Nayak shows a `Final IR` table for 10 blue links and mentions Twiddlers re-ranking selected docs; this does **not** reveal if the debugger's displayed `Final IR` is computed before all later business rules, or which Twiddlers can change it. The pipeline chart in a separate file is **a research map, not verified code**.

## 2. T* and Q* as different types of features

Kim PXR0356 (Feb 18 2025) says ABC topicality includes:
- **A (Anchors):** the existence of an originating page linking to a target, not proof of exact-match string ratio;
- **B (Body):** terms/content of document;
- **C (Clicks):** historic engagement, including return to SERP examples; not proven GSC CTR.
T* is query-dependent and hand-calibrated. `Q*` denotes page/document quality/trust, largely stable across queries but sometimes **query-conditioned**, and PageRank contributes. Therefore a two-variable site-level `Score = T* + Q*` is not an authenticated Google formula.

Kim says engineers use sigmoids, thresholds, regressions and curve-fitting; Nayak provides log aggregation description. They can describe **different layers** and are not mutually exclusive. Their exact domains/calibration are redacted.

## 3. Behavioral signals: click bias and correction vs manipulation

PXR0357 p.3–4 explicitly discusses a historic problem: clicks per impression are biased by ranking position (a result shown first receives extra opportunities). A Google engineer developed a modification considering position biases, but specifics are redacted. This is important because a raw high CTR can be an *effect of already ranking well* rather than proof of quality.

Nayak also says Google avoids simply predicting clicks because they can be manipulated and are poor direct proxies for good user experience. Yet Navboost exists as historical interaction counts. Thus these statements are compatible if Google uses debiased/aggregated interaction systems rather than optimizing naive CTR. Exactly *how* it does so remains hidden.

**SEO consequence:** don't treat bot click campaigns, artificial Chrome visits or increase in GSC CTR as a causal route to a secret quality score.

## 4. ML features and a subtle RankEmbed/RankEmbedBERT tension

The reported RankEmbed model: query and document vector encoders, dot product, trained on a sample of **one month** of search data; fast and capable on common queries but weaker on some rare queries according to the 2025 notes.

Meanwhile the September 2025 court opinion, **PDF page 162**, cites older liability-phase testimony: **RankEmbedBERT** particularly helped Google's rare *long-tail* queries, where language understanding matters most. It also states training combined click/query data and human judgments, and explains that models are periodically refreshed.

These observations are **not necessarily contradictory**: different versions, RankEmbed vs RankEmbedBERT, different evaluation tasks, time windows and absolute vs comparative baselines could explain them. The specific reconciliation is unknown. Most importantly, `query_vector · doc_vector` tells us one learned semantic mechanism, not the web-wide ranking score.

## 5. Popularity, link quality and page quality

The September 2025 court opinion p.147–148 says a key quality input is PageRank, and notes two public exhibits suggesting a popularity signal from Chrome visit data and link/anchor counts. However, the court **explicitly ruled that the record does not show how much P* depends on user data**, and declined to mandate release of those high-level scores.

Kim 2025 also describes Q* as important and largely static. The existence of a P* indicator with Chrome input **does not** prove extra browser visits improve individual URL ranks. Likewise DR/DA from third parties are not PageRank/Q*. All weights and transformations unknown.

## 6. Document retrieval, reranking, and feature selection

The 2025 PXR0357 internal debugger exposes query decomposition, signal aggregates, 10 blue links and Final IR; Twiddlers change selected rankings. The 2025 PXR0356 describes Tangram/Tetris as controlling Search features beyond the standard 10 results. Google Search Central separately documents deduplication and site diversity with explicit exceptions. These layers illustrate that **the top10 is not simply the top10 of one universal static score over every indexed page**.

A 2024 practitioner article describes a toy 'pencil' scenario: QBST→Ascorer/Mustang→Superroot with 1000 candidates, hypothetical re-ranking multipliers and content-version counts. Those exact numeric values and ordering were **not corroborated as general production constants** by the reviewed primary sources. See `FORMULA_MYTH_AUDIT_021.md`.

## 7. Strongest practical consequence: we can learn *constraints* before weights

Mathematically, rank order offers inequalities, not a calibrated score; any increasing transformation of a ranking score produces the same order. Even under a hypothetical additive linear equation, unobserved feature differences leave infinitely many plausible weight combinations. Controlled public SEO outcomes can identify local treatment effects, but not necessarily Google's hidden internal coefficient.

This shifts the research from asking "what is PageRank's exact 2026 weight?" to:
- Which mechanisms are **known to exist**?
- Which data classes are query-dependent vs broadly site/page stable?
- Which signal transforms, lookup horizons, and post-scoring re-ranking are documented?
- Which causal hypotheses about real SEO actions can be separated using controls?
- Which popular formulas and magic thresholds can we **falsify**?

See `SCORING_IDENTIFIABILITY_021.md` for precise proofs and cases.

## 8. Source register and confidence hierarchy

- PXR0357 Jan 31 2025 Nayak **PDF pp.1–4**, visually reviewed: https://www.justice.gov/atr/media/1398866/dl
- PXR0356 Feb 18 2025 Kim **PDF pp.1–5**, visually reviewed: https://www.justice.gov/atr/media/1398871/dl
- Federal Sept 2 2025 court opinion **PDF pp.147–148, 160–162**, visually reviewed: https://www.govinfo.gov/content/pkg/USCOURTS-dcd-1_20-cv-03010/pdf/USCOURTS-dcd-1_20-cv-03010-3.pdf
- Google Search ranking systems guide: https://developers.google.com/search/docs/appearance/ranking-systems-guide
- Google 2024 response to API leak: https://searchengineland.com/google-responds-to-leak-documentation-lacks-context-442705
- Search Engine Land contributor's 'Full formula' and its illustrative coefficients: https://searchengineland.com/unpacking-googles-massive-search-documentation-leak-442716
- Separate 'pencil' architecture illustration: https://searchengineland.com/how-google-search-ranking-works-445141
- Google Cloud Agent Search **other product** custom formula docs: https://docs.cloud.google.com/generative-ai-app-builder/docs/custom-ranking
- Google canonicalization: https://developers.google.com/search/docs/crawling-indexing/canonicalization

The archive is public and self-contained. Earlier private uploaded user screenshots and metrics were **not read, analyzed or reproduced for this R021**.

## 9. Recommendations for future independent research

**R022 primary priority:** audit additional court exhibits and public patent/academic technical documents for precisely named stages, monotonicity/curve properties, signal-group interactions, position-bias normalization, model retraining/versioning — while maintaining a strict table distinguishing *implemented in 2025*, *documented by schema in 2024*, *academic hypothesis*, and *unsupported inference*. Don't build a new toy rank model until public evidence suggests a falsifiable question it can answer.

This research is not a claim that Google's live November 2026 formula is public. No program changes or new unit tests were made; prior **187 local tests remain historical synthetic checks** only.

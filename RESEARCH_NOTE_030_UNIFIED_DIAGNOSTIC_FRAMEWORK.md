# Research 030 — Unified evidence-weighted SERP diagnostics

**Date:** 2026-11-03. **Status:** synthesis of R001–R029 and source verification; no new production Google code, hidden ranking weights, live-site experiments or private SEO exports.

## Mission

Convert cumulative Google Search reconstruction into an actionable, *non-fictional* answer to: **"Why is this exact URL not ranking for this specific query in this specific SERP?"** The system must offer competing explanations and stop false certainty.

## Five-layer diagnostic model (not Google's verified deployment graph)

1. **Discovery/crawl/index eligibility.** Googlebot must access content; index inclusion isn't guaranteed even when technical rules pass. Research R006–R010 and R025.
2. **Document identity and time.** Canonical clustering, redirects, alternate names, same-body duplicates, reprocessing delay, topical-history. R005–R008, R024, R027–R028.
3. **Query intent and candidate retrieval.** Country/language/device relevance, candidate funnel, semantic/lexical coverage; candidates invisible to ordinary SEO tools. R010–R011, R017–R020, R024–R026.
4. **Relative ranking.** Historic ABC/T*, Q*, PageRank, user-history Navboost, learned features, site-group quality, calibrated transforms and spam/policy. R002–R004, R012–R016, R021–R023, R029. **No live values or weights.**
5. **Serving and measurement.** Deduplication, site diversity, alternate URL presentation, SERP modules; Google Search Console aggregation and click exposure. R017–R020, R027, R029.

Observed missing rank cannot determine whether stages 3, 4 or 5 caused omission. Observed GSC CTR cannot identify Navboost.

## Evidence synthesis — 25 mechanism families

[Mechanism Registry](MECHANISM_REGISTRY_030.csv) records each family, source grade, research lineage, an observable proxy and an unsupported inference. Separate: actual product behavior (A), historic court engineering descriptions (B), leaked schema (C), patents (P), research papers (R), controlled local or vendor experiments (D), mathematics (M), unverified hypotheses (E).

**Orthogonal axes** for every future wiki claim: provenance; time and Google product/modality; claim type (existence/proposed/deployed/causal); observability; unresolved assumptions. Grade B from a 2025 court exhibit is not evidence that exact 2026 weights are deployed.

## Contradiction audit and important corrections

[Contradiction Audit (28 entries)](CONTRADICTION_AUDIT_030.csv) formalizes:

- Index eligibility ≠ inclusion ≠ ranking, and no top10 hit does not prove any particular hidden stage.
- Shown old URL ≠ independently scored old document; Google documents redirect alternate names.
- Translated main bodies may be separate *index* documents while leaked schema mentions *serving* clusters; different stages and uncertain deployment.
- Normal two-result Site Diversity has exceptions.
- A relevant one-to-one 301 migration ≠ arbitrary credit from repurposed off-topic expired links; old patent and leaked fields do not prove a universal algorithm.
- Anchors in T* and PageRank in Q* share graph ancestry; no publicly proven mathematical double count.
- Static baseline quality with query-conditioned values can reverse rankings even with fixed weights.
- Historical click systems ≠ measurable GSC CTR; position/exposure bias confounds claims.
- Sigmoid curves within engineered inputs and log combinations at high level can both exist.
- Google Voice S2R deployment ≠ typed Web retrieval architecture.
- GSC anonymous query rows, query mix and grouping can change summed metrics; vendor export date ≠ actual rank measurement timestamp.
- GSC avg rank and clicks are different from a fixed-query sampled SERP position.
- A patent formula or Content Warehouse field is not proof of a current deployed factor, and passing synthetic unit tests is not Google fidelity.
- Vendor SEO A/B experiments demonstrate local measured outcomes, not Google latent-score weights.
- Core update timing overlap does not establish causation.

**R030 editorial correction:** older wiki home referenced Atlas v3.4 and Roadmap v20 after R029 had released Atlas v3.6 and Roadmap v22. Updated links now point to v3.7/v23 while historical versions remain intact. Current Atlas v3.7 corrects inherited title/status text of older cumulative copies.

## Diagnostic rules (16)

[Decision Tree](DIAGNOSTIC_DECISION_TREE_030.md) and [CSV Rules](DECISION_RULES_030.csv) enforce measurement → indexing → URL identity → intent → ranking → experiment.

A few critical **stop rules**:
- Different country/device/date/search mode or unresolved ranking URL: stop causal attribution.
- GSC selected canonical unavailable for competitor: unknown, not guessed from HTML.
- URL indexed but not present at provider's topN: mark candidate/score/serving **unknown**.
- Query row missing in GSC: may be anonymized/limited, not necessarily zero.
- Vendor rank not found at depth 100: censored, not numerical 101.
- Concurrent URL migration and content/link changes: no clean single-factor causal estimate.

The system does **not** claim a specific Q* or PageRank cause on rank alone.

## Standard observational dataset

[Observation Dictionary (30 fields)](OBSERVATION_DICTIONARY_030.csv) and [blank template](OBSERVATION_TEMPLATE_030.csv) specify exact query, GEO, device, language, mode, timestamps, rank depth, URL, index/canonical status (owner only), GSC metrics by grouping, and historical change events. This intentionally prevents accidental conflation of GSC query rows, rank vendor samples, and live page content.

A derived average across query panels must state its denominator. A Google-selected canonical from today's inspection must not be backdated to an earlier SERP observation.

## Worked thought experiments (no real site or user data)

1. A displayed redirect-source URL may be an alternate name after new canonical indexed. Check old/new HTTP, dated GSC, ranking URL before claiming "old domain outranks new".
2. Stable query-specific positions plus falling clicks suggests exposure/CTR/SERP appearance alternatives; not proven score deterioration.
3. Indexed and not found in top100 cannot distinguish missing retrieval candidate from weak late scoring or serving suppression.

## Source links reviewed for integration

- [Google indexing minimums](https://developers.google.com/search/docs/essentials/technical), [crawl/index/serve](https://developers.google.com/search/docs/fundamentals/how-search-works), [canonicalization](https://developers.google.com/search/docs/crawling-indexing/canonicalization), [canonical troubleshooting](https://developers.google.com/search/docs/crawling-indexing/canonicalization-troubleshooting), [redirect alternate names](https://developers.google.com/search/docs/crawling-indexing/301-redirects), [site migrations](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes), [ranking systems](https://developers.google.com/search/docs/appearance/ranking-systems-guide), [spam policies](https://developers.google.com/search/docs/essentials/spam-policies).
- [Diagnose search drops](https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops), [GSC anonymized query and row limits](https://developers.google.com/search/blog/2022/10/performance-data-deep-dive), [GSC grouping](https://developers.google.com/webmaster-tools/v1/how-tos/all-your-data), [GSC position semantics](https://support.google.com/webmasters/answer/7042828).
- Previously audited court PXR0356/0357, leaked Content Warehouse, patents, academic IR and independent SEO studies are documented in R002–R029. Their *current production scope remains bounded*.

## Deliverables and next investigation

[Wiki home](wiki/README.md), [Mechanism Registry](MECHANISM_REGISTRY_030.csv), [Contradiction Audit](CONTRADICTION_AUDIT_030.csv), [Decision Tree](DIAGNOSTIC_DECISION_TREE_030.md), [30-field dictionary](OBSERVATION_DICTIONARY_030.csv), [Atlas v3.7](RESEARCH_ATLAS_v3.7.md) and [Roadmap v23](ROADMAP_SEO_v23.md).

**Next R031:** test these diagnostic rules on fictional and controlled observations, including adversarial ambiguity, before applying to privately held real-world properties. No guarantee of top rankings follows from this work.

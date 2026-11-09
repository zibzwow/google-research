# Google Search Reconstruction

> **HISTORICAL / AS OF 2026-11-04.** Это сохранённый прежний README и хронология исследования, а не современная стартовая страница. [Откройте START_HERE](docs/START_HERE.md), [поддерживаемую карту знаний](docs/KNOWLEDGE_MAP.md) и [статусы архивных документов](docs/DOCUMENT_STATUS.md). Фраза «Current entrypoints» ниже является **исторической цитатой состояния от 4 ноября 2026**.

A source-grounded research archive for reconstructing publicly described and observable Google Search mechanisms. **Not Google's proprietary source code or an exact reconstruction of active 2026 ranking weights.**

**Current entrypoints (2026-11-04):** [R048 SEO Direction / Mechanism Map](wiki/DIRECTION_SIGNAL_MAP_048.md) · [Senior SEO Playbook R046](wiki/SENIOR_SEO_PLAYBOOK_046.md) · [Junior/Middle Handbook R045](HANDBOOK_045_GOOGLE_SEARCH_SEO_RU.md) · [Wiki](wiki/README.md) · [Atlas v5.3](RESEARCH_ATLAS_v5.3.md) · [Roadmap v40](ROADMAP_SEO_v40.md) · [R044 evidence audit](RESEARCH_NOTE_044_GLOBAL_EVIDENCE_AUDIT.md). **R042 AI Search explicitly deferred** by user; not complete and not part of current research plan. Older sections referring to a current Atlas are retained as historical release notes.

## Documentation

- `RESEARCH_ATLAS_v1.md` — initial atlas, preserved.
- `RESEARCH_ATLAS_v1.1.md` — expanded systems map with primary 2025 court exhibits.
- `RESEARCH_ATLAS_v1.2.md` — mathematical signal-pipeline registry and open questions.
- `RESEARCH_ATLAS_v1.3.md` — archived atlas; PageRank/link graph extension.
- `RESEARCH_ATLAS_v1.4.md` — archived atlas; canonical/redirect/link identity extension.
- `RESEARCH_ATLAS_v1.5.md` — archived atlas; indexing/fingerprinting extension.
- `RESEARCH_NOTE_002_CONTENT_WAREHOUSE_NAVBOOST_GLUE.md` — internal-systems dossier.
- `RESEARCH_NOTE_003_RANKING_SIGNAL_PIPELINE.md` — mathematical claims, limitations and detailed source citations.
- `RESEARCH_NOTE_004_PAGERANK_LINK_GRAPH.md` — historical and 2025 PageRank, links, weighted/seeded hypothesis and model boundaries.
- `RESEARCH_NOTE_005_CANONICAL_REDIRECT_LINK_IDENTITY.md` — canonical clusters, redirect semantics, link signal consolidation and synthetic identity transformations.
- `RESEARCH_NOTE_006_INDEXING_DOCUMENT_FINGERPRINTING.md` — rendering inputs, 2007 SimHash publication, exact and near duplicates, clustering, version history.
- `EVIDENCE_REGISTER_002.csv`, `EVIDENCE_REGISTER_003.csv`, `EVIDENCE_REGISTER_004.csv`, `EVIDENCE_REGISTER_005.csv` and `EVIDENCE_REGISTER_006.csv` — machine-readable claim/source crosswalks.
- `EXPERIMENT_TEMPLATE_005.csv`, `EXPERIMENT_TEMPLATE_006.csv` — blank controlled-observation templates (contain no real GSC data).

## Demonstration only (not Google formula)

- `implementations/trace_003.py` — transparent signal transformations, synthetic T*/Q*/Navboost, Final IR and independent reranking.
- `tests/test_trace_003.py` — five unit tests.
- `implementations/link_graph_004.py` — runnable Classic PageRank, Weighted Surfer, Seeded PageRank (hypothesis).
- `tests/test_link_graph_004.py` — eight numerical and validation unit tests.
- `implementations/canonical_graph_005.py` — duplicate grouping, redirect identity, two competing graph projections and PageRank adapter.
- `tests/test_canonical_graph_005.py` — 13 tests.
- `implementations/fingerprinting_006.py` — primary text extraction, exact SHA-256 digest, near-duplicate SimHash, versioning and local complete-link clusters.
- `tests/test_fingerprinting_006.py` — 21 tests. **Total: 47.**

Run:

```bash
python3 -m unittest discover -s tests -v
python3 implementations/trace_003.py
python3 implementations/link_graph_004.py
python3 -m implementations.canonical_graph_005
python3 -m implementations.fingerprinting_006
```

**Rules:** source date is not current deployment; API attributes are not confirmed ranking signals; numerical toy models are never presented as Google calculations; redactions remain unknown. Keep observations, assertions and hypotheses separately versioned.

## GitHub migration

Keep exact filenames, history, evidence grades and primary-source URLs. Do not publish private search interaction data or proprietary company data.


## Research 006 — Content fingerprints (2026-11-03)

The 2007 Google-associated paper demonstrates SimHash for near-duplicate **crawling**, not Google's known 2026 indexing configuration. The local model uses an independent token feature set, heuristic text extraction, SHA-256 and 64-bit SimHash with experimental Hamming/Jaccard thresholds. It does not execute JavaScript and is **not integrated** with the canonical selection code from Research 005. See the research note for sources, test details and limitations.

## Research 007 — Temporal integration

- `RESEARCH_ATLAS_v1.6.md` — archived system atlas.
- `RESEARCH_NOTE_007_INDEXING_PIPELINE_LIFECYCLE.md` — temporal document lifecycle, integration, evidence and limitations.
- `EVIDENCE_REGISTER_007.csv` — source register.
- `implementations/indexing_pipeline_007.py` — synthetic stateful indexing/link-graph pipeline.
- `tests/test_indexing_pipeline_007.py` — 14 integration tests.
- Run all 61 tests: `python -m unittest discover -s tests -v`

The code never calls Google, crawls URLs or renders JavaScript; external observations must be supplied explicitly.

## Research 008 — Crawling, Rendering & Index Freshness

- RESEARCH_ATLAS_v1.7.md — CURRENT atlas.
- RESEARCH_NOTE_008_CRAWLING_RENDERING_FRESHNESS.md — primary sources, architecture and limitations.
- EVIDENCE_REGISTER_008.csv — 14 evidence/hypothesis records.
- implementations/crawl_render_008.py — deterministic offline crawl + render queue feeding R007.
- tests/test_crawl_render_008.py — 17 new tests; 78 across the project.
- TEST_RESULTS_008.txt — local test summary.

Run from repository root: python -m unittest discover -s tests -v
Run example: python -m implementations.crawl_render_008

IMPORTANT: fixtures only; no actual HTTP or JavaScript, no claim to reproduce Google's unpublished scheduling formula.

## Research 009 scoping — no implementation yet (2026-11-03)

- `RESEARCH_SCOPING_009_GOOGLEBOT_WRS.md`: documented Googlebot/robots/cache/rendering behavior, current R008 gaps and acceptance test matrix.
- `EVIDENCE_REGISTER_009.csv`: source-level claims and limitations.
- `ROADMAP_v2.md`: R009 then serving-side R010–R014 priorities.

Research 008 remains the latest implemented/tested module (78 unit tests). No R009 tests or code are claimed complete.

## Research 009 — Googlebot protocol contract (2026-11-03)

- `RESEARCH_ATLAS_v1.8.md` — **current** atlas; v1.7 preserved.
- `RESEARCH_NOTE_009_GOOGLEBOT_PROTOCOL.md` — verified public behavior, code boundaries and limitations.
- `EVIDENCE_REGISTER_009_IMPLEMENTATION.csv` — implementation-to-evidence crosswalk, alongside the earlier scoping register.
- `implementations/googlebot_contract_009.py` — robots policy/cache, HTTP validator cache, fetch limits, mobile/WRS fixture contract, DNS evidence helper and R008 adapter.
- `tests/test_googlebot_contract_009.py` — 29 additional deterministic unit tests.
- `TEST_RESULTS_009.md` — concise test verification record.

The code does **not** perform HTTP, JavaScript/Chromium execution, live DNS, or reconstruct Google's undisclosed crawl scheduling. 107 local tests passed (78 previous + 29 new). Run `python -m unittest discover -s tests -v`.
Next: Research 010, query-time retrieval.


## Research 010 — Canonical Document Retrieval (2026-11-03)

- `RESEARCH_ATLAS_v1.9.md` — **current** Research Atlas; earlier versions retained as historical.
- `RESEARCH_NOTE_010_INDEX_RETRIEVAL.md` — source-graded document indexing and retrieval analysis.
- `EVIDENCE_REGISTER_010.csv` — claim/source/limits crosswalk.
- `implementations/candidate_retrieval_010.py` — canonical-only positional inverted index, OR/AND/phrase and BM25-like lexical candidates.
- `tests/test_candidate_retrieval_010.py` — 31 new unit/integration tests (138 total).
- `EXPERIMENT_TEMPLATE_010.csv` — blank relevance-judgment template.
- `TEST_RESULTS_010.txt` — local 138-test run.

Run from root: `python -m unittest discover -s tests -v` or demo `python -m implementations.candidate_retrieval_010`.

**Integrity:** retrieval scores use arbitrary documented engineering parameters, not recovered Google ranking weights. PageRank is separate diagnostic metadata, not added to retrieval scoring. No semantic search, BERT, RankBrain, or real Google SERP results. Next: Research 011 (query understanding and semantic expansion).


## Research 011 — Query understanding analysis (2026-11-03)

- RESEARCH_SCOPING_011_QUERY_UNDERSTANDING.md — sourced distinctions between RankBrain, Neural Matching, BERT, MUM and passage-ranking; staged retrieval, boundaries and next interfaces.
- EVIDENCE_REGISTER_011.csv — claims, provenance dates, evidence grades and limitations.
- BENCHMARK_DESIGN_011.md — multilingual/semantic candidate recall and hard-negative evaluation protocol.
- ROADMAP_v3.md — Research 011 implementation gate and Research 012–014 work.

**Status:** R011 analysis and proposed tests only; R011-B implemented as a local interface (187 passing tests). No Google proprietary weights or embedding models recovered.


## Research 011-B — Hybrid Candidate Retrieval (2026-11-03)

- `RESEARCH_ATLAS_v2.0.md` — **CURRENT** source-grounded systems atlas.
- `RESEARCH_NOTE_011_HYBRID_CANDIDATES_IMPLEMENTATION.md` — technical implementation, source evidence, benchmark caveats and results.
- `EVIDENCE_REGISTER_011_IMPLEMENTATION.csv` — claims, provenance and limitations.
- `implementations/semantic_retrieval_011.py` — explicit QueryPlan; one-hop, provenance-labeled rewrites; injected vector source; exact brand-ID matching; candidate source traces and optional filters.
- `tests/test_semantic_retrieval_011.py` — 45 new unit tests.
- `benchmarks/semantic_011_fixture.json`, `benchmarks/run_semantic_011.py`, `tests/test_semantic_benchmark_011.py`, `BENCHMARK_RESULTS_011.json` — synthetic 15-case benchmark and 4 integrity tests.
- `ROADMAP_v4.md` — updated priorities, including independent human annotation and actual public embedding baseline.
- `TEST_RESULTS_011.txt` — 187 passing local unit tests, 49 new in R011.

Run:

```bash
python -m unittest discover -s tests -v
python -m benchmarks.run_semantic_011
python -m implementations.semantic_retrieval_011
```

**Important:** This is an auditable experimental candidate-source framework, NOT Google's BERT, RankBrain or Neural Matching. No pretrained embedding model is bundled. Synthetic rules, labels and metadata derive from one fixture, making its numerical results unsuitable as real-world or Google accuracy estimates.


## Research 012 — Ranking Factors Reverse Engineering (2026-11-03)

**Project focus revised:** forensic analysis of publicly evidenced ranking factors and SEO experiments, NOT implementing a clone of Google Search.

- `RESEARCH_NOTE_012_RANKING_FACTOR_ATLAS.md`: primary-source synthesis of T*, Q*, ABC, Navboost, PageRank, semantics, spam/demotion, site-wide vs page-level and observed confounders.
- `RANKING_FACTOR_REGISTER_012.csv`: **37** factor/system/unsupported-proxy entries with grades, roles, source URLs, testability, SEO priorities and limitations.
- `EXPERIMENT_PROTOCOL_012_SEO.md`: pre-registered controlled SEO experiment designs, metrics and safeguards against causal overclaiming.
- `ROADMAP_SEO_v5.md`: revised evidence-first SEO research program.

R012 introduces no new code. The earlier R011 baseline remains **187 previously reported local tests**, not measurements of real Google factors. Research priority P0/P1/P2 is NOT a Google ranking weight.


## Research 013A — T* vs Q*: primary-source decomposition (2026-11-03)

- `RESEARCH_NOTE_013_TOPICALITY_QUALITY.md`: подробный разбор Anchors/Body/Clicks, динамического vs статического качества, PageRank и различий с Navboost, скрытых переменных и SEO-гипотез.
- `TQ_EVIDENCE_REGISTER_013.csv`: **30** утверждений, с источником, страницей, уровнем доказательности и ограничениями.
- `EXPERIMENT_BLUEPRINT_013_TQ.md`: предрегистрация T* и Q*-ориентированных полевых наблюдений; контролируемые изменения и тесты опровержения.
- `TQ_DIAGNOSTIC_MATRIX_013.csv`: **16** сценариев SEO-диагностики с альтернативными объяснениями.
- `ROADMAP_SEO_v6.md`: дальнейшая программа углублённого анализа ссылок и экспериментальной проверки.

Research 013A — исследовательский, а не программный этап. Веса T*, Q*, Navboost и PageRank не восстановлены. Предыдущие 187 локальных unit tests относятся к завершённой программной части и не повторялись в этом обновлении.


## Research 013B — Links, Anchors, PageRank & Neutralization (2026-11-03)

Evidence-first SEO research, not a new Google ranking implementation:
- `RESEARCH_NOTE_013B_LINK_SIGNALS_NEUTRALIZATION.md` — detailed forensic study with direct 2025 court notes, Search Central behavior, policy risks and falsifiable SEO hypotheses.
- `LINK_EVIDENCE_REGISTER_013B.csv` — **40 claims** with original sources, dates/pages, confidence, constraints and observable proxies.
- `EXPERIMENT_BLUEPRINT_013B_LINKS.md` — authorized, low-risk internal-link controls, natural inbound citation observation and legitimate canonical/migration audits.
- `LINK_OBSERVATION_TEMPLATE_013B.csv` — blank schema, no user/customer/site-specific data.
- `ROADMAP_SEO_v7.md` — pivot from toy simulations to causal field validation.
- `RESEARCH_ATLAS_v2.2.md` — current high-level atlas with 013B correction appendix.

Research 013B performed **no Google ranking-weight estimation, no field experiment, no link purchase and no changes to legacy Python code**. The previous count of **187 passing tests** is historical; tests were not rerun for this documentation-only update.


## Research 014 — Content Warehouse & Hidden Ranking Signals (2026-11-03)

- `RESEARCH_NOTE_014_CONTENT_WAREHOUSE_AUDIT.md`: **65-entry source audit** of archived 2024 API modules, 2025 court P* evidence, disputed inferences and SEO implications.
- `CONTENT_WAREHOUSE_FIELD_REGISTER_014.csv`: per-field original direct source URL, grade, description, evidence limit and research priority.
- `EVIDENCE_CROSSWALK_014.md`: API/court/Google statement triangulation and an explicit negative-evidence log.
- `PUBLIC_SEO_TESTS_014.md`: falsifiable public-data hypotheses with alternatives and safety boundaries.
- `ROADMAP_SEO_v8.md`: updated evidence-first research plan.
- `RESEARCH_ATLAS_v2.3.md`: current systems atlas with R014 appendix.

This is a document-only audit. No private Google scoring weights, any client's data or site changes were obtained; earlier 187 unit tests were not rerun.


## Research 015 — Site Quality, NSR, Q* & Demotions (2026-11-03)

- `RESEARCH_NOTE_015_SITE_QUALITY_NSR_DEMOTIONS.md` — primary-source decomposition of siteChunk, secondarySiteChunk, NSR uncertainty, subchunk adjustments, quality and demotion fields.
- `QUALITY_EVIDENCE_REGISTER_015.csv` — **48** source-graded claims with exact source links, limits and SEO research priorities.
- `QUALITY_DIAGNOSTIC_MATRIX_015.md` — diagnostic hypotheses to separate site, URL, index, policy and SERP confounders.
- `ROADMAP_SEO_v9.md` — next focus on 2025–2026 public update natural experiments.
- `RESEARCH_ATLAS_v2.4.md` — updated atlas with R015 evidence boundaries.

This update is analytical only. No current live Google scoring coefficients or NSR values recovered; no code changed or tests rerun. Previous 187-test figure is historical.


## Research 016 — Public 2025–2026 Core/Spam Update Evidence (2026-11-03)

- `RESEARCH_NOTE_016_PUBLIC_UPDATE_NATURAL_EXPERIMENTS.md` — verified public dataset comparison, selection bias, measurement reliability and SEO factor hypotheses.
- `OFFICIAL_UPDATE_WINDOWS_016.csv` — ten exact Google incident-date ranges and proposed non-rollout evaluation weeks.
- `PUBLIC_STUDY_EVIDENCE_016.csv` — six original datasets/provider disclosures including sample and method constraints.
- `PUBLIC_OBSERVATIONS_016.csv` — **16** numeric published observations; unit, time window, sample and source preserved.
- `SOURCE_QUALITY_GATES_016.md` — quality/causality checks before accepting update effects.
- `ROADMAP_SEO_v10.md` — next public-evidence hypothesis replication.
- `RESEARCH_ATLAS_v2.5.md` — current atlas with Research 016 addendum.

**Research 016 is an analytical public-source synthesis.** It adds no simulated Google ranking code, no scraped independent SERP panel or SEO interventions. The historic 187-unit-test baseline was not rerun. Exact Google signal contributions remain undisclosed.


## Research 017 — Brand Authority vs Search Intent & Source Type (2026-11-03)

- `RESEARCH_NOTE_017_BRAND_INTENT_SOURCE_TYPE.md` — primary and original public-vendor evidence on branded-vs-Website intent, independent source types and SERP surfaces.
- `SOURCE_TYPE_BY_NICHE_017.csv` — full 20-niche Reddit top3 organic share panel from SE Ranking May 2026 public report, March→May.
- `BRAND_INTENT_EVIDENCE_REGISTER_017.csv` — **26** source-graded primary/vendor/analytical statements.
- `ILLUSTRATIVE_ASIA_INTENT_QUERIES_017.csv` — **24** hypothesis-only illustrative brand query types KR/ID/PH/VN, **NOT measured Google SERPs**.
- `SERP_SOURCE_TYPE_STUDY_PROTOCOL_017.md` — independent ownership, editorial-type, intent and SERP-feature coding standards.
- `ROADMAP_SEO_v11.md` — next step contingent on verifiable independent SERP data.
- `RESEARCH_ATLAS_v2.6.md` — updated evidence atlas.

R017 added no executable ranking code, did not access private site/search data, and did not collect first-hand Google-localized top10 for branded queries. Previous 187-test figure is historical and was not rerun.

## Research 018 — First real cross-GEO Ahrefs Desktop SERP baseline (2026-11-03)

Four user-supplied October 2026 Ahrefs desktop SERP Overview exports of the head query 1win in KR, ID, PH and BD. Ten organic URL results per GEO; four PH People Also Ask question records are NOT organic ranks. This is not a live or mobile Google SERP fetch.

- RESEARCH_NOTE_018_DESKTOP_BRAND_SERP.md — analytical findings and limitations.
- SERP_RESULTS_018.csv — forty URL observations with original Ahrefs SERP rank, ordinal organic slot, page metrics and tentative source type.
- SERP_GEO_SUMMARY_018.csv — cross-country keyword metrics and group counts.
- SERP_HOST_OVERLAP_018.csv; SERP_URL_OVERLAP_018.csv — source repeats.
- ROADMAP_SEO_v12.md — controlled follow-up study.

Original licensed raw Ahrefs exports are not committed. Search-device ratios in exported metadata represent keyword search shares, **not device rank**. Owner and source authenticity remain unverified. No current Google ranking factor weights or code changes are claimed; legacy 187 test count historical.


## Research 019 — KR/ID competitor site and multilingual SERP deep dive (2026-11-03)

- `RESEARCH_NOTE_019_KR_ID_COMPETITORS.md`: 20 actual Ahrefs desktop organic rank observations, public page audit (later date), multilingual templates, cross-region ccTLD pages, site diversity, and honest canonical/HTTP limits.
- `KR_ID_RANKING_COMPARISON_019.csv`: rank, Ahrefs DR/UR/URL RD/Backlinks/Words and live readability/locale metadata, derived **only** from R018 source rows.
- `KR_ID_PUBLIC_SITE_AUDIT_019.csv`: 16 external/public page checks including redirects but **not invented status codes or Google-selected canonicals**.
- `RANKING_HYPOTHESES_019.csv`: 9 falsifiable hypotheses and needed evidence.
- `ROADMAP_SEO_v13.md`: focus on coherent same-query/geo/device snapshots and real canonical metadata.
- `RESEARCH_ATLAS_v2.7.md`: current source-evidence atlas.

No production site changes, Google coefficients or new proprietary data; previous 187 local tests were not rerun.


## Research 020 — Korea Screenshot, Intent and Ahrefs Exact URL Audit (2026-11-03)

- RESEARCH_NOTE_020_KR_SCREENSHOT_AHREFS.md — full scope/mode/intent comparison, private-data boundaries and falsifiable conclusions.
- KR_SCREENSHOT_SERP_020.csv — **29** visible organic result slots from four user screenshots (private original images not published).
- EXACT_ROOT_KR_KEYWORDS_020.csv — **3** exact-root KR keyword positions with real last-observed row dates (Aug/Oct).
- EXACT_ROOT_HISTORY_MONTHLY_020.csv — **11** monthly summaries derived from **1,827** exact-root daily counts (no country field in original history).
- SERP_CONTEXT_PROTOCOL_020.md — controlled same-mode RU/KO comparison and safety/privacy protocol.
- ROADMAP_SEO_v14.md and RESEARCH_ATLAS_v2.8.md — evidence-first continuation.

Private GSC owner-only performance metrics and raw licensed Ahrefs CSVs were NOT published to GitHub. No new tests of original code or SEO site interventions.


## Research 021 — Google Mathematical Ranking Architecture (2026-11-03)

**Independent primary-source research; no user SEO files/metrics analyzed.**

- `RESEARCH_NOTE_021_GOOGLE_SCORING_ARCHITECTURE.md`: PXR0357 first-hand 2025 debugger details, `Final IR`, top-level log-linear aggregation, monotonic feature influences, RankEmbed dual-encoder dot product, T*/Q*/Navboost/Chrome and SERP composition limits.
- `SCORING_EVIDENCE_REGISTER_021.csv`: **44** individually sourced architectural/identifiability assertions with evidence class, primary exhibit locator and caveats.
- `SCORING_PIPELINE_MODEL_021.md`: visually readable, evidence-graded conceptual pipeline, **not** a verified production call graph.
- `SCORING_IDENTIFIABILITY_021.md`: proof that rank-only SERPs cannot identify original score scale or exact hidden factor weights.
- `FORMULA_MYTH_AUDIT_021.md`: falsifies unsupported claims around a published 'full Google ranking formula', toy pipeline multipliers and Google Cloud formulas from another product.
- `ROADMAP_SEO_v15.md`, `RESEARCH_ATLAS_v2.9.md`: updated source-first research atlas.

No actual 2026 score coefficients recovered, no user private Search Console screenshots/publication, no code modifications and no rerunning of the earlier synthetic 187 tests.


## Research 022 — Calibrated Signal Curves, Thresholds & Actual Google Patent Equations (2026-11-03)

- `RESEARCH_NOTE_022_SIGNAL_TRANSFORMS_THRESHOLDS.md` — firsthand 2025 DOJ sigmoid/threshold/regression notes plus Google-owned historical score formulas; strict deployment boundaries.
- `TRANSFORM_EVIDENCE_REGISTER_022.csv` — **46** source-graded engineering/patent/research/mathematical/negative claims.
- `PATENT_PROVENANCE_022.csv` — **9** patent ownership and product-scope records, including three explicit non-Google false positives.
- `TRANSFORM_MATHEMATICS_022.md` — verified example formulas for site-seeking ratio, freshness multiplier, local sigmoid demotion, robust engagement and sensitivity.
- `PATENT_SCOPE_EXCLUSIONS_022.md` — catalog-hostname vs ownership, patent vs deployment, web vs video/YouTube/personal/ads.
- `ROADMAP_SEO_v16.md`, `RESEARCH_ATLAS_v3.0.md` — next structural source research.

This is documentation-only and public-source-only research. No live 2026 Google weights recovered, no user metrics published, no old code changed, and historical synthetic 187 tests were not rerun.


## Research 023 — Signal Interactions & Query-Conditioned Quality (2026-11-03)

- `RESEARCH_NOTE_023_SIGNAL_INTERACTIONS.md`: independent public-source forensic analysis of ABC T*, partially online Q*, click-history/ML generalization, Final IR and post-score reordering.
- `INTERACTION_EVIDENCE_REGISTER_023.csv`: **50** evidence-graded statements with exact public source URLs and unresolved assumptions.
- `SIGNAL_DEPENDENCY_EDGES_023.csv`: **24** direct and proposed dependencies with source provenance.
- `SIGNAL_DEPENDENCY_MODEL_023.md`: readable mechanism dependency diagram, not a verified Google execution DAG.
- `INTERACTION_IDENTIFIABILITY_023.md`: why query-based ranking inversions and apparently independent SEO signals do not identify the private math.
- `FALSIFICATION_CHECKLIST_023.md`: follow-up evaluation criteria.
- `ROADMAP_SEO_v17.md`, `RESEARCH_ATLAS_v3.1.md`: continuation and current cumulative atlas.

This project update uses only public primary documents, no user-specific SEO data, no private Search Console or Ahrefs exports, no changes to working websites or simulated-engine code. Previously reported 187 unit tests not rerun.


## Research 024 — Query Understanding, QBST, Candidate Retrieval and Canonical Identity (2026-11-03)

- `RESEARCH_NOTE_024_QUERY_CANDIDATE_RETRIEVAL.md` — detailed 2024 antitrust court fact 30–31 candidate-funnel source audit and official current crawl/index/serve canonical behavior.
- `RETRIEVAL_EVIDENCE_REGISTER_024.csv` — **47** individually graded evidence items with exact public URL and limits.
- `RETRIEVAL_STAGE_MAP_024.csv` — **12** source-grounded process stages and unknowns.
- `CANDIDATE_IDENTIFIABILITY_024.md` — mathematical proof by counterexample: absence from top10 is not proof of weak detailed score.
- `QUERY_REWRITE_PATENT_024.md` — Google-owned US7840547B1 cached query rewrite concept and strict historical deployment caveat.
- `ROADMAP_SEO_v18.md`, `RESEARCH_ATLAS_v3.2.md` — next research roadmap and updated atlas.

No user-connected files/SEO data read, no real-time Google rank proxy measured, and no simulated search-engine code changed. Previously reported 187 synthetic checks not rerun.


## Research 025 — Candidate Filtering, Semantic Retrieval and RankBrain Stage Cost (2026-11-03)

- `RESEARCH_NOTE_025_CANDIDATE_FILTERING_SEMANTIC_RETRIEVAL.md` — DOJ 2024 RankBrain late 20–30 candidates, Google Voice S2R 2025 deployed embedding retrieval, TREC lexical+semantic and MUVERA scope audit.
- `CANDIDATE_EVIDENCE_REGISTER_025.csv` — **59** individually graded claims with source URL, product/mode scope, uncertainty.
- `CANDIDATE_SOURCE_PROVENANCE_025.csv` — **12** authoritative source descriptor records.
- `RETRIEVAL_STAGE_MODEL_025.csv` — **11** evidence-graded stages and unknown placements.
- `CANDIDATE_RECALL_MATH_025.md` — union recall proof, fixed-k fusion counterexample and latency rationale.
- `INDEX_ELIGIBILITY_DIAGNOSTIC_025.md` — index vs query-candidate vs ranking differences, robots/noindex diagnostic.
- `ROADMAP_SEO_v19.md`, `RESEARCH_ATLAS_v3.3.md` — updated program.

This phase is documentary Google Web/Voice/Search research only. It did not consume user private metrics, deploy code or rerun historical 187 synthetic tests.


## Ranking Research 2.0 pilot PH-001 — 1win-bet.ph (2026-11-03)

A **blank-template and protocol-only** case study. Data collection and retrospective diagnosis are scoped to PH Google Web Search for 2026-04-01–2026-10-31, with historical rank device and URL stratification. The plan explicitly disambiguates a historical 2026-10-29 Ahrefs desktop #1 row on `/ph/` from any other head-query decline and treats a planned/actual host migration as confounding, not an SEO test. Public site pages identified; declared/selected canonicals unverified.

- `pilots/PH_001/README.md`: complete phased design, GSC/Topvisor export instructions, retrospective and future paired experiments.
- `pilots/PH_001/EXPORT_GUIDE.md`: user-facing exact steps with no API requirement.
- `pilots/PH_001/DATA_REQUEST_CHECKLIST.csv`: minimum P0 and optional next-wave files.
- `pilots/PH_001/QUERY_PANEL.csv`: 14 pre-specified PH keyword variants and intent labels.
- `pilots/PH_001/URL_INVENTORY_PUBLIC.csv`: 10 public/legacy/unknown URL entries and canonical verification needs.
- `pilots/PH_001/CHANGE_LOG_TEMPLATE.csv`: blank event log (remove example row).
- `pilots/PH_001/HYPOTHESES.csv`: 7 falsifiable pilot hypotheses.

**Private company GSC, Topvisor, link, conversion and migration metrics must never be committed here.** No production changes or experiments executed by creating this plan.


## Junior SEO onboarding — Google Search explained (2026-11-03)

A new **team-readable, sourced introductory guide** is available in [`training/`](./training/README.md):
- [Full junior guide](./training/GOOGLE_SEARCH_JUNIOR_GUIDE_v1.md): 20–25 minute primer and practical diagnostic cases.
- [One-page quick reference](./training/GOOGLE_SEARCH_JUNIOR_CHEATSHEET_v1.md): 10-minute review checklist and drop triage.
- [Knowledge check](./training/GOOGLE_SEARCH_JUNIOR_QUIZ_v1.md): 12 theory questions + 2 mentoring cases with key.

Official Google sources are linked inline; internal T*/Q*/Navboost references are explicitly labeled historical and non-measurable. No user proprietary metrics or screenshots are published. This is a training artifact and not a measured ranking experiment.


## Research 026 and 027 — stage economics and serving identity (2026-11-03)

- [R026](RESEARCH_NOTE_026_STAGE_ECONOMICS_USER_DATA.md): source-graded cascade economics, Jeff Dean's February 2026 interview, research on retrieval-conditioned reranking, and CMA 2025 evidence of data use across crawl/index/query processing.
- [R027](RESEARCH_NOTE_027_CANONICAL_SERVING_IDENTITY.md): separate canonical clustering, alternate names, serving-time duplicate clusters and site diversity. Leaked Content Warehouse schema fields are **not** proof of current deployed Google Web usage.
- [Evidence register 026/027](EVIDENCE_REGISTER_026_027.csv): individually scoped claims, source types, dates and explicit limitations.
- [Atlas v3.4](RESEARCH_ATLAS_v3.4.md), [Roadmap v20](ROADMAP_SEO_v20.md): current cumulative references.
- [Knowledge Wiki starter](wiki/README.md): readable conceptual entrypoints, evidence standards and open questions.

No private user-owned Search Console, Ahrefs, Topvisor, conversion data or logs were added; no production sites were changed. These are **documentation and source-forensic updates** (not new measured Google ranking experiments).


## Research 028 — Temporal document identity and historical signals (2026-11-03)

- [R028 temporal-history research](RESEARCH_NOTE_028_TEMPORAL_HISTORY_SIGNALS.md): Google-owned 2003 history patent explicitly addresses changed-topic expired domains and potential discounting of pre-shift links; related freshness patents, directly inspected leaked Content Warehouse chronology attributes, Google migration/expired-domain policies, observational evidence.
- [25 evidence records](EVIDENCE_REGISTER_028.csv), [diagnostic matrix](TEMPORAL_IDENTITY_DIAGNOSTIC_028.csv) and [protocol](EXPERIMENT_PROTOCOL_028_TEMPORAL.md).
- [Atlas v3.5](RESEARCH_ATLAS_v3.5.md), [Roadmap v21](ROADMAP_SEO_v21.md), [Wiki guide (RU)](wiki/TEMPORAL_SIGNAL_LIFECYCLE.md).

**Evidence qualification:** patents are not 2026 running Google code; leaked fields have unknown production usage/weights; third-party vendor authority scores are not Google's PageRank. No SEO experiments, private exports or working-site changes in this phase.


## Research 029 — Query-conditioned signal interactions (2026-11-03)

- [R029 source study](RESEARCH_NOTE_029_QUERY_CONDITIONED_SIGNAL_INTERACTIONS.md): 2025 DOJ T*/Q*/Navboost/RankEmbed testimony, cross-signal dependencies, query-conditioned quality, patent examples, position bias and independent SEO intervention results.
- [Evidence register 029](EVIDENCE_REGISTER_029.csv) (**29** scoped claims), [hypothesis matrix](HYPOTHESIS_MATRIX_029.csv), [model identifiability](MODEL_IDENTIFIABILITY_029.md), [factorial experiment protocol](EXPERIMENT_PROTOCOL_029_FACTORIAL.md).
- [Atlas v3.6](RESEARCH_ATLAS_v3.6.md), [Roadmap v22](ROADMAP_SEO_v22.md), [Wiki: query-dependent signals](wiki/QUERY_DEPENDENT_SIGNALS.md).

**Caution:** engineering notes are dated historical evidence; patents are not deployment; self-published SEO A/B tests measure local outcomes, not hidden Google weights. No real site interventions or private metrics.


## Research 030 — integrated SERP diagnostics and wiki v1 (2026-11-03)

- [R030](RESEARCH_NOTE_030_UNIFIED_DIAGNOSTIC_FRAMEWORK.md) consolidates the R001–R029 archive into a five-layer **diagnostic**, not a secret Google ranking formula.
- [25 mechanisms](MECHANISM_REGISTRY_030.csv), [28 reconciled apparent contradictions](CONTRADICTION_AUDIT_030.csv), [16 diagnostic rules](DECISION_RULES_030.csv), [decision tree](DIAGNOSTIC_DECISION_TREE_030.md).
- [30-field observation dictionary](OBSERVATION_DICTIONARY_030.csv) and [blank template](OBSERVATION_TEMPLATE_030.csv), without user data.
- [Russian Wiki](wiki/README.md) with practical triage, measurement limitations, mechanism index, glossary and private case template.
- [Atlas v3.7](RESEARCH_ATLAS_v3.7.md) · [Roadmap v23](ROADMAP_SEO_v23.md).

**Source and deployment uncertainty preserved; no new SEO website interventions or private files imported.**


## Research 031 — synthetic validation of diagnostic abstention (2026-11-03)

- [R031 report](RESEARCH_NOTE_031_DIAGNOSTIC_VALIDATION.md) · [32 synthetic cases](fixtures/triage_scenarios_031.json).
- [Deterministic JavaScript implementation](implementations/serp_triage_031.mjs) and [Node test suite](tests/test_serp_triage_031.mjs). Run: `node --test tests/test_serp_triage_031.mjs`.
- All 32 cases passed an in-process V8 consistency check; Node test runner includes further safety invariants. No new actual Google rank prediction or hidden scoring recovery.
- [Atlas v3.8](RESEARCH_ATLAS_v3.8.md) · [Roadmap v24](ROADMAP_SEO_v24.md) · [R031 wiki](wiki/DIAGNOSTIC_VALIDATION_031.md).


## R032 Phase A — real historical Ahrefs SERP quality audit (2026-11-03)

- [R032 audit](RESEARCH_NOTE_032_VENDOR_OBSERVATIONAL_AUDIT.md) and [aggregate-only observations](R032_VENDOR_SNAPSHOT_SUMMARY.json) from four **historical** privately provided GEO exports; no raw rows, URLs, keyword volume or business data committed.
- [Parser](implementations/ahrefs_serp_observation_032.py) handles UTF-16 tab-separated snapshots and mixed organic/feature rows, preserves `Last Update` date separate from file export date.
- [10 unit tests](tests/test_ahrefs_serp_observation_032.py) **passed locally**, source and test included in repo.
- [Wiki findings](wiki/REAL_SERP_OBSERVATIONS_032.md) · [Atlas v3.9](RESEARCH_ATLAS_v3.9.md) · [Roadmap v25](ROADMAP_SEO_v25.md).
- Strict phase B remains open: 4/4 snapshots lack controlled device/language/search mode and owned-site GSC ground truth. This phase validates ingestion and abstention only, **not Google ranking causes**.


## R033 — Google theory gaps, no new private data requested (2026-11-03)

- [R033 source-graded theoretical audit](RESEARCH_NOTE_033_THEORY_GAP_AUDIT.md): 10 under-investigated questions, specifically site/section quality inheritance, link neutralization vs penalties, branded entity intent, multilingual markets, originality, review systems and future AI SERP.
- [Gap backlog CSV](THEORY_GAP_REGISTER_033.csv) and [Russian Wiki overview](wiki/THEORY_GAPS_033.md).
- [Atlas v4.0](RESEARCH_ATLAS_v4.0.md) · [Roadmap v26](ROADMAP_SEO_v26.md). Future theory R034 starts with **site identity/quality inheritance**, not additional GSC requests.
- **R032 Phase B and real-world experiments deferred by user preference.** No private data collected or site changes in R033.


## Research R034 — site/section identity, inherited quality and NSR scope (2026-11-03)

- [Full source-forensic R034](RESEARCH_NOTE_034_SITE_SECTION_IDENTITY_INHERITANCE.md): 2026 Google quality presumption for pages, gradual independent section evaluation and differences from manual policy actions, archived NSR sitechunk hierarchy, site name and diversity scope, independent publisher observations.
- [24 evidence records](EVIDENCE_REGISTER_034.csv) and [10 hypothesis/counterexample entries](HYPOTHESIS_MATRIX_034.csv).
- [Wiki](wiki/SITE_SECTION_QUALITY_034.md) · [Atlas v4.1](RESEARCH_ATLAS_v4.1.md) · [Roadmap v27](ROADMAP_SEO_v27.md).
- No new private data, webmaster access, source metrics, production changes or experiments.


## R035 — link credit neutralization vs sanctions and quality loss (2026-11-03)

- [Detailed theory R035](RESEARCH_NOTE_035_LINK_NEUTRALIZATION_ENFORCEMENT.md): distinguishes SpamBrain credit nullification, automatic spam assessment, GSC manual actions, core quality, independent site sections, URL history.
- [32 graded claims](EVIDENCE_REGISTER_035.csv) and [12 hypotheses](HYPOTHESIS_MATRIX_035.csv): historical Google Penguin 2016, 2022 link spam source/target detection, disavow precautions, 2024 API link metadata, independent Ahrefs and SISTRIX limitations.
- [Russian Wiki](wiki/LINK_NEUTRALIZATION_PENALTIES_035.md) · [Atlas v4.2](RESEARCH_ATLAS_v4.2.md) · [Roadmap v28](ROADMAP_SEO_v28.md).
- No private data or user production SEO changes.


## R036 — brand/entity, navigational site-seeking and SERP source intent (2026-11-03)

- [R036 full theory](RESEARCH_NOTE_036_BRAND_NAVIGATIONAL_SITE_IDENTITY.md): Google US9760641B1 site-seeking **unique-query ratio** proposed mechanism, GSC branded filter (no ranking effect), Google exact match domain over-credit system, entity/site/ownership differences, sitelinks/site names/Knowledge Graph display separation.
- [Evidence register: 35 claims](EVIDENCE_REGISTER_036.csv) · [10 query-intent classes](QUERY_INTENT_SOURCE_MATRIX_036.csv) · [14 hypotheses](HYPOTHESIS_MATRIX_036.csv).
- [Russian wiki](wiki/BRAND_NAVIGATIONAL_INTENT_036.md) · [Atlas v4.3](RESEARCH_ATLAS_v4.3.md) · [Roadmap v29](ROADMAP_SEO_v29.md).
- No new private data acquired, no actual SERP 2026 ranking formula or website changed.


## R037 — language and regional ranking context (2026-11-03)

- [Research R037](RESEARCH_NOTE_037_MULTILINGUAL_GEO_SERVING.md): content-language detection, hreflang, canonical, ccTLD/gTLD, Googlebot regional crawling, machine-translated Search results and independent MLIR evidence.
- [32 evidence records](EVIDENCE_REGISTER_037.csv), [14 Asia GEO code examples](ASIA_LOCALE_CODE_MATRIX_037.csv), [12 scenarios](LANGUAGE_GEO_SCENARIO_MATRIX_037.csv), [12 hypotheses](HYPOTHESIS_MATRIX_037.csv).
- [Wiki](wiki/LANGUAGE_GEO_SEARCH_037.md) · [Atlas v4.4](RESEARCH_ATLAS_v4.4.md) · [Roadmap v30](ROADMAP_SEO_v30.md). No new private data or site modifications.


## R038 — original content, effort, main-content usefulness and "Information Gain" (2026-11-03)

- [Detailed R038 source analysis](RESEARCH_NOTE_038_CONTENT_ORIGINALITY_VALUE.md): 2026-10-05 Google quality guidance; no preferred word count; non-text main content; rater dimensions and E-E-A-T boundaries.
- [36 source-graded findings](EVIDENCE_REGISTER_038.csv), [12 quality dimensions](CONTENT_VALUE_DIMENSIONS_038.csv), [14 theoretical page scenarios](CONTENT_CASE_MATRIX_038.csv), [14 hypotheses](HYPOTHESIS_MATRIX_038.csv).
- [Google archived Content Warehouse contentEffort](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.QualityNsrPQData.html) is **schema only**, patent US11354342B2 info gain is **session-relative and proposed**, neither a known 2026 Google score.
- [Russian wiki guide](wiki/CONTENT_VALUE_ORIGINALITY_038.md) · [Atlas v4.5](RESEARCH_ATLAS_v4.5.md) · [Roadmap v31](ROADMAP_SEO_v31.md).
- No new owned-site metrics or site changes.


## R039 — SERP structure, source types and measurement of mixed results (2026-11-03)

- [Research R039](RESEARCH_NOTE_039_SERP_COMPOSITION_SOURCE_TYPES.md): GSC parent/child links and position semantics; Site Diversity and featured snippet dedup; authentic UGC/video eligibility; 2026 AI, social platform, preferred source, multimodal Search reporting.
- [38 evidence records](EVIDENCE_REGISTER_039.csv), [18 result/surface classes](SERP_SURFACE_TAXONOMY_039.csv), [22 measurement traps](SERP_MEASUREMENT_TRAPS_039.csv), [16 hypotheses](HYPOTHESIS_MATRIX_039.csv).
- [Russian Wiki](wiki/SERP_SOURCE_MIX_039.md) · [Atlas v4.6](RESEARCH_ATLAS_v4.6.md) · [Roadmap v32](ROADMAP_SEO_v32.md).
- No live Google rendering scores, no new owned-site data and no website modifications.


## R040 — Google crawl/index/link/quality/serving/reporting have distinct clocks (2026-11-03)

- [Research R040](RESEARCH_NOTE_040_ASYNCHRONOUS_SIGNAL_CLOCKS.md): 304 content cache reuse vs optional signal recalculation, live vs indexed GSC canonical, URL processing and recrawl, redirect migration and external link clocks, core/spam recovery versus deployment, reporting latency.
- [43 evidence entries](EVIDENCE_REGISTER_040.csv), [14 clocks](TEMPORAL_CLOCKS_040.csv), [25 misconceptions](TEMPORAL_MYTHS_040.csv), [16 case examples](TEMPORAL_CASES_040.csv) and [16 hypotheses](HYPOTHESIS_MATRIX_040.csv).
- [Russian wiki](wiki/TEMPORAL_GOOGLE_CLOCKS_040.md) · [Atlas v4.7](RESEARCH_ATLAS_v4.7.md) · [Roadmap v33](ROADMAP_SEO_v33.md).
- No new private site reports, actual Google 2026 feature vectors, live experiments or site changes.


## R041 — Google Reviews System scope and review feature differences (2026-11-03)

- [R041 source analysis](RESEARCH_NOTE_041_REVIEWS_SYSTEM_SCOPE_AND_RICH_RESULTS.md): editorial standalone vs third-party UGC, 11 supported languages, mostly URL-level review assessment with possible broader site scope.
- [34 evidence items](EVIDENCE_REGISTER_041.csv) · [14 Asia language rows](ASIA_REVIEWS_LANGUAGE_SCOPE_041.csv) · [12 content classes](REVIEW_SYSTEM_BOUNDARY_041.csv) · [18 cases](REVIEW_CASE_MATRIX_041.csv) · [16 hypotheses](HYPOTHESIS_MATRIX_041.csv).
- [Wiki R041](wiki/REVIEWS_SYSTEM_041.md) · [Atlas v4.8](RESEARCH_ATLAS_v4.8.md) · [Roadmap v34](ROADMAP_SEO_v34.md). No new private data.


## R043 — Classic Google Web: Page Experience, CWV, mobile-first, WRS (2026-11-04)

- [Full R043 theory](RESEARCH_NOTE_043_PAGE_EXPERIENCE_CWV_RENDERING.md): CWV uses field p75 but no guarantee of rank; independent crawl/index access and mobile content parity; WRS cache/cookies/JS, crawlable links; 2026 Googlebot 2MB per-URL fetch cap; mandatory age gate nuance.
- [43 evidence items](EVIDENCE_REGISTER_043.csv) · [7 CWV/reporting units](CWV_MEASUREMENT_MATRIX_043.csv) · [20 illustrative cases](MOBILE_RENDERING_CASES_043.csv) · [13 severity-ranked technical areas](SEO_TECHNICAL_PRIORITY_043.csv) · [20 hypotheses](HYPOTHESIS_MATRIX_043.csv).
- [Russian wiki](wiki/PAGE_EXPERIENCE_RENDERING_043.md) · [Atlas v4.9](RESEARCH_ATLAS_v4.9.md) · [Roadmap v35](ROADMAP_SEO_v35.md).
- **R042 AI Overviews/Mode postponed** by explicit user request; no new private data and no SEO site changed.


## R044 — global theory audit (2026-11-04)

- [Full R044 evidence audit](RESEARCH_NOTE_044_GLOBAL_EVIDENCE_AUDIT.md) across core source types, 2024/2025 historical court mechanisms, 2026 Google public docs, previous synthetic tests and vendor observation limits.
- [35 knowledge verdicts](KNOWLEDGE_VERDICTS_044.csv) · [25 mechanism coverage rows](MECHANISM_COVERAGE_044.csv) · [28 reconciliations](RECONCILIATION_LEDGER_044.csv) · [17 live Web unresolved questions + 1 deferred AI](UNRESOLVED_GAPS_044.csv) · [10 R033 prior gap statuses](R033_GAP_RESOLUTION_044.csv).
- [Russian wiki summary](wiki/GLOBAL_THEORY_AUDIT_044.md) · [Atlas v5.0](RESEARCH_ATLAS_v5.0.md) · [Roadmap v36](ROADMAP_SEO_v36.md).
- We have **not** recovered active 2026 Google ranking weights; none of our synthetic tests validate Google. No new private site data accessed; R032 Phase B paused.


## R045 — Handbook for Junior and Middle Google Web SEO (2026-11-04)

- [16-chapter Russian practical guide](HANDBOOK_045_GOOGLE_SEARCH_SEO_RU.md) based on R044, with seven invented examples and clear source, rank and metric limitations.
- [Case study report template](SEO_CASE_TEMPLATE_045.md) · [One-page checklist](SEO_DIAGNOSTIC_CHECKLIST_045.md) · [10-minute study sheet](SEO_HANDOUT_045.md).
- [24 answered questions](SEO_TRAINING_QUIZ_045.md), [16-session curriculum](LEARNING_PATH_045.csv), [26 evidence-to-action examples](EVIDENCE_TO_ACTION_045.csv).
- [R045 teaching note](RESEARCH_NOTE_045_TRAINING_SYNTHESIS.md) · [Wiki entrypoint](wiki/SEO_JUNIOR_MIDDLE_HANDBOOK_045.md) · [Roadmap v37](ROADMAP_SEO_v37.md).
- This is **training on documented classical Google Web**, **not** Google live rank prediction. **R042 AI Search deferred** and no new private empirical data.


## R046 — Implementation-first Senior SEO playbook (2026-11-04)

- [Senior SEO Playbook](wiki/SENIOR_SEO_PLAYBOOK_046.md): fourteen reproducible interventions for indexing identity, query intent, canonical/migration, internal graph, original evidence, localization, SERP appearance, transparent source identity, legitimate editorial citations, safe portfolio management and controlled tests.
- [14 scheme cards](SCHEME_REGISTER_046.csv) · [14 prospective experiments](EXPERIMENT_BACKLOG_046.csv) · [12 risk gates](SCHEME_RISK_REGISTER_046.csv).
- [R046 source and scope](RESEARCH_NOTE_046_IMPLEMENTABLE_SEO_SCHEMES.md) · [Atlas v5.2](RESEARCH_ATLAS_v5.2.md) · [Roadmap v38](ROADMAP_SEO_v38.md).
- Designed for Middle+/Senior without false formulas, manipulative PBN or false official identity. **No live interventions or new private datasets**; R042 remains deferred.


## R047 — Adversarial SEO competitor research (2026-11-04)

- [R047 competitor-intelligence playbook](wiki/COMPETITOR_ADVERSARIAL_SEO_047.md) for observed PBN/link networks, expired domain repurposing, suspicious engagement and official identity claims, with source and legal gates.
- [Four observation row templates](COMPETITOR_TACTIC_EVIDENCE_047.csv): explicitly **TEMPLATE_NOT_OBSERVED**, no fake data.
- [Roadmap v39](ROADMAP_SEO_v39.md). No deployed click bots, domain redirections, spoofed identity or production SEO modifications; R042 AI Search still deferred.


## R048 — SEO directions and factor relationship map (2026-11-04)

- [Middle+/Senior 18-direction causal-channel map](wiki/DIRECTION_SIGNAL_MAP_048.md): PBN, expired domains, clicks, official identity plus 14 further technical, editorial, geo, links, SERP, site/section, measurement and real user directions.
- [96 mechanism edges with evidence grades](DIRECTION_MECHANISM_EDGES_048.csv) · [18-direction portfolio](DIRECTION_PORTFOLIO_048.csv) · [25 false factor claims rejected](FALSE_FACTOR_CLAIMS_048.csv) · [15 synthetic interacting cases](CROSS_MECHANISM_CASES_048.csv).
- [R048 findings](RESEARCH_NOTE_048_DIRECTION_SIGNAL_MAPPING.md) · [Atlas v5.3](RESEARCH_ATLAS_v5.3.md) · [Roadmap v40](ROADMAP_SEO_v40.md).
- **No current Google 2026 ranking weights, private metrics or live manipulative experiments. R042 AI Search deferred.**

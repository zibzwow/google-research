# Google Search Reconstruction — Research Atlas v5.3

Date: 2026-11-04
Status: source-graded archive through R048 18-direction mechanism map, no live interventions; R042 AI Search deferred, not completed; not a Google production specification; past sections preserve their original dated claims and are not a production architecture specification.

## Mission
Reconstruct observable and documented Google Search mechanisms and their possible interfaces, without claiming access to Google's private algorithms, current weights or deployment topology.

## Evidence conventions
- A: Official Google statement specifically describing the behavior.
- B: Primary court exhibit, sworn testimony, or directly authenticated historical material.
- C: Internal API documentation/technical leak where semantics or current usage are uncertain.
- D: Independently reproduced experiments, with experimental protocol.
- E: Unverified hypothesis.
Evidence strength is separate from *current deployment status*, *implementation completeness*, and *causal confidence*.

## Source register
- SRC-001 Google Search Central, How Search Works: https://developers.google.com/search/docs/fundamentals/how-search-works
- SRC-002 Google Search Central, Ranking Systems Guide: https://developers.google.com/search/docs/appearance/ranking-systems-guide
- SRC-003 Google Search Central, Canonicalization: https://developers.google.com/search/docs/crawling-indexing/canonicalization
- SRC-004 Google Search Central, Consolidate Duplicate URLs: https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls
- SRC-005 Google Search Central, Redirects: https://developers.google.com/search/docs/crawling-indexing/301-redirects
- SRC-006 United States DOJ, Search antitrust case: https://www.justice.gov/atr/case/us-and-plaintiff-states-v-google-llc-2023
- SRC-007 United States DOJ, Trial exhibits: https://www.justice.gov/atr/us-and-plaintiff-states-v-google-llc-2023-trial-exhibits
- SRC-008 9to5Google, May 28, 2024, leaked API documentation: https://9to5google.com/2024/05/28/how-google-search-works-leaked-docs/

## System registry (v1: scoped inventory)
Columns: ID | mechanism | logical family | observed or documented behavior | evidence | status / caveats

| ID | Mechanism | Family | Behavior | Evidence | Caveat |
|---|---|---|---|---|---|
| CRAWL-001 | URL discovery | Crawling | Discover URLs via known pages, extracted links and sitemaps | A SRC-001 | Discovery does not imply crawl |
| CRAWL-002 | Googlebot fetch and scheduling | Crawling | Algorithms select sites, frequency, volume; server response matters | A SRC-001 | Detailed scheduler undisclosed |
| CRAWL-003 | Rendering | Crawling/indexing | Render pages including JavaScript with Chrome-based renderer | A SRC-001 | Rendering schedule undisclosed |
| INDEX-001 | Content extraction | Indexing | Analyze visible text, media and document metadata | A SRC-001 | Feature schema undisclosed |
| INDEX-002 | Duplicate clustering | Indexing | Group documents with same or highly similar main content | A SRC-003 | Similarity thresholds undisclosed |
| INDEX-003 | Canonical selection | Indexing | Select representative URL from duplicate cluster | A SRC-003,004 | Owner preference is not a command |
| INDEX-004 | Redirect interpretation | Indexing | Permanent redirect signals target as canonical; temporary redirects differ | A SRC-005 | Source may still appear in some contexts |
| INDEX-005 | Regional alternate handling | Indexing | Language, regional variants and hreflang help select representative URLs | A SRC-003,004 | Distinguish language vs region |
| LINK-001 | PageRank | Link analysis | Evolved link-analysis technology remains part of core ranking | A SRC-002 | 1998 formulation is not Google's current implementation |
| QUERY-001 | BERT | Query understanding | Interpret context and meanings of word combinations | A SRC-002 | Exact usage not disclosed |
| QUERY-002 | RankBrain | Query understanding | Understand relations between words and concepts | A SRC-002 | Exact features not disclosed |
| QUERY-003 | Neural matching | Query/document matching | Match conceptual representations of queries and pages | A SRC-002 | Exact model architecture not disclosed |
| RANK-001 | Passage ranking | Ranking | Evaluate relevance of page sections | A SRC-002 | Does not imply indexing separate pages |
| RANK-002 | Freshness systems | Ranking | Favor fresher information when query calls for it | A SRC-002 | Trigger/query classification uncertain |
| RANK-003 | Exact-match-domain system | Ranking | Limit excessive credit to query-matching domains | A SRC-002 | No public weights |
| RANK-004 | Site diversity system | SERP composition | Generally limit number of results from one site | A SRC-002 | Exceptions and interpretation vary |
| RANK-005 | Deduplication in results | SERP composition | Suppress repetitive results, including featured snippet duplication | A SRC-002 | Distinguish indexing-level vs serving-level behavior |
| QUAL-001 | SpamBrain | Quality/spam | AI-based spam prevention, where officially described | A SRC-002 | Need dedicated source deep dive |
| QUAL-002 | Reviews system | Quality | Reward useful, original, expert review content | A SRC-002 | Language and vertical applicability varies |
| QUAL-003 | Reliable information systems | Quality | Prefer reliable sources in applicable contexts | A SRC-002 | Not a single universal score |
| QUAL-004 | Original content systems | Quality | Promote original work over reproductions in applicable contexts | A SRC-002 | Exact interaction with canonicalization uncertain |
| QUAL-005 | Removal-based demotions | Quality | Certain high-volume removals can trigger demotion | A SRC-002 | Policy-specific |
| FEED-001 | Navboost | Feedback/ranking | Court-disclosed named mechanism involving query and interaction data | B SRC-006,007 (follow up: exact exhibits) | Do not infer unrestricted click-to-rank causality |
| FEED-002 | Glue | Feedback/SERP | Court-referenced system; exact responsibilities require exhibit-level verification | B? SRC-006,007 | Provisional until primary exhibit is annotated |
| INT-001 | Content Warehouse attributes | Internal schemas | Leaked API documentation describes internal named data structures | C SRC-008 | Field existence ≠ active ranking use |
| INT-002 | Twiddlers | Internal reranking | Name reported in technical analyses of leaked infrastructure | C provisional | Requires direct source mapping |
| HIST-001 | Panda | Historical | Integrated into broader core ranking by 2015 | A SRC-002 | Not assumed standalone active system |
| HIST-002 | Penguin | Historical | Integrated into core ranking in 2016 | A SRC-002 | Not assumed standalone active system |
| HIST-003 | Helpful content system | Historical | Incorporated into core in March 2024 | A SRC-002 | Not assumed standalone active system |
| HIST-004 | Hummingbird | Historical | Historical major change, superseded/evolved | A SRC-002 | Not assumed standalone active system |
| HIST-005 | MUM | Specialized language AI | Specific applications, not general Search ranking as described | A SRC-002 | Avoid misclassifying as general ranker |

## Provisional logical dependency map
- Discovered URL -> crawl/fetch -> render/extract -> content comparison -> duplicate cluster -> canonical selection -> indexed document representation.
- Query -> interpretation/matching -> candidate retrieval -> ranking/quality adjustments -> SERP composition.
- Link graph and document-level features can inform ranking. Feedback/evaluation can inform systems but should not be depicted as a real-time direct loop without evidence.
- These arrows represent conceptual dependencies, not a confirmed execution order or production service boundaries.

## Canonicalization technical dossier: CANON-001
### Documented behavior
1. Google identifies main content and clusters duplicate or highly similar documents (SRC-003).
2. It picks a representative, generally preferring the most complete and useful variant (SRC-003).
3. Redirect and rel=canonical are strong signals; sitemap inclusion is weak (SRC-004).
4. Signals can combine; no method guarantees a choice (SRC-004).
5. HTTPS and hreflang cluster membership may influence selection (SRC-004).
6. A chosen canonical is ordinarily served, but an alternate may appear for a specific search context (SRC-003).
7. Permanent and temporary redirects may influence canonical interpretation differently (SRC-005).
### Unknowns
- Similarity metrics, clustering thresholds and update latency.
- Exact feature vector and mathematical objective for canonical selection.
- Cross-domain clustering logic, conflict resolution and interaction with link signals.
- Whether any observed behavior is changed in contemporary versions.
### Proposed controlled tests
- T01: identical pages with opposing sitemap vs rel=canonical hints.
- T02: similar but nonidentical pages with consistent rel=canonical.
- T03: permanent redirect vs temporary redirect with matched source conditions.
- T04: cross-domain duplicates vs same-domain duplicates; controlled, owned sites only.
- T05: HTTPS and hreflang configurations with verified reciprocal annotations.
Measurements: dates of fetch, GSC user-declared vs Google-selected canonical where accessible, independent indexed URL samples, HTTP logs, content hashes, and timeline. No test result is presumed.

## Research backlog
1. Annotate exact US DOJ exhibits for Navboost and Glue, including creation dates and quotations.
2. Obtain a legally shareable, versioned mirror of Content Warehouse schema; log hash and provenance; validate field names against source.
3. Trace original PageRank academic publication and contrast with confirmed modern disclosures.
4. Deep-dive Google's JavaScript rendering and indexing documentation.
5. Define reproducible controlled canonical experiments and data collection template.
6. Introduce separate fields: evidence_grade, current_status, last_verified, confidence, assumptions, dependencies, contradictions.

## Research integrity rules
- Never equate patent coverage with deployment.
- Never equate a named API attribute with a ranking input or weight.
- Never assert that observed correlations are causal.
- Document the historical date of each source separately from today's date.
- Use synthetic/owned data for controlled tests and avoid collecting private user interaction data.

## Changelog
- 2026-11-03: v1.0 initialized with official documentation and provisional internal-system entries.

## Research Atlas v1.1 — new evidence from Research Note 002

- **DOJ-PXR0357:** https://www.justice.gov/atr/media/1398866/dl (2025-01-31 Pandu Nayak interview notes, pp. 1–4). Documents raw vs top-level signals, Final IR, Q*, Navboost, RankEmbed, Twiddlers, PageRank.
- **DOJ-PXR0356:** https://www.justice.gov/atr/media/1398871/dl (2025-02-18 Hyung-Jin Kim interview notes, pp. 1–5). Documents ABC, T*, Q*, quality input of PageRank, and signal transformation/threshold concepts.
- **Court ECF 1436 (2025-09-02):** https://www.courthousenews.com/wp-content/uploads/2025/09/judge-amit-mehta-google-search-monopoly-remedy-ruling.pdf (printed p. 153; PDF p. 157). Describes Glue dataset as broad SERP/query/interaction data and Navboost as query-document interaction memorization.
- **DOJ closing deck:** https://www.justice.gov/d9/2024-05/421633.pdf (B-125, excerpt from 2016 Google newsletter). Glue generalized Navboost to other search feature types.

### New system IDs (append to v1 list; evidence grade B for cited 2025 records)

| ID | System / signal | Key basis | Open question |
|---|---|---|---|
| SIG-001 | Raw signals | >100 raw signals reported | Full set unknown |
| SIG-002 | Top-level signal aggregation | Raw signal logarithms and combination discussed | Full coefficients unknown |
| SIG-003 | Final IR | Internal debugging score for blue links | Not necessarily final visible SERP order |
| SIG-004 | ABC | Anchors, Body, Clicks | Mathematical formula unknown |
| SIG-005 | T* Topicality | At least ABC contributes to query relevance | Precise function unknown |
| SIG-006 | Q* Quality | Document quality, often site-associated | Per-page/site calibration unknown |
| SIG-007 | PageRank contribution to quality | 2025 engineer notes | Current graph computation unknown |
| SIG-008 | Navboost | QD interaction counts; 13-month data window described | Device/GEO and bias correction details unknown |
| SIG-009 | Glue | SERP interaction log covering web and features | Serving integration unclear |
| SIG-010 | Twiddlers | Reranking after selection | Specific algorithms unknown |
| SIG-011 | RankEmbed | Query/document dual encoder | Models and training unknown |
| SIG-012 | DeepRank / eDeepRank | Learned and decomposed model signals | Exact deployment unknown |
| SIG-013 | Tangram/Tetris | SERP feature-related system | Interface to Glue unclear |

### Evidence correction

The v1.0 provisional descriptions of FEED-002 Glue and INT-002 Twiddlers are **now backed by primary court-published sources**, not only leak speculation. The Content Warehouse API schema is still **C/secondary** until original field definitions are independently obtained and hashed. B grades for engineer-interview notes signify a court-filed account, not independently verified unredacted transcripts. Source date does not establish current November 2026 deployment.

Full field mapping and detailed uncertainty register: `RESEARCH_NOTE_002_CONTENT_WAREHOUSE_NAVBOOST_GLUE.md`.

### Changelog v1.1
- 2026-11-03: Added 2025 engineer-source evidence and expanded source registry; preserved v1.0.


## Research Atlas v1.2 — Mathematical signal pipeline (Research 003)

**Primary dossier:** `RESEARCH_NOTE_003_RANKING_SIGNAL_PIPELINE.md`. **Evidence table:** `EVIDENCE_REGISTER_003.csv`. **Synthetic executable trace:** `implementations/trace_003.py` (not Google's algorithm). **Automated tests:** `tests/test_trace_003.py`.

### Newly documented distinctions

1. Over 100 *raw* signals were reported in January 2025; *top-level* signals aggregate raw signals (PXR0357 pp.1–2).
2. PXR0357 p.2 reports that top-level signals are *linear combinations of logs of raw signals* and designed for monotonic signal contribution. Neither the coefficients nor numerical input domains were disclosed.
3. PXR0356 pp.1–2 references fitted curves, sigmoids, thresholds and regression. Actual curve shapes and thresholds are redacted.
4. PXR0356 pp.1–3 distinguishes query-specific T* (at least Anchors/Body/Clicks) from mostly query-independent Q*; Q* may sometimes be query-conditioned and PageRank is an input.
5. PXR0357 pp.1,3–4 documents internal composite Final IR, reranking Twiddlers, query–document interaction lookup (Navboost), and position bias issues.
6. Raw Clicks (C) and Navboost signals can share data provenance: their simplistic addition as independent factors is not justified.
7. Any exact weighted formula or demonstration coefficients in this archive are **Grade E** (hypothetical), regardless of how plausible or well calibrated they appear.

### Logical mechanism IDs added

| ID | Mechanism | Evidence / interpretation | Unknown |
|---|---|---|---|
| MATH-001 | Raw -> top-level log aggregation | B PXR0357 p.2 | Inputs, coefficients, valid domains, offsets |
| MATH-002 | Monotonic score curves | B PXR0357 p.2; PXR0356 pp.1–2 | Per-signal sign, thresholds and interactions |
| MATH-003 | T* topicality / ABC | B PXR0356 p.1 | Precise function and possible C/Navboost overlap |
| MATH-004 | Q* quality / PageRank | B PXR0356 pp.2–4 | Quality granularity, weights, query dependence |
| MATH-005 | Navboost contextual QD lookup | B PXR0357 pp.1,3 | Normalization, bias correction, 2026 window |
| MATH-006 | Final IR aggregation | B PXR0357 pp.1–2 | Aggregator form; relationship to all visible positions |
| MATH-007 | Postselection Twiddler reranking | B PXR0357 p.1 | Identity, trigger criteria, ordering |
| MATH-008 | Fully numeric synthetic rank trace | E local program | Intentionally not a Google implementation |

### Validation conditions

- Never conflate a normalized experimental metric with Google's internal units.
- Distinguish **evidence that a transformation family exists** from **proof that a chosen numerical transformation belongs to Google**.
- Any SERP-only reconstruction is non-identifiable: increasing transforms of latent scores preserve order.
- A historical document dated 2025 is not confirmation of 2026 deployment.

### Primary references

- DOJ PXR0357: https://www.justice.gov/atr/media/1398866/dl (pp.1–4)
- DOJ PXR0356: https://www.justice.gov/atr/media/1398871/dl (pp.1–5)
- Google Search Central: https://developers.google.com/search/docs/appearance/ranking-systems-guide

### Changelog v1.2
- 2026-11-03: Added mathematical signal-layer interface registry, explicit unknowns, and synthetic trace implementation/test results.


## Research 004 — Link analysis system extension (2026-11-03)

- `LINK-001` Core PageRank: officially confirmed as active and evolved; current mathematical formula undisclosed (SRC-002; R004-S01).
- `LINK-002` Classic PageRank: historically published recurrence, random-surfer, degree normalization, damping. Implementation: `implementations/link_graph_004.py` (R004-S02/03).
- `LINK-003` Weighted surfer: Google-held patent family describes feature-conditioned link probabilities; implementation is a test family, not a claimed active system (R004-S04).
- `LINK-004` Good-source proximity clue: 2025 Google engineer call summary describes PageRank with distance-from-known-good-source language; seeded personalized rank is **hypothetical** (R004-S05).
- `LINK-005` PageRank → quality: confirmed conceptual dependence in 2025 court exhibits; feature mapping not revealed (R004-S05/06).
- `LINK-006` Anchor signals: historical paper reports target association of anchor text; kept distinct from graph importance (R004-S02).
- `LINK-007` Link qualification hints: rel=nofollow/ugc/sponsored are hints; not assigned known numerical weights (R004-S07/08).
- `LINK-008` Link spam neutralization: official SpamBrain 2022 announcement; internal topology unknown (R004-S09).
- `LINK-009` TrustRank attribution caution: Stanford/Yahoo 2004 research is not a confirmed Google TrustRank production module (R004-S10).

See `RESEARCH_NOTE_004_PAGERANK_LINK_GRAPH.md`, `EVIDENCE_REGISTER_004.csv`, the 004 code and eight tests. Overall automated suite: 13 tests.

### New unresolved architectural dependencies

- Canonicalization/redirects -> link graph node identity: unknown exact processing and signal transfer.
- Spam classification -> link eligibility/weighting: unknown exact graph effect.
- Link graph importance -> Q*: dependence documented, conversion function unknown.
- Anchor index -> T*: semantic use historically documented, modern scoring undisclosed.

**Do not** equate PageRank with Ahrefs DR, or TrustRank/seeded PageRank with verified Google production implementation.

## Research 005 — Canonicalization, Redirects and Link-Graph Identity (2026-11-03)

**Research note:** `RESEARCH_NOTE_005_CANONICAL_REDIRECT_LINK_IDENTITY.md`  
**Evidence:** `EVIDENCE_REGISTER_005.csv` (13 claims)  
**Toy models:** `implementations/canonical_graph_005.py` (13 tests in `tests/test_canonical_graph_005.py`)  
**Current full test count:** 26.

| ID | Mechanism | Evidence | Status / unknown |
|---|---|---|---|
| IDX-001 | Duplicate clusters of primary content | A, Google Search Central R005-S01 | Similarity thresholds and representation unknown |
| IDX-002 | Canonical representative selection | A, R005-S01, S02 | Weights and tie-breaks unknown |
| IDX-003 | Canonical signal strength ranking | A, R005-S02 | Redirect/canonical strong, sitemap weak; no numeric weights |
| IDX-004 | Permanent redirects as identity hints | A, R005-S03 | 301/308 target canonical strong; not deterministic |
| IDX-005 | Temporary redirect semantics | A, R005-S03 | 302/307 not themselves canonical-target hints |
| IDX-006 | Consolidation of incoming links | A, R005-S02, S05 | No confirmed edge-rewiring mechanics |
| IDX-007 | No inherent PR loss on permanent redirects | A, R005-S04 | No guarantee of preserved SERP positions |
| IDX-008 | Alternate URL names after redirect | A, R005-S03 | Persistence/internal handling unknown |
| IDX-009 | H005-A incoming-only graph projection | E, local synthetic model | Research hypothesis only |
| IDX-010 | H005-B both-endpoints graph projection | E, local synthetic model | Research hypothesis only |

### Revised architecture dependencies

`URL resolution` and `document similarity` contribute evidence to `canonical representatives`, which may govern link-signal consolidation, but **these are conceptual dependencies, not a confirmed physical Google pipeline.** A distinct `SERP display URL` layer may render an alternate alias. Link-graph edge attribution, outbound links on noncanonical duplicates, history retention, and anti-spam interactions remain open.

### Key research warning

A 301 is a redirect/identity hint, **not** a normal PageRank hyperlink edge. `rel=canonical` is an indexing preference, not a synonym for a 301. Testing a graph-node rewrite is valuable as a counterfactual, but no available primary document specifies Google's production graph-projection matrix. See R005-S01–S07.

### Changelog v1.4
- 2026-11-03: Added document identity / canonical graph projection interfaces, first falsifiable competing hypotheses, official sources and 13 new tests.


## Research 006 — Indexing and Document Fingerprinting (2026-11-03)

**Research note:** `RESEARCH_NOTE_006_INDEXING_DOCUMENT_FINGERPRINTING.md`  
**Evidence:** `EVIDENCE_REGISTER_006.csv` (17 source/claim entries)  
**Experimental code:** `implementations/fingerprinting_006.py`, 21 tests in `tests/test_fingerprinting_006.py`. Full suite: 47 tests.

| Mechanism ID | Description | Grade | Unknown |
|---|---|---|---|
| IDX-FP-001 | Extract visible primary document content | A for external behavior | Current extractor and representation |
| IDX-FP-002 | Render HTML/JS before indexing | A | Exact scheduling, unsupported JS details |
| IDX-FP-003 | Exact primary-content fingerprints | E implementation / conceptual research | Active Google digest algorithm |
| IDX-FP-004 | Historical 64-bit SimHash near-duplicate fingerprints | B for the 2007 paper only | Whether SimHash is currently deployed |
| IDX-FP-005 | Efficient near-neighbor lookup | B for the 2007 paper only | Current retrieval index and shards |
| IDX-FP-006 | Duplicate candidate verification | E for local rules | Modern scoring thresholds and verification |
| IDX-FP-007 | Duplicate clustering | A for external behavior, E for local algorithm | Cluster merge policy and lifetimes |
| IDX-FP-008 | Document version difference detection | E local prototype | Real recrawl/update storage |
| IDX-FP-009 | Primary-content mobile-first inputs | A | Fingerprint timing/device comparison |

**Important reconciliation:** Research 005 uses Jaccard and union-find clustering, Research 006 uses SimHash candidate filtering plus Jaccard and complete-link. They are **not yet integrated**. Different clustering outcomes may lead to different canonical decisions and hyperlink graph projections. This is an explicitly tracked integration issue, not a proven Google behavior.

**Open interfaces:** rendering provenance -> extracted primary document -> fingerprint record -> candidate pair -> duplicate cluster -> canonical selector -> link graph. These are logical interfaces, not evidence of distinct internal Google services.

**Research integrity:** k=3 from the historical 2007 paper is not a verified 2026 Google setting; source publication != production deployment. Synthetic examples do not establish Google's canonical selection.

### Changelog v1.5
- 2026-11-03: Added research 006 and a reproducible extraction/fingerprinting/cluster baseline, historical SimHash evidence, limitations, and 21 tests.


## Research 007 update — Indexing Pipeline Integration & Duplicate Cluster Lifecycle

- **Integrated modules:** Fingerprinting 006 → complete-link duplicate clustering → canonical/redirect identity → link-graph projection → classic PageRank 004.
- **Time model:** a per-URL observation ledger makes a partial crawl batch different from a deletion event. Reobserving URL B with changed primary content can split an earlier cluster; new redirects can remap old aliases.
- **Observable interfaces:** timestamped source HTML, optionally externally rendered HTML, observed HTTP status/redirects, canonical declarations, sitemap inclusion and supplied links.
- **Hypothetical internal interfaces:** representative scores, URL→canonical alias mapping, alternative graph projection policies and normalized PageRank outputs.
- **Evidence:** official canonicalization, rendering and recrawling explanations; historic duplicate-detection research; testable local code. See `RESEARCH_NOTE_007_INDEXING_PIPELINE_LIFECYCLE.md` and `EVIDENCE_REGISTER_007.csv`.
- **Verification:** 61/61 local tests after adding 14 temporal integration tests. This validates implementation consistency, not identity with Google's internals.
- **Unknown:** index freshness, production duplicate-cluster algorithm, canonical-selection formula, internal link graph and recrawl timing.

### Research 007 system registry additions

| ID | Component | Output | Confidence in Google external behavior | Confidence in our internal emulation |
|---|---|---|---|---|
| GSR-007-01 | Observation ledger | Last externally observed state per URL | A for recrawling; exact ledger unknown | D-local |
| GSR-007-02 | Main-content fingerprint | Local digest/SimHash | A for primary content; historic B for SimHash | D-local |
| GSR-007-03 | Duplicate grouping | Content-equivalence clusters | A for grouping; thresholds unknown | D-local |
| GSR-007-04 | Canonical/redirect resolver | Representative aliases | A for external signals; formula unknown | E/D-local |
| GSR-007-05 | Link-graph projection | Canonicalized edges | A for link consolidation outcome; graph math unknown | E/D-local |
| GSR-007-06 | Graph-based signal | PageRank proxy | A for PageRank existence; exact current algorithm unknown | D-local |

Next planned research: 008 — rendering, crawl scheduling and freshness, explicitly asynchronous.


## Research 008 extension — Crawling, Rendering & Index Freshness

**Added 2026-11-03**. Research Note: `RESEARCH_NOTE_008_CRAWLING_RENDERING_FRESHNESS.md`.

### Distinct clocks and interfaces

- `DISCOVERY-008` — URL discovery from seed/sitemap, fetched links, supplied rendered links and redirects.
- `SCHEDULER-008` — capacity/demand scheduling hypothesis, not Google's unpublished queue policy.
- `FETCH-008` — synthetic HTTP status events, robots gate, conditional reuse of a cached result.
- `RENDER-008` — independent bounded queue, supplied rendered HTML, late content/link discovery.
- `INDEX-008` — latest **processed** documents handed to R007 fingerprinting, duplicate clustering, canonical identity, link graph and PageRank proxy.

Architecture: `URL observed → crawl scheduling → fetch → render (200) → processed corpus → Research 007`.

**Important:** An on-server update and an index update are not the same event. All simulator tick lengths, budgets and weights are invented, and no real WRS or network fetch is implemented. The model deliberately separates "seen at source" from "processed for local index".

### Evidence IDs

See `EVIDENCE_REGISTER_008.csv` (14 statements): official Google Search Central on crawling, crawl-budget, JavaScript rendering, HTTP status codes, noindex/robots and recrawl, plus explicit local-model claims.

### Scope and open questions

- Reconstructing true Googlebot scheduling or WRS requires independently verified crawl logs and controlled real-world observations.
- URL-only indexing, conditional reprocessing on 304, robots cache and mobile-first rendering remain unknown or unimplemented.
- The synthetic simulation's ability to illustrate crawling latency is **not** an empirical prediction of Google's latency.

## Research 009 note (superseded by Atlas v1.8)

See `RESEARCH_NOTE_009_GOOGLEBOT_PROTOCOL.md` and `implementations/googlebot_contract_009.py`. The new contract module is an explicit, offline layer upstream of the existing Research 008 scheduler; no actual Googlebot network client or WRS is implemented.

### New records, Research 009 (2026-11-03)

| ID | Mechanism | Evidence | Implemented boundary |
|---|---|---|---|
| GSR-009-01 | RobotsPolicy groups and match precedence | A: Google robots.txt specification | Local parser; incomplete RFC edge-case coverage |
| GSR-009-02 | Robots availability, caching and failure policy | A: Google robots.txt specification | Cached/recovery state machine with explicit 12h/30d limits |
| GSR-009-03 | Fetch-size limits | A: Googlebot March 2026 disclosure | Synthetic byte truncation, no HTTP transport |
| GSR-009-04 | HTTP cache validators and 304 | A: Google crawl/HTTP documentation | ETag/Last-Modified fixture cache and possible signal-refresh flag |
| GSR-009-05 | Mobile-first and WRS document selection | A: Search Central | Caller-supplied rendered DOM; no JS/browser execution |
| GSR-009-06 | Verification of actual bot identity | A: Google verify crawler documentation | Given-DNS consistency check; no live validation |
| GSR-009-07 | Research 008 adapter | D-local | Deterministic conversion to existing fixture-based queue |

**Current implemented baseline:** 107 unit tests (78 previous + 29 Research 009), all local. **Next:** Research 010, query-time retrieval pipeline. Architecture interfaces are a reconstruction hypothesis, not proof of Google's internal code.

## Research 010 — Canonical Document Retrieval & Query Candidates (2026-11-03)

**Status:** offline, deterministic **lexical retrieval baseline** integrated with Research 007 and Research 008 processed index. No claim of exact Google 2026 retrieval or ranking.

- `INDEX-010-01`: `IndexState.graph_nodes` + canonical 200 fingerprints => one `CanonicalDocument` per representative; no duplicate/301 alias documents. D-local implementation, A-supported canonical behavior.
- `INDEX-010-02`: explicit title (caller supplied), primary body text and inbound anchor segments -> positional inverted postings. B-historical Google 1998 precedent; modern implementation E/unknown.
- `RETR-010-01`: Unicode tokenization, OR/AND postings union/intersection, optional same-field phrase and language filter. D-local; not Google's tokenizer or matcher.
- `RETR-010-02`: field-wise weighted BM25-like scoring with IDF, field lengths and transparent per-term contributions. B-academic BM25 provenance; Google adoption/weights unproven.
- `RETR-010-03`: separate PageRank metadata from retrieval score, allowing future R012 ranking integration without invented formula. D-local.
- `RETR-010-04`: rebuild on new processed snapshot removes old query terms; R008 render delay remains visible at retrieval layer. D-local.
- `RETR-010-05`: judged `recall_at_k` helper, **not** a Google measurement. D-local.

Sources: `RESEARCH_NOTE_010_INDEX_RETRIEVAL.md` and `EVIDENCE_REGISTER_010.csv`. Code: `implementations/candidate_retrieval_010.py`; 31 new tests: `tests/test_candidate_retrieval_010.py`; 138 tests total.

**Critical missing components:** no synonym expansion, no neural/semantic matching, no BERT/RankBrain model, no true BM25F, no production Google shard architecture, no real SERP validation.

Next: **Research 011 — Query Understanding & Semantic Candidate Expansion**.


## Research 011 — Auditable Hybrid Candidate Retrieval (2026-11-03)

- **Source evidence:** Google publicly describes RankBrain and Neural Matching (concept relation and matching), BERT (context and intent); Pandu Nayak described Neural Matching as helping retrieval, RankBrain as helping ranking, and BERT as participating in both as of February 2022. Source: https://blog.google/products-and-platforms/products/search/how-ai-powers-great-search-results/ . This does not disclose the production topology, encoder weights, thresholds or live language coverage in 2026.
- **R010 preserved:** existing CandidateIndex, field-wise BM25-like experimental scores, canonical URL gating and document freshness remain unchanged.
- **R011 implemented:** immutable QueryPlan, one-hop explicitly labeled RewriteRule variants, protected identifier equality gates, Unicode script hints, opt-in English negation heuristic, optional caller-supplied document constraint tags.
- **Independent sources:** R010 lexical candidates, curated query-rewrite candidates and optional injected-vector cosine candidates. Model IDs and scores stay separate; ordering of union by source priority is a deterministic diagnostic, NOT a final ranking formula.
- **Synthetic evaluation:** 15 manufactured documents/queries. 13/15 constructed relevant documents retrieved at 10 by lexical baseline; 15/15 with curated rewrites; 11 versus 2 hard-negative inclusions before versus after manually supplied tag/language/negation constraints. This is NOT a measure of Google effectiveness or semantic model generalization: rewrites and labels were constructed using the same fixtures.
- **Vector boundary:** no trained embeddings are bundled, fetched or run. The optional vector adapter consumes explicitly injected, external vectors with a required model ID. A small toy-vector fixture verifies cosine mechanics only. LaBSE is a published Google Research model, NOT evidence of its production use in Search: https://research.google/blog/language-agnostic-bert-sentence-embedding/ .
- **Verification:** 187/187 local unit tests across all research modules; 49 tests newly added for Research 011 (45 core plus four benchmark integrity tests). This demonstrates model internal consistency, not recovered Google coefficients or SERP accuracy.
- **Unresolved:** query rewriting under a trained model, semantic encoder choice/real evaluation, morphology for ko/th/ja, role and negation semantics, stage integration with relevance/reranking, human-labeled independent corpus and latency/throughput measurements.

See RESEARCH_NOTE_011_HYBRID_CANDIDATES_IMPLEMENTATION.md, benchmarks/semantic_011_fixture.json, benchmarks/run_semantic_011.py and BENCHMARK_RESULTS_011.json.

---

## Research 013 — T* / Q* evidence update (2026-11-03)

This appendix is an **evidence correction and hypothesis register**, not new Google algorithm code.

- T* was described as combining **at least** Anchors (source links to target), Body (document terms), and Clicks (historical time before returning to SERP). The cited note does **not** publish an exact-match-anchor-text coefficient or state that C equals public GSC CTR.
- Q* describes document quality/trustworthiness; generally static across queries but can be conditioned on a narrow technical query, including online computation. PageRank contributes to Q*; external DR/DA are not equivalent.
- PXR0356 describes sigmoid curves, thresholds and regressions; PXR0357 describes log-combination of raw signals and monotone orientations. Current Final IR coefficients are undisclosed.
- Navboost is separately described as a query-document interaction table; neither the exact interaction with C nor current 2026 retention is known.
- Google Search Console metrics are external, confounded observations and have property- vs URL-level aggregation rules. Do not infer latent T* or Q* numerical values from them.
- Official Google documentation covers both page-level and site-wide systems; neither "all ranking is domain-level" nor "quality is entirely independent of query" is justified.

Primary pages: PXR0356 pp.1–4: https://www.justice.gov/atr/media/1398871/dl; PXR0357 pp.1–3: https://www.justice.gov/atr/media/1398866/dl. Google sources: https://developers.google.com/search/docs/appearance/ranking-systems-guide, https://developers.google.com/search/docs/fundamentals/creating-helpful-content, https://support.google.com/webmasters/answer/17011364?hl=en.

See RESEARCH_NOTE_013_TOPICALITY_QUALITY.md, TQ_EVIDENCE_REGISTER_013.csv, EXPERIMENT_BLUEPRINT_013_TQ.md, TQ_DIAGNOSTIC_MATRIX_013.csv.

No changes to old benchmark claims, legacy tests, or algorithm modules. The latest implemented reconstruction remains the historical R011 baseline.


---

## Research 013B — Source-audited link mechanisms (2026-11-03)

- Separately inspect **discovery/crawlability**, **query-dependent topical link cues (A within ABC/T*)**, **PageRank-type quality inputs to Q***, **canonical/redirect identity**, and **spam neutralization**. These are research categories not proven disjoint internal Google services.
- HJ Kim PXR0356 p.1 says Anchors is a source page pointing to target; does NOT disclose exact-match anchor text weight. Google's external link best practices explicitly support descriptive link text and surrounding context.
- PXR0356 p.3 and Pandu Nayak PXR0357 p.1 link PageRank to Quality; Google's live guide confirms evolved PageRank remains a core system. Current coefficients unknown.
- 301/308 as legitimate migrations don't intrinsically lose PageRank, while canonical selection can consolidate duplicate link signals. Neither proves ranking transfer for unrelated expired domains or links the spam systems have discounted.
- Google SpamBrain can neutralize artificial links; `rel=sponsored`, `rel=ugc`, `rel=nofollow` are interpreted as hints.
- The weighted-link 'reasonable surfer' patent describes possible methods, not proven 2026 deployment.
- Experimental focus moves to authorized internal-link treatment vs controls, page-level migration correctness and *observational* natural editorial link history.

See RESEARCH_NOTE_013B_LINK_SIGNALS_NEUTRALIZATION.md and LINK_EVIDENCE_REGISTER_013B.csv. PXR sources: https://www.justice.gov/atr/media/1398871/dl, https://www.justice.gov/atr/media/1398866/dl. Public sources: https://developers.google.com/search/docs/appearance/ranking-systems-guide, https://developers.google.com/search/docs/crawling-indexing/links-crawlable, https://developers.google.com/search/docs/essentials/spam-policies, https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls, https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes.

**No new executable factor simulation.** Existing 187 tests are not Google ranking-validation experiments.


---

## Research 014 — Content Warehouse primary-source crosswalk (2026-11-03)

This appendix audits schema descriptions from the leaked 2024 v0.4.0 and **does not change claims about currently deployed 2026 ranking weights**. Independently corroborated *concepts* include:
- Chrome views in a site-level field plus the 2025 US court's discussion of P* popularity drawing in part from Chrome visits and link counts. The court explicitly said the score's construction was not proven.
- Distinct quality and demotion schema fields that mention Qstar, coupled with page- and site-level behavior described by Google and court testimony.
- Site topic focus/radius and embeddings as a historical schema; no proof of a universal off-topic penalty.
- Link pagerankWeight/sourceType/context2 and canonical forwarding as **C-schema** representations, not readable live SEO link-weights.
- Navboost click arrays as stored historical structure; definitions and relevance to GSC CTR not published.
- Explicitly *unused*, *experimental* and *deprecated* attributes: important negative evidence against counting every leaked field as a live factor.

Source-graded register with 65 entries: `CONTENT_WAREHOUSE_FIELD_REGISTER_014.csv`.
Full audit and limits: `RESEARCH_NOTE_014_CONTENT_WAREHOUSE_AUDIT.md` and `EVIDENCE_CROSSWALK_014.md`.

---

## Research 015 — NSR, Q* and Site/Page Quality (2026-11-03)

- Archival NSR `siteChunk` and finer `secondarySiteChunk` are groupings of pages, not a published direct mapping to registrable domains or exact subfolders.
- `siteQualityStddev` measures dispersion of page quality and is explicitly distinguished from `nsrVariance` (prediction uncertainty), not an automatic penalty.
- Page-level `rhubarb`, `predictedDefaultNsr`, `deltaSubchunkAdjustment` and `contentEffort` exist in the archival model. Intermediate `subchunkData` has confidence, type and positive pageWeight but is **not** propagated to ascorer.
- Quality/demotion fields include siteAuthority, lowQuality, scamness, unauthoritativeScore, serpDemotion, anchorMismatchDemotion and clutterScore. Their exact 2026 usage and strength are not public.
- Legacy Panda, emergency overrides, unused and experimental fields are *negative evidence* for blanket field=ranking-signal claims.
- Google's official systems are primarily page-level with site-wide signals, and include separate policy/removal demotions; no Google Q* scalar can be reconstructed from public rank trends.
- Source citations: https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.QualityNsrNsrData.html; https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.QualityNsrPQData.html; https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.QualityNsrPQDataSubchunkData.html; https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.CompressedQualitySignals.html; https://www.justice.gov/atr/media/1398871/dl; https://developers.google.com/search/docs/appearance/ranking-systems-guide.
- Full dossier `RESEARCH_NOTE_015_SITE_QUALITY_NSR_DEMOTIONS.md`; 48-item register `QUALITY_EVIDENCE_REGISTER_015.csv`. No code modifications; previously reported tests not rerun.


---

## Research 016 — Observed public core/spam update outcomes (2026-11-03)

- Verified **10 official update periods 2025–2026** on Google's Status Dashboard. March 2026 spam and core dates are too close for naive individual-cause attribution.
- Extracted **six** dated original public source studies/data-quality disclosures and **16** reported numeric observations, not a synthesized Google factor coefficient.
- March 2026 US YouTube: Amsive/SISTRIX VI −566.9669. May 2026 US YouTube: SISTRIX VI +591.66. Same vendor underlying VI but different windows and potential keyword set.
- SE Ranking's New York 100k-query panel: May Reddit TOP3 organic share 8.56%→10.24%, YouTube 2.50%→2.14%. Top3 share ≠ SISTRIX domain-wide visibility; SERP feature exclusion matters.
- Raptive's >4,000-site publisher network and September 2026 agency GSC cohorts show sample-dependent changes and noncausal quality/demand correlations. No published Q* or Navboost recovered.
- SISTRIX October 2026 methodology warns that deep/Top100 rank coverage and crawling SERP quality changed; interpretation must check source integrity, country/device and update freshness.
- Not every traffic decline is a rank decline; official Google guidance recommends separating traffic, position, demand, site technical issues and core update timing.

Files: `RESEARCH_NOTE_016_PUBLIC_UPDATE_NATURAL_EXPERIMENTS.md`, `OFFICIAL_UPDATE_WINDOWS_016.csv`, `PUBLIC_STUDY_EVIDENCE_016.csv`, `PUBLIC_OBSERVATIONS_016.csv`, `SOURCE_QUALITY_GATES_016.md`, `ROADMAP_SEO_v10.md`.

**No direct public SERP scraping; not a controlled causal experiment; no claims about current Google internal feature values.** All code preserved; old tests not rerun.


---

## Research 017 — Brand vs intent vs source type (2026-11-03)

- Google's November 2025 Search Console branded filter is an AI-assisted **reporting** classification including brand variants/product associations, NOT a ranking factor or a universal Website navigation classifier.
- Google's Quality Rater Guidelines §12.7.3 / §12.7.5 distinguish Website queries, Know/Do and mixed interpretations. Rater labels do not directly cause positions.
- Official ranking explanation says signal emphasis is query-dependent; page-level systems co-exist with site-wide features.
- Ahrefs (~150M US keywords, May 2025) estimates branded **36.9% of unique keyword terms**, **45.7% by estimated search volume**; NOT worldwide Google search census.
- SE Ranking (100k NYC keywords across 20 niches, June 2026) shows Reddit organic TOP3 niche share varying from **1.33% Healthcare** to **18.05% Pets** after May 2026; this is an *organic-slot* study, not click/AI data.
- Ruglas (October 2026, 600 balanced branded queries/12 masked brands/2 markets/3 industries) reports AIO presence and **first-party citation differences by question class**. No iGaming or geo-specific Google web top10 behavior proven by this dataset.
- Not established: any ranking bonus for brand or forum, 2026 P*/Q*/T* coefficients, causal query-dependent domain-selection mechanism, actual localized 1win top10.
- Files: `RESEARCH_NOTE_017_BRAND_INTENT_SOURCE_TYPE.md`, `SOURCE_TYPE_BY_NICHE_017.csv`, `BRAND_INTENT_EVIDENCE_REGISTER_017.csv`, `ILLUSTRATIVE_ASIA_INTENT_QUERIES_017.csv`, `SERP_SOURCE_TYPE_STUDY_PROTOCOL_017.md`, `ROADMAP_SEO_v11.md`.


---

## Research 019 — KR/ID competitor site deep dive (2026-11-03)

**Rank observations:** 10 KR organic results from 2026-10-28, 10 ID organic results from 2026-10-31 in user-provided Ahrefs desktop exports. **Site/content observations:** public fetches 2026-11-03, which must not be read backward to the SERP dates.

- KR has **6 distinct hosts** in the top 10, including **4 different `1win.fyi` language URLs** `/pt/`, `/fr/`, `/es/`, `/ru/`, plus two `1win.io` URLs. Google documents site diversity usually limiting two but allowing exceptions; exact cause unobserved.
- `1win.fyi/ko/` has Korean main content yet is absent in the KR top10 snapshot. This does not mean it is not indexed. Check URL/Google-selected canonical and other ranks before claiming a penalty.
- ID `1win.fyi/indonesia/` is #1 (Ahrefs URL RD 1,528 and Words 662); `1win.co.tz/` #2 (URL RD 1,889 and Words 3,599). Neither URL RD nor word count establishes deterministic order.
- Current `1win.fyi/id/` visibly resolves to `/indonesia/` while current `1win.kr/` visibly resolves to `1winko.co.kr/`; **HTTP code and historic timing are unknown**.
- Multilingual `1win.fyi` pages repeat topical sections and publisher claims, but translations of main content aren't necessarily Google canonical duplicates.
- `1win.co.tz` has English Tanzania-specific content and **15 geo-looking links**, but their influence/ownership and backlink acceptance are unknown.
- Spearman rank~Ahrefs DR: KR −0.397 n10, ID −0.219 n10, not significant or causal; mixed SERP source types and ties invalidate a universal interpretation.
- Independent live HTML head canonical and exact hreflang **could not be inspected**, and no verified dated domain history was obtained.

Artifacts: `RESEARCH_NOTE_019_KR_ID_COMPETITORS.md`, `KR_ID_RANKING_COMPARISON_019.csv`, `KR_ID_PUBLIC_SITE_AUDIT_019.csv`, `RANKING_HYPOTHESES_019.csv`, `ROADMAP_SEO_v13.md`.


---

## Research 020 — Korean Search context and Ahrefs exact-root scope

Four user desktop Google screenshots show RU Google Ads testing views and a signed-in KO ordinary Search view; they do not form a controlled language comparison. Signed-in KO screen showed 1winko.kr #1 for 1win korea while RU preview showed a 1win.fyi Korean signup result #1. 1winko.kr and 1winko.co.kr must remain distinct unless technically mapped. Review query 1win 후기 yielded community/editorial/reputation sources, unlike login query with brand sites and guides. Ahrefs KR Exact root showed 3 queries with latest individual ranks Aug/Oct, not all captured in November. The exact URL history contains 1,827 daily entries with just 3 tracked keywords at last date; no GEO field. No Google weights recovered. Source artifacts: RESEARCH_NOTE_020_KR_SCREENSHOT_AHREFS.md and associated three derived CSVs. Owner-only Search Console performance values were omitted from the public repository.


---

## Research 021 — Direct mathematical evidence for Google signal aggregation (2026-11-03)

**Higher-confidence new finding:** DOJ PXR0357 p.2 (Nayak, Jan 31 2025) says high-level ranking signals are linear combinations of the logs of individual raw signals and designed for monotonic ranking influence. The same original internal debugger displayed top-level scores and a `Final IR` total for the blue-link results. **The coefficients, input definitions and final score combiner are redacted**; the exact 2026 Google formula was NOT reconstructed.

The PXR0357 p.2 RankEmbed dual encoder computes query/document embeddings compared using dot product; this is a learned semantic component, not full rank score. PXR0357 p.3–4 discusses click exposure/position bias and a confidential adjustment. PXR0356 adds hand-calibrated ABC topicality and Q* page/site quality, PageRank, P*/Chrome, sigmoid thresholds, Twiddlers and Tangram search-feature assembly.

The 2025 US federal court opinion pp.147–148 explains quality signal pyramids and cautions that P* derivation from Chrome/anchors remains insufficiently evidenced. On p.162 it quotes older testimony on `RankEmbedBERT` helping long-tail even though Jan 2025 notes describe `RankEmbed` as weaker on tail; do NOT conflate model variants.

**Mathematical limitation:** a rank list is invariant under any strictly increasing transformation of the underlying score; it does not identify scale or proprietary weights. Hidden candidate generation and reranking worsen this problem. Popular 2024 'full Google formula' and 'pencil' toy stage illustrations are **not authenticated official Web Search equations**. Google Cloud custom rank expression docs cover another product.

Files: `RESEARCH_NOTE_021_GOOGLE_SCORING_ARCHITECTURE.md`, `SCORING_EVIDENCE_REGISTER_021.csv`, `SCORING_PIPELINE_MODEL_021.md`, `SCORING_IDENTIFIABILITY_021.md`, `FORMULA_MYTH_AUDIT_021.md`, `ROADMAP_SEO_v15.md`.

Sources: https://www.justice.gov/atr/media/1398866/dl, https://www.justice.gov/atr/media/1398871/dl, https://www.govinfo.gov/content/pkg/USCOURTS-dcd-1_20-cv-03010/pdf/USCOURTS-dcd-1_20-cv-03010-3.pdf, https://searchengineland.com/google-responds-to-leak-documentation-lacks-context-442705. Source audit only; no extra ranking code or tests.


---

## Research 022 — Authenticated patent transformation classes and PXR calibration evidence (2026-11-03)

1. DOJ PXR0356 2025 says most engineer-handcrafted ranking signals undergo fitted **sigmoid or other functions**, **threshold selection**, often **regression**, and curve-fitting at many layers. DOJ PXR0357 says high-level aggregate = linear combination of logarithms of raw signals, monotonic effect designed. No released raw maps or constants.
2. Google-owned patent `US9760641B1` (2012 priority, issued 2017) describes site-seeking query ratio and lower-bound + damped denominator: `max(L,S-T)/(B+U^n)`. It can treat a site as domain, subdomain, or folder. It does not disclose current Q*/P* or siteAuthority and patent example T values are not SEO cutoffs.
3. Google-owned patent `US9189526B1` (2012) includes query-conditioned freshness `S'=S*Q^D` with multiplier able to raise or lower ranking and a tunable sigmoid `raise+magnitude/(1+exp(-slope*(x-mid)))`.
4. Google-owned **local-search** patent `US9262541B2` (2013) includes eligible score demotion `S'=S*DC*DCS` with DCS depending on local-intent sigmoid. Not generalized web spam or country penalty.
5. Google-owned patent `US9195944B1` (2012) describes visit-duration site quality, robust capping, suspicious data filtering and resource-type thresholds; NOT proof of current dwell-time ranking bonus.
6. Google LLC application `US20190155948A1` (2014 priority; **abandoned**) describes conditional selected-subset quality reranking and navigation-sensitive gate; its status excludes a production claim.
7. Google-owned `US8903812B1` has sigmoid fitted video quality, but is **video search** not web ranking.
8. Research papers from Google document **personal-search position/trust bias**, calibration on **sponsored ads**, and model deployment in **YouTube Search**. They must NOT be described as Google Web Search Final IR code.
9. Critically, patents.google.com indexes other companies: `US20110264660A1` and `US20230229710A1` belong to **Microsoft**; `US20260105506A1` belongs to **Airbnb**. Their formulas aren't Google's.
10. These are independently useful *mechanism classes* and boundary tests, not pieces to multiply into the authentic November 2026 Google formula.

Source files: `RESEARCH_NOTE_022_SIGNAL_TRANSFORMS_THRESHOLDS.md`, `TRANSFORM_EVIDENCE_REGISTER_022.csv` (46 entries), `PATENT_PROVENANCE_022.csv` (9 records), `TRANSFORM_MATHEMATICS_022.md`, `PATENT_SCOPE_EXCLUSIONS_022.md`, `ROADMAP_SEO_v16.md`. No code/test execution.


---

## Research 023 — Signal interactions, query-conditioned Q* and memory/generalization (2026-11-03)

The 2025 PXR0356 engineer notes establish that T* topicality uses at least Anchors, Body and historical Clicks and is query-dependent; Q* is generally stable but can incorporate an online query-dependent quality component for specialized queries. They also say PageRank feeds quality. PXR0357 describes Navboost as a query/document history lookup, ML predictions combined with traditional features, high-level log aggregation and a Final IR debug score. Twiddlers rerank selected documents and Tangram ranks search features in separate surface-specific ways.

The 2024 federal court (facts 95–103) provides an independent crucial interaction: QBST and Navboost memorize query/term and query/document history respectively; learned language models generalize to gaps in click data; the learned models **did not replace** traditional systems, but were balanced with them. There is **no disclosed hard threshold for switching from one system to another**. Public Google Search docs acknowledge variable factor emphasis by query and page + site-wide signals, as well as deduplication and site diversity exceptions. Google currently states MUM is **not** used for general ranking, a scope correction to uncritical reading of 2024 lists.

Mathematical constraints: a query-specific ranking inversion is consistent with fixed weights and changed query-document features; it is not proof of changing weights. PageRank inside Q* and anchor links inside T* show a **potential dependency/double-count risk** for simplistic SEO factor sums, but direct numeric shared ancestry is unknown. Historical Clicks C and Navboost must not be equated or separately weighted without a verified mapping. No proprietary coefficient has been obtained.

Artifacts: `RESEARCH_NOTE_023_SIGNAL_INTERACTIONS.md`, `INTERACTION_EVIDENCE_REGISTER_023.csv` (50 statements), `SIGNAL_DEPENDENCY_EDGES_023.csv` (24 entries), `SIGNAL_DEPENDENCY_MODEL_023.md`, `INTERACTION_IDENTIFIABILITY_023.md`, `FALSIFICATION_CHECKLIST_023.md`, `ROADMAP_SEO_v17.md`.

Sources: https://www.justice.gov/atr/media/1398871/dl; https://www.justice.gov/atr/media/1398866/dl; https://caselaw.findlaw.com/court/us-dis-crt-dis-col/116454429.html; https://developers.google.com/search/docs/appearance/ranking-systems-guide; https://www.google.com/search/howsearchworks/how-search-works/ranking-results/. No new executable search engine simulation or unit tests.


---

## Research 024 — Query understanding, candidate retrieval and canonical identity (2026-11-03)

- 2024 antitrust court findings 30–31 document query spelling/synonyms, segmentation, QBST terms and a **multistage candidate reduction** from potentially millions to tens of thousands, then hundreds scored more granularly before roughly ten shown. Order-of-magnitude testimony **not exact current stage sizes**.
- Court fact 95 specifies QBST as a query-term/word-pair memorization system (example White House ↔ 1600 Pennsylvania Avenue), historically trained on about 13 months of user data. It is **not proven to be a separate initial candidate filter**.
- Google official Search Central clearly separates crawl → index → serve; all can fail to include a page. JavaScript rendering and index tiers are upstream facts, not indicators of low final score.
- Canonicalization groups same-main-body duplicates and chooses representative by signals. Google can sometimes show an alternate URL when user context fits; declared rel=canonical is a hint, not law. Strong hints: redirects and rel=canonical; weak: sitemap. Legitimate link consolidation does not imply arbitrary expired-domain link transfer.
- Official RankBrain, BERT, neural matching and passage ranking describe semantic relevance, but documentation does NOT identify their precise current candidate-funnel position.
- Google LLC patent US7840547B1 (priority 2004, granted 2010, expired in patent catalog) describes cached frequent query/subquery rewriting *before backend retrieval*. It is an authentic historic proposal, not deployed 2026 code.
- Observed SERP lacks candidate membership and fine-score values; missing URL does not diagnose Q* or PageRank.
- The 2024 103 MB court PDF screenshot attempt failed with content-length limit; exact court fact numbers were checked against reproduced HTML court judgment rather than claiming PDF visual inspection.

Artifacts: `RESEARCH_NOTE_024_QUERY_CANDIDATE_RETRIEVAL.md`, `RETRIEVAL_EVIDENCE_REGISTER_024.csv` (47 claims), `RETRIEVAL_STAGE_MAP_024.csv` (12 stages), `CANDIDATE_IDENTIFIABILITY_024.md`, `QUERY_REWRITE_PATENT_024.md`, `ROADMAP_SEO_v18.md`.


---

## Research 025 — Late RankBrain, deployed Voice S2R, semantic retrieval vs indexing gates (2026-11-03)

- A DOJ May 2024 closing slide **B-57** quoting Pandu Nayak's trial testimony confirms expensive RankBrain was run only when candidates were reduced to around **20–30** in the described historical serving architecture. This is **not a 2026 universal stage limit** or proof all semantic models operate late.
- Google Research Oct 7, 2025 officially states **Speech-to-Retrieval is deployed live in Google Voice Search** in multiple languages: spoken query audio embedding → candidate similarity search in index → final ranking by other signals. Product scope **voice**, not all typed-text organic Web Search. Benchmark covered 17 languages/26 locales but rollout locales need not match.
- Google Research Li et al 2020 demonstrated lexical+semantic candidate combination improving retrieval **recall** on public TREC; ICLR 2020 retrieval pretraining and June 2025 MUVERA FDE+MIPS candidate search plus original multi-vector rerank are **research-only for general Web Search deployment claims**.
- Google Search Central technical requirements/access/200/indexable content indicate **eligibility but not indexing**. Official noindex guidance states robots.txt disallow may prevent Google seeing noindex; URL can still be indexed by externally linked URL alone. Policy, canonical, soft 404 and duplicate omissions are not all low final rank scores.
- Mathematical set inclusion: untruncated union of lexical+semantic sets cannot reduce recall, but truncation to a fixed top k may reduce recall if fusion bad. Expensive late ranker cannot rescue a document absent from its candidates (unless alternate retrieval path adds it).
- **No confidence is assigned to any live November 2026 typed-text Google Web candidate retrieval composition or current RankBrain processing k**.

Artifacts: `RESEARCH_NOTE_025_CANDIDATE_FILTERING_SEMANTIC_RETRIEVAL.md`, `CANDIDATE_EVIDENCE_REGISTER_025.csv` (59 claims), `CANDIDATE_SOURCE_PROVENANCE_025.csv` (12 sources), `RETRIEVAL_STAGE_MODEL_025.csv` (11 entries), `CANDIDATE_RECALL_MATH_025.md`, `INDEX_ELIGIBILITY_DIAGNOSTIC_025.md`, `ROADMAP_SEO_v19.md`.

Primary DOI/product links: https://www.justice.gov/d9/2024-05/421633.pdf; https://research.google/blog/speech-to-retrieval-s2r-a-new-approach-to-voice-search/; https://research.google/pubs/leveraging-semantic-and-lexical-matching-to-improve-the-recall-of-retrieval-systems-a-hybrid-approach/; https://research.google/blog/muvera-making-multi-vector-retrieval-as-fast-as-single-vector-search/; https://developers.google.com/search/docs/crawling-indexing/block-indexing; https://developers.google.com/search/docs/essentials/technical. Analytic only; old code/tests unchanged.


---

## Research 026 — Search stage economics and query-data dependencies (2026-11-03)

- 2026-02-12 Jeff Dean interview: Google Search's broad-to-narrow candidate cascade of lightweight early matching followed by expensive processing. "About 30,000" was spoken as an **illustrative approximate size**, NOT a recovered 2026 fixed stage threshold.
- Historical 2024 court evidence for candidate reduction and late costly RankBrain remains independently valuable, not a synchronized same-version production graph.
- Google Research ICTIR 2022 retrieval-conditioned reranking and external SIGIR 2022 RankFlow study support **general information-retrieval** mechanisms; neither proves Google's current Web training or serving implementation.
- CMA 2025 final decision §§5.194–5.198 records user/query data implications for crawl prioritization, index inclusion/tiering and query understanding. Its cited "approximately 82% of ranking impact" describes the subset of components in a historical **data-reduction experiment**, not a behavioral-weight share.
- Strong theoretical constraint: expensive late ranking cannot score a relevant document that is absent from its candidate input unless another path reintroduces it. Candidate availability and serving constraints are distinct from final ranking.
- **Not recovered:** Google 2026 Web candidate populations, thresholds, architecture timing, model parameters, index scores, or the causal meaning of any SERP inversion.

Files: [R026](RESEARCH_NOTE_026_STAGE_ECONOMICS_USER_DATA.md), [evidence](EVIDENCE_REGISTER_026_027.csv), [Roadmap v20](ROADMAP_SEO_v20.md).

## Research 027 — Index canonical, alternate names and serving-time deduplication (2026-11-03)

- Current Search Central: canonical choice clusters identical/very similar primary content; owner hint not mandatory; different-language **main body** normally prevents treating two translated pages as duplicate content merely because of a shared template. Search can show a noncanonical URL when more suitable for user context.
- Leaked Content Warehouse schema (source grade C) separately documents `IndexingDocjoinerServingTimeClusterId`: examples translated or paginated docs retained for search yet co-clustered for serving by reason type. Its `dupsComputedAlternateNames` and `webmasterAlternateNames` fields describe localized URL substitution. **Presence in leaked schema is not proof of active 2026 Google Web usage or a blanket rule suppressing translations.**
- Current Google redirect documentation acknowledges source/destination alternate names and conditional display of an old redirected URL after the new one has been indexed. Gary Illyes's Aug 2026 comments (secondary reporting) are consistent with conditional alternate-name behavior.
- Site Diversity usually limits repeated same-site top-result listings to two **with explicit exceptions**; multi-URL same-host KR snapshot in R019 does not uniquely identify the cause or deny serving clustering.
- Google-owned patent US8868559B2 historically proposes duplicate representative selection via query-independent scoring, not a deployed 2026 formula.
- Separate: (1) HTTP/redirect identities, (2) index-time duplicate/canonical clusters, (3) localized alternate URL choice, (4) serving-time dedup and same-site diversity.
- **Unresolved:** exact production serving-cluster semantics, canonical reassignment timing, case-specific ranking vs alternate URL display, 2026 deployed patent/code.

Files: [R027](RESEARCH_NOTE_027_CANONICAL_SERVING_IDENTITY.md), [evidence](EVIDENCE_REGISTER_026_027.csv), [wiki](wiki/README.md).


---

## Research 028 — Temporal document identity, repurposed domain signals and historic links (2026-11-03)

- Google LLC **US7346839B2** (priority 2003; granted 2008) proposes *history-aware scoring*: inception, substantive content change, link source/lifespan/velocity, anchors and topic shifts. It explicitly discusses a domain expiring and a new owner changing focus, and proposes inferring a focus-change date to **ignore/discount pre-change links/anchor text**. This is **documented patent proposal**, not authenticated 2026 Web deployment or automatic 100% reset.
- Related Google-owned **US7797316B2** describes deriving freshness of a target document from freshness of referring documents and link existence dates. Historical architecture example only.
- Directly inspected 2024 published **Content Warehouse API leak mirror**: `AnchorsAnchor.creationDate`, `deletionDate`, `sourceType`, `pagerankWeight`, `expired`, `originalTargetDocid` and `forwardingTypes`; plus `QualityTimebasedLastSignificantUpdate.date/source/adjustmentInfo`. Provenance grade C: **field existence/commentary != actual feature use/current ranking weight**. Secondary iPullRank analysis also discusses `bylineDate`, `syntacticDate`, `semanticDate`, `RegistrationInfo`, `hostAge`; unsupported: generic sandbox or automatic expired-link zeroing.
- Google current site move docs: relevant 301+one-to-one migrations facilitate signal reassignment over subsequent crawls; redirect retention generally >=1 year; mass irrelevant redirect may yield soft 404. Redirect source may be an alternate name and sometimes show after destination indexed. This does **not** guarantee signal acquisition from unrelated expired domains.
- Current spam docs define **expired domain abuse** as manipulative repurposing with low-value content, including gambling content on former school domain. Legitimate user-first repurposing is explicitly not categorically forbidden.
- Google crawling/recrawl docs support variable crawl demand and lack of instant or guaranteed index processing; a timeline must separate publication, fetch, canonical choice, source-link recrawl, ranking-system update and SERP observations.
- Independent observational data (2026 study, 224 mostly idle domains with Semrush metrics) and a 2020 one-redirect anecdote **do not** identify Google link weights, causes of age effects or durable transfer.
- Google 2026 core/spam update dates are available from the Search Status Dashboard as potential event confounders, not proven ranking-change causes for one site.
- Main working target: distinguish **legitimate identity transfer** from **historical off-topic link devaluation** and **processing lags**, using observable URL/site/link histories rather than a universal domain-age factor.

Artifacts: [Research R028](RESEARCH_NOTE_028_TEMPORAL_HISTORY_SIGNALS.md), [25-evidence register](EVIDENCE_REGISTER_028.csv), [diagnostic hypotheses](TEMPORAL_IDENTITY_DIAGNOSTIC_028.csv), [prospective protocol](EXPERIMENT_PROTOCOL_028_TEMPORAL.md), [Roadmap v21](ROADMAP_SEO_v21.md), [temporal wiki](wiki/TEMPORAL_SIGNAL_LIFECYCLE.md).

No new empirical Google Search experiment, weights, production code or company-private raw data. Earlier 187 synthetic tests were **not rerun**.


---

## Research 029 — Query-dependent signal interactions and identifiability (2026-11-03)

**New distinction:** `interaction` could mean (a) two features share upstream data, (b) a feature value varies by query, (c) a nonlinear conditional transform/gate, (d) candidate or serving suppression, or (e) a true causal nonadditive joint treatment effect. The SERP alone does not distinguish them.

- DOJ PXR0356 (H.J. Kim, 2025-02-18): Anchors, Body and historical Clicks contribute to T* topicality; PageRank feeds Q* quality; Q* mostly stable but may be query-conditioned for specialized intent. Clicks and anchors may share data lineage with other signal families but **exact numeric ancestry unknown**. Engineers fit nonlinear transforms/thresholds and regressions; not public 2026 values.
- DOJ PXR0357 (Pandu Nayak, 2025-01-31): Navboost QD lookup split by location/device (13 month training/lookup window **as of 2025**); RankEmbed dual encoder; traditional plus learned features; top-level log-signal aggregation, Final IR in internal debugger; Twiddlers re-rank. 2026 live scoring equations undisclosed.
- Nayak also describes an early link-exposure/click metric biased by **SERP position**, with correction details redacted; **GSC CTR is not Navboost**. Joachims et al. WSDM 2017 develops unbiased LTR corrections in a non-Google-specific research setting.
- Patents US9189526B1 (query-conditioned freshness) and US9760641B1 (site-seeking ratio) are **historical proposed transformations**, not known contemporary Web Search code.
- Controlled vendor cases: SearchPilot Sep 2026 +18% organic PLP sessions after relevant brand PDP internal links; Aug 2020 +25% combined category sessions with inter-level links; Jan 2022 −16% organic sessions on a media template after removing numbers from titles. These are **vendor-published, local traffic effects**, not precise Google signal measurements and not independently replicated in KR/ID/PH.
- Mathematical result: fixed query-independent weights + changing query-dependent **relevance values** can invert ranks. Likewise a monotone score transform leaves ranks unchanged. Only a suitably designed multi-arm trial can identify a **joint intervention effect on a defined observed outcome scale**, not proprietary `T*×Q*`.
- A two-factor content × internal link experiment needs explicit network-interference analysis, since changing a link affects both donor and linked pages and may spill into controls; small low-power or migrated cohorts cannot support causal interaction claims.

**Status:** source-forensic R029 complete; deployed 2026 interactions and causal mechanisms unresolved. No actual new experiment or hidden weights.

Artifacts: [R029 note](RESEARCH_NOTE_029_QUERY_CONDITIONED_SIGNAL_INTERACTIONS.md), [29-evidence register](EVIDENCE_REGISTER_029.csv), [hypothesis matrix](HYPOTHESIS_MATRIX_029.csv), [identifiability](MODEL_IDENTIFIABILITY_029.md), [pre-registered study draft](EXPERIMENT_PROTOCOL_029_FACTORIAL.md), [Roadmap v22](ROADMAP_SEO_v22.md), [wiki](wiki/QUERY_DEPENDENT_SIGNALS.md).


---

## Research 030 — Unified SERP diagnostic mechanism map (2026-11-03)

- **25 mechanisms across five diagnostic layers:** crawl/index, URL identity, query candidates, ranking, serving/measurement. Layer ordering is a *diagnostic abstraction*, not Google’s actual call graph.
- **28 cross-note reconciliations:** indexed is not ranked; alternate URL is not independent canonical; translated index docs and serving clusters differ; 301 transfer differs from repurposed expired-domain history; clicks are position-biased; T*/Q* graph ancestry does not reveal weights; patents and leaked fields are not live deployment evidence; source-grade is separate from causal confidence.
- **16 explicit decision rules:** match exact query, country, device, date and URL; verify index/canonical; inspect intent/source types and competition; stop claiming hidden candidates/quality scores from one SERP.
- **30-field observation contract:** GSC averages/anonymization, vendor measurement time, censored rank, owner-only canonical, changes and GEO/device data distinct.
- **Wiki v1 navigation:** Russian practical diagnosis, GSC/Ahrefs metrics, glossary, research lineage and case report template. Previous wiki "current" pointers corrected.

Sources checked: [Google technical requirements](https://developers.google.com/search/docs/essentials/technical), [Search architecture](https://developers.google.com/search/docs/fundamentals/how-search-works), [canonical](https://developers.google.com/search/docs/crawling-indexing/canonicalization), [redirect aliases](https://developers.google.com/search/docs/crawling-indexing/301-redirects), [ranking systems](https://developers.google.com/search/docs/appearance/ranking-systems-guide), [GSC privacy](https://developers.google.com/search/blog/2022/10/performance-data-deep-dive), [traffic drops](https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops); archived original-source citations remain in R001–R029.

No real-world ranking experiment, current Google score recovery or private SEO exports used. [R030](RESEARCH_NOTE_030_UNIFIED_DIAGNOSTIC_FRAMEWORK.md), [mechanism registry](MECHANISM_REGISTRY_030.csv), [wiki](wiki/README.md), [Roadmap v23](ROADMAP_SEO_v23.md).


---

## R031 — Validation of OUR diagnostic policy, not Google (2026-11-03)

- A dependency-free [JavaScript classifier](implementations/serp_triage_031.mjs) was authored from R030's 16 decision families. Output maintains explicit `hiddenStage: unknown`, `hiddenGoogleScore: null` and `causalClaim: false` on every branch.
- **32 synthetic cases** cover missing metadata, vendor stale measurements, owner-only GSC canonical, 301 identity, indexed-but-not-top100, GSC anonymization, traffic-versus-position differences, links without rank lift, simultaneous changes, algorithm-update timing and site diversity.
- All 32 cases passed the in-process V8 check using the function serialized into the source file. A [Node test harness](tests/test_serp_triage_031.mjs) includes 5 additional invariants; a Node test command is documented. This is rule-consistency evidence only, not measured accuracy against Google.
- Known limitation: single primary branch loses secondary simultaneous explanations; raw upstream trend fields are *assumed* not computed from source measurements.
- R032 must acquire independent authorized evidence before any claim of predictive diagnostic accuracy.

[Research R031](RESEARCH_NOTE_031_DIAGNOSTIC_VALIDATION.md) · [fixtures](fixtures/triage_scenarios_031.json) · [Roadmap v24](ROADMAP_SEO_v24.md) · [wiki](wiki/DIAGNOSTIC_VALIDATION_031.md).


---

## R032 Phase A — Real historical vendor SERP audit (2026-11-03)

Four privately provided Ahrefs SERP Overview files for distinct GEOs were parsed. Export date **2026-11-03** is not the actual measurement date: BD **2026-10-26**, KR **2026-10-28**, PH **2026-10-29**, ID **2026-10-31**. Across files there were **44 rows: 40 Organic, 4 People also ask**. In PH organic row positions were **1,3–11** and only 9 organic entries had numeric position ≤10. KR repeated exact-host multiplicities were **[4,2]**, BD **[2]**, PH **[2]**, ID **[]**.

The four snapshots lack proven **device, language, sign-in/search mode** and own-property Google-selected canonical/index details. All therefore **fail strict R031 D00** for a causal/comparative ranking diagnosis. Their structural observations remain valid as vendor-export properties; this motivates a new instrument-quality layer separate from Google's ranking mechanism guesses.

A Python **UTF-16 tab-separated** safe parser was implemented and **10 synthetic unit tests passed**, including date integrity, feature rows, duplicate hosts, no raw URL leaks and unknown-stage abstention. Private raw files were not committed. This is **not** 2026 Google hidden-score accuracy.

[R032 report](RESEARCH_NOTE_032_VENDOR_OBSERVATIONAL_AUDIT.md) · [aggregate JSON](R032_VENDOR_SNAPSHOT_SUMMARY.json) · [Roadmap v25](ROADMAP_SEO_v25.md) · [wiki](wiki/REAL_SERP_OBSERVATIONS_032.md).


---

## R033 — Theory gap audit: applicability of signals and source types (2026-11-03)

R001–R032 included broad accounts of PageRank, T*/Q*, Navboost, candidate retrieval, domain history, canonical/alternate names, source types and case measurement. The largest remaining theoretical opportunity is **modeling the scopes and eligibility boundaries** where those signal families apply, not inventing another Google score.

**10 gaps prioritized: P0** site/section quality inheritance, link neutralization vs penalties, brand navigational/entity intent, multilingual geo matching; **P1** content originality, SERP source-type mix, independent quality recovery clocks, reviews system language scope; **P2** AI Mode/Overviews query fan-out and Page Experience.

**Newly strengthened primary-source facts:**
- Google Nov 2024 states substantially independent sections may be ranked independently without necessarily being penalized (site reputation policy related but separate mechanism).
- Google Aug 2026 and the updated 2026 spam policy distinguish site reputation manual-action effects between searchers within and outside EEA; page quality inheritance is a general presumption with possible independent section categorization. The categorization itself is **not a ranking demotion**, nor a complete loss of all previous signals.
- Google spam updates distinguish neutralization of link credit from penalties or quality broad reassessment; old gains need not return when spam link credit ceases.
- Google can detect page language independently of hreflang and present translated results; exact language display is not equal to content language or selected canonical.
- Reviews System is language-scoped, and its documented list does not include some Asian GEO languages.
- AI Mode/AI Overviews query fan-out is a distinct product surface, not an automatic description of classic ten-blue-link candidate retrieval.

**Status:** documentary *gap audit*, not proof of 2026 internal algorithm weights or tests on real user data. Owner-data collection for R032 Phase B is paused at the user's request.

[Full audit](RESEARCH_NOTE_033_THEORY_GAP_AUDIT.md) · [10-gap register](THEORY_GAP_REGISTER_033.csv) · [Roadmap v26](ROADMAP_SEO_v26.md) · [Wiki](wiki/THEORY_GAPS_033.md).


---

## Research R034 — Site quality inheritance vs independent section grouping (2026-11-03)

**New highest-confidence public fact:** Google 2026 site reputation policy states a **general presumption** that individual pages (including new pages) reflect the overall quality of other pages on the domain. A section's classification as separate can remove that presumption, but **does not instantly remove all parent signals**, and Google says the classification **is not itself a ranking signal**. This is a qualitative statement, not a published numerical site-authority formula.

Google's 2024 official announcement separately explains non-punitive independent/starkly-different subsection handling. From **2026-08-30**, direct consequences of **site reputation manual actions only** vary by *searcher location*: affected content outside the EEA subject to manual impact; inside EEA not directly subject to manual impact but may over time be evaluated independently. The distinction is not a universal anti-spam geo exemption.

**2024 leaked NSR schema v0.4.0** shows primary `siteChunk` (mostly HOST_LEVEL_V3), optional granular `secondarySiteChunk`, `nsrdataFromFallbackPatternKey`, `site2vecEmbedding`, `nsrEpoch`, and page-level `deltaSubchunkAdjustment`. These support multi-level grouping *as a documented architecture concept* but do **not** establish a contemporary link to site reputation section classification or active Q* scoring.

**Cross-system non-equivalence:** site names operate at domain/subdomain (not folder) display level; Site Diversity generally groups subdomain+root with exceptions; canonical groups document duplicates; independent policy sections can lie within a host; quality NSR chunks are archival schema. No one-to-one mapping established.

**Independent observations:** SISTRIX 2024 publisher section-level visibility losses around Nov manual actions, and Glenn Gabe/Search Engine Land earlier reports of independent section losses, are compatible with section segmentation but **not causal traces, hidden weights or verified Search Console manual actions for each site**.

**Status:** documentary R034 completed; no live Google 2026 score/segmentation algorithm, no experiments or new user data. Next P0: R035 (link-credit neutralization vs enforcement).

[R034 detailed note](RESEARCH_NOTE_034_SITE_SECTION_IDENTITY_INHERITANCE.md) · [24 evidence entries](EVIDENCE_REGISTER_034.csv) · [hypothesis matrix](HYPOTHESIS_MATRIX_034.csv) · [wiki](wiki/SITE_SECTION_QUALITY_034.md) · [Roadmap v27](ROADMAP_SEO_v27.md).


---

## R035 — Link-credit nullification vs anti-spam sanctions and quality loss (2026-11-03)

**New central distinction:** link equity can stop contributing **without an extra negative domain-level penalty**. Google 2022 SpamBrain rollout describes neutralizing unnatural links and detecting both link buying and **sites used for passing outbound links**. The current spam-update help says old artificial benefits may **not** be regained merely by cleanup. Not a proof that every visibility loss is spam.

Six non-exclusive visible-loss classes: (N) neutralized artificial link credit; (A) automatic anti-spam classification; (M) manual action confirmed in owner's Search Console; (Q) broader core/quality re-evaluation; (S) independent section quality/parent-signal applicability (R034); (I) URL and canonical/redirect history (R027–R028).

Historical **Penguin 4.0 (2016)** was described as granular and faster than earlier periodic updates, but cannot be promoted to a total 2026 anti-spam pipeline contract. The 2024 archived **Content Warehouse AnchorsAnchor/Anchors** fields represent potential link source, PageRank weight, temporal and forwarding/dropped metadata, not live spam trust or PageRank values. The historical 2003-priority patent on domain topic changes remains *proposed only*.

Independent source validation:
- Ahrefs 2021 disavow/undo of 3476 links on 3 pages showed uneven drops/rebounds; this is a *voluntary disavow intervention*, not re-acceptance of manipulative links Google independently suppressed.
- Ahrefs Jan 2025, 1m high-volume US SERPs, Spearman ρ≈0.255 on RD/rank; *correlation, not 25.5% ranking influence or applicable to Asian brand queries*.
- SISTRIX Dec 2022 vendor visibility declines overlap helpful-content rollout, prohibiting strict SpamBrain cause inference.

**Owner-visible negative evidence limitation:** Empty GSC Manual Actions means no active *manual* action for verified property; it does not eliminate automatic spam, link neutrality, core quality, or redirects. Routine disavow is not advised; Google restricts cases to substantial artificial links with manual action or credible risk.

**No live spam credit acceptance, current Google weights, or causal 2026 classification restored. No new user data.**

[R035 detailed](RESEARCH_NOTE_035_LINK_NEUTRALIZATION_ENFORCEMENT.md) · [32 claims](EVIDENCE_REGISTER_035.csv) · [12 hypotheses](HYPOTHESIS_MATRIX_035.csv) · [wiki](wiki/LINK_NEUTRALIZATION_PENALTIES_035.md) · [Roadmap v28](ROADMAP_SEO_v28.md).


---

## R036 — Brand entity vs site destination vs query task and display layers (2026-11-03)

**Core distinction:** Brand name, recognized entity, **specific website**, first-party ownership, searcher's actual intent, ranked document and SERP presentation **are different analytical objects**. A branded query is not necessarily a navigational query. Google Search Console's 2025 branded filter (available to eligible sites from March 2026) explicitly has **no effect on ranking**.

**Google-owned patent US9760641B1:** historical proposed method distinguishes **unique site-seeking queries** from **unique queries that lead users to choose content from the site**, describing ratio/threshold/damping variants. Destination navigation may be inferred from relative selection share. Patent does **not** authenticate a 2026 site authority or Navboost formula; vendor raw brand demand/DR/CTR cannot be substituted into the patent's unique-query terms.

**EMD:** Google officially says words in domain can help relevance but its **Exact Match Domain System** limits over-credit to exact query-match names. Same spelling as brand does **not** establish official ownership or a universal brand ranking boost.

**Google's differing visible products:** Site Name from WebSite/home and external refs is a *display* label, domain/subdomain only; sitelinks are algorithmic shortcuts conditioned on internal links and query; Knowledge Graph identifies entities and can link websites; Organization markup can help presentation. None proves that a displayed "official" title/link has higher hidden Q* or that an unrelated brand-named site is legitimately first party.

**Intent/source matrix:** `brand` head, `brand+country`, `brand login`, `brand app`, `brand review`, `brand alternative` and script variants imply distinct plausible tasks and possible source type mixes; no fixed organic slot quotas disclosed. Our historic R019 one-query KR/ID vendor snapshots show different mixes but cannot reveal causal scoring.

**Continuity with prior work:** Historical 2025 DOJ ABC/T*/Q*, Navboost and RankEmbed, R017 source mix, R024 query rewrite and R029 query-conditioned feature values remain separate from a hypothetical brand boost. Rank reversal between intent classes does not prove changed weights.

**Status:** sourced theory; no real experiments, new user data, active Google 2026 navigational thresholds, query-to-brand mappings or hidden score values.

[R036 full study](RESEARCH_NOTE_036_BRAND_NAVIGATIONAL_SITE_IDENTITY.md) · [35 claims](EVIDENCE_REGISTER_036.csv) · [10 query classes](QUERY_INTENT_SOURCE_MATRIX_036.csv) · [14 hypotheses](HYPOTHESIS_MATRIX_036.csv) · [Wiki](wiki/BRAND_NAVIGATIONAL_INTENT_036.md) · [Roadmap v29](ROADMAP_SEO_v29.md).


---

## R037 — Multi-lingual GEO search and document identity (2026-11-03)

The query language, searcher country, UI language, main-body content language, intended URL locale, Google-selected canonical/alternate identity and displayed result language are **separate variables**. An English URL appearing high in a Korean SERP is not evidence that Google Web penalizes Korean.

- Language is **algorithmically detected** and not read directly from hreflang/HTML lang. Hreflang is reciprocal alternate mapping. x-default is fallback, not rank multiplier.
- Full translation of main body alone does not make documents duplicates merely because layout is identical. Same-language regional near duplicates can be clustered; canonical representative and served alternate may differ.
- Actual country ccTLD signals are often strong but non-deterministic; .io and several others treated generic. Server IP/local currency/local links can affect regional interpretation but no weights published.
- Locale-adaptive content on one URL can be hidden when Googlebot crawls from US without Accept-Language; geo-distributed crawling does not ensure full variant discovery.
- Google Translated Results may translate snippets/on-click original views without creating separately indexed translated URLs. GSC can report these as Search Appearance.
- Google country-domain search-website redirects toward google.com (2025) do not erase publisher ccTLD geographic associations.
- Independent MRL 2024 and EMNLP 2025 language-bias/retriever-reranker studies concern general multilingual IR, **not a proven Google Web rank formula**.
- The 14-market code reference distinguishes en-KR vs ko-KR and warns that internal Sri Lanka abbreviation SL should map to ISO LK and si-LK, while sl is Slovenian.

**Evidence:** 32 records, 14 GEO examples, 12 interpretive scenarios, 12 hypotheses. No private data collected; R032 Phase B paused.

[R037](RESEARCH_NOTE_037_MULTILINGUAL_GEO_SERVING.md) · [code matrix](ASIA_LOCALE_CODE_MATRIX_037.csv) · [wiki](wiki/LANGUAGE_GEO_SEARCH_037.md) · [Roadmap v30](ROADMAP_SEO_v30.md).


---

## R038 — Source-graded original content and incremental value (2026-11-03)

**New distinction:** Originality, information gain, trust, effort, task relevance and document length are **not one score**. Google's 2026-10-05 help guide says there is **no preferred word count**; main content can be functional tools, interactive pages, research or user contributions, not only text. It uses rater dimensions Effort, Originality, Talent/skill and Accuracy; E-E-A-T is not a specific ranking factor, and rater data does not directly rank individual sites.

**Original reporting systems** exist in Google's current ranking guide; passage ranking helps understand relevant paragraphs, not reward length. The former separate Helpful Content System was incorporated into core ranking in March 2024.

**Archive v0.4.0 (2024):** `QualityNsrPQData.contentEffort` described as LLM-based effort estimation for article pages. Already noted in R014; do not infer deployed 2026 use or mathematical connection to E-E-A-T. Other PQ signals such as `rhubarb` and `predictedDefaultNsr` are representations, not recovered Q*.

**Google patent US11354342B2**, priority 2018-10-18, grant 2022-06-07, proposes *session-conditioned information gain relative to previously-viewed content*. It is **not** a universal novelty index, not production evidence and not an additive content factor derived from word count.

**Policies:** Google's scaled content abuse, thin affiliation, scraping and doorway rules differ. AI text and affiliate links are not inherently prohibited, while large low-value paraphrase/templated networks intended to manipulate rankings can violate policy. Relevance and truthfulness remain independently important.

**Independent intervention:** SearchPilot 2024 retailer controlled test removing category SEO text: reported significant **mobile organic traffic gain** and negligible desktop effect; hypothesis of scrolling UX was unverified and traffic effect mixes rank and CTR. No universal content deletion rule follows.

36 evidence records, 12 value dimensions, 14 illustrative page cases and 14 hypotheses archived. **No private user data collected.** Next R039: SERP composition/source types.

[Full R038](RESEARCH_NOTE_038_CONTENT_ORIGINALITY_VALUE.md) · [Evidence](EVIDENCE_REGISTER_038.csv) · [Value dimensions](CONTENT_VALUE_DIMENSIONS_038.csv) · [Wiki](wiki/CONTENT_VALUE_ORIGINALITY_038.md) · [Roadmap v31](ROADMAP_SEO_v31.md).


---

## R039 — Composition of Google results, source-type eligibility, measurement semantics (2026-11-03)

**Strongest new source-backed finding:** Google Search Console measures **search result elements**, which may contain multiple links at **one position**, rather than simple 10 enumerated blue links. Ads and purely query-refinement widgets don't necessarily occupy an organic position; People Also Ask link impression can require expanding, while expansion isn't a website click. Google AI Overview links share one containing position; AI Mode follow-ups count as new queries. Property topmost position vs URL-level visibility have different aggregation denominators.

**Known serving mechanisms:** Site Diversity usually limits upper results per site but has relevancy and subdomain exceptions; featured snippet dedup removes duplicate same-page ordinary listing in first SERP; canonical and site identity can cause alternate display. These are **not** recoverable score penalties from one rank chart.

**2026 feature measurement updates:** June 3 Search Console generative AI reports, global by **Aug 31**; July 7 platform properties for Instagram/TikTok/X/YouTube; September 24 separate multimodal Search reports; April 30 Preferred Sources global all-language news choices. These changes expose **new measurement dimensions and user-selected source preferences**, not a published universal social-source ranking bonus.

**Eligibility vs score:** Google forum features use genuine DiscussionForumPosting UGC; Video mode (Dec 2023 rule) requires video to be main content; structured rich enhancement removal in June 2025 explicitly did **not** change page ranking. Display and CTR changes can occur with unchanged rank.

**Independent evidence:** Pew Research 900 US adults March 2025, published July 22: clicked ordinary link on **8%** of AI-summary visits vs **15%** of visits without; **1%** visited a link in the AI summary. Different intents and March browsing vs April reconstructed SERPs **confound causality**. Academic WWW2010 xQuAD and 2022 retrieval diversity research illustrate aspect coverage; not Google's deployed source slot quotas.

**Original project integrity:** Earlier R032 archive includes 10 Organic + 4 People Also Ask rows in PH vendor snapshot, demonstrating flat CSV row counts are not GSC organic positions. R039 accesses **no new private files**, and publishes no domain-specific SERP or account metrics. No Google 2026 source selection formula recovered.

Artifacts: 38 cited items, 18 surface types, 22 metric traps, 16 hypotheses, Russian wiki. Next R040: independent time clocks of signal lifecycle and recovery.

[R039](RESEARCH_NOTE_039_SERP_COMPOSITION_SOURCE_TYPES.md) · [source register](EVIDENCE_REGISTER_039.csv) · [surface taxonomy](SERP_SURFACE_TAXONOMY_039.csv) · [wiki](wiki/SERP_SOURCE_MIX_039.md) · [Roadmap v32](ROADMAP_SEO_v32.md).


---

## Research R040 — Asynchronous signal lifecycles and timing pitfalls (2026-11-03)

R028 studied temporal URL identity, links and patents. **R040's new focus:** timing of **edit, discovery, Googlebot HTTP fetch, JavaScript render, document indexing, canonical selection, donor link fetch/credit, site-wide quality learning, algorithm deployment, query serving, GSC event aggregation/reporting**. These are separate processes, sometimes parallel. No observed single rank-change time identifies a hidden Google re-evaluation event or its cause.

**Specific primary-source discoveries:**
- The [Google HTTP status guide](https://developers.google.com/crawling/docs/troubleshooting/http-status-codes) explicitly allows **Google Search URL signal recalculation on `304 Not Modified`** while original content is reused; content unchanged ≠ all factors unchanged. Which signals change remains unknown.
- [Google GSC URL Inspection](https://support.google.com/webmasters/answer/9012289): **Live Test** cannot predict Google-selected canonical or confirm indexed version; indexed result is separate. Indexable != ranking eligibility certainty.
- [Crawl schedule](https://developers.google.com/crawling/docs/about-crawling) varies widely, from minutes for news to month for rarely changed pages; [recrawl requests](https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl) days/weeks and not guaranteed. Generic [Indexing API](https://developers.google.com/search/apis/indexing-api/v3/using-api) only for JobPosting/BroadcastEvent.
- [Canonical fixes](https://developers.google.com/search/docs/crawling-indexing/canonicalization-troubleshooting) may leave duplicates clustered for **up to two weeks**; a local purpose-specific figure, **not universal SEO recalc deadline**.
- [Site moves](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes): weeks for small/medium, per-URL old/new processing, links outside site recrawled independently; 301 kept **at least 1 year** as maintenance recommendation, not recovery timer.
- [Core update guidance](https://developers.google.com/search/docs/appearance/core-updates): site improvements days to months, smaller unannounced updates; wait **≥1 full week after major rollout completes** before *analytical comparison*, not for mandated rank rebound.
- [Spam update help](https://developers.google.com/search/docs/appearance/spam-updates): automated compliance learning months, but artificial link credit benefit removed by neutralization **cannot simply reappear**.
- Latest completed 2026 Ranking incident [September spam update](https://status.search.google.com/incidents/XhUDXP7A67iHCD2kmbVu): Sept 24 to Oct 8 global all-language rollout; **not site treatment timestamp**.
- [GSC Performance freshness](https://support.google.com/webmasters/answer/17011364): newest metrics may be **preliminary**; unavailable values sometimes export as zero, **not evidence of real zero impressions**.

**Method:** model a partial dependency order, not a single `total latency = sum of all stage times` formula. Observed SERP change from two snapshots is interval-censored (under comparability/stability assumptions), not a recovered Q*, link score or SpamBrain update timestamp. User-provided current empirical ground truth is intentionally deferred.

**Artifacts:** 43 evidence entries, 14 clock types, 25 myth corrections, 16 hypothetical cases, 16 hypotheses. No private user data accessed.

[R040 full note](RESEARCH_NOTE_040_ASYNCHRONOUS_SIGNAL_CLOCKS.md) · [evidence](EVIDENCE_REGISTER_040.csv) · [clocks](TEMPORAL_CLOCKS_040.csv) · [wiki](wiki/TEMPORAL_GOOGLE_CLOCKS_040.md) · [Roadmap v33](ROADMAP_SEO_v33.md).


---

## R041 — Reviews System vs user reviews and rich star display (2026-11-03)

**New sourced separation:** Google Reviews System (official docs last updated 2025-12-10) assesses publisher-authored editorial standalone reviews of things including businesses/services/media, comparisons and recommendation lists, **not visitor UGC reviews in product/service comment sections** as a direct target. "First-party" is authored by the independent publisher, **not necessarily brand owner**. System is mostly page-level, possibly sitewide for large review-content portfolios; no numeric threshold.

**Eleven named languages:** English, Spanish, German, French, Italian, Vietnamese, Indonesian, Russian, Dutch, Portuguese and Polish. Korean/Japanese/Thai absent, but general Search ranking functions still operate in those languages; English aimed at KR may be in English scope **without evidence of rank superiority**.

**Different surfaces:** Review System rank quality, Review/AggregateRating rich star markup, and Product editorial pros/cons have **different purposes and language eligibility**. Product pros/cons **supports Japanese/Turkish**, unlike named Reviews System. Organization/LocalBusiness self-controlled stars ineligible, including widgets, but official 2019 Google FAQ says no manual action merely for self-serving stars. Product rich-result content guidelines exclude gambling-related promotion; not ordinary organic indexing.

**Historical / recovery:** Google 2023 April broadened beyond products; Nov 2023 said future improvements would be regular without periodic announcements. SISTRIX Nov 2023 vendor panel had **overlapping core and reviews updates**, so no sole-cause attribution possible. Reviews may recover after quality improvement, not guaranteed timeframe. Authentic firsthand evidence, measurements, trade-offs and alternatives prioritized over word count; affiliate links alone not violation.

**Evidence:** 34 source-graded items, 14 Asia GEO-language rows, 12 content classes, 18 cases, 16 hypotheses; no real 2026 system feature vectors or new private user data.

[R041 full](RESEARCH_NOTE_041_REVIEWS_SYSTEM_SCOPE_AND_RICH_RESULTS.md) · [Evidences](EVIDENCE_REGISTER_041.csv) · [GEO matrix](ASIA_REVIEWS_LANGUAGE_SCOPE_041.csv) · [Wiki](wiki/REVIEWS_SYSTEM_041.md) · [Roadmap v34](ROADMAP_SEO_v34.md).


---

## R043 — Page Experience, mobile-first content eligibility and CWV measurement (2026-11-04)

**User-requested scope correction:** AI Search **R042 deferred, not completed**, because present work is classic organic Google Web ranking. Proceeded directly to **R043**. Next is **R044 theory audit**, not AI research. Historical R042 references in older roadmap releases are kept as historical proposals, not current tasks.

**Separate two mechanisms:** A URL can be too fragile to **fetch/render/index/understand** its essential content (mobile parity, click-only JS, no anchors, blocked assets, age-check redirects), which is *not* just a small page-experience feature. On correctly indexed URLs, **Core Web Vitals are used** in ranking systems, but **no single Page Experience score** exists and perfect metrics alone don't guarantee rank: relevance and content usefulness can dominate.

**Current CWV:** real-user **p75** LCP ≤2.5s, INP ≤200ms, CLS ≤0.1; FID replaced March 12 2024. CrUX rolling prior 28d / URL-or-origin and PSI mixed field+lab; GSC groups related indexed URLs, CWV based on **actual URL not canonical**, and no data ≠ fast or slow. Lighthouse 100 isn't Google score.

**Mobile-first:** Google uses mobile content for indexing/ranking and finished shift to Googlebot Smartphone for Web Search after July 5 2024. Source HTML and rendered smartphone DOM need equivalent main body, links, metadata, robots and structured data. Main body not dependent on click/swipe/tap or user session.

**Google JS/WRS:** crawl/render/index stages, evergreen Chromium, stateless cookies/storage, JS cache, network/permission limitations. Real `<a href>` links are crawlable; onclick-only links unreliable. Server-rendered/static pages can simplify crawler visibility, but **no documented framework-based ranking bonus**.

**New 2026 URL byte boundary:** Googlebot's individual URL fetch maximum **2MB including response headers** (Google 2026-03-31, correction 2026-10-29); PDF 64MB; external JS/CSS each have own resource limit. Content after 2MB cutoff ignored, page not automatically rejected. This is a **fetch truncation**, not a separate page-size rank penalty.

**Interstitial nuance:** Mandatory age checks, including example casino, exempt from generic intrusive interstitial guidance, but redirecting every URL to one gate may prevent specific URL content indexing. Human laws still apply. Performance optimization LCP/INP/CLS remains useful independently of indexability and may help conversion.

**Independent SearchPilot Dec 2025** retailer SEO split test removing heavy expert-video review carousel showed +4.1% organic traffic on branded category PLPs, follow-up class PLPs inconclusive; not a CWV-only intervention and no performance-ranking coefficient isolated.

**Evidence:** 43 entries, 7 measurement rows, 20 synthetic rendering cases, 13 technical priorities, 20 hypotheses. No private user data or actual production website modifications.

[Research R043](RESEARCH_NOTE_043_PAGE_EXPERIENCE_CWV_RENDERING.md) · [Evidence](EVIDENCE_REGISTER_043.csv) · [CWV tools](CWV_MEASUREMENT_MATRIX_043.csv) · [Priority triage](SEO_TECHNICAL_PRIORITY_043.csv) · [Wiki](wiki/PAGE_EXPERIENCE_RENDERING_043.md) · [Roadmap v35](ROADMAP_SEO_v35.md).


---

## R044 — Cumulative global evidence audit and limits of ranking reconstruction (2026-11-04)

**Central verdict:** This project reconstructs a **defensible diagnostic mechanism map**, not Google's proprietary live 2026 ranking formula. Official product docs establish many behaviors and system families; 2024/2025 first-hand court exhibits establish *dated* technical signal names and some dependency relationships; 2024 leaked Content Warehouse model pages establish field labels only; patents show historical proposals; independent experiments demonstrate local outcomes only. **None exposes current candidate-stage membership, per-URL effective Google link credit, T*/Q*/Navboost values, complete weight vectors or 2026 final ranking order.**

**Audit scope:** pre-R044 309 files / 319 Git tree entries, 42 Research Notes (R002–R041 plus R013B, R043), 25 named R030 mechanism classes, 28 prior R030 contradiction reconciliations, 24 evidence registers, 11 explanatory prototype implementation files / 12 test files. Counting files/tests is not claiming Google model validation.

**R033 gap status:** nine of ten theorized issues covered by R034–R041 and R043, AI-related R042 **deferred explicitly** because user does not pursue AI Search. Covered ≠ deployed behavior or empirically calibrated effects. Source-grade, date/product scope, causality and observability must be separate dimensions.

**Recurring high-risk overclaims corrected:**
- Redirect/canonical representative ≠ full link-credit preservation. Ahrefs RD ≠ Google accepted PageRank.
- GSC CTR ≠ Navboost. Public top10 omission can't reveal candidate vs ranking vs serving stage.
- Content Warehouse `contentEffort` (already in R014, revisited R038) not confirmed 2026 Google score; patent Information Gain describes context-relative novelty, not live universal freshness.
- Named Reviews System vs ratings stars and Product pros/cons feature have different purpose/language eligibility; English in KR no general Google bonus.
- Parent SERP elements vs child links/GSC impressions and vendor ordinals don't share one universal rank unit.
- Smartphone rendering/main content / crawl links / Googlebot URL byte limit affect **availability/indexability**, separately from the modest/conditional possible effect of CWV on correctly indexed pages.
- Rank changes during Google updates are not proof of Google penalty or phase timestamp; link neutralization may remove prior artificial credit nonrecoverably.

**Remaining unknowns:** 17 active classic Web research questions in [remaining gaps](UNRESOLVED_GAPS_044.csv); one user-deferred AI topic. Real data independent diagnostic calibration (R032 Phase B) remains paused. Next potential theory-only R045 = readable Russian junior/middle **guide integrating findings and stop rules**, not another speculative factor list.

[R044 global report](RESEARCH_NOTE_044_GLOBAL_EVIDENCE_AUDIT.md) · [35 verdicts](KNOWLEDGE_VERDICTS_044.csv) · [25 mechanism crosswalk](MECHANISM_COVERAGE_044.csv) · [28 reconciliations](RECONCILIATION_LEDGER_044.csv) · [R033 gap resolution](R033_GAP_RESOLUTION_044.csv) · [Russian wiki](wiki/GLOBAL_THEORY_AUDIT_044.md) · [Roadmap v36](ROADMAP_SEO_v36.md).


---

## R045 — Russian SEO Handbook / practical diagnostics, as of 2026-11-04

**16 teaching chapters and seven synthetic cases** bring together the documented external Search stages, mobile-first and WRS, canonical/redirect identity, query semantics and source classes, source-graded Q*/T*/PageRank/Navboost boundaries, spam and reviews, GSC feature positions, CWV field vs lab, independent Google processing clocks, and a five-gate stop-rule diagnosis.

**Training:** [Main handbook](HANDBOOK_045_GOOGLE_SEARCH_SEO_RU.md) · [One-page checklist](SEO_DIAGNOSTIC_CHECKLIST_045.md) · [Case report template](SEO_CASE_TEMPLATE_045.md) · [Quiz 24 answered questions](SEO_TRAINING_QUIZ_045.md) · [16 sessions](LEARNING_PATH_045.csv) · [26 evidence-to-action records](EVIDENCE_TO_ACTION_045.csv) · [10-minute sheet](SEO_HANDOUT_045.md) · [Wiki](wiki/SEO_JUNIOR_MIDDLE_HANDBOOK_045.md).

**Epistemic limit:** No current ranking weights, real-Google validation or independent empirical user test. Training quiz pass thresholds are team-made and not standardized. 2024/2025 historical engineer/court testimony remains dated, not proven exact 2026 runtime. **R042 AI Search remains deferred/uncompleted; R032 Phase B paused.** [Roadmap v37](ROADMAP_SEO_v37.md) · [R045 synthesis](RESEARCH_NOTE_045_TRAINING_SYNTHESIS.md).


---

## R046 — Middle+/Senior implementation strategy, not unverified hacking (2026-11-04)

[Russian Senior SEO Playbook](wiki/SENIOR_SEO_PLAYBOOK_046.md) provides **14 precisely-scoped deployable interventions** covering query/intent splitting, index canonical identity and real 301 migrations, competitor/cannibalization diagnosis, editorial internal links, independent original data, GEO/localization, title snippets/site names, transparent publisher identity, earned editorial citations, site section coherence, URL-index portfolio cleanups, mobile JS access and controlled test methodology.

Every scheme has **entry trigger, specific change, expected observable result, stop/rollback condition and uncertainty statement**. Machine-readable companions: [14 scheme register](SCHEME_REGISTER_046.csv), [14 experiments](EXPERIMENT_BACKLOG_046.csv), [12 implementation risks](SCHEME_RISK_REGISTER_046.csv). [R046 note](RESEARCH_NOTE_046_IMPLEMENTABLE_SEO_SCHEMES.md) and [Roadmap v38](ROADMAP_SEO_v38.md).

**Crucial limitation:** the guide does **not** recover production Google scores, guarantee top-one, test actual private sites or endorse paid link/PBN/expired-domain ranking exploitation, fake official identity or spam. User's R042 AI Search deferred; R032 Phase B paused. Numerical pilot sizes (2–5 contextual links, 10/10 matched pages, 28-day baseline) are analyst experiment-design conventions, **not Google ranking thresholds**.


---

## R048 — Which mechanism each SEO direction may affect, rather than fabricated Google factor weights (2026-11-04)

**18 research directions (4 R047 gray-tactic subjects + 14 new independent subjects)** map to **96 explicit mechanism edges**, source grade, relationship class (input/eligibility/serving/measurement/policy), observable proxy and forbidden inference.

**Original 4:**
1. PBN attempts PageRank M014 and historic ABC Anchors M012, while anti-spam M023 can neutralize credit. Vendor RD M024 != Google accepted credit; no known link count→rank formula.
2. Expired domains may involve historic-topic M018, canonical M005, real 301 M006, alternate displayed URL M007/M020, PageRank M014 *conditional*, and M023 expired-domain spam policy. Historic age patent != deployed age bonus.
3. Behavioral manipulation cites historic M015 Navboost and M012 ABC Clicks, but M024/M025 metrics are not Google click logs; no synthetic click effect proven and machine-generated traffic violates policy.
4. Official-source impersonation confounds query M008, SERP M020/M021/M022, automated site name X29 and human CTR M025. Displayed name doesn't prove affiliation; deception is not endorsed.

**14 additions:** canonical/redirect identity, real internal navigation links, original content and semantic intent coverage, geo/language, site/section evaluation, SERP snippets/site diversity, Googlebot/mobile WRS indexability, CWV, query freshness and processing clocks, programmatic site portfolio, earned editorial citations, review systems, genuine brand demand, and competitive search intelligence.

**Critical:** X26–X34 are **our analytic topic IDs** from current Google documentation, not recovered internal signal names. 25 false claims rejected and 15 hypothetical multi-mechanism cases labeled as *synthetic*. Nothing was empirically deployed, no user private data accessed.

[R048 Wiki](wiki/DIRECTION_SIGNAL_MAP_048.md) · [96 edges](DIRECTION_MECHANISM_EDGES_048.csv) · [18 directions](DIRECTION_PORTFOLIO_048.csv) · [25 rejected factor claims](FALSE_FACTOR_CLAIMS_048.csv) · [15 hypothetical cases](CROSS_MECHANISM_CASES_048.csv) · [R048 notes](RESEARCH_NOTE_048_DIRECTION_SIGNAL_MAPPING.md) · [Roadmap v40](ROADMAP_SEO_v40.md).

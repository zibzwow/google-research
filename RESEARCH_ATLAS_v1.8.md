# Google Search Reconstruction — Research Atlas v1.8

Date: 2026-11-03
Status: source-grounded research inventory, updated through Research 007; not a production architecture specification.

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

## Research 007 — Temporal integration of indexing and link signals

- **Linked modules:** fingerprints and complete-link duplicate clustering (006), canonical/redirect identity (005), link-graph projection (005), and classical PageRank proxy (004).
- **Input:** timestamped, potentially partial observed batches of HTTP status, HTML, externally rendered HTML, canonical hints, and supplied hyperlinks.
- **Document lifecycle:** B changing primary content can split an A+B cluster. A later 301 of A → B can remap historic permanent redirect aliases.
- **Output:** per-URL last crawl timestamp, fingerprints, cluster membership, aliases, projected graph, normalized synthetic PageRank, and event log.
- **Source grounding:** Google's public canonicalization, JavaScript indexing, crawling and migration documentation plus historical SimHash research. See `RESEARCH_NOTE_007_INDEXING_PIPELINE_LIFECYCLE.md`.
- **Evidence boundary:** the interface is supported by public behavior, but internal Google thresholds, representative weights, graph math, storage and time-to-index are unknown.
- **Verification:** 61/61 local unit tests across Research 003–007.

| ID | Research component | Interface | Evidence |
|---|---|---|---|
| GSR-007-01 | Observation ledger | URL → last observed status and timestamp | A for external recrawling; internal ledger E |
| GSR-007-02 | Primary content fingerprint | HTML → SHA-256/SimHash | A for primary content, B-historical for SimHash, D-local for code |
| GSR-007-03 | Duplicate clustering | Fingerprints → equivalence groups | A for groups, E for actual algorithm |
| GSR-007-04 | Canonical identity | Cluster + hints + 301 → representative | A for public signals, E for scoring |
| GSR-007-05 | Link projection | Aliases + links → graph | A for consolidation outcome, E for math |
| GSR-007-06 | PageRank proxy | Graph → normalized scores | A for PageRank's relevance, D-local for algorithm |

Next research: 008 — asynchronous crawling, rendering and indexing freshness.

## Research 008 — Crawling, Rendering & Index Freshness (2026-11-03)

Core finding: a document can change on the origin server without its newest version yet having been fetched, rendered or processed by a search engine. These distinct clocks must be modeled separately.

Interfaces:
- DISCOVERY-008: discovered URLs, sitemap seeds, fetched and rendered anchors, redirect destinations.
- SCHEDULER-008: a fictional crawl budget and per-host capacity; supplied toy demand priority.
- FETCH-008: robot allowance and simulated HTTP statuses 200, 304, 301/302/308, 404, 429, 503.
- RENDER-008: capacity-limited queue, supplied rendered HTML, late noindex and link extraction.
- INDEX-008: forward only last processed documents into the Research 007 fingerprint, duplicate, canonical and link graph model.

All delays, intervals, weights, host caps, and 503 backoff in this experiment are invented. No network fetch, JavaScript execution, full robots.txt parsing, Google Search Console integration or real indexed timing data.

Sources and evidence grades: RESEARCH_NOTE_008_CRAWLING_RENDERING_FRESHNESS.md, EVIDENCE_REGISTER_008.csv.
Implementation: implementations/crawl_render_008.py; tests: tests/test_crawl_render_008.py.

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

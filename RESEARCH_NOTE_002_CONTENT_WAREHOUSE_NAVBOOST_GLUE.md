# Google Search Reconstruction — Research Note 002

**Subject:** Content Warehouse, Navboost, Glue, ABC / T*, Q*, PageRank, RankEmbed, Twiddlers and ranking-signal processing  
**Version:** 1.0  
**Compiled:** 2026-11-03  
**Scope:** Publicly available documentation and court-published material. This is NOT Google's source code or a verified description of its present-day production configuration.

## Executive result

This investigation substantially upgrades the evidence base for the system-level reconstruction. Two published, redacted 2025 interview summaries with Google engineers directly describe signal families, how signals are aggregated, query-document click information, quality, rank embedding, and reranking. A September 2025 court opinion independently describes Glue and Navboost data. The 2024 Content Warehouse documentation remains useful principally as a **data-schema map**, NOT as a published scoring algorithm.

Key distinction: a stored feature, a raw signal, a top-level signal, a model, an interaction log and a stage of the serving pipeline are different kinds of objects. Never combine them into a flat list of 'ranking factors'.

## Evidence grading

- **A:** Official Google documentation explicitly describes current/general behavior.
- **B:** Court opinion, publicly filed witness material or published record of a conversation with an identified Google engineer. For interview *notes*, B means a named-source account in a filed document, **not** a verbatim authenticated recording of each statement.
- **C:** Leaked schema (if independently verified) or detailed expert study of it. The latter is noted **C/secondary** when raw schema has not been independently obtained and hashed.
- **D:** Reproducible controlled experiment (none carried out in this note).
- **E:** Inference / working hypothesis.

Evidence grade is distinct from (1) confidence in *interpretation*, (2) evidence for *deployment in November 2026*, and (3) confidence in *causality*.

## Primary sources, precise identifiers

| ID | Date of underlying material | Source | Specific pages | Link |
|---|---|---|---|---|
| DOJ-NAYAK-2025 | 2025-01-31 | Trial Exhibit PXR0357, redacted summary of call with Pandu Nayak | pp. 1–4 | https://www.justice.gov/atr/media/1398866/dl |
| DOJ-KIM-2025 | 2025-02-18 | Trial Exhibit PXR0356, redacted summary of call with Hyung-Jin Kim | pp. 1–5 | https://www.justice.gov/atr/media/1398871/dl |
| COURT-REMEDY-2025 | 2025-09-02 | US v. Google, ECF 1436, redacted remedies opinion | court pp. 137–154, especially printed p. 153 (PDF p. 157) | https://www.courthousenews.com/wp-content/uploads/2025/09/judge-amit-mehta-google-search-monopoly-remedy-ruling.pdf |
| COURT-LIABILITY-2024 | 2024-08-05 | US v. Google, liability opinion | Findings of Fact § on user-side data / Navboost | https://appliedantitrust.com/16_foreclosure/cases_doj/google_DOJ2020/1_ddc/liability/google_ddc_opinion2024_08_05.pdf |
| DOJ-2016-GLUE | underlying newsletter from 2016, displayed in 2024 trial demonstrative | DOJ closing deck (2016 Google newsletter UPX0262 reproduced at slide B-125) | B-125 | https://www.justice.gov/d9/2024-05/421633.pdf |
| GOOGLE-RANKING | periodically updated | Google Search Central, ranking systems guide | sections on PageRank, Neural Matching etc. | https://developers.google.com/search/docs/appearance/ranking-systems-guide |

## Secondary sources for Content Warehouse schema

| ID | Source | Notes | Link |
|---|---|---|---|
| LEAK-IPULLRANK-2024 | Mike King, 2024-05-27 technical analysis | Reports module and attribute names; useful screenshots; commentary includes hypotheses that are not separately confirmed | https://ipullrank.com/google-algo-leak |
| LEAK-SEL-2024 | Search Engine Land analysis of original documents | Field descriptions and interpretation; not a direct local copy of the schema | https://searchengineland.com/unpacking-googles-massive-search-documentation-leak-442716 |
| LEAK-EXPLORER | Missing Intent searchable leak attribute index | Third-party explorer; needs source/version/hash verification | https://missingintent.com/signal-explorer?q=navboost |
| LEAK-CONFIRM | Ars Technica's report of Google confirming authenticity to The Verge | Authentication of the *document collection*, not evidence that every field was actively used | https://arstechnica.com/gadgets/2024/06/google-accidentally-published-internal-search-documentation-to-github/ |

**Provenance restriction:** This investigation has not downloaded a verifiable original package of the Content Warehouse schema; therefore no schema feature in the next table is yet rated B or identified as an empirically established, currently active ranking factor. Note also that Google Cloud's public **Document AI Warehouse API** is not, by itself, the leaked Google Search internal Content Warehouse schema.

## 1. Court-grounded system & signal register

| ID | Name / unit type | What is actually supported | Evidence | Not established |
|---|---|---|---|---|
| SIG-001 | Raw signals — inputs | More than 100 raw signals; signals can combine into top-level signals | B DOJ-NAYAK-2025 p.1 | Full set, availability, 2026 count |
| SIG-002 | Top-level signals — aggregation layer | Top-level signals are combinations of raw signals; summary discusses linear combinations of logarithms of individual raw signals | B DOJ-NAYAK-2025 pp.1–2 | Coefficients, completeness, whether every score uses same transformation |
| SIG-003 | Final IR — score | Internal debugger displayed per-result top-level scores and a combined 'Final IR' score for blue links | B DOJ-NAYAK-2025 p.1 | Exact combination, weights and code |
| SIG-004 | ABC — signal family | Anchors (source links), Body (document terms), Clicks (behavior/history) identified as fundamental signals | B DOJ-KIM-2025 p.1 | Universal weights, exhaustive inputs |
| SIG-005 | T* / Topicality — query relevance | A query-dependent relevance/topicality score combines at least ABC | B DOJ-KIM-2025 pp.1–2 | Formula, interaction with every model |
| SIG-006 | Q* / Quality — quality score | Document/page quality; often site-level and relatively static, sometimes query-dependent | B DOJ-KIM-2025 pp.2–3; DOJ-NAYAK-2025 p.1 | Direct equivalence to any 3rd-party DR/DA metric |
| SIG-007 | PageRank — quality input | Still feeds into page quality; engineer summarized relation to distance from a known good source | B DOJ-KIM-2025 p.3; A GOOGLE-RANKING | 1998 iteration as current implementation |
| SIG-008 | Navboost — query/document interaction | Query-to-document lookup / memorization using click-query data, segmented by device/location, 13-month historical window in 2025 summary | B DOJ-NAYAK-2025 pp.1,3; COURT-REMEDY-2025 p.153 | 2026 retention; simple CTR = ranking; click-spam effectiveness |
| SIG-009 | Glue — interaction dataset / generalization | Broad query + SERP + feature + interaction records; extends beyond web links and includes Navboost information | B COURT-REMEDY-2025 p.153; DOJ-2016-GLUE B-125 | Whether it alone is a single post-ranking module; precise current deployment |
| SIG-010 | Twiddlers — reranking functions | Rerank an already selected set of results | B DOJ-NAYAK-2025 p.1 | All named twiddler implementations and ordering |
| SIG-011 | RankEmbed — learned signal/model | Dual-encoder query/document representation with dot-product scoring, used for matching/retrieval/ranking | B DOJ-NAYAK-2025 p.2 | Exact parameters, training recipe, 2026 version |
| SIG-012 | DeepRank and eDeepRank — ML representations | DeepRank/BERT ML signals coexist with traditional signals; eDeepRank discussed as decomposing ML signals for transparency | B DOJ-NAYAK-2025 p.2; DOJ-KIM-2025 p.3 | Exact live model lineage |
| SIG-013 | Tangram/Tetris — search feature arrangement | Engineer identified work to apply search principles across SERP features | B DOJ-KIM-2025 p.4 | Precise logic / relationship with Glue |
| SIG-014 | Position bias correction — interaction measurement | Historical uncorrected ratios were biased by rank position; engineers adjusted metrics to address bias | B DOJ-NAYAK-2025 p.4 | Particular corrected equation |

### Interpretation details

**SIG-002: Aggregation.** The Nayak interview notes state that *top-level signals* are a linear combination of the logs of individual raw signals; this provides a plausible mathematical **pattern**, not a universal published Google ranking equation. Do not assume every type of ranking score follows that form.

**SIG-004/005: ABC and T*.** The Kim document presents anchors, body and clicks as the key family for topicality. It does NOT imply a single globally shared A+B+C sum, nor that click count is directly equal to relevance.

**SIG-006/007: Q* and PageRank.** Q* is a quality construct, often broadly stable across queries, with exceptions. PageRank contributes to quality; the engineer described it in relation to a good-source distance. It is not a guarantee that the public PageRank equation was deployed as written.

**SIG-008: Navboost.** The Nayak notes describe query-document lookup counts/frequencies and 13 months of historical data. Independent court findings also call it a memorization system. Behavioral observations require debiasing, particularly for rank position. This is not proof of any feasible manipulation technique.

**SIG-009: Glue.** The September 2025 judicial description calls Glue a 'super query log' containing query text/language/location/device; links and features rendered; interactions such as clicks and hovers; and query interpretation metadata. A 2016 Google newsletter reproduced in a public DOJ slide deck characterizes it as extending Navboost to all types of search results. This is evidence for wider *data coverage*, not a fully disclosed runtime execution plan.

**SIG-011: RankEmbed.** The 2025 notes describe a dual encoder and dot-product similarity. The court's 2025 opinion separately describes RankEmbedBERT and human rater scores. The notation 'LLM' used in the interview summary should not be read as proof that every historical model was a contemporary generative LLM.

## 2. Content Warehouse schema entries — provisional

The following are **names and descriptions reported by third-party inspections** of the 2024 leaked API documentation. They should remain labeled **C/secondary** until the original schema package is independently retrieved, versioned and hashed.

| Field / item | Reported parent module | Reported semantics | Linked system hypothesis | Evidence | Limit |
|---|---|---|---|---|---|
| `siteAuthority` | `CompressedQualitySignals` | Converted from `quality_nsr.SiteAuthority`, applied in Qstar | SIG-006 Q* | C/secondary LEAK-IPULLRANK-2024 and LEAK-EXPLORER | Field existence ≠ known formula/weight |
| `unauthoritativeScore` | `CompressedQualitySignals` | Described as one web page quality signal | SIG-006 Q* | C/secondary LEAK-EXPLORER | No verified usage or calibration |
| `homepagePagerankNs` | `PerDocData` | PageRank measure of homepage copied from homepage doc field | SIG-007 link/quality | C/secondary LEAK-EXPLORER | Relationship to present ranking unknown |
| `hostAge` | `PerDocData` | Earliest first-seen date of pages at host/domain; description mentions fresh-spam sandbox in serving twiddler | SIG-010 / quality | C/secondary LEAK-SEL-2024 | Does NOT prove generic age bonus |
| `goodClicks` | `QualityNavboostCrapsCrapsClickSignals` | Named click field | SIG-008 Navboost | C/secondary LEAK-EXPLORER | Operational definition unknown |
| `badClicks` | `QualityNavboostCrapsCrapsClickSignals` | Named click field | SIG-008 Navboost | C/secondary LEAK-EXPLORER | Not necessarily immediate bounce |
| `lastLongestClicks` | `QualityNavboostCrapsCrapsClickSignals` | Named click field | SIG-008 Navboost | C/secondary LEAK-EXPLORER | Specific aggregation unknown |
| `smallPersonalSite` | `QualityNsrNsrData` | Third-party explorer reports small personal site promotion score | SIG-006 / possible promotions | C/secondary LEAK-EXPLORER | Not necessarily active 2026 |

The name `Craps` should be treated as a schema/module identifier, *not* a fully decoded acronym or a standalone ranking algorithm. Claims about exact definitions of 'good clicks', 'bad clicks' or scoring should await direct field-level technical documentation.

## 3. Hypothesized logical architecture (not Google's confirmed serving topology)

```text
[DOCUMENT SIDE]                    [QUERY / INTERACTION SIDE]
 URL discovery -> crawl             query -> interpretation / expansion
        |                              |
 render -> canonical clustering    candidate retrieval / neural matching
        |                              |
 document content + link graph         +
        |                       [query-document match]
        v                              |
   PageRank? --> Q* quality      ABC/T* topicality
        |                              |
        +-----------+------------------+
                    |
            Navboost QD lookup? <------ aggregated query-document interactions
                    |
            top-level signals
                    |
               Final IR score
                    |
          selected blue links
                    |
           Twiddler reranking?
                    |
            SERP composition  <------- feature/vertical selection (Tangram?)
                    |
                rendered SERP
                    |
       interactions -> Glue / Navboost-derived data
```

Question marks are intentional: published records support the named functions and broad roles but not every directed edge, execution stage, or online/offline timing. A system may compute inputs asynchronously or at serving time; some layers operate concurrently.

## 4. Explicit uncertainties and contradictions

1. Is Q* per-page, per-site, per-topic, or multi-granularity? The interview summaries indicate page/document quality with a substantial site-level component. The precise vector remains undisclosed.
2. Is Glue only user-interaction logging, or also a set of features consumed at runtime? Court testimony associates Glue with both data and models; avoid equating logging storage with a single ranker.
3. Can raw schema entries be safely mapped to their runtime consumers? `siteAuthority` is described as applied in Qstar, but that does not expose scoring or present-day enablement.
4. Do some query/document signals live outside the inverted index? The Kim notes distinguish inverted content index, side tables, and query-time computation.
5. Is 'Final IR' the final visible SERP position? No: the same evidence describes later reranking and the placement of non-blue-link features.
6. What changed after 2025? No inspected source here independently establishes the exact live November 2026 configuration.
7. How are position, device, locality and query frequency biases corrected in click-derived signals? Documented concern; correction functions redacted.

## 5. Engineering-ready contracts for reconstruction

These are our **proposed experimental representations**, not leaked Google types:

```text
DocumentRecord { doc_id, canonical_cluster, text_features, anchor_features,
                 site_context, quality_signals, link_graph_refs, timestamps }
QueryContext { query, normalized_query, language, geo, device, timestamp }
InteractionAggregate { query_key, doc_id, geo, device, observations,
                       exposure_context, lookback_window }
SignalResult { name, raw_value, transformed_value, provenance, confidence }
RankedResult { doc_id, topicality_score?, quality_score?, navboost_score?,
               final_ir_score?, rerank_reason?, visible_position? }
```

A future implementation must preserve `raw_value` versus `transformed_value` and distinguish **unknown** from **zero**. Explanations should log both model provenance and evidence grade.

## 6. Research backlog (ordered)

1. **CW-PROVENANCE:** Locate an original or reliably archived `google_api_content_warehouse` package, record version, license, SHA-256 and exact attribute paths; do not assume a secondary explorer is authoritative.
2. **SIG-MATH:** Extract every non-redacted statement about aggregation curves, logarithms, transforms and sigmoid thresholds; document what can and cannot be concluded mathematically.
3. **NAVBOOST-SCHEMA:** Reconstruct plausible QD storage / query-key / device / geo segmentation schema and document sources for each edge. No actual private click logs necessary.
4. **GLUE-SERVING:** Differentiate logging, features, models and SERP composition. Trace 2016 UPX0262 against 2025 court description.
5. **QSTAR-DETAILS:** Inspect `CompressedQualitySignals`, `quality_nsr`, PageRank and trust inputs once raw schemas are validated.
6. **SCORE-TRACE:** Build a transparent synthetic debug trace with raw, top-level, Final IR and reranked positions. Test architecture consistency, not Google ranking accuracy.
7. **TIMELINE:** Maintain explicit source/pipeline version dates; distinguish described 2016, 2024, 2025 behavior from unverified 2026 status.

## Conclusions

- We now have evidence for several **distinct levels of ranking processing** (raw signals, aggregated top-level signals, final blue-link IR scores, and reranking). The exact implementation remains redacted.
- Navboost's existence and query/document interaction role are **court-grounded**. Glue's wider SERP interaction/logging role is **court-grounded**. Their complete models are not disclosed.
- Content Warehouse is best used as a **schema crosswalk** alongside primary trial material. Unverified named fields are not automatically 'Google ranking factors'.
- We should reconstruct signal interfaces and explainability first, not invent ranking weights.

## Change log

- 2026-11-03: Research Note 002 v1.0 — reviewed DOJ PXR0356 / PXR0357, 2025 remedies opinion, 2016 Glue newsletter excerpt, and secondary Content Warehouse field indexes.

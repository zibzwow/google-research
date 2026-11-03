# Research 015 — Site Quality, NSR, Q* and Demotion Architecture

Date: **2026-11-03**  
Status: **forensic public-source analysis**, not access to live Google scoring systems or a measured SEO intervention. No new executable Google-reconstruction models.
Mission: separate **page-level quality**, **site/group quality**, **intermediate subchunk scoring**, **Q* inputs**, and **distinct demotion mechanisms**; identify legitimate observable hypotheses for SEO decisions.

## Executive findings

1. The 2024 archived `QualityNsrNsrData` data model has **primary `siteChunk` and optional finer `secondarySiteChunk`**, not a guarantee that registered domain, hostname and URL path are interchangeable units of quality. In most cases siteChunk corresponds to a HOST_LEVEL_V3 grouping; documentation explicitly acknowledges exceptions based on page markup. Neither the grouping algorithm nor exact live assignment is public.
2. Site quality has **multiple stored measurements**: `nsr`, content-based `chardEncoded` and `tofu`, `siteQualityStddev`, `priorAdjustedNsr`, `nsrVariance`, `siteLinkIn`, `clutterScore`, `site2vecEmbedding`. Their coexistence does not mean all are independently weighted live ranking factors.
3. **Crucial statistical distinction:** `siteQualityStddev` is a measure of spread of PAGE-quality judgments within a site; by contrast the schema contrasts `nsrVariance` as prediction uncertainty/error of NSR. Neither should be casually used as an actual penalty on heterogeneous websites.
4. Page-level `QualityNsrPQData` has **`rhubarb` and `unversionedRhubarb` URL deltas, `predictedDefaultNsr`, `deltaSubchunkAdjustment` and `contentEffort`**. This allows a richer *hypothesis*: site-group and page-specific quality components may interact. It does **not** prove a formula of siteScore + URLScore or a modern signed coefficient.
5. The original `QualityNsrPQDataSubchunkData` schema specifies **`confidence`, `deltaNsr`, `pageWeight` (positive) and `type`** such as `ymyl_health`. **It explicitly says these intermediate records are not propagated to ascorer.** The associated page-level `deltaSubchunkAdjustment` is a different field and may be an output of the aggregation.
6. The `CompressedQualitySignals` archival model describes **per-document compressed data available for preliminary scoring** in Mustang/TeraGoogle. Some fields, such as `siteAuthority`, `lowQuality`, `scamness`, `unauthoritativeScore`, `serpDemotion`, link/EMD/Panda-related corrections, are described as Q* quality or quality-adjustment inputs. That is strong *schema provenance*, NOT public proof of current deployment or weights.
7. `QualityNsrNsrData.clutterScore` has a direct archived description: **a site-level delta in Q* for distracting resources**. This is particularly valuable negative-quality evidence; however it doesn't tell us what exactly triggers it, how it is weighted, or whether the same signal persists in November 2026.
8. **Important counterexamples:** `versionedData` exists for experimenting with next NSR versions; `nsrOverrideBid` is an **emergency override**; `experimentalQstarDeltaSignal` explicitly isn't propagated to shards; `pairwiseqScoringData` is deprecated and unused; the Panda named system is retired as a *separate* system. Do not count these as independent active factors.

## Evidence classification

- **A-official**: current Google Search Central/public status dashboard statement of search policy/behavior. It does not expose Q* formula.
- **B-2025**: public DOJ exhibit PXR0356, 2025-02-18, *notes of discussion* with H.J. Kim, partially redacted. Direct description of Q* importance and mostly query-stable quality, sometimes query-conditioned; PageRank as input.
- **C-schema**: archived `google_api_content_warehouse` version 0.4.0, 2024; technical descriptions/field presence do not establish their 2026 live ranking usage.
- **C-experiment/legacy/negative**: documentation that explicitly limits serving availability/current use; direct reason to reject simplistic SEO claims.
- **E**: untested SEO interpretation or causal hypothesis.

### Primary sources

- [QualityNsrNsrData](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.QualityNsrNsrData.html): siteChunk, secondarySiteChunk, spread, fallback, content predictors, link and clutter fields.
- [QualityNsrPQData](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.QualityNsrPQData.html): URL-level quality deltas, contentEffort and subchunk adjustment.
- [QualityNsrPQDataSubchunkData](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.QualityNsrPQDataSubchunkData.html): intermediate subchunk weights and explicit not-propagated clause.
- [CompressedQualitySignals](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.CompressedQualitySignals.html): compressed site/page quality and demotion fields.
- [DOJ PXR0356](https://www.justice.gov/atr/media/1398871/dl) pp.3–4, verified visually from official redacted PDF.
- [Google ranking systems guide](https://developers.google.com/search/docs/appearance/ranking-systems-guide): page and site-level signals; removal-based demotions; retired systems.
- [Google helpful people-first guidance](https://developers.google.com/search/docs/fundamentals/creating-helpful-content): E-E-A-T caveat and real content utility.
- [Google spam policies](https://developers.google.com/search/docs/essentials/spam-policies): algorithmic and manual enforcement.
- [Google core update guidance](https://developers.google.com/search/docs/appearance/core-updates): reasons why changes can't be assigned to one site score.
- [Google update timeline](https://status.search.google.com/products/rGHU1u87FJnkP6W2GwMi/history): confounding 2026 update windows.

## Five conceptual levels (NOT a disclosed live formula)

```text
[Site and cohort identity]        siteChunk / secondarySiteChunk
                 |
[Aggregated group representations] NSR / siteQualityStddev / site content predictors
                 |
[Page and subchunk adjustments]   rhubarb / deltaSubchunkAdjustment / contentEffort
                 |
[Quality/demotion data fields]    compressed Q* inputs, EMD, anchor mismatch, clutter
                 |
[Other ranking and policy gates]  topicality, links, Navboost, reranking, spam, removals
                 |
[Observed ranking outcomes]       query × page × location × device
```

This picture is our *conceptual analytical stack*. In particular it is **not** evidence that `Q* = nsr + deltaSubchunkAdjustment - clutterScore`, that every field is added in this order, or that all variables have numeric values for every page.

### Separate observed, implied and unknown

**Directly described in C:** siteChunk often host-based; secondarySiteChunk more granular; content-model predictors; subchunk `pageWeight` and `deltaNsr`; quality and demotion fields; emergency/experimental statuses.

**Corroborated at class-level in A/B:** mostly page-level ranking with some site signals; quality important; PageRank as Q* input in historical court notes; E-E-A-T is not one scalar factor; documented manual/policy/site-level demotions.

**Not established:** actual NSR expansion, 2026 deployment, number of chunks, current net quality formula, whether heterogeneity increases or decreases ranks, the role of redirect or topical path in chunk assignment, probability of demotion, and numerical changes to Q*.

## Critical methodological distinctions

### (1) Site-level ≠ all URLs receive the same score

Google officially states that ranking happens primarily at page level with site-wide signals/classifiers as additional context; some bad site-level signals do not cause every page to rank badly, nor does good site reputation guarantee each page ranks high. This is consistent with having site and URL representations, but no schema-to-algorithm mapping is proven.

**SEO hypothesis:** compare same-host pages of different meaningful topical or utility classes under a shared SERP event. A within-site quality variation pattern might reveal useful treatment decisions but never a Google `siteChunk` identity or Q* score.

### (2) Distinguish site spread and score uncertainty

`siteQualityStddev` is a spread of page quality; `nsrVariance` is explicitly contrasted as estimation error of the overall NSR. A mixed site can have broad-quality spread without a known automatic ranking penalty. An uncertain score may invoke fallback/priors, but internal rules are not exposed.

**SEO anti-hypothesis:** "Remove all low-traffic/off-topic pages to shrink siteQualityStddev and gain Q*" is unsupported. Low traffic is not low content quality and removal can destroy useful content. Google actively discourages mass additions/removals just to force site freshness.

### (3) Subchunk classification is not necessarily URL-folder grouping

A `type` such as `ymyl_health` denotes a category used in a schema; `pageWeight` is positive and `confidence` reflects intermediate data. This does not show each /en/ or /ko/ subfolder is assigned an independent quality score, nor does it expose any YMYL scoring constant.

**SEO experiment:** document language, intent, page utility and clusters as externally reproducible labels; do not pretend these are Google subchunk IDs.

### (4) Normal quality and penalties are separate interpretive causes

The archival names `serpDemotion`, `anchorMismatchDemotion`, `scamness`, `lowQuality` and `clutterScore` describe different signal families. Meanwhile Google separately documents spam penalties/manual actions and removal-based demotion systems. A site-wide search drop can arise from a core ranking update, topicality change, index/canonical issue, result layout shift, removal request, policy enforcement, or competition—not necessarily an NSR or Q* penalty.

**Historical names:** Panda was merged into core ranking in 2015. A `pandaDemotion` storage field is not a standalone 2026 Panda event.

## Public-data research priorities

| ID | Study | Observation method | Rejection/limitation |
|---|---|---|---|
| H15-01 | Are quality effects site-wide or group-specific? | Time series of multiple page/query-intent groups with independent ranking history and SERP competitors | Co-movement can be updates, migration, demand or reindexing; chunk IDs hidden |
| H15-02 | Does original utility beat generic templates on otherwise comparable URLs? | Matched public page reviews and organic visibility, with query relevance held as close as possible | Improvement can be topicality, not necessarily Q* |
| H15-03 | Do intrusive resources coincide with lower satisfaction/visibility? | Independent ad/overlay resource audits in matched site cohorts | `clutterScore` unknown; usability and domain reputation confound |
| H15-04 | Do specialized pages avoid a broad-site handicap on niche queries? | Matched specialized topical pages vs broad sites, by locale/device/query class | Query-conditioned Q* vs T* cannot be separated from SERP |
| H15-05 | Do sites with many weak pages suffer generalized decline? | Site-section panels during official algorithm updates | Cannot equate traffic, low rank or quality spread to internal `siteQualityStddev` |
| H15-06 | Can archive field status be independently corroborated? | Cross-source technical documentation/version notes and court/public behavior | Field existence never establishes live coefficient |
| H15-07 | Do spam/removal demotions differ from quality shifts? | Separately classify documented manual actions/removals, spam update timing and core update timing | No public evidence for a specific hidden penalty without corroboration |

### Required negative controls and confounders

- Compare within same country, device, intent and query group; do not aggregate unrelated GEOs.
- Verify correct canonical, indexability, mobile content version and redirect status before ranking interpretation.
- Keep cohort page types (home vs article vs regional guide) separate.
- Track official core/spam rollout windows and documented site-wide technical changes.
- Use independent site- or query-matched controls; distinguish correlation from causal intervention.
- Avoid calling historical third-party visibility estimates measured Google quality.
- Don't create spam/doorway/drops or fake traffic for study purposes.

## Technical corrections to Research 014

Research 014's audit correctly enumerated many schema fields. R015 adds explicit distinction between (a) quality spread vs NSR uncertainty, (b) page/subchunk intermediate records vs the page adjustment field, (c) emergency override vs ordinary score, (d) archival demotions vs official current policy demotions, and (e) original court Q* notes vs a hypothetical active NSR-to-Q* formula.

## Interpretation for SEO teams

**Useful today:** prioritize genuine page utility, precise query intent, source quality, avoidance of clutter and misleading content, coherent page architecture, correct index identity, and separate tracking by page cohort.

**Not justified:** buying a domain to import Q*, creating an "NSR score" from Ahrefs DR, pruning all off-topic pages for a theoretical `siteRadius`/variance boost, predicting Google Q* by own additive formula, or claiming that EMD/anchor demotion is activated without an observable Google signal.

## Next research

**Research 016 — Public SERP and algorithm-update natural experiments** using official 2025–2026 rollout windows and verifiably archived page/SERP evidence. This is the next step that could provide more information than additional code simulations. External conclusions require actual observations; this report itself contains no observed ranking treatment result.

## Deliverables

- `RESEARCH_NOTE_015_SITE_QUALITY_NSR_DEMOTIONS.md`
- `QUALITY_EVIDENCE_REGISTER_015.csv` — **48** claims with direct source URLs and limitations.
- `QUALITY_DIAGNOSTIC_MATRIX_015.md` — differential diagnosis of site-wide vs URL-level decline.
- `ROADMAP_SEO_v9.md` — source-to-observation continuation.
- `RESEARCH_ATLAS_v2.4.md` — atlas appendix.

No legacy code changes; **187 previously reported tests were not rerun** in this document-only study.

# Research 014 — Content Warehouse & Hidden Ranking Signals: Primary-Source Evidence Audit

Date: **2026-11-03**  
Status: **completed document/source audit, not a reconstruction of active 2026 Google feature weights or a live SEO experiment.**  
Mission: recover what archival API documentation *actually says*, cross-reference with court and first-party statements, then rank falsifiable SEO research questions by evidence value rather than by sensational field names.

## 1. Provenance: what exactly was checked

**Primary technical source:** archived `google_api_content_warehouse` **v0.4.0**, originally published in March 2024, preserving internal-looking model schema descriptions. This is **not** Google's live Search ranking source code. Its API package name overlaps with a later public *Document AI Warehouse* client; mixing versioned documentation can lead to serious misattribution. All references in our register point to the explicit `0.4.0` model page.

Directly examined schema modules:
- [CompressedQualitySignals](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.CompressedQualitySignals.html)
- [QualityNsrNsrData](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.QualityNsrNsrData.html)
- [QualityAuthorityTopicEmbeddingsVersionedItem](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.QualityAuthorityTopicEmbeddingsVersionedItem.html)
- [QualityNsrPQData](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.QualityNsrPQData.html)
- [AnchorsAnchor](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.AnchorsAnchor.html)
- [QualityNavboostCrapsCrapsClickSignals](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.QualityNavboostCrapsCrapsClickSignals.html)
- [QualityNavboostCrapsCrapsData](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.QualityNavboostCrapsCrapsData.html)

**Independent sources:**
- [US v. Google, federal court remedies opinion, 2025-09-02, pp. 143–144](https://law.justia.com/cases/federal/district-courts/district-of-columbia/dcdce/1:2020cv03010/223205/1436/) (court cites PXR0171 and PXR0356 in discussing P* / popularity, Chrome visits and anchor counts).
- [PXR0356: Kim call notes, 2025-02-18](https://www.justice.gov/atr/media/1398871/dl) and [PXR0357: Nayak call notes, 2025-01-31](https://www.justice.gov/atr/media/1398866/dl), already catalogued in Research 013A/B.
- [Google Search Central ranking systems guide](https://developers.google.com/search/docs/appearance/ranking-systems-guide); [official link best practices](https://developers.google.com/search/docs/crawling-indexing/links-crawlable); [official spam policy](https://developers.google.com/search/docs/essentials/spam-policies).
- [Google spokesperson responding to 2024 leak](https://searchengineland.com/google-responds-to-leak-documentation-lacks-context-442705): material may be out of context, obsolete or incomplete.

**What leaked schema documentation proves:** model/interface field names, described storage, data-flow hints, versions and some experimental/deprecation warnings as of archival time. **What it does not prove:** that values were populated for all URLs, which fields participate in current web ranking, actual weights, operating thresholds, feature-combination order, or causal SEO intervention outcomes.

### Evidence grades

- A = official public statement on Search behavior.
- B-court = court's description of the record / authenticated 2025 exhibit; only what court actually established.
- C-schema = archived 2024 API field. In-code descriptions are more informative than field names but still do not prove current production impact.
- C-ambiguous = name only or sparse description; treat interpretation as unknown.
- C-experiment / C-deprecated / C-not-populated = source's own *negative* evidence against sweeping ranking claims.
- E = SEO hypotheses untested against field behavior.
- Priority P0/P1/P2/P3 = **research value**, never ranking strength; STOP means unsupported optimization target.

## 2. The most important corroboration: P* and Chrome

The September 2, 2025 federal court opinion (pp.143–144) explicitly reports: exhibits **suggest** that a popularity measure draws on Chrome visits and number of anchor links. It cites PXR0356's statement that **P*** uses Chrome data. But the court rejects a broad disclosure demand because plaintiffs had **not shown how much this score is actually constructed from user data**. These constraints are as important as the mention.

The v0.4.0 `QualityNsrNsrData.chromeInTotal` field is described as site-level Chrome views. This provides separate technical documentation that Chrome view quantities can appear in a quality-related data structure. The record does **not** prove that `chromeInTotal` is the exact input to P*, that P* and Navboost are identical, that all Chrome page visits are used, or that SEO direct-traffic stimulation is a causal ranking tactic.

**Practical implication:** study pre-existing legitimate brand awareness/direct traffic as a **descriptive competing explanation**, not as an instruction to manipulate Chrome traffic.

## 3. Quality Q*: stronger than 'Google uses domain authority' narrative

`CompressedQualitySignals` explicitly says its packed per-document fields enter Mustang/TeraGoogle and preliminary scoring. Specific archived descriptions connect `siteAuthority`, `lowQuality`, `scamness` and `serpDemotion` with Qstar; `exactMatchDomainDemotion`, `pandaDemotion` and `anchorMismatchDemotion` represent classes of encoded quality/demotion signals.

This strengthens a **historical architectural claim**: score processing included a mixture of document/site quality, components that could promote/demote, and compression/version selection. The documentation does **not** provide active 2026 factors or universal demotion thresholds.

The schema also contains `experimentalQstarSignal`, `experimentalQstarSiteSignal` (both described as not propagated to shards), `nsrVersionedData` (deprecated) and `pairwiseqScoringData` (deprecated/unused). These provide direct falsification of the simplistic assertion "every one of 14,000 API attributes is a ranking factor".

**New SEO research question:** when content/query relevance is comparable, could variation in real user utility and site-wide credibility explain persistent result gaps? Study independently evaluated helpfulness and stability across many queries, not a made-up siteAuthority number.

## 4. Site-level quality is not necessarily the apex domain

`QualityNsrNsrData.siteChunk` is described as a grouping usually related to a host-level canonical URL, with exceptions depending on markup. `secondarySiteChunk`, `nsrdataFromFallbackPatternKey`, `siteQualityStddev`, `site2vecEmbeddingEncoded` and `sitePr` show multiple ways to represent site/group characteristics, and fallback from other chunks.

**Important correction:** do not assume every site-wide system operates on a simple registrable-domain unit or every subfolder is automatically independent. The archival notes support a more flexible site-grouping *data structure*, not a recovered domain-grouping algorithm.

## 5. Topic coherence: siteFocusScore / siteRadius

The archive `QualityAuthorityTopicEmbeddingsVersionedItem` says:
- `siteFocusScore` denotes a site's concentration around one topic.
- `siteRadius` quantifies deviation of page embeddings from a site embedding.
- `pageEmbedding` and `siteEmbedding` hold embeddings; `versionId` tracks versions.

The module description says versioned topic embeddings are populated into shards and copied to superroot. This is **more concrete than a vague SEO buzzword 'topical authority'**. However, it does not disclose a ranking coefficient, a direction for every document, an optimal radius, or evidence that deleting topical outliers boosts other URLs.

**Research hypothesis** (not a claim): after matching content relevance, user demand and other site properties, coherent sites might exhibit different ranking response than broad-topic sites. Public data may help evaluate this but cannot observe Google's internal vector space.

## 6. Links: new details strengthening Research 013B

The archived `AnchorsAnchor` model names:
- `pagerankWeight`: linkmap weight for pageranker.
- `sourceType`: categories tied to the source-page's quality and anchor importance / deduplication.
- `context2`: hash of surrounding anchor terms.
- `forwardingTypes`: reason/mechanism for forwarding anchors to a canonical target.
- `originalTargetDocid`: original target for forwarded anchors.
- `firstseenDate`: first recognition in link extraction, **not** a third-party vendor's date.
- `experimental`: an explicit exclude-from-serving flag.
- `expired`: abbreviated 'exp domain' description, NOT proof it means expired-domain SEO abuse.

These fill a **critical gap** in earlier link analysis: the 2024 data model contains separate concepts for *source quality*, *link context*, *PageRank-like weight* and *canonical forwarding*. But their current interaction, 2026 weights, link acceptance and spam neutralization remain undisclosed.

**Implication:** compare link context and provenance rather than optimizing referring-domain totals or exact-match anchor ratios. Do not translate sourceType into Ahrefs DR tiers.

## 7. Page quality and 'contentEffort' misinterpretations

`QualityNsrPQData.contentEffort` is explicitly described as an **LLM-based effort estimate for article pages**. It is NOT described as an AI-writing detector and does not prove AI content automatically receives a demotion. Other fields `rhubarb` (site-URL quality delta), `predictedDefaultNsr`, `numOffdomainAnchors`, `deltaSubchunkAdjustment` and `unversionedRhubarb` indicate page-level quality variation.

**Implication:** original evidence and genuinely useful content are still proper SEO study targets; they are not a method for reverse-computing a leaked 'effort score'.

## 8. User interaction: data existence vs click-signal meaning

`QualityNavboostCrapsCrapsClickSignals` defines `goodClicks`, `badClicks`, `lastLongestClicks`, `impressions` and several special compressed/unsquashed variants; the related model includes country and device slices. This corroborates a historical multi-signal click data architecture described at a broad level by court evidence.

The archive does **not define good/bad operationally** here, show which 2026 scores are active, or establish a mapping from Search Console CTR to those values. One field `unsquashedClicks` is **explicitly marked as not populated** for the then-current format. Treating it as active just because it exists would be a technical error.

**No artificial clicking or browser visits as a proposed SEO experiment.** Observational traffic patterns are highly confounded by ranking, query demand, seasonality and SERP presentation.

## 9. Top SEO research decisions — ranked by expected information gain

| Priority | Research area | Why worth investigating | Public-data method | Decisive limitation |
|---|---|---|---|---|
| P0 | Site authority / page-level quality vs siteChunk | Cross-field and court corroboration of quality structure | Compare site cohorts and substantive page quality; preserve query intent | Cannot observe Qstar/siteAuthority |
| P0 | Link sourceType/context2/pagerankWeight | More informative architecture than raw link counts | Historical link contexts and high-quality editorial sources, separate canonical mappings | No direct accepted-link or live PR score |
| P0 | SiteFocusScore/siteRadius | Explicit site/topic embedding representations | Topic cluster analysis with independent relevance labels | No real Google embeddings or scoring weights |
| P0 | Chrome/P* popularity | Independent court + archival schema documentation | Compare real brand interest/site adoption as alternative explanations | Confounding: traffic popularity often consequence of ranking |
| P0 | Demotions/lowQuality/clutter | Explains why relevance and links do not guarantee top rankings | Audit genuine poor experience, doorway/spam policy risk, site cohorts | No live demotion activation proof |
| P1 | URL/site quality deltas and contentEffort | Distinguish high/low-value pages within a site | Original content depth/utility, independent editor evaluation | No contentEffort measurement |
| P1 | Good/bad click segmentation | Better than simplistic CTR narrative | Only natural aggregated observations by country/device | Definitions and identification impossible from public GSC alone |
| P1 | Canonical forwarding of anchor signals | Might explain consolidation inconsistencies | Public redirect/canonical comparisons over time | Cannot read forwardingTypes or transfer amounts |

Low-information / STOP: computing a fake `siteAuthority`; forcing a domain's topic radius to zero; inventing PageRank weights from DR; generating Chrome traffic; pruning all off-topic pages on the strength of `siteRadius`; claiming a historic Panda field proves live Panda score; treating experimental proto attributes as active.

## 10. Reconciliation with existing Research 012–013

- Research 012 correctly separated T* vs Q*; archive makes site/page grouping and quality-binning hypothesis more concrete, **but still no coefficient recovery**.
- Research 013A's ABC interpretation remains valid. `AnchorsAnchor.sourceType` enriches the mechanism class but does not disclose A's weight.
- Research 013B should be amended to explicitly list `pagerankWeight`, `context2`, `forwardingTypes`, `sourceType` as **C-schema** evidence, distinct from B-court and A-official. No new '2026 link weights' statement is justified.
- The older toy PageRank/semantic pipeline modules are **not the right instruments to establish ranking impact**. The goal remains source-grounded SEO factor analysis.

## 11. Open questions

1. Which 2024 fields were merely stored, which were evaluated in serving and which remain active?
2. How is `P*` built and where does `chromeInTotal` enter, if at all?
3. Are site-topic coherence features used for ranking, quality grouping, classification, spam control, retrieval or only some of these?
4. Do `pagerankWeight` and `sourceType` coexist with modern link spam/neutralization as separate gates?
5. Does page Qstar rely on subchunking for query-specialized relevance, and under which triggers?
6. Which demotions apply to sitechunks vs URLs, and how do they interact?
7. What would distinguish cause from effect for brand popularity and organic traffic?
8. How reliably can a public investigator distinguish a site-wide quality issue from indexing, update, locale, and competitor changes?

## 12. Artifacts and reproducibility

- `RESEARCH_NOTE_014_CONTENT_WAREHOUSE_AUDIT.md` — current report.
- `CONTENT_WAREHOUSE_FIELD_REGISTER_014.csv` — **65** field/claim entries with per-record exact source URL, version, grade, limits, and research priority.
- `EVIDENCE_CROSSWALK_014.md` — source-to-claim cross-validation matrix and corrected overclaims.
- `PUBLIC_SEO_TESTS_014.md` — practical public-data hypotheses and falsification standards.
- `ROADMAP_SEO_v8.md` — next research priorities after this desk review.

No existing source code modified, no private data exposed, no SEO experiments executed. Current prior automated tests remain the 187 tests previously reported for R011; they were not rerun for this documentation-only step.

# Research 014 — Cross-source evidence matrix

**Rules:** C-schema means the technical field exists *in the March 2024 archive*. B-court shows what the 2025 court or engineer notes actually say. A-official establishes publicly described Search behavior. These grades must not be added together as a probability that a 2026 field has a particular weight.

| Topic | Archived schema (C) | Independent material | Conclusion with allowed confidence | Unwarranted conclusion |
|---|---|---|---|---|
| P* popularity and Chrome | `QualityNsrNsrData.chromeInTotal`: site-level Chrome views | Federal court Sep 2025 pp.143–144 cites PXR0356, PXR0171: P* may be based on Chrome visits and anchor count, but court emphasizes evidence gap | Chrome-related quantities exist; court references Chrome in popularity | chromeInTotal is definitely the P* input or direct visits cause SEO gains |
| Q* site authority | `CompressedQualitySignals.siteAuthority` says Qstar use | Court PXR0356 links PageRank and quality; Google uses site-wide plus page-level signals | A quality-score feature type historically exists | DR/DA is Q*, siteAuthority remains the same in 2026 |
| Q* low quality/demotions | lowQuality, scamness, serpDemotion, exactMatchDomainDemotion, pandaDemotion | Google spam policies and EMD limiting system | Different classes of quality and demotion data are documented | Every EMD is demoted / Panda still runs unchanged |
| Topic coherence | siteFocusScore, siteRadius and embeddings | Google confirms site-wide signals but does not disclose these fields | Historic topic embeddings stored for site/page relation | Topic radius is a direct optimization scalar; deleting outliers improves all rankings |
| Page-level effort | contentEffort, rhubarb, unversionedRhubarb | Google's helpful-content guidance | Historic field for LLM-based effort estimation for articles | Detects AI-written pages or assigns a published ranking penalty |
| Link weighting | AnchorsAnchor.pagerankWeight, sourceType, context2 | Court references PageRank Q* and Anchors T*; Google describes anchor context | Different link metadata families existed in 2024 | Recovered Google link-credit formula / DR→pagerankWeight mapping |
| Link forwarding | forwardingTypes, originalTargetDocid | Google canonical docs permit signal consolidation | Infrastructure considered forwarding links to canonical | A 301 from any unrelated expired domain transfers useful ranking weight |
| Interaction | goodClicks, badClicks, lastLongestClicks; country/device | PXR0357 Navboost description | Historical structure for multiple interaction measures | GSC CTR is goodClicks, click-farm effect is known |
| Page/site grouping | siteChunk, secondarySiteChunk, fallback average | Google describes both page- and site-level systems | Aggregation can be more flexible than registrable-domain boundary | Every subdomain/subfolder receives independent site-level score |
| Experimental vs live | experimentalQstarSignal, pairwiseqScoringData, unsquashedClicks marked no shard/unused/unpopulated | Google warned archive incomplete/out of context | Negative documentation directly limits SEO inference | Every API field is a live ranking factor |

### Source set

- 2024 CompressedQualitySignals: https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.CompressedQualitySignals.html
- 2024 QualityNsrNsrData: https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.QualityNsrNsrData.html
- 2024 TopicEmbeddings: https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.QualityAuthorityTopicEmbeddingsVersionedItem.html
- 2024 PQData: https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.QualityNsrPQData.html
- 2024 AnchorsAnchor: https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.AnchorsAnchor.html
- 2024 NavboostCraps click signals: https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.QualityNavboostCrapsCrapsClickSignals.html
- Federal court order (September 2025): https://law.justia.com/cases/federal/district-courts/district-of-columbia/dcdce/1:2020cv03010/223205/1436/
- Kim and Nayak call exhibits: https://www.justice.gov/atr/media/1398871/dl, https://www.justice.gov/atr/media/1398866/dl
- Google's caveat about the leak: https://searchengineland.com/google-responds-to-leak-documentation-lacks-context-442705
- Current published ranking systems: https://developers.google.com/search/docs/appearance/ranking-systems-guide

### Negative evidence log

1. `experimentalQstarSignal` and `experimentalQstarSiteSignal`: not propagated to shards; do not present as standard ranking inputs.
2. `pairwiseqScoringData`: explicitly deprecated and unused.
3. `unsquashedClicks`: explicitly not populated in the documented format.
4. `nsrVersionedData`: marked deprecated in favor of successor.
5. `AnchorsAnchor.experimental`: marked should not be used for serving when true.
6. `AnchorsAnchor.expired`: abbreviation 'exp domain' is insufficient to equate to expired-domain abuse; ambiguous.
7. `directFrac`: insufficient documentation to state direct visits or rank impact.
8. `siteRadius`: documented measure, but no penalty threshold/direction provided.

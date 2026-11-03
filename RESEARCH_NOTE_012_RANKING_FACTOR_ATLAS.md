# Research 012 — Ranking Factor Evidence Atlas & SEO Prioritization

Date: 2026-11-03
Status: PRIMARY SOURCE SYNTHESIS + SEO EXPERIMENT DESIGN. No active Google weights recovered; no new ranking code or user-site tests executed.
Repository baseline: R001–R011, 187 reported passing unit tests. Do not claim these tests validate Google ranking fidelity.

## Executive decision

Pause attempts to re-create Google Search's proprietary ranking formula or train a stand-in multilingual retrieval model. Our actual objective is to infer **which observable ranking mechanisms affect SEO outcomes, under what conditions and with what uncertainty**.

Prioritize: (1) topicality T* and query-to-document correspondence; (2) Q* / page and site quality; (3) accepted link-related signals (Anchors and PageRank); (4) Navboost and user behavior as an observational research target; (5) canonicalization/index eligibility and spam/demotion as essential gates. Later: semantic systems, re-ranking, contextual freshness and page experience.

**Priority is our estimated research usefulness, never a numerical Google signal weight.**

## Source-grade hierarchy

- **A — Google official:** documented public behavior, not private numeric weights.
- **B — firsthand/court:** authenticated exhibit summary of engineer discussions; date-specific and partly redacted.
- **C — API/leak:** field names require independent confirmation of production role.
- **D — local experiments:** a test reproduces OUR behavior, not Google's.
- **E — hypothesis:** plausible but unverified.
- **NOT_SUPPORTED — equivalence contradicted or absent:** do not treat proxy as Google internal feature.

Keep **deployment confidence**, **effect sign**, **effect magnitude**, **SEO controllability** and **risk** separately from grade.

## Core architecture derived from court records

### T*: topicality / query-document relevance

Hyung-Jin Kim's 2025-02-18 discussion describes ABC components: Anchors (references from other pages), Body (terms), and Clicks (historical interactions), at least partly combined into T*, with curves, thresholding, and engineering choices. T* is query-sensitive; this is not merely a keyword-density score.

Research question: under consistent domain/site quality and query class, does a substantive change to **the main document's relevance** and helpfulness shift impressions/rank coverage? Measure terms and intent coverage, not repeated strings. Link anchors must be analyzed independently to prevent conflating A and B.

Source: https://www.justice.gov/atr/media/1398871/dl (PXR0356, pp. 1–2).

### Q*: page and site quality

Kim describes Q* as highly important and generally stable across queries, but it can also incorporate query-related information. PageRank is among its inputs; thus 'Q* = DR', 'Q* = EEAT score', 'Q* = number of referring domains' are unsupported substitutions. Google's live ranking-systems guide describes both page-level and site-wide signals. Query-independent **does not mean** domain-only, and a site can have mixed-quality pages.

Research question: can improving original value, trustworthiness, factual detail, transparency, and main-content task completion on selected pages produce a sustained *relative* change over controls? Such a test probes a package of quality mechanisms; it cannot identify Q* coefficient or diagnose an isolated internal score.

Sources: https://www.justice.gov/atr/media/1398871/dl (p. 3); https://developers.google.com/search/docs/appearance/ranking-systems-guide; https://developers.google.com/search/docs/fundamentals/creating-helpful-content.

### PageRank, Anchors, links

Nayak says PageRank continues among quality signals; Kim describes it as an input to quality. Google's ranking guide confirms that PageRank has evolved but remains a core ranking component. **We cannot recover the current formula from the 1998 paper.**

Links may influence both **query-specific topicality** (anchor and contextual references) and more general **quality** (link graph/PageRank). These mechanisms should be analyzed as separate explanatory hypotheses. PageRank and Anchors are neither synonymous nor proven independent in the final model. An Ahrefs DR difference is not a measured Google PageRank difference.

Sources: https://www.justice.gov/atr/media/1398866/dl (p. 1); https://www.justice.gov/atr/media/1398871/dl (pp. 1, 3); https://developers.google.com/search/docs/appearance/ranking-systems-guide.

### Navboost and click-related information

Nayak's 2025-01-31 summary describes a query-document click/frequency table segmented by location and device, citing the preceding **13 months**. This is **a historical description from January 2025**; do not assume the exact window or features remain unchanged in November 2026. The same exhibit discusses position bias and why naive click measures can reinforce existing rankings; 'CTR alone causes improved positions' does not follow.

SEO research: examine natural query-page-device-location time series and ranking patterns as *observational data*. Impressions, CTR and clicks are also outcomes of ranking; they are highly endogenous. Do not use artificial click traffic or manipulation experiments.

Source: https://www.justice.gov/atr/media/1398866/dl (pp. 1, 3–4); https://www.justice.gov/atr/media/1398871/dl (pp. 1–2).

### Semantic signals and postrank

Pandu Nayak describes RankEmbed (dual encoder) and DeepRank variants; Twiddlers can rerank selected results. Official Google docs describe BERT, Neural Matching, RankBrain, passage systems. None disclose active per-query formula, feature weights or exact 2026 pipeline topology.

Implication: if an intervention changes *candidate inclusion* it may not be interpretable as *higher rank from relevance*. Separate inclusion, first appearance, ranking and SERP composition in dashboards.

Sources: https://www.justice.gov/atr/media/1398866/dl; https://www.justice.gov/atr/media/1398871/dl; https://developers.google.com/search/docs/appearance/ranking-systems-guide.

## Mechanisms SEO analysts must NOT misclassify

| Mechanism | Role | Why it matters |
|---|---|---|
| Canonical and 301/308 | Document identity / link-signal consolidation | Can change the URL receiving exposure; not a direct additive rank bonus |
| Deduplication | Index/serving selection | Duplicate not shown need not be low-quality by score |
| SpamBrain / link spam | Neutralization and policy enforcement | Link volume can rise while actual benefit is zero or negative |
| Expired domain abuse | Policy enforcement | Purchasing an old domain is not itself a benefit; low-value repurposing primarily for rankings can violate spam policy |
| Doorway / scaled content | Policy enforcement | Similar site networks funneling to the same destination can trigger policy issues |
| EMD system | Adjusts over-credit from query wording in domain | EMD is not a shortcut to rank authority |
| hreflang | Alternate regional/language selection | Not a general ranking multiplier |
| Core Web Vitals | One contributor to experience | Useful to fix poor UX, but does not outweigh irrelevance |
| E-E-A-T | Quality concepts, **not one literal ranking factor** | Do not create a proprietary Q* estimate named E-E-A-T |
| Site diversity | Result-set composition | Can't infer quality coefficient from one domain appearing twice |

Primary sources: https://developers.google.com/search/docs/essentials/spam-policies, https://developers.google.com/search/docs/appearance/ranking-systems-guide, https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls, https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites, https://developers.google.com/search/docs/appearance/page-experience, https://developers.google.com/search/docs/fundamentals/creating-helpful-content.

## Separate variables before studying rankings

**Query-dependent:** T*, ABC, semantically related terms, query-intent, freshness when relevant, locale, device, user interaction histories.

**Mostly document/site-level:** Q* components, PageRank-related link graph properties, site-wide classifiers, original/verified content, page experience.

**Eligibility/identity:** crawl/index availability, redirects, canonical decisions, duplication and noindex.

**Negative and composition controls:** link-spam neutralization, expired-domain/doorway/scaled-content policy risks, site diversity, postrank systems.

This classification is a research taxonomy, not Google source architecture. Many mechanisms may straddle categories.

## SEO prioritization method (not a ranking formula)

Our triage score is qualitative:
- Evidence: direct primary / historical / speculative.
- Observability: measurable on controlled URLs vs only latent.
- Testability: feasible comparison, confounders, power, risk.
- Decision leverage: will the outcome change content, internal linking or quality allocation?
- Policy risk: strong penalty can move a hypothesis to 'audit only'.

**P0**: topicality and original page utility, Q* hypotheses, accepted link context, index eligibility, Navboost observation, spam risk.
**P1**: semantic intent, title presentation, geo/language targeting, freshness-dependent content, EMD comparison, page sections, site diversity.
**P2**: CWV where pages are already healthy, narrow presentational tweaks.
**STOP**: manufactured Q* or E-E-A-T score, click manipulation, unqualified link purchase, assumed benefit from unrelated expired domains.

P0 denotes analytical importance; not every P0 item is safe or suitable for an intervention.

## Evidence register

See `RANKING_FACTOR_REGISTER_012.csv` (37 mechanisms/claims, with source, category, observational proxy, proposed validation and explicit limits).

## Decision gate after Research 012

1. Prioritize controlled studies rather than writing more toy ranker code.
2. Select one actual SEO site cohort with ownership/consent and stable technical status.
3. Freeze a baseline for query/page/geo/device before making changes.
4. Run a low-risk on-page topicality/utility study and an independent internal-link study, if enough matched pages are available.
5. Track ranking and indexing separately and report uncertainty and competing explanations.
6. Treat Q* and Navboost as *latent* constructs and avoid asserting that observed GSC movements prove them.
7. Preserve all R001–R011 material, but change future deliverables to evidence dossiers, datasets, hypotheses, field experiments and decision memos.

## Source list

- PXR0357 (Nayak, 2025-01-31): https://www.justice.gov/atr/media/1398866/dl
- PXR0356 (Kim, 2025-02-18): https://www.justice.gov/atr/media/1398871/dl
- Google ranking systems guide: https://developers.google.com/search/docs/appearance/ranking-systems-guide
- Google helpful/reliable content and E-E-A-T caveat: https://developers.google.com/search/docs/fundamentals/creating-helpful-content
- Google spam policies: https://developers.google.com/search/docs/essentials/spam-policies
- Link spam/SpamBrain: https://developers.google.com/search/blog/2022/12/december-22-link-spam-update
- Canonical selection: https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls
- International signals: https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites
- Page experience: https://developers.google.com/search/docs/appearance/page-experience
- Title links: https://developers.google.com/search/docs/appearance/title-link
- How Search Works: https://developers.google.com/search/docs/fundamentals/how-search-works

Evidence statements refer to docs checked 2026-11-03 and original dates above. The court materials are partially redacted; don't fill in redacted algorithms or weights.

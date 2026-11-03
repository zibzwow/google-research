# Research 029 — Query-conditioned signal interactions, contextual quality, behavioral bias and causal identifiability

**Date:** 2026-11-03  
**Status:** primary-source forensic synthesis recorded; **no new Google Web weights, deployed interaction formula, or live SEO experiment**.  
**Prior art in this repository:** [R021](RESEARCH_NOTE_021_GOOGLE_SCORING_ARCHITECTURE.md), [R022](RESEARCH_NOTE_022_SIGNAL_TRANSFORMS_THRESHOLDS.md), [R023](RESEARCH_NOTE_023_SIGNAL_INTERACTIONS.md), [R026](RESEARCH_NOTE_026_STAGE_ECONOMICS_USER_DATA.md), [R027](RESEARCH_NOTE_027_CANONICAL_SERVING_IDENTITY.md), [R028](RESEARCH_NOTE_028_TEMPORAL_HISTORY_SIGNALS.md).

## Executive findings: what is new beyond R023

1. **Distinguish four concepts usually conflated as an "interaction":** shared signal ancestry; query-dependent *input value*; genuinely conditional *mathematical effect*; candidate/serving *eligibility*. The visible rank cannot isolate one of these. [R029-M01]
2. **Strong dated testimony:** H.J. Kim's 2025-02-18 court exhibit PXR0356, PDF pages 1, 3–4, describes ABC Anchors/Body/Clicks as T* topicality components, PageRank as input to Q*, and Q* as mostly stable **but sometimes query-conditioned** for narrowly specialized results. This proves some cross-layer dependencies historically, **not an exact product of Q×T or a fixed link-quality multiplier**. [R029-B01–B04]
3. **Strong dated testimony:** Pandu Nayak's 2025-01-31 exhibit PXR0357, PDF pages 1–3, describes raw→top-level signal log combinations, `Final IR`, RankEmbed, QD Navboost segmented by device/location, and re-rankers (Twiddlers). Predicted/ML plus traditional features reportedly improved ranking outcomes. None exposes live 2026 coefficients or complete serving order. [R029-B05–B10]
4. **Position bias is not optional in behavioral reasoning:** Nayak described an early click/exposure metric biased by rank position and a subsequent correction (redacted); Joachims, Swaminathan & Schnabel's WSDM 2017 paper proves how position bias can invalidate naïve click-supervised LTR and develops propensity weighting, **in a general IR context**. Hence `CTR observed -> Navboost score` is unsupported. [R029-B11, R029-R01]
5. **Historical patents support classes of conditional transformation:** Google-owned US9189526B1 discusses ranking changes gated by query's freshness demand; US9760641B1 proposes a ratio of site-seeking queries to broader queries. These are authentic patents **not known to be live Google Web 2026 formulas or identical to Q*/Navboost**. [R029-P01, P02]
6. **Independent controlled SEO examples reveal heterogeneous *outcomes*, not secret interactions:** SearchPilot's September 2026 brand-PDP→PLP internal-link test reports estimated +18% organic sessions for linked brand PLPs, while source PDPs were inconclusive. Its 2020 tiered-category internal-link experiment reports +25% across donor/recipient groups. These show potential dual-page effects, not verified PageRank vs T* pathway weights. [R029-D01, D02]
7. **Negative interventions matter:** SearchPilot (2022) reports −16% organic traffic for removal of numbers from a media site's titles; its Aug 2026 interview notes even plausible best practices may lose or be inconclusive. These are vendor-reported tests, not independently replicated in KR/ID/PH or a proof Google penalizes numberless titles. [R029-D03, D04]
8. **New methodological obligation:** To infer a real interaction (effect modification), estimate the additional joint effect of two treatments beyond their separate effects, using matched/rand­omized cohorts and addressing internal-link network interference; rank inversions and outcome correlations alone cannot do so. [R029-M02–M05]

## 1. What "signal interaction" can mean: four distinct mechanisms

| Kind | Example | Evidence strength | Not proven |
|---|---|---|---|
| (A) **Shared ancestry** | Link graph contributes to anchor-based topicality and to PageRank feeding quality | B, PXR0356 pages 1 and 3 | That exact same numeric edge weight appears twice or is multiplied |
| (B) **Query-conditional feature value** | `relevance(q, doc)` changes for `brand login` versus `brand reviews` | B, Google Search public docs | A separate weight vector per query must exist |
| (C) **Conditional score transform or gate** | Freshness affects fresh-seeking queries differently, historical patent | P (patent), plus official broad description | That patented formula is deployed in 2026 |
| (D) **Retrieval/serving membership** | An indexed document misses candidates or is omitted by dedup/site diversity | B/A for system classes, R024–R027 | Its hypothetical late-stage score is low |

A fifth concept, **statistical effect modification**, concerns an intervention's causal impact on outcomes under different baseline conditions; it cannot be read from the architecture without experiments.

## 2. Direct 2025 engineering evidence: T*, Q*, PageRank, behavior and Final IR

Source B1: [PXR0356 PDF](https://www.justice.gov/atr/media/1398871/dl), **visual pages 1, 3, 4 (zero-based 0,2,3) verified 2026-11-03**:
- Page 1: Anchors (link source→target), Body, and historical Clicks feed topicality (T*). "Clicks" description references staying before returning to SERP; this is not license to equate it with publicly measurable CTR or an exact Navboost feature.
- Page 3: general Q* is usually stable across queries, yet some specialized/technical requests incorporate the query; PageRank feeds quality. Source also mentions a Chrome-based popularity signal, with its exact computation redacted.
- Page 4: some Q* signals may be computed online; query-based signals may be stored in separate lookup tables or some in the index. Tangram/Tetris separately handles SERP-feature composition.
- Page 1/2: signal curves/threshold calibration; no raw production coefficients are public.

Source B2: [PXR0357 PDF](https://www.justice.gov/atr/media/1398866/dl), **visually inspected pages 1–3**:
- Page 1: Q*, Navboost QD with geographic/device subdivision and **13-month window as of Jan 2025**, RankEmbed, Twiddlers, PageRank. The 13 months is not a 2026 invariant.
- Page 2: high-level scores described as linear combinations of logarithms of raw inputs; `Final IR` debugger. DeepRank's learned and traditional signals together reportedly improved outcomes. RankEmbed query/document dual encoder dot-product.
- Page 3: Nayak rejected simple click prediction as easy to manipulate and an inadequate proxy for user experience; a past raw click/exposure signal suffered **position bias** and was modified by an undisclosed correction.
- Pages contain redactions and exhibit notes prepared in litigation; dates and scope matter. No present-time 2026 exact scoring pipeline is published.

### Direct dependency graph vs model-only edges

```text
link anchors ---------------------------> ABC/T*(query,doc)     [B: Kim 2025]
body terms -----------------------------> ABC/T*(query,doc)     [B]
historical click-related observations --> ABC/T*(query,doc)     [B; not identical to Navboost]
link graph -> PageRank -----------------> Quality/Q*            [B]
query and specialist intent ------------> online quality part   [B]
query-document activity by geo/device --> Navboost QD lookup    [B: Nayak 2025]
query/doc semantic representation ------> RankEmbed similarity [B]
learned + traditional signals ---------> combination stage     [B]
raw fields -----------------------------> high-level log combos [B]
scores -> selected-result Twiddlers / feature composition       [B; order unknown]
```

**Prohibited extra edge:** `T* × Q* × Navboost × PageRank` with known coefficients. Also, although PageRank and anchors use link graph data, the two derivatives could be different, overlapping or redundant — no released feature-ancestry audit proves double counting.

## 3. What "more links but no rank movement" can actually mean

A null rank outcome can result from:
- no crawl/index/eligible canonical or wrong indexed representative (R005–R010);
- missed retrieval or early-stage truncation (R024–R026);
- weak anchor relevance for target query despite increased RD;
- link-source eligibility, temporal relevance, spam policy or no Google-observed link change (R013B, R028);
- quality/intent/competitor changes offsetting any positive influence;
- ceiling/saturation/threshold in a **hypothetical** internal feature;
- SERP rerank/diversity/source-type effects;
- rank provider/GEO/device variation, censoring and insufficient sample.

**Crucial:** do not choose a threshold/saturation explanation if a simpler index/canonical/measurement problem has not been ruled out.

## 4. Query context and local interventions

The Google Search ranking explanation says freshness can carry more importance for recent news than dictionary definitions; user location, language, and device affect matching. This public statement describes variable factor emphasis but **does not show its exact mathematical implementation**. [R029-A01]

Patent [US9189526B1](https://patents.google.com/patent/US9189526B1/en) (Google-owned, priority 2012, granted 2015) details a score adjusted conditional on query freshness demand. Patent [US9760641B1](https://patents.google.com/patent/US9760641B1/en) (Google-owned, priority 2012, granted 2017) describes site-seeking-query ratio with threshold and damping; site can be domain/subdomain/folder. Neither can be read as the exact 2026 query-type or brand-boost formula.

**Distinct query classes worth treating as separate empirical units:** head brand, brand+country, website/navigation, login/registration, app, informational review/legitimacy and payment questions. Source-type mixtures may vary, but never assume a particular target page type wins because of the query name alone.

## 5. Position bias, click measurement and Navboost

```text
Displayed position --------------> clicks
Document usefulness -------------> clicks
Result title/snippet -------------> clicks
Query/user/device/locale --------> clicks
Clicks/history ----?> modeled search signals
```

The arrow `Clicks/history -> modeled signals` is supported as a historical class, but the **function is hidden**. Measured CTR is simultaneously influenced by rank, SERP features and intent, so `higher CTR ⇒ higher secret signal ⇒ better rank` is circular. Correct for exposure/position before any causal interpretation. See [WSDM 2017 Joachims et al.](https://www.cs.cornell.edu/~tj/publications/joachims_etal_17a.pdf) for a **generic**, not Google-specific, counterfactual LTR method.

Never recommend fabricated clicks or manipulative engagement as a validated optimization strategy; they don't measure the genuine variables described and can violate platform policies.

## 6. Independent SEO experiments: observe outcome heterogeneity, don't hallucinate latent cause

| Experiment | Design and public result | Valid conclusion | Invalid conclusion |
|---|---|---|---|
| SearchPilot 2026-09-30 ecommerce brand label plain text→link to brand PLP | Vendor reports predicted **+18%** organic sessions for brand PLPs at 95% credible interval; donor PDPs inconclusive | Relevant internal linking intervention helped that template/target cohort | Exact anchor/PR/Q* weights measured |
| SearchPilot 2020-08-03 Iceland tier2→tier3 link buttons | Vendor reports **+25%** across tier2+3 and positive result for both groups | Both origin and target page groups may benefit from changed architecture | The mechanism must be "PageRank sent from source" rather than content/crawl/engagement |
| SearchPilot 2022-01-11 title number removal | Vendor reports **−16%** organic sessions on tested media pages | A seemingly reasonable title change can hurt an observed outcome | Google assigns numeric-title bonus universally |
| SearchPilot 2026-08-28 commentary | Cases of breadcrumb/title changes yielding mixed or inconclusive effects | SEO priors should be conditional and testable | All Google signals are stochastic or unimportant |

Vendor cases can be useful but are self-reported, partially anonymized and not independently replicated; organic traffic conflates ranking, impressions, title/snippet CTR and SERP composition. Use **separate GSC impressions/rank vs clicks** if performing your own tests.

## 7. Mathematics and identifiability

See [MODEL_IDENTIFIABILITY_029](MODEL_IDENTIFIABILITY_029.md) for precise examples:

- **Ranking inversion without changing weights:** with fixed `S(q,d)=2*Rel(q,d)+Q(d)`, varying `Rel` between queries reverses A and B without any learned new weights.
- **A true treatment-interaction contrast:** `Δ_interaction=Y11−Y10−Y01+Y00` (additive outcome scale) tests whether two interventions have nonadditive combined effect. Does **not** recover a Google feature score or mechanism.
- **Selection bias and link interference:** if treatments change links among pages, randomization must consider shared network neighborhoods; donor and recipient pages aren't always independent units.
- **Monotonic transformations preserve rank:** rank-order observations cannot identify absolute Google score scale, coefficient magnitudes or internal latency gates.

## 8. Registered hypotheses for future causal research

H29-01: The effect of improving task-specific relevance differs between broad-brand and subintent query panels.  
H29-02: Internal linking improvement to contextually relevant targets has a different outcome for pages that already have high link centrality.  
H29-03: Content and internal linking treatments produce a **nonadditive** joint effect, measured with cluster-safe 2×2 factorial design.  
H29-04: A snippet/title change can increase clicks without changing rankings (mediation via SERP presentation).  
H29-05: A rank-order reversal between intents arises from changing relevance features without changing published site-wide quality or links.  
H29-06: A change in serving URL (alternate/canonical) may appear as a ranking loss unless URL identity is reconciled.  
H29-07: Freshness interventions have different outcomes across stale vs freshness-sensitive queries, **without treating a patent as the deployed code**.  
H29-08: A link campaign coinciding with algorithm updates has weak causal identification unless an appropriate untreated control exists.

See [HYPOTHESIS_MATRIX_029.csv](HYPOTHESIS_MATRIX_029.csv) and [EXPERIMENT_PROTOCOL_029_FACTORIAL.md](EXPERIMENT_PROTOCOL_029_FACTORIAL.md).

## 9. Status and limitations

- **No proof** of deployed 2026 `Quality × Relevance` multiplication or universal domain authority threshold.
- **No direct measurement** of T*, Q*, P*, PageRank, Navboost, RankEmbed scores for any real site.
- **No exact mapping** between internal signals and Ahrefs DR/UR/RD, GSC CTR, word count, or engagement.
- **No demonstration** that a particular 1win KR/ID/PH SERP ordering is caused by Q*, Navboost, anchors, content or any one interaction.
- Patent ownership is not live deployment. Court testimony is dated and redacted; API leak fields are not evidence of current use. Vendor experiments are local outcomes, not Google internals.

## Source list (exact reference)

- [R029-B01–B04] DOJ PXR0356, *Feb 18 2025 Call with Google Engineer HJ Kim*, PDF pp.1,3–4: https://www.justice.gov/atr/media/1398871/dl
- [R029-B05–B11] DOJ PXR0357, *Jan 31 2025 Call with Google Engineer Pandu Nayak*, PDF pp.1–3: https://www.justice.gov/atr/media/1398866/dl
- [R029-A01] Google Search, *How ranking results work*: https://www.google.com/search/howsearchworks/how-search-works/ranking-results/
- [R029-A02] Google Search Central, *Guide to ranking systems*: https://developers.google.com/search/docs/appearance/ranking-systems-guide
- [R029-P01] Google patent US9189526B1, *Freshness based ranking*: https://patents.google.com/patent/US9189526B1/en
- [R029-P02] Google patent US9760641B1, *Site quality score*: https://patents.google.com/patent/US9760641B1/en
- [R029-R01] Joachims, Swaminathan, Schnabel, *Unbiased Learning-to-Rank with Biased Feedback*, WSDM 2017: https://www.cs.cornell.edu/~tj/publications/joachims_etal_17a.pdf
- [R029-D01] SearchPilot 2026 internal linking: https://www.searchpilot.com/resources/case-studies/how-we-increased-organic-pdp-traffic-by-18-percent
- [R029-D02] SearchPilot 2020 Iceland internal linking: https://www.searchpilot.com/resources/case-studies/seo-split-test-lessons-increasing-internal-linking
- [R029-D03] SearchPilot 2022 losing tests: https://www.searchpilot.com/resources/blog/8-losing-seo-tests
- [R029-D04] SearchPilot 2026 interview: https://www.searchpilot.com/resources/blog/when-seo-best-practices-backfire
- [R029-R02] Historical court 2024 ranking and user data facts: https://caselaw.findlaw.com/court/us-dis-crt-dis-col/116454429.html

**No private GSC/Ahrefs/Topvisor exports or user-specific SEO metrics were read or committed in R029. No live websites were changed.**

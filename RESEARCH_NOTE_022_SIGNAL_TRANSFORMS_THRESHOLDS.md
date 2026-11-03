# Research 022 — Signal Transformations, Thresholds, Sigmoid Calibration & Conditional Ranking: Authentic Source Audit

Date: **2026-11-03**  
Goal: continue independent Google Web Search ranking-formula forensics from public information only. No user SERP/GSC/Ahrefs data required or used. Primary DOJ exhibits were **visually inspected as PDFs**; patent assignee, priority date and product scope verified rather than relying on patents.google.com hostname.

## Executive conclusion

**The most credible finding:** Google engineering notes (Feb 18 2025 HJ Kim) directly describe broad *hand-crafted calibrated signals*: engineers inspect raw observations, fit **sigmoidal or other curves**, select **thresholds**, and frequently use **regression**. Curves are tuned across **multiple signal layers**. A separate Jan 31 2025 Nayak account says high-level aggregates are **linear combinations of logarithms of raw signals with monotonic intended influence**. These statements can both be correct because they characterize different levels. **No exact current 2026 transformation of an individual SEO input was released.**

**New beyond R021:** four authentic Google patents provide unusually concrete *historical* mathematical mechanism examples:
1. Brand/site-seeking query interest vs broad user-selected-query exposure as a **ratio** with optional lower-bound threshold and damped denominator `max(L,S-T)/(B+U^n)` — patent `US9760641B1`.
2. Query-dependent freshness adjustment `S'=S·Q^D` and tunable logistic `raise+magnitude/(1+exp(-slope(x-mid)))` — `US9189526B1`.
3. Eligible local-document demotion `S'=S·DC·DCS`, where DCS can use a sigmoid on query local intent — **local-search patent** `US9262541B2`.
4. **Conditional** re-ranking when selected result subset passes a quality/navigation gate, with strong navigational query possibly **suppressing** reranking — Google abandoned application `US20190155948A1`.

Also, `US9195944B1` covers site quality aggregation of user visit duration, with **outlier capping, suspicious-input exclusion** and resource-type weighting. This helps explain why click/dwell metrics cannot be substituted directly into a hypothetical SEO score, yet it proves **no live Navboost formula**.

Each of these is a patent/technical proposal, NOT a confirmed ingredient in Google's November 2026 Web Search ranking formula. They should NOT be stitched together into `FinalIR=siteRatio * freshness * localDemotion`.

## 1. Highest confidence: firsthand engineering evidence

### H.J. Kim, PXR0356, Feb 18 2025, p.1–2

Official DOJ PDF: https://www.justice.gov/atr/media/1398871/dl

Statements in the redacted call notes:
- Most non-LLM signals described as "hand crafted" and individually interpretable/adjustable.
- Engineers plot measurements and use a sigmoid or other transformation, selecting/calibrating thresholds.
- For the majority of such signals, development involves regression against data, including content/structure, user click behavior and human rating labels.
- Curve-fitting reportedly occurs at multiple levels; **specific curves and adjustments are redacted**.
- Engineers value the ability to adjust responses for edge cases.

**What follows:** nonlinear local transformations and fitted thresholds are historically documented as Google engineering practice.  
**What does not follow:** Google gives every webpage an all-purpose sigmoid of DR/word count, a universal minimum number of backlinks or single production Q* threshold.

### Pandu Nayak, PXR0357, Jan 31 2025, p.2

Official DOJ PDF: https://www.justice.gov/atr/media/1398866/dl

- Top-level scores described as linear combinations of logarithms of individual raw signals.
- Each signal is intended to have monotonic effect *relative to the signal*.
- `Final IR` exists in the internal debugger, but coefficients and score table values are not released.

**Compatibility:** if `z_i=g_i(x_i)` is a calibrated raw transformed input and `H_j≈Σ_i w_ji·log(z_i)` is a high-level aggregate, nonlinear `g_i`, piecewise curves/thresholds and log aggregation can coexist. The displayed expressions are **our class-level schematic**, not the production DAG.

## 2. Patent P1 — Web site-seeking interest relative to broad selected-query interest

Google LLC patent `US9760641B1`, priority **2012-01-05**, issued **2017-09-12**: https://patents.google.com/patent/US9760641B1/en.

```text
S = count of distinct search queries categorized as seeking a particular site
U = count of distinct queries for which user selected a result from the site
T = offset/threshold; L = numerator floor; B = denominator smoothing; n ∈ (0,1)
```

Published mathematical options:
- `Qsite=S/U`;
- `Qsite=(S−T)/U`;
- `Qsite=max(L,S−T)/U`;
- `Qsite=S/(B+U^n)`;
- `Qsite=max(L,S−T)/(B+U^n)`.

**Interpretation:** ratio encodes *site-seeking preference* relative to wider search selection; dampening and thresholding can make the output differ from raw brand query volume. The site unit may be a **domain, subdomain or subdirectory** in the patent. The listed example `T` values (1–30) are **illustrative inventor choices**, not production Search thresholds.

**Critical boundary:** it is unsupported to identify this patent's ratio with leaked `siteAuthority`, Q*, P* or Chrome data, or to advocate manufactured brand searches for rank gains.

## 3. Patent P2 — Freshness curve and score multiplier

Google LLC patent `US9189526B1`, priority **2012-03-21**, granted **2015-11-17**: https://patents.google.com/patent/US9189526B1/en.

Defines a tunable sigmoid:

```math
g(x)=raise+\frac{magnitude}{1+e^{-slope(x-mid)}}
```

where parameters are fitted and the output can be shifted/scaled. It describes `S'=S·Q^D`: freshness-oriented **query value Q**, plus **document age/freshness value D**. A multiplier may be <1, =1 or >1. Query intent and resource properties jointly decide direction.

**SEO implication:** more recent timestamps cannot be treated as an unconditional fixed positive factor. The relative importance of freshness can be task-dependent. **No current function parameter published.**

## 4. Patent P3 — Conditional local-distance demotion

Google LLC patent `US9262541B2`, priority **2013-10-18**, granted **2016-02-16**: https://patents.google.com/patent/US9262541B2/en.

Contains an example `Sdemoted = S * DC * DCS`; `DC<1` and `DCS` maps to query *local intent* using a sigmoid. Before adjustment, the system can require:
- local document is distant from user or otherwise eligible;
- relevant nearby local candidates or strong non-local candidates available;
- locality threshold reached and preservation exceptions evaluated.

This suggests not a naive flat penalty but a **gated, context-sensitive demotion**. **Scope: local results.** It cannot be used to assert a general country mismatch demotion for all brand queries or a generic spam penalty.

## 5. Patent P4 — Reranking gate by intent and result-set quality

Google LLC application `US20190155948A1`, priority **2014-03-31**, published **2019-05-23**, **status abandoned**: https://patents.google.com/patent/US20190155948A1/en.

The proposed reranker:
1. Receives an initial relevant document ordering and proper subset.
2. Computes per-resource quality signals (navigation to resource, topical fit, performance) and query navigational strength.
3. Requires a subset-level **quality condition** to cross threshold before reranking.
4. Strong Website-navigation intent can decrease the likelihood of reranking.

**Value:** concrete possible interaction among query intent, baseline score and a conditional post-score adjustment, consistent with the R017 source-type and R021 multi-layer framework.

**Caveat:** not authenticated current Google production. The patent's `Q_Cond_Val(R_i,RQ)` formula is a named aggregation, not the Q* score or final proprietary Search rank.

## 6. Patent P5 — Robust site-level interaction quality (and why naive clicks fail)

Google LLC patent `US9195944B1`, priority **2012-02-24**, issued **2015-11-24**: https://patents.google.com/patent/US9195944B1/en.

Offers:
- site-quality statistics from visit durations including mean/median/geometric means;
- cap unusually large durations at a chosen maximum;
- discard suspicious activity via user model and short events;
- weight resource classes differently and adjust when a type's share crosses a threshold;
- possibly use quality score for ranking OR crawling/indexing gating.

This **proposes** robustness against contamination and unusual observations. It does NOT mean Google Web Search currently gives direct rank bonus for longer time on site, nor that artificial clicking/direct traffic will work.

## 7. Google research papers — different products must remain distinct

| Source | What was actually studied | What we learn | What we must not infer |
|---|---|---|---|
| Google Research WSDM 2018, https://research.google/pubs/position-bias-estimation-for-unbiased-learning-to-rank-in-personal-search/ | **Personal Search** | Regression EM methods to estimate position bias from regular clicks | Exact Navboost debias function |
| Google Research WWW 2019, https://research.google/pubs/addressing-trust-bias-for-unbiased-learning-to-rank/ | **Personal Search** | Position-dependent trust/click noise, IPS limitations | Current Web Search trust signal coefficient |
| Google Research KDD 2022, https://research.google/pubs/scale-calibration-of-deep-ranking-models/ | Benchmarks + **sponsored search ads** | Score calibration vs ranking order are separate objectives | Google Web Search Final IR calibration |
| Google Research CIKM 2023, https://research.google/pubs/regression-compatible-listwise-objectives-for-calibrated-ranking-with-binary-relevance/ | **YouTube Search deployed** | Calibration and listwise training can coexist in production | General Google organic SERP deployment |

The papers support technical feasibility and reinforce the **rank/score scale identifiability limit** from Research 021; they are not direct Google Web Search scoring disclosures.

## 8. Patent provenance: three popular search results that are NOT Google patents

Searching patents.google.com exposed tempting false positives:
- `US20110264660A1` on sigmoid/tanh neural ranking — assignee **Microsoft**: https://patents.google.com/patent/US20110264660A1/en.
- `US20230229710A1` on neural retrieval and ranking — assignee **Microsoft**: https://patents.google.com/patent/US20230229710A1/en.
- `US20260105506A1` on co-host ranking `normalized relevance × sigmoid activation probability` — assignee **Airbnb**: https://patents.google.com/patent/US20260105506A1/en.

**Google Patents is a patent database**. A link under that hostname does not authenticate Google LLC authorship. Patent assignee and product scope are essential evidence fields.

The related Google-owned patent `US8903812B1` truly does show sigmoid curve-fitting, but it mainly concerns **video resources, ratings, watch time and view counts**; useful as a technical analogy, NOT a Web Search ranking algorithm: https://patents.google.com/patent/US8903812B1/en.

## 9. Mathematics we can demonstrate without inventing Google weights

For a positive, scalar input x under `a ln(x)`, marginal sensitivity is `a/x`: pure diminishing marginal contribution **in that simple model**, not universal Google behavior.

For a standard logistic curve with scale `magnitude` and positive `slope`, the greatest derivative magnitude is at its midpoint; it is less sensitive at both extremes. This does not mean all SEO effects have sigmoid shapes or that any inflection point can be inferred from third-party DR/RD.

For a hard threshold `I(x≥T)`, a small change near T can cause a discontinuous effect. But a smooth sigmoid has a transition zone, not an exact eligibility cutoff. The 2025 exhibit mentions both *functions* and *threshold selection*, so assuming a hard binary rule in every case is unwarranted.

**Most important:** separate (a) signal transformation, (b) aggregate ranking score, (c) optional contextual multiplier, (d) eligibility gate, (e) reranking. Several changes can produce the same rank movement. The current Google stack's exact order and live applicability remain undisclosed.

## 10. Practical hypotheses — evidence-first, no false magic numbers

1. **Conditional source selection:** query intent moderates what kinds of documents are useful; one may have an initial score but lose/retain position after a contextual gating rule. A single SERP cannot confirm which mechanism.
2. **More of a good input need not scale linearly:** link counts, content words or brand demand can show diminishing empirical associations for many reasons, only one of which is transform shape.
3. **Site brand interest ≠ absolute popularity:** the patented *site-seeking ratio* is a different mathematical concept than direct traffic or GSC CTR. No live score proxy has been validated.
4. **Freshness may be important for some query classes, weak for others:** consistent with official Google guidance and patented query-conditioned approach; changing timestamps alone provides no valid cause.
5. **Data quality and robustness matter:** click behavior is confounded by position and susceptibility to anomaly/suspicious-input handling. No artificial clicks/traffic as research intervention.

These hypotheses are not operational advice to game quality/spam filters. For serious SEO validation, separate site/page relevance and useful content treatments from confounding indexing, search demand, competitive changes and multiple signals moving simultaneously.

## 11. What evidence has actually been added?

**Authenticated**:
- 2025 Google engineer notes about sigmoid threshold regression and multilevel curve fitting, plus logarithmic top-level aggregation;
- five Google-owned patent embodiments, **three with direct symbolic score expressions** and another with explicit reranking gates;
- exact inventors/assignees/priority dates and scope limits (2010–2014);
- Google Research results about calibrated ranking and debiased clicks in **different** products;
- three false Google-patent attributions excluded.

**Not recovered**:
- Real 2026 transformation values, sigmoid midpoints, thresholds, clipping bounds and Q* scale;
- Which patent ideas entered live Google Web Search, or were later retired;
- Whether `Final IR` includes these separate historical components or their evaluation order;
- Any universal optimal SEO backlinks, content length, click target or brand-search ratio.

## Artifacts

- `RESEARCH_NOTE_022_SIGNAL_TRANSFORMS_THRESHOLDS.md` — this dossier.
- `TRANSFORM_EVIDENCE_REGISTER_022.csv` — **46** individually source-classified entries, no hidden invented scores.
- `PATENT_PROVENANCE_022.csv` — **9** authenticated patent records with product applicability.
- `TRANSFORM_MATHEMATICS_022.md` — exact historic patent forms vs mathematical illustrations.
- `PATENT_SCOPE_EXCLUSIONS_022.md` — false positives and cross-product limits.
- `ROADMAP_SEO_v16.md` — next source work.
- `RESEARCH_ATLAS_v3.0.md` — cumulative atlas with R022 appendix.

Documentation-only research. No private user data requested, read or published. No site or link actions. No existing synthetic code changed; previous **187 tests were not rerun**.

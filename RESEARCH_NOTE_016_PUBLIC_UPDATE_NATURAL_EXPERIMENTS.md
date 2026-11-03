# Research 016 — Retrospective Google Core/Spam Updates: Public Evidence, Natural Experiments and Measurement Validity

**Research date:** 2026-11-03  
**Status:** source-verified observational synthesis with a reproducible extraction of **10 official rollout periods**, **6 independent public evidence datasets/methodology sources** and **16 verbatim-or-unit-preserving published numeric observations**. NO live SERP access, no historical SERP snapshots independently reconstructed, no private GSC logs, no causal Google scoring coefficients and no new ranking-code simulations.

## Executive findings

1. **Same domain, opposite movements on successive updates.** March 2026 Amsive analysis (using SISTRIX US VI): YouTube `4222.595 → 3655.628` (reported `−566.9669 VI`) during March 27–April 8. SISTRIX's May 21–June 5 US data reports YouTube **+591.66 VI (+16.32%)**. Same underlying vendor visibility metric and country, but not necessarily the same underlying keyword panel or interventions. This falsifies a crude timeless statement that "Google permanently penalized YouTube/social sources in 2026"; it **does not** identify a recovered system or guarantee that the domains recovered exact previous keywords.
2. **Apparently conflicting May YouTube findings can both be true.** SE Ranking's fixed 100,000-keyword, 20-niche **New York** study found YouTube's TOP-3 ordinary-organic share moved `2.50% → 2.14%`, while the SISTRIX US domain-wide Visibility Index **increased +16.32%** in a roughly related May window. Different query panels, scopes, ranking tiers, video features and metrics invalidate direct contradictory-factor conclusions.
3. **March spam and March core cannot be isolated cleanly using published snapshots.** March 24–25 spam was immediately followed by March 27–April 8 core. SE Ranking itself labels the March comparisons as the **two updates together**. Any March “winner” analysis that attributes the entire change solely to core is confounded; our event register flags both events.
4. **Ranking and demand changes must be separated.** The public September 2026 agency study started with 107 client sites (100 usable; 77 with enough clicks, 60 year-on-year, 71 for ranking). On queries that retained position within one rank, reported median click change was **−12%** and impressions **−8%**; the median site's average position change in the rank panel was **0.1 positions worse**, yet clicks moved. This indicates why clicks alone cannot diagnose Q*, Navboost or SpamBrain. Sample is biased toward the agency's legitimate clients and includes ongoing SEO work; not generalizable to spam sites.
5. **Quality and page experience have correlational cohort data, not numeric Q*.** Raptive examined >4,000 affiliated sites and reports 70% stable or improving during May; lower ad density, reliable content, authority proxies and reader experience appeared among resilient sites. This is consistent with hypotheses about user value and clutter, but selection and confounding do **not** identify the leaked `clutterScore` field or prove that *7 updates/month*, *1,200-word articles*, or Semrush AS >35 are Google thresholds.
6. **Measurement itself shifted in September 2026.** SISTRIX disclosed divergent results for some automated data collection, altered redirect URLs (`/goto`) and incomplete deep results. The provider explicitly favors verified top-10/Visibility Index over historic top-100 keyword counts. A missing result at position 80 may reflect collection differences rather than Google dropping the URL. Third-party keyword and domain panels require provider/time/geo/device/feature metadata and freshness validity.

**Conclusion:** public update reports can falsify simple universal claims and motivate controlled SEO hypotheses, but cannot decompose the secret contribution of T*, Q*, PageRank, Navboost, siteAuthority or a particular demotion without independent pre/post URL-query SERP and intervention records.

## 1. Official chronology and isolation rules

The **official Google Search Status Dashboard** lists 2025–2026 events. We transcribed exact **calendar dates** from 10 official incident pages; the original times are US/Pacific. February 2026 Discover update is intentionally excluded from ordinary Web ranking core/spam events.

| Event | Official rollout | Methodological warning |
|---|---|---|
| 2025-03 core | 13–27 March | no independently extracted public matched dataset in this report |
| 2025-06 core | 30 June–17 July | as above |
| 2025-08 spam | 26 August–22 September | as above |
| 2025-12 core | 11–29 December | same-panel historical context in SE Ranking |
| **2026-03 spam** | **24–25 March** | close to March core; isolate only with much richer time-series evidence |
| **2026-03 core** | **27 March–8 April** | **March spam overlap in pre-window** |
| **2026-05 core** | **21 May–2 June** | multiple public datasets, but different samples/metrics |
| 2026-06 spam | 24–26 June | no selected robust public matched cohort |
| 2026-08 spam | 18–21 August | no selected robust public matched cohort |
| **2026-09 spam** | **24 September–8 October** | cohort data, SERP collection reliability changes |

Downloadable exact-date records: `OFFICIAL_UPDATE_WINDOWS_016.csv`. The file includes *suggested* control weeks, not Google-specified event windows. For core updates, Google recommends waiting at least a full week after rollout finishes before evaluating changes. The 7-day buffer is a sensible design convention for all events, but it is not proof of fixed signal-settling latency.

Sources: [Google Status Dashboard](https://status.search.google.com/products/rGHU1u87FJnkP6W2GwMi/history) and [Google core update analysis guidance](https://developers.google.com/search/docs/appearance/core-updates).

## 2. Study A: March Amsive/SISTRIX, 2,076 selected domains

Original [Amsive study, published 2026-04-30](https://www.amsive.com/insights/seo/google-march-2026-core-update-winners-losers-analysis/) extracted four **extreme-mover** lists (500 greatest positive percentage, 500 negative percentage, 500 positive absolute VI, 500 negative absolute VI) and deduplicated to 2,076 domains. Classification used Google Product Taxonomy through DataForSEO; underlying visibility came from SISTRIX. **This is not a random sample of the web or all categories.**

Explicit US examples March 27–April 8:
- YouTube: 4222.595 → 3655.628 (−566.9669 VI).
- Reddit: 2190.542 → 2126.298 (−64.2434 VI).
- Instagram: 1654.656 → 1606.531 (−48.1257 VI).
- X: 255.293 → 209.365 (−45.9275 VI).

The publisher interprets category-wide shifts as an advantage for first-party/original or official sources; plausible, but selection on largest gains/losses can exaggerate narratives. March 24–25 spam update is a material alternative source for any movement near the March 27 core start.

**Implication for SEO:** ask whether a source better satisfies the task and intent than an aggregator; do not automatically penalize or de-prioritize all UGC domains in a current SEO forecast.

## 3. Study B: May SISTRIX vendor domain visibility

[Original SISTRIX May 2026 report](https://www.sistrix.com/blog/may-2026-core-update-visibility-analysis-and-data-updates/) shows US domain movers for May 21–June 5:
- YouTube +591.66 VI (+16.32%).
- Facebook +200.10 VI (+10.25%).
- Yelp +180.51 VI (+37.83%).
For UK in the same report YouTube was +414.04 VI (+13.02%).

These lists focus on large movers and are vendor-defined keyword visibility, not GSC traffic. The measurement ends **June 5, three days after** the official June 2 rollout completion, shorter than Google's recommended week after core completion for more stable analysis. Treat as an early observational snapshot.

**Within-vendor direction change:** US YouTube had a large negative March VI movement and a positive May VI movement. No causal reset was proven; it does reject simplistic one-direction classification.

## 4. Study C: SE Ranking fixed 100,000-keyword SERP panel

[Original SE Ranking May 2026 study](https://seranking.com/blog/google-may-2026-core-update-analysis/) says the same **100,000 queries across 20 niches from New York** were measured for the 2025 December, 2026 March and 2026 May comparisons. May before: April 15; after: June 2; only normal web organic links, not video and other SERP features.

Reported:
- Reddit share of TOP3 organic results increased `8.56% → 10.24%` after May compared with March.
- YouTube share of TOP3 decreased `2.50% → 2.14%`.
- `88.39%` of TOP10 URLs changed ranking position, a positional-churn measure; `76.03%` of TOP3 changed position.
- March snapshot denotes both **March spam and March core**, explicitly impossible to separate.

**Interpretation:** SERP composition and query-type source preference can change, even when absolute domain VI moves in another direction. SE Ranking's May period is also a single before/after snapshot without follow-up recrawl stability. The top100-exit finding should not be used as a definitive deindexing rate, especially given later 2026 collection issues.

## 5. Study D: Raptive publisher-network cohort (>4,000 sites)

[Original Raptive report, published June 26 2026](https://raptive.com/blog/googles-may-2026-core-update/) covers **over 4,000** publisher-network sites, selected for sufficient data quality, and says 70% remained stable or improved through May core. The report correlates resilience with lower advertisement density, source credibility, useful complete answers, adequate page experience and audience diversity.

**Interpretation:** useful prospective hypotheses consistent with Google's helpful content and page experience guidance and archival `clutterScore` descriptions, **but not direct verification of `clutterScore`**. Raptive is itself an advertising/publisher business, with a non-random client base and an interest in ad density controls. The report also suggests specific publishing frequencies, Authority Score and word-count thresholds; **none is a Google-published ranking cut-off**.

## 6. Study E: September agency cohort (107→100 usable sites)

[Original TJ Digital report, published Oct 23 2026](https://tjrobertson.com/september-2026-spam-update-results/):
- Site sample: 107 inspected, 100 usable, 77 with ≥30 baseline clicks, 60 with same-year-ago comparison, 71 usable for page-position analysis.
- Before: Sep 11–21; after: Oct 9–19; same weekdays and no rollout interval.
- Among 60 with yearly baseline: median performance about **6% fewer clicks** versus comparable 2025 seasonal change.
- Among 71 ranking-analysis sites: median site's average position **0.1 positions worse**; 27% of pages moved 3+ positions vs 35% in control period.
- For queries where ranking remained within one position: median site clicks **−12%**, impressions **−8%**. Thus large traffic loss is not necessarily a ranking drop.
- Agency actively edited client content in those windows, and all sites were legitimate business clients, not a sample of known manipulative/spam websites. This sample cannot estimate the broader spam update's impact, nor prove AI-written content is immune.

**Practical consequence:** first investigate query demand and SERP presentation when clicks fall with stable rank. Do not label every decline a quality demotion or Navboost event.

## 7. Provider data-integrity caveat — essential for 2026

In [SISTRIX's data collection note dated Oct 7 2026](https://www.sistrix.com/support/google-ranking-data-collection/), provider discloses:
- since September, some crawler-collected SERPs differ from normal results;
- some keywords are refreshed less often while provider verifies;
- Google redirects result URLs via `/goto` routes (since June 2026);
- a stable 'top100' is no longer guaranteed for all searches; provider increasingly emphasizes verified top10/Visibility Index.

This **measurement-system change** may mimic a ranking move, especially below the first page. Prior 'top100 disappeared' analyses may conflate real changes with collection limits. Always record vendor, captured_at, original SERP, country/device, ranking feature/URL resolution, and verification status where known.

An additional editorial quality warning: the SISTRIX March 2026 blog's visible UK winners/losers table contains December 2025 column labels in a March 2026 context; these particular cells have NOT been used in this report without date re-verification.

## 8. Research-grade synthesis against existing factor atlas

| Existing mechanism | What public update evidence does/does not imply |
|---|---|
| T* query relevance | Query and destination type changes are consistent with relevance effects. **No T* value or shift measured** |
| Q* / site-page quality | Original usefulness and clutter are correlates within publisher studies; may also reflect brand, content, links or query mix |
| PageRank / links | None of these aggregate update studies isolate link effects or PageRank accepted-link strength |
| Navboost / popularity | Clicks can decline while rank stays stable; not direct validation or falsification of Navboost |
| Site diversity/Tangram | Changes in Reddit/YouTube blue-link representation can reflect SERP features and candidate mix |
| SpamBrain/demotions | September cohort of mainly compliant client sites is not representative of spam targets |
| EMD/siteFocus/NSR | No controlled comparisons in the selected public studies validate these leaked attributes |

## 9. Reproducible next study without private data

**Design:** monitor one pre-registered fixed set of query×geo×device combinations from an established legally accessible public archive or licensed SERP source, with repeated observations before/during/after a future declared update. Use authorized/terms-compliant acquisition only.

Record query, language, country, device, timestamp, rank source, canonical URL, actual destination after `/goto` resolution (where access permits), top10 organic and special-result features, page topic/utility labels evaluated without seeing post-update outcome, and time of page changes.

**Controls:** unrelated query groups, matched market sites, untouched URLs, verified provider collection quality, result-type changes, search demand, migration/canonical updates, page content history, spam-policy events and seasonality.

**Metrics:** fixed-keyword top10 share, URL-inclusion rate, SERP source-type proportion, rank change within constant candidate sets, click/visibility changes as separate outcomes, difference-in-differences only where parallel pretrends are plausible. Report uncertainty, missingness, instrument version and negative results.

**Failure:** if historical SERP panels are inaccessible or not independently validated, we have **published aggregate evidence only**, not a new causal natural experiment. Do not invent per-URL data from vendor blog charts.

## Research integrity and files

- `OFFICIAL_UPDATE_WINDOWS_016.csv` — 10 exact public event windows + hypothetical evaluation weeks.
- `PUBLIC_STUDY_EVIDENCE_016.csv` — six public source-based datasets and restrictions.
- `PUBLIC_OBSERVATIONS_016.csv` — 16 published numbers with unit/panel provenance.
- `SOURCE_QUALITY_GATES_016.md` — acquisition and causal-inference checklist.
- `ROADMAP_SEO_v10.md` — next research focused on geo/intent/first-party-vs-intermediary hypotheses.
- `RESEARCH_ATLAS_v2.5.md` — source-grade addendum.

Data have been manually transcribed into illustrative public research files; they do NOT exhaust underlying vendor samples. No proprietary user GSC values or Google source code. Legacy model code remains unchanged; previously reported 187 unit tests were not rerun for this documentation-only research.

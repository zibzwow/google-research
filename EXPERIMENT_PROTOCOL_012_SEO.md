# Research 012 — Controlled SEO Experiment Protocol

Date: 2026-11-03
Status: prospective methodology, NOT an executed experiment.

## Operational objective

Test changes a team can actually make, while identifying the difference between effects on: **index eligibility**, **candidate inclusion**, **rank position**, **traffic exposure**, and **genuine user satisfaction**. Each is a separate outcome.

## Minimal dataset (one row per date × page × query × geo × device)

- experiment_id, assignment_id, cohort_id, url, canonical_url, query, query_class, country, language, device, date
- pre_registered_treatment, actual_change_timestamp, indexed_version_verified_at, last_google_crawl_if_known
- gsc_clicks, gsc_impressions, gsc_ctr, gsc_average_position, independent_rank_if_permitted, serp_feature_presence
- organic_landing_sessions_if_available, conversions_if_appropriate, update_rollout_indicator
- title_version, main_content_hash, internal_link_count, referring_domain_change_count (measurement proxies, not Google values)
- control_notes, outages, redirect_changes, canonical_changes, security incidents, exclusions

Data provenance must distinguish the Google Search Console export/API, first-party server logs, consented analytics and third-party SEO estimators. Do not put private business or user data in a public repository.

## Study A: query topicality / main content — P0

**Hypothesis:** better intent coverage and original useful detail can improve query-specific visibility relative to matched control pages.

Assignment: select pairs of eligible, stable pages within same site, same query-intent class, similar pretrend/traffic/age, no concurrent redirects. Randomly assign one per pair to treatment; keep control unchanged.

Treatment: substantively improve task completion, accuracy, clarity, missing information and page sections. Do not run pure keyword-stuffing tests or add unsupported claims. Keep titles/internal links unchanged for isolation.

Primary outcome: difference-in-differences in query-page impressions or stable geo/device matched rank, after *observed processing* of the updated content. Secondary: clicks, query breadth, index coverage and engagement. Set horizon based on actual recrawl/processing; no guaranteed universal number of days.

Failure conditions: treated pages fail indexing; sitewide update; massively unequal baseline trends; low sample coverage; edits affect redirects. Results cannot estimate Google's exact T* weight.

## Study B: editorial internal-link and anchor context — P0

**Hypothesis:** contextually helpful internal links to relevant target pages improve discovery and/or topical performance relative to comparable unaffected URLs.

Choose same-site target pairs matched by baseline and architecture. Add naturally descriptive links only where users benefit, without exact-anchor saturation, and preserve an unchanged control. Do not simultaneously rewrite target-body content.

Outcomes: indexing changes separately from rank, query classes that match natural anchor context, and click through the added navigation. Risk: changes affect crawling and architecture as well as link signal; cannot isolate PageRank from Anchors mechanically.

## Study C: original content and quality package — P0 observational/experimental

**Hypothesis:** pages containing unique evidence and genuine utility outperform otherwise comparable generic versions after controlling for intent and exposure.

Treat matched pages with original research, citations, accurate local information, clear source disclosure, up-to-date verifiable details. Do NOT present one hidden 'Q* score' as measured; compare downstream visibility and user outcomes.

## Study D: canonicalization and document identity — P0 technical gate

Audit 301, 308, 302, canonical and duplicate clusters. Success: Google-selected canonical and intended regional URL align with the intended index target; canonical-selected page receives impressions.

This is not a factorial 'ranking boost' experiment. Fix technical misconfiguration first, then test ranking separately.

## Study E: link-profile and expired domain networks — P0 compliance + observational

Do not generate paid links, artificial click traffic, doorways or low-value expired-domain repurposing as experiments. Audit historical domains for prior topic, actual utility, linking patterns, redirects, index status, and suspected spam-policy triggers.

Compare pre-existing organically earned editorial links and content quality using descriptive matched cohorts; label observed associations as correlational. Report a clear policy-risk flag, including expired-domain abuse / doorway / link spam guidance.

## Study F: device and GEO relevance — P1

Predefine markets (e.g., KR, ID, PH) and query-language groups; compare the same page's visibility by geo/device without assuming rank differences come from a single parameter. Validate correct language and regional URL selection and canonical before attributing changes to relevance.

## Analysis rules

- Pre-register hypothesis, assignment, main metric, exclusion criteria, and monitoring window **before changes**.
- Stratify by query/page/geo/device. A date is not an independent randomized unit if the same pages share site-level effects.
- Use per-page or per-query clusters for uncertainty estimates; avoid treating hundreds of daily observations as hundreds of independent treatments.
- Prefer randomized, matched controls and difference-in-differences; check pre-trends. If no control is available, report an interrupted time series as lower-grade evidence.
- If samples are small, report directional/interval findings without premature significance claims. Be explicit if the study is underpowered.
- Watch concurrent core/spam updates, holidays, seasonality, competitor launches, security incidents, and indexing delays.
- Track **outcomes** rather than inventing access to T*, Q*, PageRank or Navboost values.
- Observed CTR is entangled with rank and SERP appearance. Do not attribute CTR movement to Navboost without experimental evidence.
- Do not use any manufactured queries, artificial clicks or automated unauthorized SERP scraping.
- Separate data from inference: OBSERVED / ASSOCIATION / HYPOTHESIS / CAUSAL EVIDENCE / UNKNOWN.

## First three experiments to queue

1. Clean topicality + original utility on-page paired trial with fixed canonical and links.
2. Editorial internal-link relevance trial on another eligible subset.
3. Cross-GEO index/canonical and exact-match-domain descriptive panel — **not** a claims-of-causality experiment.

If a legitimate traffic sample or page-pair count is insufficient, collect baseline data and avoid claiming a treatment result.

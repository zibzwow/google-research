# R029 — Pre-registered SEO interaction and mediation study

Status: **design only**; no treatment executed. The objective is causal effects on **observable outcomes**, never reconstruction of hidden Google coefficients.

## A. Rank / intent panel (descriptive precursor)

For fixed `GEO × device × engine/source × time`, stratify exact queries:
- head brand and brand+GEO;
- navigational/login/app;
- review, legitimacy, transactional and specialized informational needs.

Record target URL and *actual clicked/displayed URL*, query, rank band, source type, site groups, snapshots; for owned sites include GSC page+query state, declared/Google-selected canonical, HTTP and crawl timestamps. Compare top1/top3/top10 presence and query→URL substitution. **A rank inversion is not a causal interaction.**

## B. 2×2 factorial for task content (A) × relevant internal links (B)

Four randomized comparable **non-overlapping network clusters**:
- Arm 00: neither change;
- Arm 10: improve task-specific factual/usable content only;
- Arm 01: add meaningful, crawlable, descriptive internal links only;
- Arm 11: both.

**Important network interference:** donor and recipient pages share crawl/link graph and can affect controls. Do not randomize adjacent URLs linked by common nav or leak treatments via shared templates. Prefer disconnected site sections/independent eligible site groups and verify spillovers; if not feasible, drop factorial causal claim and report descriptive evidence only.

### Pre-specify baseline and outcomes
- Primary observable: page cohort organic click / impression / rank-band performance per preselected query set, with device/GEO split and sufficient power.
- Primary *interaction estimand*: `(Y11−Y10)−(Y01−Y00)` on explicitly chosen scale (e.g., per-page normalized organic sessions), with uncertainty interval.
- Secondary: position for exact keywords, GSC impressions, exact landing URL, Google processed date, crawling and canonical stability, and CTR separately.
- Placebo queries and unaffected control pages; algorithm update window and competitor/source-mix log.
- Pre-registration: cohorts, minimum sample/effect, observational period, failure/stop criteria and analysis plan fixed **before** changes.

### Fatal confounders / exclusions
- Host migration, changed 301/canonical, leaked sitewide navigation or external link campaign while interventions run.
- GSC source/query/device aggregation differences, anonymized omitted query rows, incomplete rank depth treated as literal 101.
- Unverified processing: content or link change never picked up by Google.
- Post-hoc stopping on first gain; only publishing winners; treating an anonymous vendor case as directly transferable to iGaming.

## C. Title/snippet mediation test

To distinguish **ranking** from **CTR**:
1. Fix query panel and record pre/post SERP title and snippet, display/brand modules, query intent.
2. Monitor relative rank and impressions separately from clicks/CTR.
3. If clicks improve without rank or impression increase, report *presentation/CTR-consistent* effect, not new Navboost score.
4. Direct rank change and CTR change may co-occur; mediation is not automatically identifiable.

## D. Reporting requirements

For each outcome: hypothesis, exposed page groups and controls, exact changes, processing check, query/device/GEO, effect and interval, failures, alternate explanations, replication need. Distinguish interaction *on outcome scale* from interactions among unobservable proprietary features.

Export files with private metrics must remain outside this GitHub repo; commit only public protocols and sanitized/aggregated non-sensitive findings.

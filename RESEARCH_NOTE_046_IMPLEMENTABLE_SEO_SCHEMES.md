# R046 — Advanced organic SEO interventions, not an algorithm exploit claim

**Date:** 2026-11-04. **Audience:** Middle+/Senior. **Scope:** classic Google Web; R042 AI Search explicitly deferred. User asked to replace generalized wiki explanation with concrete repeatable promotion patterns and algorithm-oriented tests.

## Deliverable

**Primary artifact:** [Senior SEO Playbook (Russian)](wiki/SENIOR_SEO_PLAYBOOK_046.md) — **14 interventions**, each with trigger, implementation, Google-related mechanism, measurable acceptance, kill switch and rejected overclaim.

**Execution:** [14 scheme records](SCHEME_REGISTER_046.csv), [14 prospective experiments](EXPERIMENT_BACKLOG_046.csv), [12 explicit risk gates](SCHEME_RISK_REGISTER_046.csv).

No owner sites, real Google Search Console projects, private SERP exports, PageRank, Q* or Navboost were inspected in R046. **None of the intervention effects is claimed verified.** The repository already has archived vendor observations, but user did not authorize new empiricism or an ongoing monitoring task.

## Decision discipline

The Google documentation [Ranking Systems](https://developers.google.com/search/docs/appearance/ranking-systems-guide) confirms relevance, PageRank and page/site classes; [Canonical](https://developers.google.com/search/docs/crawling-indexing/canonicalization) and [Site Moves](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes) document URL identity and genuine migration; [Links](https://developers.google.com/search/docs/crawling-indexing/links-crawlable) documents crawlable anchor/context; [Localized versions](https://developers.google.com/search/docs/specialty/international/localized-versions) governs hreflang; [Spam policies](https://developers.google.com/search/docs/essentials/spam-policies) covers manipulative links, expired-domain, doorway and scaled-content abuse; [Site reputation](https://developers.google.com/search/blog/2024/11/site-reputation-abuse) warns that unrelated hosted sections may be independently evaluated; [Crawl budget](https://developers.google.com/crawling/docs/crawl-budget) describes limited relevance for small sites.

**We cannot infer current Google weights or guarantee top ranking**. We can use official external product behaviors as inputs for an operational intervention and evaluate local outcomes.

## Intervention groups

- **Access/identity P0**: S02 (canonical/301), S13 (mobile/index/render), S10 (real site moves).
- **Intent/content/graph P1**: S01, S03, S04, S05, S06; S11/S12 if actual site/policy or index-portfolio risk.
- **Display/earned source P2**: S07, S08, S09.
- **Causal guardrail for all**: S14 with matched query×URL×country×device×surface snapshots, separated release/crawl/index/serve clocks and four outcome classes (win, loss, inconclusive, not yet indexed).

Experiment-number parameters (2–5 contextual links, sample 10/10, 28-day baseline) are **team pilot design choices, not Google thresholds**. No automatic transfer of historical links, no fixed source-type SERP quotas, no fake PageRank/Information Gain, no illegal/source-impersonation tactics.

## Priority for actual application

Start by producing **two inputs**: matched query→intended URL→observed SERP mapping and indexed canonical/HTTP/JS ledger, then classify which scheme actually has a verified trigger. Do not commit to mass link purchases, expired domain repurposing or many doorway copies because those measures cannot be defended by the evidence archive and risk Google spam enforcement. In regulated verticals establish legal eligibility before any acquisition-oriented implementation.

## Linkage

- [R044 audit](RESEARCH_NOTE_044_GLOBAL_EVIDENCE_AUDIT.md), [R045 training](HANDBOOK_045_GOOGLE_SEARCH_SEO_RU.md).
- [R027 canonical](RESEARCH_NOTE_027_CANONICAL_SERVING_IDENTITY.md), [R029 signal interactions](RESEARCH_NOTE_029_QUERY_CONDITIONED_SIGNAL_INTERACTIONS.md), [R034 sections](RESEARCH_NOTE_034_SITE_SECTION_IDENTITY_INHERITANCE.md), [R035 link spam](RESEARCH_NOTE_035_LINK_NEUTRALIZATION_ENFORCEMENT.md), [R036 brand](RESEARCH_NOTE_036_BRAND_NAVIGATIONAL_SITE_IDENTITY.md), [R037 geo](RESEARCH_NOTE_037_MULTILINGUAL_GEO_SERVING.md), [R039 SERP](RESEARCH_NOTE_039_SERP_COMPOSITION_SOURCE_TYPES.md), [R040 time](RESEARCH_NOTE_040_ASYNCHRONOUS_SIGNAL_CLOCKS.md), [R043 technical](RESEARCH_NOTE_043_PAGE_EXPERIENCE_CWV_RENDERING.md).

**Known limitation:** This is a sourced experimental strategy, **not** a successful live ranking exploit or an empirically calibrated model.

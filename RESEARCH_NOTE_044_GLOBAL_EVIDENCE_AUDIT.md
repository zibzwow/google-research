# R044 — Global source-weighted audit of the Google Search Reconstruction theory archive

**Date:** 2026-11-04. **Scope:** classical Google organic Web ranking and SEO methodology. R042 generative AI Search remains **explicitly DEFERRED, NOT COMPLETED**, at the user's request. No additional private data were opened; no commercial sites were inspected, modified or experimentally influenced.

## Executive answer

**The archive has achieved a useful, defensible *mechanism and diagnosis framework*. It has NOT recovered the current 2026 Google ranking formula, hidden values/weights, candidate-stage membership or robust quantitative predictions.** A correct answer to "why not TOP" must first distinguish content accessibility, indexed identity, query intent, competing page relevance, accepted quality/link signals, serving/surface selection and metric definitions. Several hidden-stage hypotheses can produce the same observed ranking; the right answer often is to **abstain from attributing a single cause**.

### Repository inventory, directly enumerated via Git tree on 2026-11-04, pre-R044 commit

- **309 files** and **319 tree entries** including directories.
- **42 research note markdown files** with numbered IDs covering R002–R041 plus R013B and R043; **R001 has no separate `RESEARCH_NOTE_001*.md`** and is the baseline project foundation, not a missing measured study. **R042 has no research note** because explicitly deferred.
- **25 mechanisms** in [R030 original registry](MECHANISM_REGISTRY_030.csv) and **28 earlier reconciliations** in [R030 contradictions](CONTRADICTION_AUDIT_030.csv).
- **24 evidence-register CSV files**, **10 hypothesis-matrix CSVs**, **11 prototype implementation files** and **12 test files**. Counts of files are **not evidence of 25 verified score factors or Google's deployed architecture**.
- **R033's ten theory gaps:** nine topics were expanded in R034–R041/R043, and one (AI Search R042) was deferred. These are **theory coverage**, not empirical validation.

Inventory and sources **were checked**, but this audit is **not a literal line-by-line revalidation of every URL inside all 309 files**; it cross-examines the central architecture, R030/R033 gatekeepers, latest topic notes, current official public docs and key contradictory claims. Older historical versions remain immutable.

## 1. Epistemic result: evidence strength, deployment, causality and operationality are orthogonal

Use **five independent columns** for every causal-sounding statement:

1. **Source trust/type:** A official product, B dated authenticated testimony/court exhibit, C archived technical schema, P patent, R academic IR work, D study or observation, M conditional math, E speculation.
2. **Exact product/locale/date applicability:** Web versus other Google products, 2024/2025 historic architecture versus 2026 official help, review system language scope.
3. **What claim it proves:** existence of a component, documented behavior, proposal or *observed outcome*. Not an implicit coefficient.
4. **Causal identifiability:** can a current SERP, GSC report or external Ahrefs export uniquely distinguish mechanisms? Usually no for internal ranking.
5. **Practical visibility:** owner GSC indexed canonical and verified bot logs partly observable; Google accepted link credit, raw Navboost, live Q* and T*, candidate filters hidden.

A court transcript describing `Final IR`/`T*`/`Q*` is strong B evidence that engineers described these mechanisms at that time, but not a live 2026 formula. A current product document about canonicalization is A evidence about external behavior, not Google Search internal code structure. A schema field `contentEffort` exists in the 2024 archive, not automatically in production ranker. A patent titled Information Gain is a proposed context-relative method, not a current Web Search score.

**Do NOT attach confidence percentages, made-up score tables or "Google coefficient" weights to evidence grades.**

## 2. What the audit confirms across Google Search layers

[35 knowledge verdicts](KNOWLEDGE_VERDICTS_044.csv) are classified with source grade and **allowed vs forbidden inference**; [25 original R030 mechanisms](MECHANISM_COVERAGE_044.csv) are cross-referenced to R034–R043 updates.

### Strongest directly documented public mechanisms (A)

- **Discovery/crawl/index/mobile/render:** Googlebot eligibility, smartphone indexing, WRS JS rendering, crawlable `a[href]`, asynchronous propagation, and 2026 Googlebot 2MB per-URL byte fetching including **response headers**.
- **Canonical/duplicates/redirects:** declared hint vs Google-selected representative; duplicate clustering; legitimate alternate older URL in results after redirects; full translations vs same-language near duplicates and hreflang mapping.
- **Search understanding:** RankBrain/BERT/neural matching named as Google systems, but their exact deployment details, code and final scoring contribution are unknown.
- **Links and core ranking:** PageRank continues in Google's official ranking systems. Accepted contribution of individual donors is **not exposed** by vendor domain counts. Link-spam neutralization and manual actions are different consequences.
- **Quality/content/sections:** helpful/original content and no prescribed word count; page and site-level signals; separate handling for markedly independent site portions in some contexts; spam policies on scaled content/thin affiliates/doorway/scraping.
- **Serving:** Site Diversity usually two site links with exceptions; featured snippet dedup, SERP compound elements and GSC position accounting vary by result feature.
- **Special subtypes and UX:** named Reviews System applies to standalone editorial review in its documented language list; Review rich stars are distinct. CWV used by rank systems, no one Page Experience Score, fast Lighthouse 100 doesn't guarantee rank.
- **Time:** Google recrawl requests, canonical re-evaluation, migration, quality/spam re-evaluation, feature/metric reporting use different timelines. No single SEO reset timer.

Official anchor docs: [Ranking systems](https://developers.google.com/search/docs/appearance/ranking-systems-guide); [canonicalization](https://developers.google.com/search/docs/crawling-indexing/canonicalization); [page experience](https://developers.google.com/search/docs/appearance/page-experience); [helpful content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content); [spam policy](https://developers.google.com/search/docs/essentials/spam-policies); [link-spam updates](https://developers.google.com/search/docs/appearance/spam-updates).

### Strong historical engineering descriptions (B) — highly informative but not live code

- [R029](RESEARCH_NOTE_029_QUERY_CONDITIONED_SIGNAL_INTERACTIONS.md), [R021](RESEARCH_NOTE_021_GOOGLE_SCORING_ARCHITECTURE.md) analyze H.J. Kim's 2025 exhibit PXR0356 and Pandu Nayak's PXR0357. Evidence includes **T*** topicality (Anchor/Body/Clicks), **Q*** quality with PageRank, historical QD Navboost, RankEmbed, `Final IR` and high-level transforms/reranking. Some specialized query contexts may shift quality treatment.
- The [2024 antitrust fact findings audited in R024](RESEARCH_NOTE_024_QUERY_CANDIDATE_RETRIEVAL.md) report a multi-stage candidate funnel, on a 2024 architecture timeline.
- **No 2026 ranking feature vector, weights, exact candidate budget or final execution order.** Do not model the historical evidence as literal sequence of current services; names may persist while implementation changes.

### Weaker direct production evidence (C/P/R/D/M)

- [R014](RESEARCH_NOTE_014_CONTENT_WAREHOUSE_AUDIT.md) contentEffort/quality fields = **archived schema** and names, no proof of active site signal or weights. R038 re-contextualized, **not newly discovered**.
- [R028](RESEARCH_NOTE_028_TEMPORAL_HISTORY_SIGNALS.md) patent dated 2003 on domain history/shift is a proposal; [R038](RESEARCH_NOTE_038_CONTENT_ORIGINALITY_VALUE.md) Information Gain patent describes session-relative new information. Neither demonstrates a current site-age filter or novelty score.
- [R010–R011](RESEARCH_NOTE_011_HYBRID_CANDIDATES_IMPLEMENTATION.md) offline candidate search and other Python demos are explainable prototypes: **187/187 historically reported local synthetic tests** do not validate Google's rank model.
- [R031](RESEARCH_NOTE_031_DIAGNOSTIC_VALIDATION.md) 32/32 constructed fixtures demonstrate **internal consistency of our own deterministic diagnosis rules**, not external classification performance; full 38 Node tests were not asserted independently run there.
- [R032](RESEARCH_NOTE_032_VENDOR_OBSERVATIONAL_AUDIT.md) real historic *vendor* exports: 4 snapshots, 40 Organic + 4 PAA rows, **four of four not controlled on missing device/language/mode fields**. R032 ingestion produced 10/10 local unit tests but did not validate why Google ranked specific documents. R032 Phase B remains paused.
- Third-party correlational studies and selected SEO split tests show **local traffic effects**; cannot isolate hidden Q*/T*/Navboost/CWV or generalize coefficients.

## 3. The 28 apparent conflicts reconciled, not 28 Google system contradictions

[Updated reconciliations](RECONCILIATION_LEDGER_044.csv) cover cases where different words describe different variables:

1. **Ranked/document identity:** rel canonical vs Google-selected canonical, old redirected URL displayed as alternate, screenshot URL vs indexed representative, full translation vs header-only duplicate.
2. **Signals vs indicators:** Ahrefs referring domains vs accepted PageRank, GSC CTR vs Navboost, historic `contentEffort` vs live article quality, information-gain patent vs Google indexing/ranking.
3. **Spam vs recovery:** losing previously credited artificial links ≠ having an independent negative manual penalty; removing spam links won't restore artificial credit, and manual revocation doesn't promise full recovery.
4. **Serving vs ranking:** a social/video/forum source is not a fixed quota; Site Diversity not hard cap; rich snippets, Pros/Cons, AI results, PAA have different eligibility and metric semantics. **R042 out of scope**; earlier R039 discussion of AI is historical/source context only.
5. **Google measurements:** a GSC parent position can represent multiple links; vendor ordinal not GSC rank; property clicks/position not raw per-page state; newest report not internal processing timestamp.
6. **CWV vs access:** failing mobile JS, lost body behind Googlebot cutoff or inaccessible anchors is content eligibility, not merely a poor PageSpeed score.
7. **Quality vs review scope:** named Reviews System supported languages differ from a Product snippet feature's language list. E-E-A-T is no single public factor; word count not a prescribed ranking variable.

The **overlooked false conflict**: a page may have **unchanged HTML served via 304** while Google can recalculate URL signals; conversely a page's body may have changed on the server but not yet been indexed. These are distinct technical observation states, not contradictions.

## 4. Which original gaps are covered — without claiming solved Google production internals?

[R033-gap ledger](R033_GAP_RESOLUTION_044.csv): nine theoretically investigated topics (R034 independent site sections, R035 link neutralization, R036 brand/user intent, R037 languages, R038 content originality, R039 SERP composition, R040 propagation/recovery clocks, R041 editorial review scope, R043 mobile/CWV), and AI Search R042 **deferred by user**. **All nine retain hidden internal conditions or missing calibrated effects.**

**Conclusion:** theoretical topical *coverage* high, empirical *identification* low. Research phase number ≠ independent source count or verified Google ranking factor count.

## 5. Remaining high-priority blind spots (not gaps that disappear just by rewording theory)

[18 open and deferred questions](UNRESOLVED_GAPS_044.csv), of which 17 concern the active classic Web scope and one is R042 deferred. The main P0 set:

- **Current candidate membership and pruning:** absent top10 cannot distinguish retrieval, lower final score or SERP serving. A public screenshot doesn't reveal what was discarded earlier.
- **Signal aggregation and interaction:** T*/Q*/PageRank/Navboost historical architecture known, numeric and query-conditioned effects inaccessible in live 2026.
- **Google accepted link credit:** Ahrefs backlinks and DR are convenient proxies, **not Google's actual recognized edge weights**; URL/domain reuse and topical history complicate attribution.
- **Brand navigation vs source types:** user intent changes and competing source-type mix could explain why branded results rank different sites across countries, but no fixed Google editorial/social/official quota is documented.
- **Site/page/section assessment unit:** page/site signals and separate section handling documented, but numeric grouping boundaries remain unknown.
- **Document continuity across redirects/canonical/content/geo changes:** index representative transfer is distinct from old link benefits and independent from history filters.
- **External validity:** synthetic fixtures and vendor snapshots haven't been independently checked against owner confirmed GSC/canonical and matched query context. User explicitly deferred providing real data.
- **User behavior:** court-described Navboost and exposure correction cannot be read off GSC CTR.

P1: review classifier decision boundary, time clocks, CRUX input aggregation, source-specific SERP visibility and cross-lingual candidate competition.

## 6. Practical conclusion: a reliable five-gate SEO reasoning process

These steps are **analyst logic** built from docs, not a claimed internal Google ranking pipeline:

**Gate 1 — Measurement valid?** Exact query, country, device, interface/query language, provider measured timestamp and SERP mode must be comparable. For vendor data remember export timestamp may differ from actual capture.

**Gate 2 — Page and URL usable?** HTTP/robots, smartphone Googlebot, main body/rendered DOM, real internal links, new content in indexed Google snapshot, and Google-selected canonical on an owner verified property (if available). Avoid forcing owner-only facts about third parties.

**Gate 3 — Intent and candidate relevance?** Classify head-brand vs country/task/independent review/source type; separate a document being relevant from being one of selected retrieved candidates. Never assert a hidden stage solely from absence of rank.

**Gate 4 — Competitive signal classes?** Review original value, trustworthy content, reasonable site/source relevance, legitimate accepted-link hypothesis and documented spam/manual-action status. Do not equate vendor RD to PageRank or old URL 301 to credit preservation.

**Gate 5 — Serving, delay and outcome?** Site Diversity/canonical alternate, rich/PAA feature slots, reporting lag, public update timeline and relative competition. A CTR fall can be changed exposure while rank remains steady.

**Stopping rule:** When all observable prerequisites appear satisfied yet rank remains low, valid conclusion is: "**the public evidence doesn't uniquely identify Google's candidate/ranking/serving reason**"; list discriminating hypotheses. Do **not** invent Google score, active penalty, or promised recovery date.

## 7. Plan after R044: avoid low-value endless theoretical notes

- **R045, if theory-only continues:** distill the archive into a **single Russian-language SEO diagnostic handbook for junior/middle** with a transparent evidence status for every claim, checklists, and a "what not to claim" chapter. This is consolidation, not discovery of another "secret factor".
- **R032 Phase B:** only when user explicitly elects to provide new real data, test diagnostics on independently adjudicated query×URL×GEO×device observations with dates and ownership-known indexed canonical. **No request for data now.**
- **AI Search R042:** remains **deferred/not completed**, excluded from R045, unless user later changes scope.
- **Research stopping criterion:** no further broad factor-list research without a *new primary source*, a falsifiable missing mechanism or a distinct contradictory finding. More summaries cannot reveal redacted 2026 Google coefficients.

## 8. Source status and integrity

**Source trust ≠ current production status ≠ causal reliability.** This audit revisited public official docs for Google ranking systems, page experience, canonicalization, spam and reviews; historical DOJ evidence is summarized from archived R021/R029 primary-source reviews; no fresh authenticated Google backend, no raw Google source or secret scoring parameters. Counts measure repository artifacts, **not** factual truth, model performance or analysis completeness. No new actual SEO files, domains or private customer datasets accessed in R044.

- [Official Ranking Systems](https://developers.google.com/search/docs/appearance/ranking-systems-guide)
- [Canonicalization](https://developers.google.com/search/docs/crawling-indexing/canonicalization)
- [Page Experience](https://developers.google.com/search/docs/appearance/page-experience)
- [Content Quality](https://developers.google.com/search/docs/fundamentals/creating-helpful-content)
- [Spam Policies](https://developers.google.com/search/docs/essentials/spam-policies)
- [Spam Updates](https://developers.google.com/search/docs/appearance/spam-updates)
- [Named Reviews System](https://developers.google.com/search/docs/appearance/reviews-system)
- [Googlebot 2MB response limit, corrected 2026-10-29](https://developers.google.com/search/blog/2026/03/crawler-blog-post)
- [Archived 2025 court evidence synthesis](RESEARCH_NOTE_029_QUERY_CONDITIONED_SIGNAL_INTERACTIONS.md)
- [Prior diagnostic rule set](RESEARCH_NOTE_030_UNIFIED_DIAGNOSTIC_FRAMEWORK.md)
- [R033 gap audit](RESEARCH_NOTE_033_THEORY_GAP_AUDIT.md)

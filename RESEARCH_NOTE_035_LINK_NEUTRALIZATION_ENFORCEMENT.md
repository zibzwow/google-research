# R035 — Link-credit neutralization, algorithmic spam, manual enforcement and quality recovery

**Research date:** 2026-11-03. **Mode:** source-forensic theory only. **No new GSC/Ahrefs user data, no controlled experiment on live sites, no hidden Google scores.**  
**Prior work:** [R013B](RESEARCH_NOTE_013B_LINK_SIGNALS_NEUTRALIZATION.md), [R016](RESEARCH_NOTE_016_PUBLIC_UPDATE_NATURAL_EXPERIMENTS.md), [R021](RESEARCH_NOTE_021_GOOGLE_SCORING_ARCHITECTURE.md), [R028](RESEARCH_NOTE_028_TEMPORAL_HISTORY_SIGNALS.md), [R034](RESEARCH_NOTE_034_SITE_SECTION_IDENTITY_INHERITANCE.md).

## Executive discoveries

1. Google **explicitly describes credit nullification**: December 2022 SpamBrain link-spam rollout detected both sites **buying links** and sites **created to pass outgoing links**. Rankings may fall because unnatural links stop conferring positive credit. This does **not** require a standalone negative penalty applied to the target domain. The claim is **existence** of such a mechanism, not a statement that all link losses are neutralization or all link spam never produces penalties. [R35-01,02]
2. Google says **link spam update recovery is asymmetric**. Even after corrective actions, previously received benefit from spam links may not come back, because the links' effect has been removed; compare with ordinary algorithmic spam compliance improvements, which may take months, and core quality reassessment, also potentially taking months. **These are different processes, not a common "Google penalty timeout."** [R35-03..05]
3. **Manual actions are explicitly observable to verified owners** in Search Console, including action type and affected patterns, and allow a reconsideration request. An empty Manual actions report rules out a **current manual action visible for that property**, not automatic policy classification, link neutralization, a core quality change, or an unobserved ranking/canonical issue. A legitimate owner's recorded manual action is stronger evidence than a rank chart. [R35-06..08]
4. Historical 2016 Penguin 4.0 engineering communication reports **granular** spam devaluation and faster processing after recrawling/reindexing, versus former whole-site-focused behavior. **It must not be universalized to all Google anti-spam as of 2026**, nor does "devalue" guarantee strictly nonnegative treatment of every spam source. [R35-09,10]
5. 2024 circulated *Content Warehouse API v0.4.0* contains **`AnchorsAnchor` attributes** such as `sourceType`, `pagerankWeight`, `creationDate`/`deletionDate`, `expired`, `forwardingTypes`, `originalTargetDocid`, and `linkTags`; `Anchors` describes dropped/redundant local/nonlocal anchor counts. **Field names and internal comments do not prove Google Search's currently deployed link trust filters, coefficients, or automatic expired-domain link zeroing.** [R35-11..15]
6. Google-owned **US7346839B2**, historically proposed (priority 2003, granted 2008), describes possible topical-focus reassignment of expired domains and discount of earlier links. This is a separate **proposed temporal devaluation** mechanism; do not present it as proven current spam model. [R35-16]
7. **Google's disavow tool does not equal SpamBrain neutralization.** In 2021, Ahrefs voluntarily disavowed 3,476 links to three editorial pages, then reversed the disavow after four weeks; rank/visibility proxies declined and partly recovered, but heterogeneous outcomes, concurrent SERP changes and 3-page sample prevent recovering current Google links weights. Removing a disavow can allow links to count again *if Google otherwise accepts them*; it does **not** override Google's independent spam judgment. [R35-17..19]
8. **A million-SERP correlational sample is not evidence of accepted-link score weights.** Ahrefs (2025-01-30) used top 1M US keywords by estimated search volume, top 20, reported Spearman ρ≈0.255 for referring domains vs rank order; sampling excludes long-tail and non-US, reverse causality/brand/exposure and latent relevance remain. 0.255 is **not** 25.5% of ranking score. [R35-20,21]
9. SISTRIX (2022-12-19/20) observed sharp visibility declines in several US/UK domains near the link-spam rollout, but the contemporaneous helpful content update **overlapped**; no owner GSC manual-action data or randomized control was provided. These are real *vendor observations* with major cause ambiguity. [R35-22,23]
10. Google distinguishes **link neutralization**, **automatic policy-related classification**, **manual action**, **broader quality/core re-evaluation**, **independent section assessment** (R034) and **URL/redirect/canonical signal reassignment** (R027–R028). A drop on stable indexed URLs cannot uniquely identify which applied. [R35-24..31]

## Six distinct mechanisms, one similar visible symptom

| Process | Conceptual unit | Owner-visible evidence | Recovery mechanism / clock | Causal inference limit |
|---|---|---|---|---|
| **N: Neutralization of artificial link credit** | Edge/source/target link-based contribution, actual unit unknown | No per-link Google acceptance indicator; no manual notice required | Former spam-derived benefit may **not** be recoverable by deleting offending links | Normal RD count still exists in vendor graphs |
| **A: Algorithmic spam assessment / exclusion** | Page/section/site as system determines | No direct report of each automatic score | Improvements might be recognized as systems reassess over months | Missing notice **does not rule out automatic action** |
| **M: Manual action** | Verified property + specified affected page patterns | Google Search Console Manual Actions + messages | Correct violation and request review; reviewed by Google | A ranking drop **alone** never proves M |
| **Q: Core/quality re-evaluation** | Query/page/site and quality classifiers | No "Q* penalty" report; check content and trends | Improvements can take days or months; next core update is not strictly required | Not necessarily spam; demand/rank mix can mimic |
| **S: Section independence / lost inherited benefit** | Independently classifiable subsite/portion | May be inferred from scope; special site reputation notices are narrower | Gradual reassessment of section independently | Classification ≠ penalty; policy EEA exception narrow (R034) |
| **I: Identity/temporal reassignment** | URLs, canonicals, redirects, historical linked docs | HTTP old/new, own GSC selected canonical (dated) | Depends on recrawling/indexing/source recrawl, no universal 301 transfer time | Off-topic expired domain can differ from legitimate transfer |

**Critical:** these mechanisms can co-occur. There is no proven universal chronological waterfall or exclusive classification for Google Web 2026.

## 1. Direct Google evidence, not dependent on a publicity narrative

### 2022-12-14 SpamBrain statement

Google's Search Central blog says the new system detects both the purchaser and source used for **unnatural outbound link passing**, and that ranking may change from lost credit. No numerical link classification feature, threshold, per-site impact or 2026 live implementation details are released. Source: https://developers.google.com/search/blog/2022/12/december-22-link-spam-update

### Spam update guidance, last updated 2025-12-10

Automated anti-spam is continuous; selected updates are announced. A site's changes may be recognized after months. Specifically, a link spam update can remove a previously received artificial benefit that **cannot be regained as that link-derived benefit**. This doesn't mean legitimate new links or unrelated site improvements can never produce fresh ranking gains. Source: https://developers.google.com/search/docs/appearance/spam-updates

### 2016 Penguin granularity

Google's original September 2016 statement, preserved on a publication mirror and Google ranking guide's historical entry, describes a move to "more granular" link-spam devaluation and periodic→faster processing. Archived statement: https://www.googblogs.com/penguin-is-now-part-of-our-core-algorithm/ ; current guide: https://developers.google.com/search/docs/appearance/ranking-systems-guide . Independent 2016 interview with Gary Illyes draws the useful contrast between **devalue** and **demote**, but is **secondary reporting about that era**, not a strict proof all 2026 automatic spam systems use edge-wise no-penalty treatment: https://searchengineland.com/google-penguin-doesnt-penalize-bad-links-259981

### Manual actions report is a separate review surface

Google documents explicit messages in Search Console, descriptions and URL patterns; a subdirectory can be impacted while other sections are not. A reconsideration request for manual action is not an appeal procedure for every automatic quality re-evaluation. **Security Issues** is another report and is not the same as Manual Actions. Source: https://support.google.com/webmasters/answer/9044175

### Disavow must not be routine

Google says most sites don't need disavow; it recommends its use **only when many spammy/artificial/low-quality links AND a manual action or real likelihood of one**, warning that misuse can harm traffic. Don't use it simply because a vendor metric calls donors "toxic" or because a site lost rankings. Source: https://support.google.com/webmasters/answer/2648487

## 2. Leaked anchor representation: what it can and cannot establish

Archival [AnchorsAnchor](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.AnchorsAnchor.html) and [Anchors](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.Anchors.html) reference:
- `sourceType` (source document category/quality), `pagerankWeight` (linkmaps weight for pageranker), `linkTags` (typed metadata), `isLocal` (not the same as Mustang onsite/ondomain/offdomain handling), and `creationDate`/`deletionDate`.
- `expired` flag (corresponding to an expired-domain condition, **not a published zero-weight decision**).
- `forwardingTypes` + `originalTargetDocid` when anchors were forwarded to a canonical under certain URL map processing.
- `homepageAnchorsDropped`, `localAnchorsDropped`, `nonlocalAnchorsDropped`, `redundantAnchorsDropped` in anchor-aggregate structures. Names suggest some links may be dropped/redundant in **data processing**, but the source warns these are not populated by Alexandria and uses other fields for that processing, so **these are not evidence that Google's anti-spam software zeroed a link**.

**Do not infer** `pagerankWeight` → actual live 2026 PageRank; `expired=true` → bad link; `isLocal` → always ignored; `*_AnchorsDropped` → spam enforcement; vendor first-seen → Google first-seen. Field scope and provenance must be preserved.

## 3. Why link count, link quality and Google-used credit are different concepts

Proposed analytical separation — **not an executable Google formula**:
```text
VendorDetectedEdges(t)   — edges currently in Ahrefs/Majestic/Semrush graph
GoogleKnownEdges(t)      — links crawled and processed, hidden to us
GoogleEligibleEdges(t)   — subset of GoogleKnownEdges after filtering, hidden
EffectiveContribution(q,t) = proprietary function of eligible links and context
```
Set inclusion is illustrative: sources can have different indexes, canonical names, temporality and edge eligibility; no simple one-to-one mapping. Link role may be discovery, topicality/anchors T*, quality/PageRank to Q*, and canonical forwarding (R013B, R021, R027). **Nullifying one of those roles doesn't prove all roles disappear together.**

### Toy example (pure reasoning)

Suppose a page once received organic outcome 100 and later 60, while vendor RD stayed 500. A hypothetical decomposition could be:
```text
Old observed outcome = page/intent strength + some accepted links + other factors
New outcome = page/intent strength + fewer accepted links + other factors
```
No observed `RD=500` identifies Google acceptance or effect size. The **same** rank pattern can arise if competitors improved or canonical changed. The toy variables are not Google latent scores and cannot be fitted to rank directly.

## 4. Independent experiments: what really follows

### Ahrefs 2021 — direct manipulation of disavow, tiny cohort

3,476 links disavowed across **three** Ahrefs blog pages Aug 17–Sep 14; then disavow lifted. Their internally estimated search visibility and some GSC patterns declined, then generally improved, but each page's dynamics differed and competitors/snippets moved. This is a **small, self-run intervention without adequate independent randomized controls**, and disavow processing may lag with source recrawls. It does not estimate link-spam neutralization, link weight for other sites or guaranteed improvement if disavow is removed. https://ahrefs.com/blog/impact-of-links/

### Ahrefs 2025 — correlational high-volume panel

For 1m highest-volume US keywords and top20 results: Spearman ρ for refdomains ≈0.255; for backlinks ≈0.248; for DR ≈0.131 (per vendor scoring). These are **low correlations**, affected by selection and reverse causality, and cannot be converted to algorithmic % weights or extrapolated to brand KR/ID/PH directly. https://ahrefs.com/blog/links-matter-less-but-still-matter/

### SISTRIX Dec 2022 — overlapped updates

SISTRIX reports notable drops among selected domains during Dec 14–20 in its US/UK visibility index, but its own authors warn another *helpful content update was ongoing*, and they did not inspect affected content or obtain manual-action statuses. This is **a dated vendor cohort observation, not a verified SpamBrain attribution**. https://www.sistrix.com/blog/december-link-spam-update-generally-quiet-clear-candidates/

## 5. A non-overfitted theory of recovery

| Observed class | Necessary condition for a *particular* recovery path | Why a ranking rebound is not guaranteed |
|---|---|---|
| Voluntary disavow of otherwise eligible editorial links | Stop asking Google to ignore those links, then their current eligibility/processing may be reevaluated | Other relevance/competition and link history change |
| Google already nullified manipulative links | Not enough merely to undo disavow; those old artificial credits remain unearned | No positive contribution to restore; page must compete on other merits |
| Manual action | Resolve violation, request review, receive revocation | Loss of spam-derived boost and normal ranking continue |
| Algorithmic spam classification | Cease violations and allow systems to reassess | No fixed signal refresh/clock, multiple overlapping classifications |
| Core quality reassessment | Demonstrate sustained user-first utility relative to competing sites | Indexing/retraining/competitive landscape change at different speeds |
| Independent section evaluation | Demonstrate actual section quality, not merely parent reputation | Parent site signal inheritance may not resume |
| Migrated/repurposed URL | Relevant mapping, stable content/index/canonical, source links may need recrawl | Old domain link intent/topicality may no longer apply |

**Key negative inference:** a previously artificial benefit disappearing is not an extra separate penalty that can automatically be "lifted" by waiting 30/60/90 days. No universal expiration date for link suppression or ranking restoration was identified.

## 6. Falsifiable hypotheses, without requesting user data

H35-01: A verified manual action can coexist with link neutralization; revocation may improve eligibility without recreating fake link credit.
H35-02: A vendor RD-stable visibility fall can reflect *lost accepted contribution* without visible link deletion — but so can competitor shifts and canonical changes.
H35-03: In a controlled disavow experiment of **legitimate** links, reversibility depends on later processing; irrelevant to permanent spam credit.
H35-04: One target source may be ignored/discounted but still available for discovery; no current per-edge role map is public.
H35-05: Spam update date coincidence remains insufficient under overlapping site moves, core/helpful update, demand and vendor measurement error.
H35-06: Changed topic and domain ownership may affect old anchor relevance independently of SpamBrain (historical patent only).
H35-07: Quality + link effects can change together, and site/section independence changes which page-group prior applies (R034).
H35-08: A site with no manual-action notice can nonetheless face automatic spam classification or link-credit loss.
H35-09: There is no fixed recovery waiting period across distinct mechanisms.
H35-10: SpamBrain's role includes assessment of **outgoing linking sources**, not only targets receiving those links.

See [HYPOTHESIS_MATRIX_035.csv](HYPOTHESIS_MATRIX_035.csv).

## 7. Conclusions for wiki and triage

The question **"Why did it fall despite same RD?"** is insufficiently specified. A defensible explanation distinguishes:
1. Exact query/GEO/device/time and rank URL (R030/R032).
2. Indexed and chosen canonical (owner-only GSC where authorized).
3. Verified manual action? If yes, known action class; if no, *not proof of algorithmic clean bill*.
4. Timing of link spam update, core update, site move, content change, competitor move; changes are **confounded until isolated**.
5. Link graph lifecycle and topic/source context, without equating Ahrefs RD to accepted PageRank.
6. Whether the outcome changed on page, folder, host or entire site; R034 independent sections.
7. Further testing possible? If no clean control, report hypotheses and abstain from cause.

**Never prescribe disavow en masse**, never claim a known hidden SpamBrain classification, never infer penalty from visibility alone, and don't give link-scheme evasion recipes. Relevant recommendations focus on transparent, useful content and legitimate site improvement.

## Sources / evidence boundaries

- [Google 2022 SpamBrain link spam announcement](https://developers.google.com/search/blog/2022/12/december-22-link-spam-update)
- [Spam updates](https://developers.google.com/search/docs/appearance/spam-updates)
- [Spam policies](https://developers.google.com/search/docs/essentials/spam-policies)
- [Manual Actions report](https://support.google.com/webmasters/answer/9044175)
- [Google Disavow Links help](https://support.google.com/webmasters/answer/2648487)
- [Google Core Updates](https://developers.google.com/search/docs/appearance/core-updates)
- [Ranking Systems: Penguin](https://developers.google.com/search/docs/appearance/ranking-systems-guide)
- [Historical 2016 official Penguin text mirror](https://www.googblogs.com/penguin-is-now-part-of-our-core-algorithm/)
- [Gary Illyes 2016 interview](https://searchengineland.com/google-penguin-doesnt-penalize-bad-links-259981)
- [Leaked Content Warehouse anchor schema v0.4.0](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.AnchorsAnchor.html) and [aggregate schema](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.Anchors.html)
- [Historical Google patent US7346839B2](https://patents.google.com/patent/US7346839B2/en)
- [Ahrefs 2021 voluntary disavow intervention](https://ahrefs.com/blog/impact-of-links/)
- [Ahrefs 2025 million-SERP cross-sectional study](https://ahrefs.com/blog/links-matter-less-but-still-matter/)
- [SISTRIX Dec 2022 vendor observation](https://www.sistrix.com/blog/december-link-spam-update-generally-quiet-clear-candidates/)

**No live Google 2026 link-acceptance vector, Q*/PageRank weights or spam thresholds found. No new private data accessed and no production website changes.**

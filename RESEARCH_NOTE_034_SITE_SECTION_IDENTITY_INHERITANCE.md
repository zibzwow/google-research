# Research 034 — What is a "site" to Google? Section identity, inherited site quality and independent evaluation

**Date:** 2026-11-03  
**Status:** source-forensic **theory completed**; Google production grouping and signal coefficients remain unknown. No user data, experiment or live site changes.  
**Lineage:** [R014](RESEARCH_NOTE_014_CONTENT_WAREHOUSE_AUDIT.md) → [R015](RESEARCH_NOTE_015_SITE_QUALITY_NSR_DEMOTIONS.md) → [R027](RESEARCH_NOTE_027_CANONICAL_SERVING_IDENTITY.md) → [R029](RESEARCH_NOTE_029_QUERY_CONDITIONED_SIGNAL_INTERACTIONS.md) → [R033](RESEARCH_NOTE_033_THEORY_GAP_AUDIT.md).

## Executive findings

1. **Current Google Web Search guidance confirms combined page-level + site-wide signals/classifiers** but says good site signals do not force every page to rank well, and poor signals do not force every page to rank poorly. This rules out a publicly proven, universal "domain score" as a sufficient ranking formula. [G34-01]
2. The *November 19, 2024* [Google Search Central announcement](https://developers.google.com/search/blog/2024/11/site-reputation-abuse) directly confirms that its systems assess whether a section is **independent or starkly different** from the host's main content, and may treat that section as a standalone site for ranking purposes. The resulting loss of inherited benefit **is not necessarily a demotion or spam action**. [G34-02]
3. The current *2026 site reputation policy* is unusually explicit: Google **generally presumes individual/new pages resemble other pages on the domain in overall quality**. Certain policy-related section classifications can remove that presumption. Google explicitly says the separate portion **does not instantly lose all host signals**, learns to rank independently **over time**, and **the classification itself is not a ranking signal**. This establishes **general existence of a quality prior and scoped exception** but not its numeric value or exact mapping to NSR. [G34-03,04,05]
4. *August 28, 2026* Google announced that, **from August 30**, manual-action consequences under **this specific site reputation abuse policy** differ by searcher location: direct effect on affected section **outside EEA**, **no manual-action impact within EEA**; inside EEA the affected section **may** instead be separated and evaluated on its own merits. This is **not** a blanket relaxation of all spam policies, not a statement of global ranking equality, and not automatically applicable to pages simply related to iGaming. [G34-06,07]
5. A publicly circulated *2024 Content Warehouse API v0.4.0* schema describes **`siteChunk`**, **`secondarySiteChunk`**, **`nsrdataFromFallbackPatternKey`**, **`site2vecEmbedding`**, **`nsrEpoch`** and page-level **`deltaSubchunkAdjustment`**. These support the plausibility of **hierarchical group-quality computation with fallback**. They do **not** prove the present 2026 runtime, nor that policy-oriented independent-section classification is the same as NSR sitechunk segmentation. [G34-08..14]
6. **Google uses different units of "site" for different systems.** Site-name presentation supports domain/subdomain, **not subdirectory**. Site Diversity generally counts subdomains with root but permits treating some separately; canonical clusters group nearly identical documents; policy section independence can be **inside** a host. None implies identical internal keys across systems. [G34-15..17]
7. Independent public SEO visibility data exist, but attribution is limited: SISTRIX's 2024 year-end review documented sharp losses in particular publisher subfolders during the November 19 enforcement window, while explicitly noting **you cannot verify a manual action without that site's Search Console**. Contemporaneous Glenn Gabe/Search Engine Land reporting documented *earlier* independent-section visibility losses and a Google spokesperson's explanation **before** the November manual enforcement; these observations must not be conflated into one algorithm. [G34-18..20]
8. The historical Google-owned patent US9760641B1 describes *site-seeking query ratio* as a possible site-quality evaluation concept. This does **not** prove that brand query demand, Search Console branded-click shares, or traffic to a parent site supply the current mechanism for inheriting quality on a subfolder. [G34-21]

## 1. Four different "site" identities — and one extra URL identity

Do not assume the same key is used by every component:

| Domain concept | What is grouped | Source-backed behavior | Critical boundary |
|---|---|---|---|
| **URL/document canonical identity** | Duplicate/near-duplicate documents and alternate addresses | Search Central canonicalization; R027 | Not the same as a site-quality or reputation group |
| **Page / site-signal scope** | Individual pages + site-wide classifiers | General ranking systems guide | Not a single domain score or identical weight for every URL |
| **Quality sitechunk (archived NSR)** | Mostly canonical host-level primary chunk; optional granular secondary chunk | Leaked schema v0.4.0 | No public method to compute ID or live Q* weighting |
| **Independent content section** | Sections independent or starkly different from site's main content | Google 2024 announcement, 2026 policy | May be within one hostname; not always policy violation |
| **Presentation "site" identity** | Domain/subdomain site name; flexible Site Diversity root+subdomain grouping | Google Search Central docs | A site's display name is not its ranking siteChunk |
| **Site reputation enforcement unit** | Specific third-party content section; location-dependent action | 2026 policy | Manual-action effect depends on **searcher EEA**, not ownership country alone |

**Important:** no evidence establishes a one-to-one mapping from the archived NSR `siteChunk` to independent-subsite handling, to site-name `WebSite` markup, or to site-diversity host grouping.

## 2. Actual Google 2026 statements vs speculative Bayesian narrative

Google's policy statement is stronger than generic "some sitewide signals exist": it mentions the **presumption** about quality of new pages and **removal of the presumption** when a subsection is separated. This is a confirmed *qualitative* mechanism class.

**Possible pedagogical model (NOT code/coefficients/algorithm):**

```text
PageEvidence(u) = page-specific evidence for URL u
GroupContext(g) = page population / site-level characteristics for group g
Applicability(u,g,t,policy) = whether/how group context contributes

ConceptualScore(q,u,t) = F(query, PageEvidence(u), GroupContext(g),
                           Applicability(u,g,t,policy), other ranking inputs)
```

Never infer `Score = 70% site authority + 30% URL quality` or `Applicability = 0` after classification. In fact Google's docs explicitly state the opposite of **instant removal of all site signals**.

One page can have multiple possible group contexts under different subsystems. Group context and **direct link equity to a page** are not necessarily the same thing. The existing R015 notes that site variance of page-quality scores is not the NSR predictor's uncertainty variance.

## 3. Content Warehouse — precise field semantics and negatives

Source: [QualityNsrNsrData](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.QualityNsrNsrData.html) and [QualityNsrPQData](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.QualityNsrPQData.html). Schema provenance grade **C**, circa 2024 documentation, runtime mapping unknown.

| Field | Supported description | Not supported |
|---|---|---|
| `siteChunk` | Primary NSR sitechunk, usually canonical HOST_LEVEL_V3 and rarely markup-dependent | Registered-domain-level scalar always shared by every subfolder |
| `secondarySiteChunk` | More granular NSR chunk, when present | Each directory deterministically gets a separate chunk |
| `nsrdataFromFallbackPatternKey` | Fallback to average of other host chunks if own NSR data missing | New sites inherit authority or link-credit of the largest host |
| `site2vecEmbedding` | Stored site embedding representation | Embedding cosine is the live score or visible category |
| `nsrEpoch` | NSR epoch identifier | A fixed Google re-ranking update period |
| `siteQualityStddevs` | Site-level spread across page quality | An automatic penalty for heterogeneity |
| `nsrVariance` | NSR estimated uncertainty/predictor variance, per R015 | Equivalent to spread of actual page-quality scores |
| `siteLinkIn` / `sitePr` | Link-related aggregate fields | Ahrefs RD, PR tool score or live Final IR |
| `deltaSubchunkAdjustment` | Page-level adjustment based on subchunks | Publicly known weight or split threshold |
| `predictedDefaultNsr` | Page's predicted default NSR concept | Measured Q* for a URL |
| `contentEffort` | LLM-based article effort estimator field | Proof that AI-written/high token counts automatically increase quality |

A field can be legacy, sparsely populated, debug-only, modality-specific or version-specific. `Fallback` is **not** a disclosed formula for trusted-domain borrowing.

## 4. Site reputation policy is not merely "topic mismatch"

Google's policy targets **third-party pages hosted mainly to exploit an established host's ranking signals**. It is *not* a blanket ban on freelancers, affiliate links, forums, editorial partnerships, or all content outside a publisher's core topic. Google's own policy includes examples of permissible third-party content. A section can be independently ranked under ordinary site-understanding systems without the policy violation.

Three different outcomes:
- **Independent section grouping:** potential loss of previously applicable group-level advantage; not inherently punitive.
- **Manual action for site reputation abuse:** owner notified in Search Console; **outside EEA** direct affected-part ranking impact under rules effective Aug 30 2026.
- **EEA policy classification / gradual reassessment:** no direct manual-action effect, but possible independent assessment over time; classification itself is not a standalone negative signal.

Other policies (scaled content abuse, expired domain abuse, link spam) remain separate and **cannot** be inferred from this one policy paragraph.

### Locale and timeline guards

- Dates: 2024-11-19 classification clarification; 2026-08-28 announcement; **2026-08-30** new EEA treatment. Prior 2024–2025 case effects must not be analyzed under the August 2026 enforcement regime.
- The switch is keyed to **the user's search results location**, not necessarily publisher address or ccTLD.
- EEA and non-EEA SERP comparisons remain confounded by query intent, language, device, source mix and market competition; changing enforcement is only one possible contributor.
- An affected site can still improve or decline for general ranking reasons; policy separation ≠ guarantee of traffic.

## 5. Independent observations: distinguish unrelated September versus November 2024 events

- [Search Engine Land, 2024](https://searchengineland.com/google-search-demoting-content-that-is-starkly-different-from-the-main-content-of-the-site-447816) records Google spokesperson statement to Glenn Gabe: systems identify independent/starkly different site sections. The article describes earlier section-level drops and explicitly says this is **not** evidence of manual site reputation abuse enforcement at that time.
- [SISTRIX IndexWatch 2024](https://www.sistrix.com/blog/indexwatch-seo-losers-in-google-us-search-2024/) documents strong November 19–24 visibility losses in particular publishers' affiliate sections, including /advisor/, /health/ and /home-improvement/ (some approaching 0 according to the study). **Data are vendor SERP Visibility Index, not GSC traffic and not authenticated manual actions.** Timing alone is not causality.
- [Marie Haynes 2024 analysis](https://www.mariehaynes.com/analyzing-sites-that-saw-big-declines-in-google-performance-in-september-of-2024/) reviews September section declines and the separate-independent-section hypothesis; case evidence, not controlled assignment or system trace.
- [Search Engine Land, May 2024](https://searchengineland.com/google-begins-enforcement-of-site-reputation-abuse-policy-with-portions-of-sites-being-delisted-440294) shows that earlier coupon/affiliate-hosting manual actions existed and affected *subdomains or subfolders*, but cannot tell NSR scores or independent group IDs.

**Conclusion:** real-world section-level impact is an observed class, but Google did not release per-section quality values, grouping keys or counterfactual control data. Never attribute all publisher subdirectory loss to the 2026 EEA rules or to NSR.

## 6. Distinguishing hypotheses for future research (NO request for user data now)

| ID | Hypothesis | What would support | Major competing explanation |
|---|---|---|---|
| H34-01 | A topical split can reduce inherited group benefit independently of penalties | Dated section/main-site divergence with no GSC manual action | Query composition, update timing, shifted competitor mix |
| H34-02 | Finer quality groups coexist with host-level quality | Schema-level presence of primary/secondary chunk and page adjustment | Field unused/deprecated in current production |
| H34-03 | Low-data group gets fallback quality features | `nsrdataFromFallbackPatternKey` semantics | Fallback may be solely for intermediate engineering, not ranking |
| H34-04 | Subdirectory and subdomain differ in section identity | Carefully controlled content-matched pages with URL migration status | Redirects, backlinks, canonical and site-name changes |
| H34-05 | Policy manual action and independent grouping yield different time/country patterns | Explicit Search Console notice and EEA/non-EEA split, dated | Localized SERP demand, query and competitor differences |
| H34-06 | Page quality can overcome weak inherited group priors | Repeated strong URL vs weak-host examples with data/controls | Direct inbound links, brand intent, indexing and modules |
| H34-07 | Site-name markup affects only presentation identity | Current site-name docs don't claim independent quality score | Cannot prove global absence of indirect engagement effects |
| H34-08 | Site2vec embedding identifies topical outliers | Leaked field plus independent-section statements coexist | No confirmed relation between those mechanisms |

None of these identifies a numeric value, a universal domain-authority threshold, or a current exact section classifier.

## 7. Practical *reasoning*, not an evasion recipe

- Do not assume that placing unrelated content under an established domain will **necessarily** confer that host's site quality.
- Do not assume putting that content on a subdomain instantly severs or preserves all group signals.
- Do not treat a visible separation of search results as proof a manual action exists.
- Do not treat a changed site name, URL path or `rel=canonical` as a control for NSR group assignment.
- Legitimate content quality and clear, authentic source/topic continuity matter for users regardless of opaque ranking signals.
- Google's general spam policies still apply; neither EEA geographic difference nor "no direct ranking signal from classification" should be misconstrued as a shortcut around them.

## 8. Sources / integrity labels

| Key | Source and date | What it establishes | Status |
|---|---|---|---|
| [G34-01] | [Google Ranking Systems Guide](https://developers.google.com/search/docs/appearance/ranking-systems-guide), current | Page-level + site-wide used, non-deterministic inherited effects | A |
| [G34-02] | [Google site reputation blog](https://developers.google.com/search/blog/2024/11/site-reputation-abuse), 2024-11-19 | Independent/stark section systems; non-punitive loss of inherited benefit | A |
| [G34-03..05] | [Google Web spam policy site reputation](https://developers.google.com/search/docs/essentials/spam-policies), updated 2026 | Domain page-quality presumption, not immediate loss, classifier not ranking feature | A |
| [G34-06..07] | [Google EEA update](https://developers.google.com/search/blog/2026/08/update-site-reputation-policy), 2026-08-28 | 2026-08-30 manual effect split by EEA, optional independent ranking | A |
| [G34-08..13] | [NSR Schema v0.4.0](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.QualityNsrNsrData.html), archived 2024 | siteChunk, secondarySiteChunk, fallback, embeddings, epoch, link aggregation | C |
| [G34-14] | [PQ schema v0.4.0](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.QualityNsrPQData.html) | deltaSubchunkAdjustment/page fields | C |
| [G34-15] | [Google Site Names](https://developers.google.com/search/docs/appearance/site-names), current | Domain/subdomain display names, not subfolder | A |
| [G34-16] | [Ranking Systems Guide diversity](https://developers.google.com/search/docs/appearance/ranking-systems-guide), current | root+subdomain grouping generally, exceptions | A |
| [G34-17] | [Canonicalization](https://developers.google.com/search/docs/crawling-indexing/canonicalization), current | Document identity grouping is separate topic | A |
| [G34-18] | [SISTRIX IndexWatch 2024](https://www.sistrix.com/blog/indexwatch-seo-losers-in-google-us-search-2024/) | Dated vendor section-level visibility loss | D observational |
| [G34-19] | [Search Engine Land / Glenn Gabe](https://searchengineland.com/google-search-demoting-content-that-is-starkly-different-from-the-main-content-of-the-site-447816), 2024 | Earlier independent-section decline + attributed Google quote | B-secondary / D |
| [G34-20] | [Marie Haynes 2024](https://www.mariehaynes.com/analyzing-sites-that-saw-big-declines-in-google-performance-in-september-of-2024/) | Independent interpretation of September declines | D observational |
| [G34-21] | [Google patent US9760641B1](https://patents.google.com/patent/US9760641B1/en), 2017 grant | Proposed site-seeking quality ratio, not current running feature | P |

**No personal/organizational user data used; no production website touched; no 2026 hidden Google quality thresholds, or deployed NSR siteChunk clustering recovered.**

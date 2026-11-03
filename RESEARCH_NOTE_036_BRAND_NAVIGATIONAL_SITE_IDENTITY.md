# Research 036 — Brand, navigation, entity-to-website mapping and source-type arbitration

**Date:** 2026-11-03  
**Research mode:** **theory only**, no new private SEO data, no new live SERP sampling, no experiments, no user website changes.  
**Prior work:** [R017](RESEARCH_NOTE_017_BRAND_INTENT_SOURCE_TYPE.md), [R019](RESEARCH_NOTE_019_KR_ID_COMPETITORS.md), [R021](RESEARCH_NOTE_021_GOOGLE_SCORING_ARCHITECTURE.md), [R024](RESEARCH_NOTE_024_QUERY_CANDIDATE_RETRIEVAL.md), [R027](RESEARCH_NOTE_027_CANONICAL_SERVING_IDENTITY.md), [R029](RESEARCH_NOTE_029_QUERY_CONDITIONED_SIGNAL_INTERACTIONS.md), [R034](RESEARCH_NOTE_034_SITE_SECTION_IDENTITY_INHERITANCE.md).

## Main new understanding beyond R017

**Separate BRAND ENTITY ≠ SPECIFIC WEBSITE ≠ INTENT ≠ RESULT SURFACE ≠ OWNERSHIP.** A branded query may be navigational, informational, comparative, local or ambiguous. Google's **2025 branded-GSC reporting classifier** is **not** a ranker, and Google-owned patent site-seeking score is a historical proposal, not a recovered production formula.

Crucial source [US9760641B1](https://patents.google.com/patent/US9760641B1/en) (Google LLC, 2012 priority, 2017 grant) contains a *more discriminating mechanism than raw branded query volume*: it distinguishes **queries referring to a site** from **all queries whose results led to selections on that site**. It proposes a quality-related ratio of **unique query counts** and describes determination that a short query is navigational via **relative selection share to one site**. Alternative normalizations/thresholds exist; current 2026 deployment and brand/section keys remain unknown.

**High-value counterclaim:** raw branded impressions, branded search volume and an exact-match domain cannot be substituted into the proposed formula. GSC branded labels include unique products, typos, multilingual brand names and are a reporting feature with **no ranking effect**. A site's name in the SERP or Knowledge Graph listing is not a measured organic score. Google EMD system explicitly prevents over-crediting exact-match query domains.

## 1. Seven independent conceptual objects

1. **Lexical query**: literal `1win`, `1win korea`, `1win app`, `1win review` and script variants (example brand in prior analysis, no current actual SERP sampled).
2. **Entity candidate(s)**: identifiable real-world brand/company/service/product, possible ambiguous aliases; Knowledge Graph is an entity data system, not published brand-rank boost.
3. **Navigation destination/site**: a particular domain, host, URL or product; whether it is **verified first party** is an independent factual question.
4. **User task / intent**: navigate, install, sign in, understand, review, compare, troubleshoot or access location-specific info; can be mixed even for one-token query.
5. **Document**: actual indexed and chosen canonical page; specific content may match only one subintent.
6. **Source type**: first-party, authorized partner, independent review, encyclopedia, app store, social, forum, regulator, etc. Ownership and content format are separate labels.
7. **SERP surface**: organic ranked result, Knowledge Graph panel, site name, sitelinks, AI citation, video/social module, and translated display. **Do not add ranks across surfaces.**

This is an **analysis ontology**, not a proven seven-stage Google internal pipeline.

## 2. Google's 2012-priority patent: what the site-seeking ratio really says

Source [US9760641B1](https://patents.google.com/patent/US9760641B1/en), authored by April Lehman and Navneet Panda; priority **2012-01-05**, grant **2017**.

**S = distinct site-directed query strings**, i.e., a user expresses an intent to get to a specific site (known name, acronym/alias, site: query, or a query inferred navigational through result-selection share). **U = distinct query strings that have resulted in a selection of a resource from a site**. The patent provides *multiple possible* ratios, offsets, base constants and exponent damping. Some embodiments define site flexibly as a resource collection. **It is not an observed PageRank, Q*, Navboost, or site-reputation score.**

Toy interpretation, not Google formula: a brand owner might have lots of searches specifically for its home destination, whereas an independent content hub receives traffic on generic topics without users searching for it by name. The patented scoring concept distinguishes the pattern of *intentional seeking* from incidental visits.

**Important non-conclusion:** changing `WebSite.name`, domain spelling, fake searches or click behavior cannot be claimed to increase the real score; any manipulative query generation wouldn't establish genuine user preference and could violate policy.

## 3. GSC brand filter is evidence of label separation, NOT ranking

[Google Branded Query Filter announcement 2025-11-20; 2026-03-11 update](https://developers.google.com/search/blog/2025/11/search-console-branded-filter):
- Branded query includes name in multiple languages, typo and associated product/service name **even without literal brand token**.
- AI-assisted/semantic classifier rather than one regex.
- Eligible top-level properties and adequate query data; classification can be occasionally wrong.
- **Google explicitly says filter does not affect ranking.**

**Therefore:** branded impressions/CTR can't measure query navigationality exactly; one branded query may need review or comparison. Brand filter is an analysis view, not a new Google site-authority signal.

## 4. EMD query match is not brand ownership

[Google Ranking Systems Guide](https://developers.google.com/search/docs/appearance/ranking-systems-guide) says:
- Domain-name words can contribute to topical relevance.
- The **Exact Match Domain System** specifically prevents excessive credit from domains designed to match the query.
- Ranking systems are chiefly **page-level** but site-wide classifiers also matter.
- Site Diversity generally limits duplicates per root domain, allows context-relevant exceptions.

**Non-inference:** `brand.tld` cannot be presumed Google's official domain, an implicit entity parent or the intended user's destination. Multiple unrelated domains can contain the same brand term without Google treating them as first party. An official brand-associated domain can be an important result but is not guaranteed all-brand #1.

## 5. Search visual labels are distinct from ranking

- [Site Names](https://developers.google.com/search/docs/appearance/site-names): automated label from homepage and offsite references; site owner can state preference through `WebSite`, but not force it. Domain/subdomain unit, not subfolder. A declared label is **not** an organic rank score or verification of website ownership.
- [Sitelinks](https://developers.google.com/search/docs/appearance/sitelinks): algorithmic same-domain shortcuts using internal link structure and query usefulness; useful navigation and anchors improve their eligibility, but the feature is **not a general domain boost**.
- [Title Links](https://developers.google.com/search/docs/appearance/title-link): title may be generated from title/H1/OG/onsite/offsite anchors and snippets; a brand-looking title can be generated without the result being authorized by that brand.
- [Knowledge Graph and Panels](https://blog.google/products-and-platforms/products/search/about-knowledge-graph-and-knowledge-panels/): structured facts on **entities**, panels may show website/social profiles; does not disclose rank score for independent organic documents.
- [Official presence and Organization](https://developers.google.com/search/docs/appearance/establish-business-details) and [Organization structured data](https://developers.google.com/search/docs/appearance/structured-data/organization) can help representation and understanding of **truthful** business details; even successful presentation doesn't guarantee a ranking preference.

**Originality/ownership constraint:** a third-party page describing itself as "official" is **not verified first party**. Distinguish published claim, owner authorization, and entity association; never rely on title/domain/logo as ownership proof.

## 6. Source-type arbitration as a conceptual question

[Query Intent / Source Type Matrix](QUERY_INTENT_SOURCE_MATRIX_036.csv) defines 10 task types. A head brand query may admit direct site, social, encyclopedia, app or news results, while brand+review may demand independent evidence. This is **not evidence Google allocates exactly N slots per source or has a deterministic brand source gate**.

Google [How Search ranks](https://www.google.com/search/howsearchworks/how-search-works/ranking-results/) explicitly mentions intent, relevance, context/locality, aggregate user interaction and historical visits. Published general descriptions support *context sensitivity*, but do not reveal whether source type is an input feature, reranking policy, implicit query intent or mixed selection effects.

Our earlier [R019 KR/ID vendor screenshots](RESEARCH_NOTE_019_KR_ID_COMPETITORS.md) contain different source-type mixes for the same short brand query:
- KR 2026-10-28: social/encyclopedia results top3, four language versions from one host later in top10.
- ID 2026-10-31: a localized brand-themed commercial page at #1 and an app store among the visible results.
These are **single dated vendor snapshots**, no fresh measurements today and no causal proof a site needed a "social trust signal" or locale boost.

## 7. Historical click/popularity vs current user intent

R021 and R029 previously audited [DOJ PXR0356](https://www.justice.gov/atr/media/1398871/dl) and [PXR0357](https://www.justice.gov/atr/media/1398866/dl):
- Historical T* Anchors/Body/Clicks and Q* (including PageRank), query-conditioned in some technical-intent cases.
- Navboost query-document history segmented by locale/device **at January 2025 described timeframe**, not a timeless universal raw CTR boost.
- Position-exposure confounding: popular/top results receive more clicks because they are prominent.

**We did not perform a fresh PDF forensic verification during R036.** This is prior-source synthesis, not new 2026 engineering evidence. [Google's general ranking explanation](https://www.google.com/search/howsearchworks/how-search-works/ranking-results/) confirms aggregated interactions and personalized page revisit context, but does not disclose per-query brand navigation weights.

## 8. A safe, minimal theoretical decision graph (not Google code)

```text
USER INPUT
  |
  +-- Recognize words/aliases/entities?       [conceptually]
  |
  +-- Guess one or several tasks/intents?     [conceptually]
  |     nav to site | login | app | review | local | comparison
  |
  +-- Determine relevant DOCUMENT candidates and canonical identity
  |     actual page topics, quality, link and query relevance
  |
  +-- Rank/present a mix of source/surface types
        organic links | Knowledge Graph | sitelinks | PAA | others
```

**Unknown:** whether such separate stages run sequentially, any site-seeking query threshold, any brand entity→site rank coefficient, accepted link weights, source type "quotas", page vs site scopes or 2026 Navboost values.

## 9. How to interpret common SERP patterns without inventing hidden boost

| Observable symptom | Possible hypothesis | Equal-priority alternative |
|---|---|---|
| Brand head query shows Wikipedia/social first | Info/brand entity intent and different source mix | Their content/click history/quality/backlinks, rank provider mode |
| Brand+country switches preferred URL | Localization or different task intent | Different indexed candidates/canonical, rank measurement |
| Brand+login shows article rather than homepage | Help/steps might satisfy task | Better text relevance/availability, no "login boost" |
| Domain exactly matches brand but ranks low | EMD matching alone insufficient | Missing indexing, brand identity ambiguity, low content or source trust |
| A sitelink appears for one result | Google found a useful internal shortcut | Display algorithm only; no evidence of new "sitelink authority" score |
| Different URL shown under same site name | Presentation and canonical identity differ | Alternative name or translated result |
| Site described as official in title | Publisher claim | Not independent brand ownership proof |

## 10. Falsifiable hypotheses and the next theory

[14 hypotheses](HYPOTHESIS_MATRIX_036.csv) separate site-seeking patent, entity association, brand/local intent, EMD, display, navigational clicks and source types. None is claimed empirically tested in R036.

**Next R037** should study exactly the cross-language and country transition, separating the **language of query**, **page content**, **SERP interface**, **user location**, **country targeting/ccTLD**, **display translation**, **canonical** and **alternate URL**. Brand intent may change with GEO without changing the underlying page score weights.

## Source integrity

- **A official behavior**: Search Central branded filter, EMD systems guide, Site Names, Sitelinks, Title Links, Organization, Knowledge Panels, How Search ranks.
- **P patent proposal**: US9760641B1, 2012 priority, 2017 grant. Real Google-owned patent **does not prove deployed 2026 implementation**.
- **B historic engineering testimony**: DOJ 2025 exhibit details already documented R021–R029; no 2026 direct ranking trace.
- **D private vendor archive**: R019, dates and mode limitations; no new user data accessed this phase.
- **M inference**: brand/entity/site/task separation and method design, not Google-secret feature claims.

No new user data were accessed, no real SEO site was edited, no patent equation was implemented as a Google rank score and no private SERP export was published.

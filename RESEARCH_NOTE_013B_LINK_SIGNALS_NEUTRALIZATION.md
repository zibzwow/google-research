# Research 013B — Links, Anchors, PageRank & Link Neutralization: forensic SEO dossier

**Study date:** 2026-11-03  
**Status:** source-audited research and experiment design; no real link campaigns, URL moves, client data inspection or measurement of Google's internal scores.  
**Goal:** establish how linking may affect *discovery*, *query-specific relevance*, *page/document quality* and *eligibility after spam filtering*—and distinguish observed effects from unverifiable production weights.

## Executive findings

1. The same hyperlink may participate in several **logically distinct processes**: discovery; query-document topicality (historical Anchors A); link-analysis and PageRank-related page quality; canonical URL identity; and spam neutralization. This is a research taxonomy, **not** a literal map of Google modules.
2. PXR0356 (2025-02-18 Kim) calls **Anchors (A)** a source-page-to-target-page link among the **ABC** components of T*, but does **not disclose** the processing weight of exact-match anchor strings or its relation to link position. Separately Google Search Central confirms that **descriptive anchor text, surroundings and crawlable links help Google understand a target page**.
3. PXR0356 pp.3 and PXR0357 p.1 say **PageRank contributes to Quality**; Google's ranking-systems guide explicitly says **PageRank has evolved substantially and remains a core ranking system**. No current random-surfer formula, link acceptance decision, damping constant, PageRank value or Q* transformation is public.
4. Google says **permanent redirects don't impose a fixed PageRank loss** for a legitimate site move. Its canonical docs describe possible consolidation of link signals for duplicate URLs. Nevertheless, **this does not guarantee transfer of the value of a repurposed unrelated expired domain**, nor mean that a redirected URL and every incoming link are treated as independently validated SEO credit.
5. SpamBrain can **neutralize** unnatural links, and removal of spam-derived benefit does not mean it can be earned back simply by deleting those links. Penalization, neutralization and canonicalization are different causes of ranking movement and must be diagnosed separately.
6. `rel=sponsored`, `rel=ugc` and `rel=nofollow` provide **hints**, not a simple public Boolean for PageRank eligibility. Sponsored/paid placements must be qualified. The absence of a rel flag is not proof of useful ranking credit.
7. The reasonable-surfer patent is a **possible weighted-link model**, not evidence that Google runs that patented equation in 2026. Domain/URL metrics from third-party SEO tools are observational proxies and **not PageRank, Q*, accepted link counts or T* coefficients**.
8. For SEO, the first tests should use **useful internal linking and legitimate migrations**, with separate technical controls. External editorial links are best studied in observational matched cohorts rather than bought/artificially created experimental links.

## Evidence: direct primary-source passages

| Claim | Primary source | Confidence | Caveat |
|---|---|---|---|
| Anchors (A) = source page linking to target, part of T* | [DOJ PXR0356, p.1](https://www.justice.gov/atr/media/1398871/dl) | B, notes of an engineer call | No anchor-string coefficient |
| PageRank as input to Quality; distance from good sources mentioned | [DOJ PXR0356, p.3](https://www.justice.gov/atr/media/1398871/dl) | B, 2025 evidence | Not a current PageRank algorithm or TrustRank proof |
| PageRank still quality input | [DOJ PXR0357, p.1](https://www.justice.gov/atr/media/1398866/dl) | B, 2025 evidence | No score value, weight or link filtering rules |
| PageRank is evolved, active core system | [Google ranking systems guide](https://developers.google.com/search/docs/appearance/ranking-systems-guide) | A | Not the 1998 implementation |
| Crawlable links, anchor text and surrounding words | [Google link best practices](https://developers.google.com/search/docs/crawling-indexing/links-crawlable) | A | No exact thresholds/weights |
| Unnatural links can be neutralized | [Google December 2022 link spam update](https://developers.google.com/search/blog/2022/12/december-22-link-spam-update) | A, historical release | Which links are rejected is not disclosed |
| 301 and other permanent redirects don't intrinsically lose PR | [Google site moves](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes) | A | Relevant mapping, processing, canonical and spam gates still matter |
| Link signals can consolidate to duplicate canonical | [Google canonicalization](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls) | A | Selection is algorithmic, rel canonical is a hint |
| Paid/automated/optimized-anchor link schemes risk spam | [Google spam policies](https://developers.google.com/search/docs/essentials/spam-policies) | A | Paid links can be legitimately qualified |
| Nofollow, UGC, sponsored are hints | [Google nofollow update, 2019](https://developers.google.com/search/blog/2019/09/evolving-nofollow-new-ways-to-identify) | A, policy interpretation | Doesn't prove positive credit for qualified links |
| Weighted link navigation model | [US9305099B1 patent](https://patents.google.com/patent/US9305099B1/en) | B-patent | Patent ≠ currently deployed Google Search |
| Expired-domain abuse and doorway patterns | [Google spam policies](https://developers.google.com/search/docs/essentials/spam-policies) | A | Expiry/redirect alone is not abuse |

The 2025 DOJ records are **notes of calls**, partly redacted, not released production source code or complete transcript. Do not silently extrapolate exact behavior to late 2026.

## 1. Five separable roles of links

### L1. Discovery/crawlability

Google documents that `<a href="...">` is a reliable crawlable link and that important internal pages should normally have at least one link from another page. Navigation and rendered anchor markup may affect discovery, even when their ranking credit is unknown. A page's crawler reachability is **not** a ranking score.

**Observable:** canonical URL, status 200, source HTML/rendered DOM, target discoverability, internal click paths, last verified Googlebot fetch if available. **Unknown:** exact Googlebot queue priority and discovery credit.

### L2. Relevance: Anchors / T*

PXR0356: A is a source-to-target relation in ABC; Google publicly recommends concise, descriptive anchor text and relevant surrounding words. This supports link-topic cues but **not** any fixed weight for partial-match, exact-match or branded anchors; neither does it prove title, position and surrounding words are multiplied by a private known coefficient.

**Observable:** terms in descriptive anchor text, surrounding context, intent relationship to target, genuinely useful source-target navigation. **Unknown:** exact T* component transformations and possible duplicate link consolidation.

### L3. Quality: PageRank / Q*

PXR0356 p.3 and PXR0357 p.1 place PageRank in quality signals. Google says modern PageRank evolved; the old academic random-surfer formula and the reasonable-surfer patent may inform *mechanism classes* but cannot recover active production values. Link sources, quality, topology and trust may be relevant, but any claim to Google-specific weights requires evidence.

**Observable:** source and destination IDs, canonical link graph approximations, known topical context, third-party link graph counts and first-seen timestamps. **Never claim:** PageRank(x) = Ahrefs DR(x), Q*(d)=UR(d), each new backlink increases rank monotonically.

### L4. Identity: canonical, redirect and site move

Google can consolidate signals (including links) from duplicate URLs into selected canonical. Permanent redirects and rel canonical are strong hints; sitemap inclusion is weaker. Google's site-move documentation explicitly states **301 and other permanent redirects do not cause PageRank loss**, advises appropriate **old→new page-level mapping**, notes site moves are processed **per URL**, and says irrelevant blanket redirection to a homepage may be considered soft 404. Keep appropriate redirects at least a year; the duration is maintenance guidance, **not** an exact formula.

**Important distinction:** a legitimate movement of the *same relevant content* and a redirect from a formerly unrelated site into different commercial subject matter are not the same event. Neither the canonical documentation nor the no-loss statement guarantees useful link quality on repurposed expired domains. The other policy gate below still applies.

### L5. Spam neutralization, qualification and risk

Google formally identifies buying/selling links to manipulate ranking, automated ranking-link programs, excessive link exchanges and optimized-anchor paid advertorials as spam patterns. It also identifies **expired-domain abuse** where old names are repurposed primarily to manipulate ranking with little user value, with an explicit example of casino content on a former elementary-school domain. Legitimacy of an expired domain depends on purpose and user value, not expiration alone. Similar location-targeted doorway pages, low-value scaled content and page reputation abuse introduce further, separate risks.

SpamBrain's official December 2022 announcement describes neutralizing unnatural links, not indiscriminately punishing every website with a questionable backlink. The 2025-updated spam guidance says cleanup may **not** restore former ranking credit because the previous artificial benefit has disappeared. A negative association after a link update does not uniquely prove a manual action.

**Classification:** eligible/editorial; qualified/sponsored/UGC; uncertain; likely-neutralized pattern; documented violation; technical/canonical not comparable. Never transform these qualitative tags into invented “Google accepted-link probabilities.”

## 2. What to test, in priority order

### H-LINK-01: internal links vs matched control pages (P0)

**Hypothesis:** adding genuinely useful descriptive internal links from relevant source content to related target pages changes discovery and/or topical visibility relative to otherwise comparable targets.

Design:
- Preselect matched target URL pairs *within the same site*, matched by existing index status, content, crawl depth, search demand, query class and pre-trend.
- Randomize which page gets helpful new contextual links; keep target title, body, canonical and external promotion unchanged.
- Record: newly added link source, exact href/rel, short anchor, paragraph context, deployment time, actual source reprocessing where known, target Google index version, GSC query×page×country×device outcomes.
- Controls: unaffected query classes on target, untreated matched target URLs, unrelated navigation links.
- Compare separate outcomes: (a) index/discovery changes; (b) query-specific visibility; (c) page-level traffic. Prefer paired difference-in-differences after evidence that changes were fetched.
- **Cannot infer:** unique contribution to T* A vs PageRank vs crawling.

### H-LINK-02: naturally earned editorial inbound links (P1 observational)

Study publicly visible unsolicited editorial mentions/referrals or genuinely relevant citations earned through useful content. Match targets with similar baseline demand and quality, separate brand/intent/locale, and account for simultaneous publication and other campaigns.

Record source-page indexability and context, target, rel attributes, link lifespan and third-party first-seen estimates. Those dates **are not verified Googlebot discovery times**. Differences in ranks remain correlational without an identified counterfactual. Do not buy links or generate artificial ones merely for a “controlled” test.

### H-LINK-03: legitimate page-to-page migration/canonical correction (P0 technical)

Pre-map old and new pages with corresponding purpose and substantive content; use an appropriate permanent redirect; align canonical, sitemap and internal links. Measure selected canonical and old/new query impressions across independent properties, recognizing a per-URL migration period.

This is a **technical correctness intervention**, not an experiment to test whether transferring unrelated expired-domain links yields rank credit. Avoid irrelevant redirects, multiple hops, artificial domain revival and doorway networks.

### H-LINK-04: link-profile neutralization diagnostics (P0 observational)

Construct a panel of donor links and target visibility across naturally occurring spam/core updates. Split link features into categories: source status, actual source context, target mapping, rel qualification, duplication across hosts, and policy risk. Compare index/canonical and content changes independently. A lack of rank uplift after link appearance is **consistent with** no link credit but does not prove that Google classified that specific link as spam.

### H-LINK-05: link labels and source HTML validation (P0 compliance)

Audit `rel=sponsored`, `rel=ugc`, `rel=nofollow`, anchor markup, source-to-target redirects and source canonical. This is a **compliance and crawlability check**, not a test of Boolean ranking credit.

## 3. Research decision matrix

| Observation | Competing mechanisms | First required checks | Do not conclude |
|---|---|---|---|
| Link count grows, rank flat | no credit, neutralization, low demand, weak topicality, indexing lag | donor URLs, page content, target canonical, competitors | Google rejected every new backlink |
| Link count falls, rank stable | link count proxy inaccurate, no credit, others gained, time lag | source deletions, GSC ranking by query, cohort controls | links are irrelevant |
| Internal-link test raises rankings | discovery, A, PageRank, navigability, new query relevance | source fetch, target crawl, negative controls | the A coefficient is recovered |
| One homepage redirect appears ineffective | irrelevant target / soft 404, canonical not selected, spam filtering | page-level URL mapping and site purpose | PageRank was lost mechanically on every 301 |
| External links unchanged but site rank falls | competitors, sitewide quality, updates, spam, index | site changes, timestamps, query split | Q* fell by a known amount |
| Old brand URL appears after migration | alternate-name behavior, incomplete migration | GSC selected canonical, redirects, URL-by-URL crawl | old URL is independently gaining PageRank |
| Paid/UGC link marked nofollow | hint/qualification | actual rel and disclosure | must or must not transmit a specific amount of credit |
| Expired-domain backlinks seem powerful | brand/history/relevance confounders, redirect identity, policy risk | historical topic, true page usefulness, legitimate mapping | expiration grants an automatic SEO boost |

## 4. Proposed observational dataset schema

For an authorized domain cohort:

`observation_date, source_url, source_host, source_http, source_canonical, source_indexed_if_verified, link_href, target_url, target_canonical, link_rel, anchor_text, context_excerpt, link_position, source_topic_class, target_topic_class, source_purpose, target_purpose, appeared_at_vendor, verified_at_by_owner, removed_at_if_observed, evidence_provenance, link_qualification, suspected_policy_risk, gsc_query, country, device, gsc_impressions, gsc_clicks, gsc_average_position, rank_tracker_position_if_authorized, target_index_version, treatment_id, concurrent_changes, notes`

Date discipline: `appeared_at_vendor` is **not** Googlebot first seen. Do not compute “days to Google credit” from it. GSC report lacks a PageRank and accepted-link feed. A donor appearing in Ahrefs is not proof Google counts its link.

Avoid uploading private GSC values or server logs to a public repository. Use synthetic fixtures and explicit user-approved private handling.

## 5. False inferences to reject

1. “Dofollow” = Google-approved positive transfer.
2. Ahrefs DR/Moz DA = Q* or PageRank.
3. Exactly N referring domains needed for top-1.
4. An optimal exact-match anchor percentage was disclosed.
5. A 301 must lose a known percentage of PageRank.
6. A 301 from an unrelated expired domain must transfer ranking power.
7. A patent describing weighted-link behavior is proven current production.
8. Every lack of uplift demonstrates SpamBrain link neutralization.
9. Third-party first-seen timestamp equals Google index/crawl timestamp.
10. Redirection/canonical selection and spam-eligibility are one process.

## 6. What Research 013B establishes vs does not

**Established:** coexistence of link topic and PageRank quality mechanisms; official anchor/crawl guidelines; potential consolidation under canonical; no fixed PageRank loss for ordinary permanent redirects; documented neutralization; policy-based risks and `rel` semantics.

**Unknown:** which precise individual backlinks Google credits, contemporary PageRank weights, threshold functions, interaction of A and PageRank, precise time of recognition, how spam and site-level systems interact, expected performance change from purchased/repurposed-domain links.

**Next step:** Research 014A should set up a *privacy-preserving, real-world observation protocol* before further hypothetical algorithm coding. A small, pre-registered internal-link study plus controlled canonical audit can yield practical evidence; the returns of a further PageRank toy simulation are low.

## Sources

- PXR0356 (Kim, 2025-02-18): https://www.justice.gov/atr/media/1398871/dl
- PXR0357 (Nayak, 2025-01-31): https://www.justice.gov/atr/media/1398866/dl
- Google ranking systems guide: https://developers.google.com/search/docs/appearance/ranking-systems-guide
- Google link best practices: https://developers.google.com/search/docs/crawling-indexing/links-crawlable
- Google qualify outbound links: https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links
- Google evolving nofollow (2019): https://developers.google.com/search/blog/2019/09/evolving-nofollow-new-ways-to-identify
- Google spam policies: https://developers.google.com/search/docs/essentials/spam-policies
- Google SpamBrain neutralization (2022): https://developers.google.com/search/blog/2022/12/december-22-link-spam-update
- Google spam update recovery guidance: https://developers.google.com/search/docs/appearance/spam-updates
- Google canonicalization: https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls
- Google site moves: https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes
- Google redirect behavior: https://developers.google.com/search/docs/crawling-indexing/301-redirects
- Reasonable-surfer patent US9305099B1: https://patents.google.com/patent/US9305099B1/en

**Evidence codes:** A official published behavior; B 2025 court notes; B-patent historical hypothesis; E plausible speculation; NOT_SUPPORTED inference contradicted or not derived. Confidence in behavior and SEO controllability are distinct. The underlying Google Search implementation, weights and thresholds are not public.

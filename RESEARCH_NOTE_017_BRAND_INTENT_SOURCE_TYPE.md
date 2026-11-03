# Research 017 — Brand Authority vs Query Intent & Source Type

Date: **2026-11-03**  
Status: **primary-source + independently published aggregate research and a reproducible source-type labeling plan**. NOT a freshly captured Google SERP top-10 panel; no geo-specific ranking positions or undocumented weights are claimed. The Google Search Reconstruction project is pursuing **ranking-factor evidence for SEO**, not building a search engine clone.

## Executive findings

1. **Branded ≠ website/navigation intent.** Google Search Console's November 2025 branded query filter uses brand names, typos, associated products and related site-specific services, and explicitly says the filter **does not affect rankings**. Google's published search quality rater guidance separately defines Website queries as seeking a specific site or page, while many broad queries have several plausible intents. Branding is a query property; navigation is a user-task interpretation.
2. **Google explicitly says factor importance changes with query nature** (e.g. different weight of freshness across topic classes). Ranking is mainly page-level with site-wide signals/classifiers. Thus a single timeless *brand authority* weight cannot be inferred from domain-level visibility.
3. **Branded terms are not a small traffic niche:** Ahrefs' May 30, 2025 vendor sample (~150m unique US keywords) reports **36.9%** of distinct terms branded and **45.7%** of search-volume-weighted volume branded. These are **estimated US vendor panel values**, not a census of all Google searches.
4. **Source-type selection differs strongly between query classes.** SE Ranking's fixed New York 100k-query, 20-niche organic panel (published June 5, 2026) shows Reddit's top-3 share after May core in Pets **18.05%**, Education **13.49%**, Sports and Exercise **12.77%**, E-Commerce **14.11%**, but Healthcare **1.33%**, News and Politics **3.53%** and Real Estate **3.73%**. All niches increased from March to May, yet absolute presence and movement differ. This supports a *query-class source suitability hypothesis*, **not** proof of a specific Reddit bonus, Google Q* coefficient or ranking-policy decision.
5. **Brand-associated search SERP surfaces are different outcome variables.** An October 19, 2026 **Ruglas** report deliberately balanced 600 queries (12 brands x 50; masked 12 brands from insurance, SaaS, e-commerce; two markets; one SERP API pass) and observed AI Overviews in **553/600 (92.2%)**. For brand reviews/prices/comparisons: **200/201 (99.5%)**; for plain brand names: **63/78 (80.8%)**. Among AIOs, brand-own-site citation rate was **95.8% price**, **65.7% reputation**, **49.2% comparison**. These are small/non-random AI Overview data—not **organic top-10 positions**, not iGaming evidence, not all query frequency-weighted searches.
6. **Visibility, positions, clicks and AIO citations must remain separate.** Reddit's top-3 organic share, a first-party site's position for a Website-intent query, third-party citations in AIO, brand query volume and P* popularity are different quantities. There is **no disclosed numeric transfer function** from any to Google's Q*, T* or PageRank.

## Method, source dates, evidence hierarchy

| Source | Scope | What it establishes | Limitation |
|---|---|---|---|
| [Google ranking guide](https://developers.google.com/search/docs/appearance/ranking-systems-guide) and [How Search ranks](https://www.google.com/search/howsearchworks/how-search-works/ranking-results/) | public Search behavior | relevance, source quality, context; factor emphasis query-dependent | private scoring and intent pipeline undisclosed |
| [Google Search Console branded filter, Nov 2025](https://developers.google.com/search/blog/2025/11/search-console-branded-filter) | first-party analysis feature | branded queries include brand variations, special products, typos; filter not a ranking mechanism | brand label is not Google's public intent weight |
| [Google Quality Rater Guidelines, Jan 2025, §12.7.3, §12.7.5, §13.3](https://guidelines.raterhub.com/searchqualityevaluatorguidelines.pdf) | human evaluation rubric | Website-intent vs mixed user intents; different helpful source types | rater scores do NOT directly affect rankings |
| [Ahrefs branded-query study, May 30 2025](https://ahrefs.com/blog/almost-half-of-google-searches-are-branded-study/) | ~150m US vendor keywords | unique-term and volume-weighted branded proportions | not all Google searches; proprietary brand classification |
| [SE Ranking May core analysis, June 5 2026](https://seranking.com/blog/google-may-2026-core-update-analysis/) | 100k NYC keywords, 20 niches | organic-top3 Reddit, YouTube and SERP distribution by niche | no international GEO, SERP features excluded |
| [Ruglas branded AIO study, Oct 19 2026](https://ruglas.com/ai-overviews-branded-search-study/) | 600 balanced branded queries, 12 masked brands, two markets, three industries | AIO prevalence and third-party versus first-party citations by task type | small/balanced non-random selection, not blue-link SERP and not gaming |
| [Similarweb keyword intent documentation](https://support.similarweb.com/hc/en-us/articles/7340850354065-Keyword-Search-Intent) | third-party classifier | country, SERP features and branded share used as intent inputs | NOT a public Google intent classifier |
| [US federal court 2025 remedies opinion](https://law.justia.com/cases/federal/district-courts/district-of-columbia/dcdce/1:2020cv03010/223205/1436/) | historical court record | P* popularity/Chrome context relevant to source popularity | score construction and causality explicitly not established |

**Evidence levels:** A Google official behavior; A-guidelines Google evaluation rubric; B court historical; D-vendor observed aggregates; E proposed but not tested. Never silently upgrade D or E to proven live Google factor weights.

## Interpretation: four different axes that should not be collapsed

### Axis 1 — brand relation

- brand-exact, brand-typo, brand-associated product, brand+generic, multi-brand comparison, nonbrand category, ambiguous brand token.
- A brand-related query might still request **independent criticism**, a download, a support process or comparison rather than the brand homepage.
- The public GSC classification is a reporting tool; it is **not a ranking boost**.

### Axis 2 — user intent

- **Website/navigation:** find a specific verified destination, support/login page, application.
- **Know:** identify, explain, review, reputation, operating conditions or risks.
- **Do/transaction:** perform a task, install, sign in, make a purchase or use a service.
- **Investigate/compare:** weigh options or independent evidence.
- **Mixed/geographic:** brand name + country/language does not automatically specify an official site.

Allow more than one plausible intent with explicit labels (primary, secondary, undecidable), not one forced bucket for every short query. The labels below are a proposed SEO analysis taxonomy, not an official Google intent classifier.

### Axis 3 — result source type

Separate **ownership** from **publication format**:
- `verified_first_party`: brand-owned and independently verified (official text on a cloned site is NOT ownership proof);
- `authorized_partner`: publicly documented licensed distributor/affiliate but not first party;
- `independent_review`: third party comparing/evaluating the brand;
- `comparison_aggregator`: multiple providers/platforms presented in structured comparison;
- `community_ugc`: forum/Q&A user discussions;
- `publisher_editorial`: independent publication reporting/investigating;
- `social_video`: published video or social experience;
- `app_store`: platform listing with verifiable publisher;
- `local_info`: localized independent destination or guide;
- `government_regulator`: official authority; 
- `other_unknown`: insufficient evidence.

One result can receive two labels: e.g. a third-party editorial comparison or brand-owned social account. Retain **owner verified yes/no**, **source type**, **SERP surface**, and **monetization/affiliate relationship** separately. Never infer ownership from matching brand names in domains, titles or icons.

### Axis 4 — SERP surface and ranking position

- 10 organic blue-link URL slots (rank 1..10) are not AI Overview source citations.
- AIO answer present, number of AIO sources and brand-owned citation share need an independent denominator and time window.
- Video, forum features, local pack, knowledge panel, ads and AI Mode are separate modules.
- Top-3 Reddit share is a **slot share**, not 18% of all queries necessarily show Reddit at #1 and not its click share.
- Rank, appearance, click share, branded search share and revenue must never be added into one undocumented "Google brand strength" score.

## Empirical study A: Ahrefs branded query proportions

May 30, 2025, ~150 million US keywords:
- 36.9% of distinct keywords classified branded.
- 45.7% of estimated search activity after weighting by provider search-volume estimates classified branded.
- The 8.8 percentage point difference is a reminder to keep **per-term** vs **demand-weighted** distributions separate.
- Brand names and associated product terms do not imply Website intent: `iphone 15 pro max`, `bank of america` and comparison terms may need distinct destination types.

**Not justified:** "45.7% of all live worldwide Google requests are brand navigations".

## Empirical study B: SE Ranking niche source-type response

Dataset: 100,000 fixed New York keywords / 20 topical groups, normal organic top-3, published June 2026. March comparison includes the preceding March spam and core sequence.

Full reconstructed table of **all 20 niches** in `SOURCE_TYPE_BY_NICHE_017.csv`. Selected:
- Pets Reddit TOP3 share: March 14.87% → May 18.05% (**+3.18 pp**).
- Education: 10.46% → 13.49% (**+3.03 pp**).
- E-commerce/retail: 11.50% → 14.11% (**+2.61 pp**).
- Healthcare: 0.93% → 1.33% (**+0.40 pp**).
- Real Estate: 3.67% → 3.73% (**+0.06 pp**).
- Reddit gains appear in all twenty categories, but the magnitude varies.
- Overall Reddit TOP3 share May 10.24% vs March 8.56%. YouTube normal-blue-link share May 2.14% vs March 2.50%.
- Same-domain complete top-3 monopoly decreased 3.24% → 1.99% after March-to-May, but causal "site diversity twiddler change" is NOT established.

**SEO take:** interpret the destination fit of a page for a **specific query intention** before treating all forum/UGC or site authority as intrinsically high/low. We lack query-level source-type labels for the full 100k panel, so forum occupation by **intent** is not directly measured; topical category is an imperfect proxy for user task.

## Empirical study C: Ruglas brand AIOs (distinct SERP measurement)

October 19, 2026, 600 manually balanced branded queries / 12 masked brands / 3 industries / 2 markets:
- AIO appeared 553/600 (92.2%); report resamples at brand level to give range 89.5–94.7%, which is methodologically better than treating 600 queries as independent brands.
- Reviews, prices and comparisons collectively: 200/201 AIO (99.5%); brand-only queries: 63/78 (80.8%).
- AIO brand-own-site cited anywhere: 466/553 (84.3%).
- AIO brand-own-site citation by question: price 95.8%, reputation 65.7%, comparisons 49.2%.
- Of 3,916 AIO *citation links*, only 26.6% went to brand-owned sites; different denominator than 466/553 AIOs citing brand at least once.
- Known vs micro brand incidence 94.3% vs 90.0%, **p=0.153** with only six brands per stratum: cannot conclude zero brand-size effect.

**Key insight:** first-party can rank for navigation and still be omitted from citations in a comparison answer. These are different retrieval/result-composition tasks.

**Strong limitations:** Report uses code-masked brands and a single SERP API capture; not a random sample of all brand searches, not verified iGaming or KR/ID/PH, cannot infer real source position or direct causal effect of brand reputation.

## Applied query design — South/SE/East Asia branded search

See `ILLUSTRATIVE_ASIA_INTENT_QUERIES_017.csv` for **24 illustrative query labels**, not observed ranking samples, covering KR, ID, PH, VN and generic brand terms. This uses the brand name `1win` for contextual specificity but includes **no live Google geo-specific SERP positions**.

Research focus:
- Query `1win`: ambiguous short brand with possible navigation, reputation and other needs.
- `1win login` / `1win 로그인` / `login 1win`: stronger website/task intent; verify first-party authenticity rather than treating branded satellite as official.
- `1win review` / `1win 후기` / `ulasan 1win`: independent opinions/comparison source could be more appropriate than brand own site.
- `1win korea` / `1win 한국` / `1win indonesia` / `1win Philippines`: brand+geo is **mixed**; identify local intent, language preference and authorized pages separately.
- Comparison and support queries require specific, verifiable information; avoid fabricating offers, claims, market availability or regulated service legality.

**Policy boundary:** a multi-domain affiliate or expired-domain network presenting every site as “official” risks misrepresentation and Google spam policy (doorway/expired domain abuse). The research does not recommend artificial site identity claims or link schemes.

## Five falsifiable hypotheses

**H17-01: Intent moderates source type.** Fixed query panels with manual intent labels should show different source-type shares for navigation vs review/comparison, beyond brand size and general topic. Rejection: after matching same brand and GEO, no reproducible difference in verified owner/source-type proportions.

**H17-02: Topic/category moderates UGC exposure.** First-hand experience queries may give forums more top slots than high-consequence expert queries. Rejection: within fixed niche and intent-matched samples forum rate does not differ. SE Ranking niche data is only preliminary aggregate evidence.

**H17-03: Brand prominence is insufficient to explain ownership of all SERP surfaces.** Under brand-held navigation queries, third-party sources might have higher exposure on review/comparison, especially AIO. Rejection: same brand geo snapshot shows identical first-party/third-party mix after intent controls. Ruglas shows a limited other-industry AIO example.

**H17-04: GEO/language modifies desired destination and result source mix.** Identical brand+task with KR vs ID vs PH contexts can differ in localized result mix; no effect claimed yet. Rejection: repeated controlled panels show no reproducible difference after language/availability control.

**H17-05: Page vs domain recognition.** A known domain can lose a specific task query to a less-known specialized URL, consistent with query relevance and helpfulness being evaluated at page level. Rejection: no task-specific source specialization effects after matching pages, intents and site quality.

**None of these hypotheses identifies a current Google P*, Q*, T*, Navboost or PageRank coefficient.**

## What would establish a real empirical SEO result (not done)

For each query×country×language×device×collection time, independently collect authorized Google organic top10 and all SERP features. Verify at least two independent collection timestamps and one source reliability check; normalize redirected results; classify ownership with documentation. Compare first-party vs third-party by query-intent **within a brand and GEO**; use uncertainty estimates clustered at the brand/query level; check rank and AIO separately; keep market restrictions and technical index eligibility explicit.

Our web search discovery and the studies above **do not substitute for the requested geolocated Google SERP top-10 panel**. The project has **not** claimed to collect that panel in Research 017.

## Research artifacts

- `RESEARCH_NOTE_017_BRAND_INTENT_SOURCE_TYPE.md`: this report and empirical limitations.
- `SOURCE_TYPE_BY_NICHE_017.csv`: 20 category observations of Reddit ordinary organic top3 source share.
- `BRAND_INTENT_EVIDENCE_REGISTER_017.csv`: 26 source-graded statements / quantitative claims.
- `ILLUSTRATIVE_ASIA_INTENT_QUERIES_017.csv`: 24 labeled hypothetical brand/geo-language queries. **Not a SERP.**
- `SERP_SOURCE_TYPE_STUDY_PROTOCOL_017.md`: row schema and lawful source categorization.
- `ROADMAP_SEO_v11.md`, `RESEARCH_ATLAS_v2.6.md`.

No new training, link campaigns, search manipulation, real client data or Google internal models. Prior 187 local tests not rerun for this documentation-only phase.

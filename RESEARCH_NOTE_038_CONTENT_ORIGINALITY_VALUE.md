# Research 038 — Originality, main-content value, effort and thin/scale policies

**Date:** 2026-11-03. **Status:** primary-source documentary research. No private files, GSC, ranking experiments or site changes. No Google 2026 weights or internal originality scores recovered.

## Executive findings — new beyond R013–R015

1. **Google states it has no preferred word count.** The Search Central helpful content guide explicitly says writing toward a "Google preferred word count" is misguided, as is changing publication dates merely to look fresh. Short high-function pages and long complex explanations can both be useful, depending on query task. [G38-01, 12]
2. **Main content is not just paragraphs.** As of Google Search Central's 2026-10-05 guidance it may consist of tools, interactive functionality, visuals, videos and user contributions. Main content quality is evaluated relative to its PURPOSE. A functional task page can contain little prose. This corrects SEO's simplistic "content = word count" assumption. [G38-03..07]
3. **Effort, originality, talent/skill, factual accuracy** are quality-rater evaluation categories described in the up-to-date Google guide. Trust is central to E-E-A-T, but **E-E-A-T is not a specific ranking factor and rater judgments do not directly rank documents**. This is evaluative target evidence, **not a published scorecard of algorithm features**. [G38-04..10]
4. **2024 archived Content Warehouse `QualityNsrPQData.contentEffort`** is described as "LLM-based effort estimation for article pages", a URL-level list of versioned float signals. Coexisting `rhubarb`, `vlq` and `predictedDefaultNsr` do not establish formula or use in current 2026 Web production. Importantly, this exact field was already discussed in R014: **R038 confirms/recontextualizes, not a newly discovered field.** [G38-28,29]
5. **Google's original content systems** say they aim to surface original reporting ahead of mere citation. They do not say "first online timestamp always gets first position" or "originality alone outranks search intent/quality." **Passage ranking** helps understand relevant sections of a larger document, **not a disclosed passage length reward**. [G38-13..16]
6. **Google-owned patent US11354342B2, priority 2018-10-18, granted 2022-06-07** proposes `contextual information gain`: additional information to the user **relative to documents already presented/viewed in a session**. An unchanged document's marginal value may change after a user reads another. Search result reranking is described as a possible implementation, including other assistant contexts. **No proof of current classic Google organic rank deployment**. This is not web-wide "unique word percentage". [G38-30..32]
7. **Spam policy distinguishes several mechanisms:** scaled-content abuse (many low-value pages primarily to manipulate rank, whether human, machine, AI or translated); thin affiliation (copied merchant/network template without additional user utility); scraping/rephrasing/stitched content; and doorway abuse (many geo/query pages funneling to same destination). A network's URL count, AI involvement or affiliate link **alone** does not prove any violation. [G38-17..24]
8. **Google's Reviews System is a separate applicability condition**, focused on first-party standalone reviews/recommendations/opinion/analysis, mostly page-level, with documented language scope (including Indonesian and Vietnamese, not Korean/Thai). Product-review guidance asks for original tests, visual evidence, comparisons and quantitative observations. Other quality systems still function in languages not listed for this particular named system. [G38-25..27]
9. **SearchPilot October 2024 controlled retailer test** removed the bottom SEO text from category pages and reported statistically significant organic **mobile** traffic increase and negligible desktop effect. Their hypothesis (reduced scroll depth / better mobile UX) is an **unverified mechanism**; organic visits combine rank and CTR, sample/site/market are narrow, raw counterfactual not public. The study refutes a universal rule that more SEO text always helps, but **does not prove text removal generally boosts Google rankings**. [G38-33,34]
10. **Recoveries have different clocks**: immediate on-page/content/canonical updates and slow broad site-quality reassessment can coexist; Google core guidance says days-to-months, with no guarantee or universal threshold. [G38-35]

## 1. Separate at least six different meanings of "content quality"

| Variable | Meaning | Common misdiagnosis |
|---|---|---|
| Relevance / T* | Does this content answer this precise query/task? | Mistaking mentions of all keyword variants for useful intent match |
| Main content utility | Does user accomplish task using text, tool, evidence, forum, media? | Demanding every page have an essay |
| Originality | Has it genuine new knowledge, perspective, results or information? | Treating lexical rewording as original analysis |
| Trust/accuracy | Is information correct, author/ownership verifiable and claims supported? | Fake author portrait, deceptive "official" badge |
| Content production effort | Human editorial investigation, quality control, functional development | Word count or AI detector score |
| Spam/scale eligibility | Is multi-page activity mainly manipulating Search with low user value? | Equating all AI/affiliate/template content with spam |
| Canonical and document identity | Are these copies/near-copies eligible independent documents? | Calling deduplication an algorithmic quality penalty |
| Review-system eligibility | Is this actually a first-party standalone review in a supported language? | Treating every user comment as review-system evaluated |

These are an **analyst conceptual map**, not recovered Google subscore names or runtime execution order.

## 2. The 2026-10-05 quality guide: unusually precise distinction

Official: https://developers.google.com/search/docs/fundamentals/creating-helpful-content

Google explicitly lists in the self-assessment:

- Original reporting/research/analysis, depth and insights beyond the obvious;
- Substantial value relative to other search results, not just verbatim rewriting;
- Factual accuracy, bylines when expected, honest Who/How/Why;
- Main content includes user reviews, software, calculators and visual media;
- Four rater criteria: Effort, Originality, Talent/skill, Accuracy;
- Why page exists for humans rather than solely to draw Google traffic;
- **No preferred word count** and **no artificial freshness dates**.

Google simultaneously says E-E-A-T is **not a specific ranking factor** and that quality raters **do not directly affect page rankings**. Do not present rater rubric as production coefficient vector. A one-page calculator or verified store login can fully satisfy a user without a long essay. A detailed report on a complicated topic can require length; no universally optimal length.

## 3. Actual archived contentEffort vs rater "Effort" — connection not proven

Source: https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.QualityNsrPQData.html

The API's `contentEffort` is a versioned float signal annotated **LLM-based effort estimation for article pages**. The 2026-10-05 Search Central guide separately summarizes rater "Effort" as work in original analysis or building useful tools and notes uncurated mass AI text is low effort. The **semantic resemblance** is interesting. It is **not enough to establish** that the archived field powers the 2026 public rater concept or the current ranking Q*. There is no accessible formula, population rate, threshold, or direct length transformation. Earlier R014 and R015 already audited `contentEffort` and NSR, so R038 concentrates on the **interpretation boundary**.

Other archived PQData fields (not new): `predictedDefaultNsr`, `rhubarb` (site-URL delta quality), `vlq` and `deltaSubchunkAdjustment`. Their coexistence suggests multiple representations may be used somewhere in the schema, not an additive public ranking formula.

## 4. Information Gain patent: context-relative, not generic uniqueness

Source: https://patents.google.com/patent/US11354342B2/en. Priority **2018-10-18**, grant **2022-06-07**, Google LLC, Victor Carbune and Pedro Gonnet Anders.

Patent describes prospective information gain of candidate documents compared to one or more documents already presented/viewed. It describes embeddings and other representations, possible application of ML to sets of old+new documents, reranking or excluding redundant remaining results as a session evolves. Some examples are assistant use cases; another speaks of result lists in search interface.

**Counterexample by thought experiment:**
- User U has read only common introductory article A. A novel independent measurement in B may add a lot to U's knowledge.
- User V already read B. Re-reading B adds little to V; another source C might be more useful.
- Text of B never changed, yet **marginal** information value is different in those contextual examples.

This is more sophisticated than "two articles have only 60% cosine similarity" or "a keyword document must add N unique words". **Patent is not proof of a deployed classic Search input** and no reliable Google "Information Gain Score" can be measured from SERP alone. A score from a proposed assistant patent is not automatically R038 content quality factor.

## 5. Policy-driven distinctions: Scaled abuse, thin affiliate, doorway, scraping

Google official: https://developers.google.com/search/docs/essentials/spam-policies and March 5 2024 clarification https://developers.google.com/search/blog/2024/03/core-update-spam-policies.

### Scaled content abuse
Large numbers of **unoriginal, low-value** pages made primarily to influence rank. Human labor, AI generation, automated rewriting or translating can all be involved. Key questions are **purpose and actual value**. Not all AI/human content at scale is a violation. Legitimate multilingual content can be helpful without invented facts. Search intent and actual distinct content matter.

### Thin affiliation
Merchant boilerplate and partner network cookie-cutter pages with little added value. Google explicitly says **not all affiliate sites are thin**. Helpful original reviews, independent testing, comparisons, useful navigational product features and accurate price information can create additional user value. That does not entitle any given affiliate to top positions.

### Doorway abuse
Many slight-variation domains or location pages created to capture closely related query sets and funnel visitors to one destination rather than satisfying the query themselves. Do not infer all multi-geo legitimate local landing pages are doorway abuse. This is a **purpose and user-utility** policy, separate from text duplication and canonical.

### Scraping and paraphrase
Just rewriting/word-spinning or combining sources without independent value can meet scraping/scale abuse descriptions. **Attribution alone is not independent originality**: cites source but no new insight is still weak added value in this framework.

### Deceptive "Who"
Google explicitly warns against fabricated author names/credentials/AI portraits. Visible authorship helps trust when genuine, but invented reviewer profiles are not E-E-A-T optimization.

**Policy vs rank:** A high-quality page may still rank low due to intent mismatch, competition, candidate eligibility or canonical. A copied page may still be indexed; not every duplicate is a spam action.

## 6. Site- and query-conditional effects: why shorter can outrank longer

R013/R029 documented relevance/quality and query-conditioned mechanisms, R036 established different brand-intent classes, R037 language/geo nuances.

- A brand+login task may be best answered by functional access/help and truthful destination identity, not 2500 words of affiliate advertorial.
- A brand+review task may need independently verified experience, specific testing methods and trade-offs; a short paragraph of copied official claims often fails.
- A brand+country informational need can legitimately include region-relevant legal/terms/payment details, but unverified localized claims are worse than clear disclaimers.
- A price comparison/category/search tool may have useful main content primarily as functionality.
- A long general article can answer multiple subqueries, while a brief targeted passage can be especially relevant to one query. Google passage ranking is an understanding system, not evidence of a one-paragraph bonus.
- A SERP with multiple rephrasings or duplicates may suppress some copies under dedup or source diversity, **not proof a standalone penalty happened**.

Not any of these examples guarantees rank or bypasses Google's spam policies.

## 7. Independent SEO experiment with controlled but local outcome

SearchPilot October 31, 2024: https://www.searchpilot.com/resources/case-studies/removing-seo-text-2024

- Treatment removed bottom-of-page SEO text from retail PLP/category URLs; matched control pages retained it.
- Vendor reports statistically significant **mobile organic traffic** increase; desktop change negligible.
- The author hypothesized shorter scroll depth / improved mobile UX. Neither user experience nor a specific Google ranking feature was directly isolated.
- Traffic outcome may reflect rank *and/or* CTR. Generalizability to brand navigation, Korean/iGaming, product reviews or all pages is **not established**.
- No exact numeric lift asserted because source page presents plots, not machine-readable cohort details.

**Inference:** universal word-count optimization is unsound. **Not:** "Google penalizes all long texts" or "remove 1,000 words to gain Google scores".

## 8. Twelve-plus thought cases and falsifiable hypotheses

[Content Case Matrix](CONTENT_CASE_MATRIX_038.csv): 14 illustrative cases including a short original measurement, 3000-word generic copy, interactive calculator, copied merchant feed, first-hand review, truthful AI-assisted FAQ, 1000 AI paraphrases, city doorway pages, syndicated content, original journalism, fake freshness, SearchPilot's retailer experiment, session-relative patent novelty and genuine localization.

[Hypothesis Matrix](HYPOTHESIS_MATRIX_038.csv): 14 competing or rejected claims. Some are directly refuted by Google docs (preferred word count, all AI automatically penalized, all affiliate sites spam); some supported only as product guidance (main-content functionality), others remain unmeasurable hidden-score propositions (contentEffort=Q* or Information Gain live).

## 9. What remains unknown

- If, and how, Google's current Web ranking model uses a current `contentEffort` variant or other LLM-based effort classifier.
- Whether session-relative patent Information Gain has any deployed role in standard organic Web results; if yes, where and for which queries.
- How original-source systems identify first reporters beyond public article provenance, especially with licensed syndication.
- Whether a content-length intervention changes rank, CTR, query coverage, crawl path, or other things in a specific site.
- Exact boundary between responsible scaled content and scaled abuse for individual examples (purpose, intent, quality and review are case-specific).
- How review-specific source systems interact with general quality in Korean/Thai/Japanese language results; named Reviews System language scope has limits.
- Which page purpose and content format best satisfies a given branded query; absent controlled data no one-feature explanation.

## 10. Methodological recommendation for wiki, not experiment

For each page compare **purpose**, **task completion**, **evidence of original work**, **accuracy/trust**, **genuine added value relative to similar sources**, **template duplication risk**, and **surface type**. Do not assign fake 0-100 Google originality score. A page-quality rubric for editorial review is useful but cannot claim direct mapping to Q*, T*, Navboost or live Google proprietary algorithm.

References:
- https://developers.google.com/search/docs/fundamentals/creating-helpful-content (2026-10-05 content guidance)
- https://developers.google.com/search/docs/appearance/ranking-systems-guide (original content, passage ranking, helpful core integration)
- https://developers.google.com/search/docs/essentials/spam-policies (thin affiliation, doorway, scaled abuse, scraping)
- https://developers.google.com/search/blog/2023/02/google-search-and-ai-content and https://developers.google.com/search/blog/2024/03/core-update-spam-policies (AI not inherently spam, scaled abuse regardless method)
- https://developers.google.com/search/docs/appearance/reviews-system and https://developers.google.com/search/docs/specialty/ecommerce/write-high-quality-reviews (reviews applicability, experience)
- https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.QualityNsrPQData.html (archived contentEffort field)
- https://patents.google.com/patent/US11354342B2/en (session-conditioned gain)
- https://www.searchpilot.com/resources/case-studies/removing-seo-text-2024 (controlled one-market traffic experiment)
- https://developers.google.com/search/docs/crawling-indexing/canonicalization and https://developers.google.com/search/docs/appearance/core-updates (dedup and quality re-evaluation)

**No new user data acquired, no live SEO website changed and no live Google 2026 secret scoring formula reconstructed.**

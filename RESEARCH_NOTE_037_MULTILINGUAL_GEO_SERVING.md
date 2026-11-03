# R037 — Multilingual, geo relevance, canonical and translated-result serving

**Date:** 2026-11-03. **Status:** documentary research, no new user datasets, no site changes, no actual Google ranking weights recovered.
**Earlier work:** [R019](RESEARCH_NOTE_019_KR_ID_COMPETITORS.md), [R024](RESEARCH_NOTE_024_QUERY_CANDIDATE_RETRIEVAL.md), [R027](RESEARCH_NOTE_027_CANONICAL_SERVING_IDENTITY.md), [R029](RESEARCH_NOTE_029_QUERY_CONDITIONED_SIGNAL_INTERACTIONS.md), [R036](RESEARCH_NOTE_036_BRAND_NAVIGATIONAL_SITE_IDENTITY.md).

## Main insight

International Google Search does not use one binary “country language matched” variable. We must distinguish (1) query words and language; (2) searcher country; (3) UI language/preferences/device; (4) actual main-body language; (5) target URL country and site signals; (6) canonical/indexed versus alternate URL identity; (7) translated result presentation.

An English page can plausibly rank in Korea for a Latin-script brand query because it is useful and query-relevant, without proving that Google favors English. The converse is also possible. We have **no published 2026 live Google coefficient** for English vs Korean or for ccTLD vs language.

## Official findings with clear boundaries

**A. Language is detected from content.** Google states that neither HTML lang nor hreflang is its language detector. A fully translated main body is generally a distinct-language document, not automatically duplicated because layout and subject match. A page with only Korean menu/footer but English main body can be grouped as a duplicate of the English page. [Localized Versions](https://developers.google.com/search/docs/specialty/international/localized-versions); [Canonicalization](https://developers.google.com/search/docs/crawling-indexing/canonicalization).

**B. Hreflang maps known alternatives.** Google supports HTML head, HTTP headers and sitemap annotations with equal methods. Each linked page should list itself and reciprocate the alternate set, even across separate hosts, with absolute URLs. Code is language-first ISO 639-1 and optional ISO 3166-1 region, plus documented script extensions. x-default is an unmatched locale fallback, not a global top-1 bonus. This mapping is not evidence of transferred Google PageRank or direct rank uplift. [Google hreflang specification](https://developers.google.com/search/docs/specialty/international/localized-versions).

**C. Canonical and hreflang solve different problems.** Same-language regional near-duplicates may cluster and have a preferred canonical; alternate local URLs may nevertheless be displayed when better suited to a searcher. Fully translated English/Korean documents are not automatically duplicative. Google advises selecting a canonical **in the same language** when possible alongside hreflang. A forced English root canonical for every fully translated page is not a general Google recommendation. [Canonical](https://developers.google.com/search/docs/crawling-indexing/canonicalization); [Canonical method guide](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls).

**D. Country indicators are not absolute.** Typical ccTLDs strongly indicate target country, while .com/.org/.asia/.eu are generic, and Google treats historical ccTLDs including .io, .co, .ai, .me, .tv as **generic**. Currency, addresses, local language and local inbound links can also help target-region interpretation; server IP is inconclusive and location meta tags are ignored. No ccTLD alone guarantees a top rank. [Multi-regional guide](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites).

**E. Locale-adaptive same-URL content is a crawling risk.** Googlebot commonly originates from US IP addresses and requests without Accept-Language; it also sometimes crawls from other countries. If an English body is served by default and Korean is only available to users by IP/Accept-Language, Google may not discover all variants. Google recommends stable, distinct locale URLs and hreflang. [Locale-adaptive crawling](https://developers.google.com/search/docs/specialty/international/locale-adaptive-pages).

**F. Google Translated Results are not separate source documents.** Google may translate title/snippet to query language and show a translated view of the original when clicked; Google says it does not host separately translated pages. GSC Search Appearance can report translated-result activity. The feature document supports Bengali, Korean, Indonesian, Thai, Vietnamese; it does not list Japanese as target language as of this retrieval. This is only about this Search feature, not other Google Translate products. [Translated Results](https://developers.google.com/search/docs/appearance/translated-results).

**G. Google consumer search hosts are separate.** Google's April 15, 2025 redirection of its own country-code Search domains to google.com did **not** end local results or discontinue geographic relevance of publisher ccTLD sites. [Google announcement](https://blog.google/products-and-platforms/products/search/country-code-top-level-domains/).

## Why an English URL can win a Korean SERP

We register alternatives rather than selecting a convenient explanation:

1. User’s Latin-script head brand may express general information, website navigation, app or other tasks. Source-type suitability differs (R036).
2. The English page may contain stronger direct query/task matches, independent content, genuine links or quality signals than a Korean counterpart.
3. The supposed Korean version may only have a localized template, not Korean main-body content; it may be indexed separately or not, and canonical selection may be different.
4. Hreflang could be incomplete, one-way or mismatched to the actual content language. Yet mere markup errors are not proof of a penalty.
5. Different language-setting, country, device or search mode changes the user context and selected result set.
6. Google might display an alternate URL or a translated title/snippet of an English original.
7. Independent academic research shows some multilingual retrieval models have language biases, but **no proof** Google Web 2026 systematically favors English.

We cannot establish which cause applies to any real site without independently dated, controlled observations; the user intentionally paused new data.

## Region code errors relevant to 14 Asia markets

Machine-readable source: [Asia country and language matrix](ASIA_LOCALE_CODE_MATRIX_037.csv).

- en-KR means **English content intended for Korea**, ko-KR means **Korean content intended for Korea**. Both are meaningful tags, not ranking promises.
- ja-JP Japanese for Japan, not jp-JP; vi-VN Vietnamese for Vietnam, not vn-VN.
- ms-MY is **Malay for Malaysia**; my-MM is **Burmese for Myanmar**. The string my does not mean Malay in the language position.
- Internal abbreviation SL for Sri Lanka is **not official country code**: LK = Sri Lanka, SL = Sierra Leone; si = Sinhala, sl = Slovenian. Use si-LK, ta-LK, en-LK as appropriate.
- en-GB is valid for the UK; en-UK is an unsupported region suffix in Google's hreflang specification.
- en-IN, en-PH and en-JP are legitimate when main body is actually English and country audience matches. Never label English content as Japanese merely to target Japan.

No single language represents all users in India, Malaysia, the Philippines, Sri Lanka or other multilingual countries.

## Canonical scenarios and their epistemic status

See [12 scenario cases](LANGUAGE_GEO_SCENARIO_MATRIX_037.csv). Highest value:
- English and fully translated Korean main-body URLs: **not automatically duplicates**, can be linked by hreflang and have language-appropriate canonicals.
- Identical English copy on en-US and en-KR URLs: **can** be regional duplicates; canonical + hreflang are complementary.
- Korean navigation with English main body: may be treated as duplicate English core, regardless of URL name.
- Translated Korean title/snippet of English source: **display translation**, not second indexed Korean page.
- .io website in KR: .io is treated generic, not a local Korean ccTLD.

## Independent academic studies: language bias technically possible, Google deployment unknown

[Yang, Jiang and Baldwin, MRL 2024](https://aclanthology.org/2024.mrl-1.23/) found fairness disparities in multilingual retrieval evaluations with lexical and neural baselines. [Zuo et al., Findings EMNLP 2025](https://aclanthology.org/2025.findings-emnlp.612/) demonstrate sensitivity to first-stage translation/retriever and second-stage reranking configurations in generic cross-lingual search research. These establish **research possibilities**, not that Google Web uses those exact models or has a known English-over-Korean bonus.

## Falsifiability and next work

[12 hypotheses](HYPOTHESIS_MATRIX_037.csv) mark supported, rejected and unmeasured claims. To attribute a real KR SERP behavior, in principle compare the exact query, interface language, location, device and timestamp alongside owner GSC selected canonical, main-body language and source pages. That empirical phase remains **paused**.

R038 should now focus on **originality and incremental informational value**, including scaled content and affiliate context, without assuming word count is a ranking factor.

## Provenance and limits

[A] Search Central current international, canonical, translated features and 2025 Search host domain changes; [R] MRL 2024 and EMNLP 2025 academic research not specific to live Google; [M] ISO code examples and non-identifiability reasoning.

**No raw user exports, new site data or live Google SERP rankings accessed in R037.**

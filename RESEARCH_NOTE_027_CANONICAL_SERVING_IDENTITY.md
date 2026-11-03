# Research 027 — Canonical identity, alternate URL names, serving-time clusters and site diversity

Date: 2026-11-03
Status: **source-forensic synthesis complete; field-validation and deployed-system mapping pending.**
Predecessors: R005, R006, R019, R020, R024.

## Executive findings

1. **Index-time canonicalization** groups identical or highly similar **main-content** URLs and selects a representative by multiple signals; the site-declared canonical is a **hint**. Translated primary text is not automatically an index-time duplicate. [SRC-027-01]
2. **Serving-time clustering** is explicitly described in a 2024 publicly circulated *Content Warehouse API documentation* copy, under `IndexingDocjoinerServingTimeClusterId`: some translated/paginated documents are retained separately for searchable tokens yet can be assigned a common serving cluster to show one per `reasontype`. This is a **leaked schema description**, not proof of current deployment, universal translation grouping, or current cluster policy. [SRC-027-02]
3. The same circulated documentation describes `CompositeDocLocalizedVariations.dupsComputedAlternateNames` and `webmasterAlternateNames` as localized alternate URL choices for region/language substitution during serving/ranking. Existence and comments of fields do **not** reveal usage rates, rules or current pipeline wiring. [SRC-027-02]
4. Google Search Central directly documents **redirect alternate names**: source and destination may be tracked, and the noncanonical URL may be shown when query context suggests it; even after a new domain is indexed an old URL may occasionally be displayed. [SRC-027-03]
5. A report dated **2026-08-10** quotes Google engineer Gary Illyes explaining canonical duplicate names, `site:` queries, and hreflang alternates that may appear without separately being indexed as primary documents. This is a **secondary report of an attributed employee statement**, not independent index inspection. [SRC-027-04]
6. Site diversity *generally* aims to show at most two results per site in top results but **explicitly allows exceptions** when relevant; subdomains often count with root, but exceptions are possible. [SRC-027-05]
7. Google-owned **US8868559B2**, priority 2003, describes a historical **proposed** duplicate representative selected using query-independent scores, document fingerprints and possibly link-anchor consolidation. A patent is **not evidence** of unchanged Google Web deployment in 2026. [SRC-027-06]

## Four separate identities (do not collapse into one Boolean)

| Layer | Question | Observable proxy | Remaining unknown |
|---|---|---|---|
| URL and HTTP identity | Does A redirect to B? | Dated HTTP chain; status; content | Google's stored alias timestamps |
| Index-time duplicate/canonical cluster | Which document is indexed as primary? | Own GSC Google-selected canonical, technical HTML | Hidden duplicate membership/score |
| Localized/alternate name | Which URL text is displayed for a canonical? | Exact SERP clicked URL vs GSC declared/selected canonical | Swap conditions and query features |
| Serving-time duplicate and site diversity | Which scored candidates are jointly displayable? | Repeated-host counts in controlled SERP | Internal serving clusters and site-group IDs |

**Critical distinction:** a displayed URL can be an alternate name and not a separately indexed canonical. Conversely, a translated URL can remain independent in the index but lose a *particular* SERP display opportunity. These are distinct explanatory pathways, not inferred facts for any uninspected site.

## Content Warehouse source integrity

The cited source is a third-party mirror of a leaked API documentation corpus:
- `IndexingDocjoinerServingTimeClusterId` schema prose explicitly distinguishes serving clusters from Alexandria duplicate clustering. **Provenance grade C**, not an authenticated runtime trace.
- `CompositeDocLocalizedVariations` fields describe computed and webmaster-localized alternates. **Fields describe potential data flow; no per-query or current-run validation.**
- The schema says one result per `reasontype` in the described serving cluster; **this must not** be generalized into "all translations are always suppressed" or "all languages have one canonical".
- The documentation can reflect older internal configurations; timestamps of individual schema comments are not necessarily live deployment dates.

## Independent / official evidence in context

- Google canonical docs say Google processes **main content**, uses multiple signals, may select a canonical different from the declared URL, and may show a duplicate URL specifically suitable for a user. [SRC-027-01]
- Google redirect docs explicitly describe keeping alternate names after redirects. [SRC-027-03]
- Google public ranking-systems guide distinguishes deduplication and site diversity, with explicit >2 exceptions. [SRC-027-05]
- The Gary Illyes 2026 quote adds a named-engineer explanation but should not be interpreted as a statement that every hreflang URL is never indexed individually. [SRC-027-04]

## Analytical model (not Google's implementation)

```text
URL -> fetch/render -> primary_content_signature
                          |-- possible index-time duplicate group
                          |-- chosen primary canonical identity
                          |-- stored alternate URL representations
query + context -> retrieve candidates -> scoring
                                 |-- some serving-time clusters can suppress duplicates
                                 |-- diversity constraints / exceptions
                                 |-- localized alternate URL substitution
                           -> displayed result URL
```

The diagram describes potential dependency, **not known strict temporal order**: URL substitution, filtering, reranking and module assembly can interact.

## Application to R019 KR observation — not a causal explanation

The archived 2026-10-28 Ahrefs desktop KR `1win` top10 snapshot in R019 showed several same-host, different-language URLs simultaneously. It does **not** prove the pages lack common serving clusters, override a specific site-diversity rule, or independently rank because of translation. The `/ko/` absence is not proof of non-indexing or penalty. Original export and business-sensitive raw metrics remain outside this file. See [R019](RESEARCH_NOTE_019_KR_ID_COMPETITORS.md) for captured scope and caveats.

## Testable counter-hypotheses / observations

| Hypothesis | Distinguishing observation | Non-diagnostic result |
|---|---|---|
| H27-A: canonical selection explains an absent URL | Own GSC selected canonical over dates, page body similarity, HTML canonical and redirects | `site:` query alone |
| H27-B: SERP URL is an alternate name | SERP shows URL A while own property confirms B canonical, with linked alias/hreflang evidence | A visible snippet alone |
| H27-C: serving dedup suppresses one of several independently indexable docs | Matched query results, separately inspected canonical states, omitted-results variation | One rank snapshot; cannot prove internal cluster ID |
| H27-D: site-diversity exception explains multi-host slots | Same-query, same-country/device captured topN; multiple URLs same registrable site | Assuming fixed max-2 |
| H27-E: intent/language causes URL selection | Controlled language/query-intent variants holding context and snapshot method constant | Comparing signed-in Google with Ads preview |

**Minimum observational protocol:** record exact query; timestamp/time zone; country; device; language; logged-in status; Search mode; fully resolved clicked URL; rank; domain; and technical URL identity audit. For owned properties, add declared vs Google-selected canonical and crawl timestamps. Do not treat these proxies as hidden ranking scores or causal evidence of any internal suppression algorithm.

## Source ledger

- [SRC-027-01] Google Search Central, *What is canonicalization?*: https://developers.google.com/search/docs/crawling-indexing/canonicalization
- [SRC-027-02] Leaked Content Warehouse schema **third-party copy** (search document for the exact field names): https://serpintelligence.io/google-leaked-api-reference-document/
- [SRC-027-03] Google Search Central, *Redirects and Google Search*, alternate names section: https://developers.google.com/search/docs/crawling-indexing/301-redirects
- [SRC-027-04] Search Engine Roundtable, 2026-08-10, Gary Illyes's reported explanation: https://www.seroundtable.com/google-hreflang-urls-not-indexed-41838.html
- [SRC-027-05] Google Search Central, *Guide to Search ranking systems*, deduplication and site diversity: https://developers.google.com/search/docs/appearance/ranking-systems-guide
- [SRC-027-06] Google LLC patent US8868559B2, *Representative document selection for a set of duplicate documents*: https://patents.google.com/patent/US8868559B2/en

Do not infer "Google 2026 uses exact patent" / "all translated pages are canonical dups" / "visible position reveals one particular internal serving cluster." No private user or company metrics were published here.

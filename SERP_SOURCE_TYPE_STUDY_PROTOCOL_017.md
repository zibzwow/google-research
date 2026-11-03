# Research 017 — SERP Source Type / Intent Study Protocol

Status: **protocol only**, no new Google KR/ID/PH top10 snapshots collected as of 2026-11-03.

## 1. Unit of observation

Each **query × country × search language × device × local capture timestamp × ranking surface** is one sampling unit. Within it, store **rank 1..10 individual organic URLs** and separately each AIO citation, map result, video/forum feature, shopping unit and ad.

Do not fill a single "rank" column for an AI Overview citation. Don't classify web search engine discovery results as real Google results without proper provider evidence.

## 2. Source type / ownership codebook

Record independent fields:
- `site_owner_type`: verified brand first-party; documented authorized affiliate; independent commercial; independent noncommercial; regulator/government; unresolved
- `editorial_format`: corporate support; specialist independent guide; comparison/aggregator; independent review; forum Q&A UGC; editorial news; video/social; app store; local service; other
- `business_relation`: first-party; paid/sponsored disclosed; affiliate disclosed; unknown
- `user_need_fit`: directly fulfills; partially; unrelated; cannot judge
- `ownership_evidence_url`: independent owner verification, **not** brand name in title or an EMD
- `serp_surface`: organic_web; AIO_citation; forum_feature; video_feature; map; local; shopping; ad

One page may have multiple editorial labels; never conflate a UGC distribution domain with the original brand owner.

## 3. Query category codebook

Brand axis: `brand_exact`, `brand_variant`, `brand_associated_product`, `brand_geo`, `brand_review`, `brand_comparison`, `generic_nonbrand`, `ambiguous`.

Intent axis independently: `website_nav`, `do`, `know`, `independent_evaluation`, `compare`, `local`, `mixed`. Keep primary + alternative + label confidence. The same branded term can have mixed/unknown intent. Don't use the presence of brand string as a proxy for navigation.

Locale: exact search country, UI language, query language/script, device and if known location in country. Treat English page in KR differently from Korean-language query and from site hreflang.

## 4. Metrics and denominators

- `brand_owned_top1_rate` = share of fixed query units with verified brand-owned #1 ORGANIC web result.
- `top3_source_type_share(type)` = count of organic rank1..3 slots labeled type / eligible organic top3 slots; pages can have multiple content labels, thus nonexclusive total may exceed 100%.
- `top10_type_presence` = queries with at least one type in organic top10 / eligible queries; do NOT report as slot share.
- `AIO_incidence` = queries with AIO / queries with usable AIO presence flag.
- `AIO_brand_site_cited_anywhere` = AIOs with >=1 verified first-party citation / all AIOs.
- `AIO_brand_owned_link_share` = first-party citation links / all citation links.
- `query_volume_weighted_brand_fraction` is different from fraction of unique branded keywords; vendor volume estimates have uncertainty.

Keep denominator for **each** number explicit; brand sites are weighted by site not by arbitrarily multiplying all their keyword entries (cluster bootstrap by brand).

## 5. Data integrity and covariate controls

- Fixed queries per brand+geo, tested at separate timestamps, full returned URL resolution where permitted.
- GEO, language, device, browser personalization state, date, provider version and URL canonical stored.
- Keep noindex/canonical/redirect events and known site outages as separate explanations.
- Distinguish local legal/regulatory access restrictions in regulated industries.
- Compare first party to independent source **within the same query intent**, not only domain average.
- Collect no private user histories or manufactured clicks.
- Use legitimate/authorized SERP collection; respect robots, rate limits and provider terms.

## 6. Interventions and counterfactuals

This phase is observation only. No experiments on Google behavior or SEO visibility were performed. Once a stable panel exists, compare navigation vs review/comparison and geo-context while holding brand, device and time as constant as possible. Repeat across independent source datasets if available. Treat effect sizes as observed differences, not proof of Q*, P* or user behavior causality.

## 7. Missingness

If first-party ownership cannot be confirmed, label `unresolved`. If the provider omitted a result or used a proxy engine, mark unavailable; NEVER assume rank missing equals index removal. If vendor report provides only aggregate values, keep it in a separate aggregate dataset — do not invent query-level records.

## Example schema

`capture_id,source_provider,captured_at_utc,google_country,search_language,query_script,device,query_text,brand_axis,primary_intent,secondary_intent,intent_label_confidence,rank_organic,url_canonical,source_owner_type,owner_evidence_url,editorial_format,affiliate_relation,relevance_judgment,serp_surface,feature_present,source_html_evidence,notes`

**No raw query-level Google SERPs have been generated in R017; the illustrative query file is for study design only.**

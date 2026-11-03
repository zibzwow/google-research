# Google Ranking Research Roadmap v29 — theory only, after R036

**2026-11-03**. Continue **theory-only**; user does not want to provide new data until later.

| Phase | State | Output or next focus |
|---|---|---|
| R001–R035 | Existing archive | Search systems, links, canonical, site quality, anti-spam, source-type and prior SERP observations |
| **R036** | **New source-forensic synthesis complete** | Brand entity ≠ destination site ≠ query task ≠ SERP display; 2017 Google site-seeking query patent; GSC branded filter not rank; EMD over-credit system; source-type arbitration |
| **R037** | **Next P0** | Language/GEO: independently detected page language, query locale, geo intent, hreflang, ccTLD, translated results, canonical alternate names |
| R038 | P1 | Originality, content efficiency, thin affiliation and helpfulness |
| R039 | P1 | Mixed SERP source type and modules |
| R040 | P1 | Recovery and temporal reassessment |
| R041 | P1 | Review system language and topical applicability |
| R042–R043 | P2 | AI Mode/AI Overviews distinct surfaces and page experience |
| R032 Phase B | Paused | Private owned-site GSC/Topvisor validation until user chooses |

## R036 insights and negatives

1. [US9760641B1](https://patents.google.com/patent/US9760641B1/en) uses **unique queries referring to a site** relative to broader query-result selections; a patented **site-seeking** method, not deployed 2026 formula.
2. [Branded filter](https://developers.google.com/search/blog/2025/11/search-console-branded-filter) is AI-assisted, captures typos/related products, explicitly **no ranking effect**, updated available to eligible sites March 2026.
3. [EMD system](https://developers.google.com/search/docs/appearance/ranking-systems-guide) prevents over-credit for exact search-term domains; `brand.tld` isn't first-party verification or guarantee of top1.
4. [Site names](https://developers.google.com/search/docs/appearance/site-names), [sitelinks](https://developers.google.com/search/docs/appearance/sitelinks), [knowledge panels](https://blog.google/products-and-platforms/products/search/about-knowledge-graph-and-knowledge-panels/) and organic results have different systems. Visual branding does not equal Q* or site identity.
5. Different intents `brand / brand+country / login / app / review` can legitimately require different result sources without any proof of coefficient changes.
6. Historical Navboost/T*/Q* testimony supports broad signal families, but **raw CTR or site-seeking patent ratio cannot be computed from visible GSC data**.
7. Past R019 KR/ID mixed SERP snapshots are **illustrative only**; no new live SERP, ownership, canonical or current Google weights measured.
8. An "official" statement in a page title or source URL is not verified authorization; avoid counterfeit brand impersonation.

## Artifacts

- [R036 detailed theory](RESEARCH_NOTE_036_BRAND_NAVIGATIONAL_SITE_IDENTITY.md)
- [35 evidence records](EVIDENCE_REGISTER_036.csv)
- [10 query-intent classes](QUERY_INTENT_SOURCE_MATRIX_036.csv)
- [14 hypotheses](HYPOTHESIS_MATRIX_036.csv)
- [Russian wiki article](wiki/BRAND_NAVIGATIONAL_INTENT_036.md)
- [Atlas v4.3](RESEARCH_ATLAS_v4.3.md)

**No new private user data, no live website modifications or Google ranking formula recovered.**

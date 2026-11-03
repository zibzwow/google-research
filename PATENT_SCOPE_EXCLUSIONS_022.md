# Research 022 — Scope and provenance audit: Google Patents vs Google ownership

## Three tempting false positives explicitly rejected

A search result on **patents.google.com** is an item in Google's **patent catalog**, not automatically a Google-owned patent.

- `US20110264660A1` (techniques to perform relative ranking): assignee **Microsoft**; it describes sigmoid/tanh neural scoring. NOT Google Search.
- `US20230229710A1` (neural networks for search retrieval): assignee **Microsoft Technology Licensing**. NOT Google Search.
- `US20260105506A1` (optimized co-host ranking): assignee **Airbnb**, not Google; includes **normalized relevance × sigmoid activation probability**. The 2026 date does not authenticate it as Google's modern formula.

Original patent titles and assignees: https://patents.google.com/patent/US20110264660A1/en, https://patents.google.com/patent/US20230229710A1/en, https://patents.google.com/patent/US20260105506A1/en.

## Within genuine Google patents: product scope matters

- `US8903812B1`: Google's "Query independent quality signals" explicitly centers **videos** and watch-time/ratings. Sigmoid fitting here is a historical *technical illustration*, NOT a present web-page ranking equation.
- `US9262541B2`: Google's local-distance demotion explicitly centers **local search**. Local intent sigmoid is not proof all organic URLs have a geographic demotion sigmoid.
- `US20190155948A1`: Google's categorical quality reranking **application marked abandoned**. It is technical disclosure, not a deployed-product guarantee.
- `US9189526B1`: Google freshness application concerns search results potentially from web, video, blogs and news. One example math expression is `S'=S Q^D`, but it is not a universal all-query freshness equation.
- `US9760641B1`: Google web site quality ratio is an actual historical published *patented embodiment*, not evidence `siteAuthority` field or Q* uses that exact ratio.

## Other Google products

- [2018 position bias paper](https://research.google/pubs/position-bias-estimation-for-unbiased-learning-to-rank-in-personal-search/) studies **personal search**.
- [2019 trust bias paper](https://research.google/pubs/addressing-trust-bias-for-unbiased-learning-to-rank/) studies **personal search**.
- [2022 score calibration paper](https://research.google/pubs/scale-calibration-of-deep-ranking-models/) reports **sponsored search ads** data among experiments.
- [2023 regression/listwise calibration paper](https://research.google/pubs/regression-compatible-listwise-objectives-for-calibrated-ranking-with-binary-relevance/) **was deployed in YouTube Search**, not claimed in Google Web Search.

## Source-level evidence grading

- `B-2025`: historic engineer call notes, best evidence for Google's actual signal calibration classes; redacted, not live code.
- `P-Google-historic`: authentic Google-owned patent with exact optional algorithm; not proof of implementation.
- `G-other-product`: Google research or production from other product; demonstrates design possibility only.
- `N-exclusion`: incompatible provenance/scope, explicit counterevidence to attribution.
- `M-demonstration`: mathematically true under stated assumptions, not a measured Google ranking phenomenon.

Never present one patent's sample parameters as a ranking requirement for a real page, domain or user.

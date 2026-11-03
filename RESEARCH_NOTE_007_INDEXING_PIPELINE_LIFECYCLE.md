# Research 007 — Indexing Pipeline Integration & Duplicate Cluster Lifecycle

Date: 2026-11-03
Status: experimental integration, verified locally. **Not Google's proprietary software or an exact 2026 indexing pipeline.**

## Research question

What behavior emerges when we connect the independently studied mechanisms from Research 004 (link graph), Research 005 (canonicalization and redirects), and Research 006 (content fingerprints and near duplicates), and then observe the **same URLs across multiple crawl dates**?

This project models a local corpus of observations. It does not claim to know Google's internal graph structures, storage, exact canonical preference weights, or recrawl latency.

## Primary public sources and evidence grades

| ID | Primary source | What it establishes | Grade |
|---|---|---|---|
| IDX-007-01 | [Google canonicalization](https://developers.google.com/search/docs/crawling-indexing/canonicalization) | Google identifies main content, groups duplicates or highly similar pages, and selects a representative | A |
| IDX-007-02 | [Google canonical methods](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls) | Redirect and rel=canonical are strong preferences; sitemap weaker; link signals can be consolidated | A |
| IDX-007-03 | [Google JavaScript processing](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics) | Crawling, Chromium rendering, and indexing are separate conceptual phases | A |
| IDX-007-04 | [Google crawling infrastructure](https://developers.google.com/crawling/docs/about-crawling) | Recrawl frequencies vary depending on content and other factors | A |
| IDX-007-05 | [Google site moves](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes) | Permanent redirects do not introduce an inherent fixed PageRank loss | A |
| IDX-007-06 | [Manku et al. 2007](https://www2007.org/papers/paper215.pdf) | Historical 64-bit SimHash research on near-duplicate detection at web scale | B, historical |
| IDX-007-07 | Local experiment and tests | Our code's specific grouping, alias selection and link projection behavior | D-local |

Evidence for public *behavior* is not proof of an implementation detail. In particular, SimHash settings and duplicate thresholds used by Google in 2026 cannot be derived from the 2007 paper.

## Auditable interfaces

1. **Batch input** — explicit ISO-8601 timestamp, observed HTML/HTTP responses, and optional observed links. A missing URL in a new batch means *not observed in that batch*, not deleted.
2. **Observation ledger** — last observed response and crawl timestamp per URL. Previous observations are retained until replaced by a new observed response.
3. **Fingerprint 006** — heuristic main-content extraction, SHA-256 and weighted SimHash; only HTTP 200 responses have a main-content fingerprint. The tool never fetches or renders a live web page.
4. **Duplicate clustering 006** — complete-link clusters of HTTP 200 pages. The integrated prototype intentionally uses this instead of Research 005's Union-Find transitive grouping.
5. **Canonical identity** — synthetic representative selection within a cluster (canonical-vote, self-canonical, sitemap, HTTPS, deterministic tie-breaker). 301/308 chains ending in known HTTP 200 pages resolve to the representative; 302/307 have no hard alias in this experiment.
6. **Link projection 005** — two different experimental policies, "incoming_only" and "both_endpoints", producing separate graph hypotheses. Nodes are known canonical representatives with HTTP 200 status. Links into unknown/temporary-only targets are dropped from the small closed-corpus model.
7. **PageRank proxy 004** — classic normalized random surfer on the projected graph. Scores sum to 1 within the modeled graph, and are **not** Google ranking scores.
8. **Event log** — local change flags for source-content modifications, HTTP response changes, canonical alias changes and duplicate-cluster membership changes.

## Conceptual flow

    Observed responses by date
               |
       Observation ledger
               |
      Content Fingerprint 006
               |
      Duplicate Clustering 006
               |
        Canonical Identity
               |
      Graph Projection 005
               |
       PageRank Proxy 004
               |
       Local state + events

This is a pedagogical decomposition, not a confirmed execution order within Google's infrastructure.

## Temporal experiment: three snapshots

The corpus contains invented documents at https://demo.test/a and /b, a previous URL http://demo.test/old, a donor and a reference page. All hyperlinks and dates are synthetic.

- **T1, 2026-11-01:** A and B share identical main content. B points canonical to A, Old redirects permanently to A. Local identity selects A, with A/B grouped.
- **T2, 2026-11-02:** Only B is reobserved. It now has different content and self-canonical. The cluster splits into A and B, and the local alias for B changes to itself. Other pages keep their last observed state with old crawl timestamps.
- **T3, 2026-11-03:** A begins returning 301 to B. The stored Old → A → B chain resolves to B and A ceases to be a content-bearing graph node in our model.

The run logs content-change, cluster-membership and alias-change events. No claim is made that Google will update its own canonical or PageRank on these dates.

### Local CLI illustration

| Observation | Groups | B alias | Synthetic PR(A) | Synthetic PR(B) |
|---|---|---|---:|---:|
| T1 | A+B; donor | A | 0.649123 | Not an independent node |
| T2 | A; B; donor | B | 0.370130 | 0.370130 |

Absolute numbers are normalized across changing graph sizes; they are not directly comparable as units of Google link equity.

## Verification

The local run on Python 3.13 passed **61 of 61 unit tests**: 47 regression tests from Research 003–006 and 14 new temporal integration tests.

New cases cover exact duplicate grouping, splitting clusters after content updates, 301 chain changes, preserving URLs across partial batches, two link projection policies, status 302 exclusion, externally supplied rendered HTML, non-mutating failed batches, strict timestamps, probability mass conservation, unchanged recrawls, HTTP 404 handling and input order determinism.

From the project root:

    python -m unittest discover -s tests -v
    python implementations/indexing_pipeline_007.py

Automated tests prove internal consistency of our implementation, **not similarity to Google's actual internal code**.

## Key limitations

- There is no Googlebot, HTTP client, Chromium renderer, or real indexing clock in this program.
- Content extraction, near-duplicate thresholds, cluster algorithm and canonical-vote function are our inventions or historical proxies.
- A locally chosen representative is not equivalent to Google-selected canonical as measured by GSC URL Inspection.
- Real temporary redirects and rel=canonical can be handled more flexibly; our model deliberately does not infer hard aliases from 302/307.
- We have no production PageRank transfer formula. The two graph policies are alternative research hypotheses, not discovered Google operations.
- Unobserved/uncrawled URLs, link spam systems, Navboost, semantic relevance, E-E-A-T and ranking systems are outside the model.
- Our ledger retains historical last-seen responses indefinitely; this does not model Google's actual retention policies.

## Follow-on experiments

Research 008 should separate crawling schedules, rendering queues and indexing freshness as asynchronous processes, and compare source HTML with rendered HTML. A second track should collect legitimate, controlled GSC canonical observations as external validation data, without treating correlations as proof of Google's internal computations.

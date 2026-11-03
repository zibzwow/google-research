# Research 006 — Indexing Pipeline & Document Fingerprinting

**Project:** Google Search Reconstruction  
**Date:** 2026-11-03  
**Scope:** Main-content extraction, content fingerprints, near-duplicate candidate retrieval, cluster formation, version changes and interface to canonical selection.  
**Deliverables:** `implementations/fingerprinting_006.py`, `tests/test_fingerprinting_006.py`, `EVIDENCE_REGISTER_006.csv`, and `EXPERIMENT_TEMPLATE_006.csv`.  
**Integrity boundary:** We can reconstruct a *published 2007 method and contemporary documented behavior*. We cannot know the exact extractor, thresholds, cluster storage, link eligibility, or production duplicate-detection stack in November 2026.

## Executive findings

1. **Current public behavior:** Google says it identifies each document's primary content, groups pages with identical or highly similar main content, and chooses a canonical representative; an explicit canonical annotation is a hint rather than a guaranteed decision [R006-S01].
2. **Rendering matters:** Google's documentation describes crawling, rendering in headless Chromium, and indexing rendered HTML; mobile content is the primary indexing source. Therefore fingerprint inputs may differ from raw HTTP response bytes [R006-S02, R006-S04].
3. **Concrete historical algorithm:** The WWW 2007 paper by Manku, Jain and Das Sarma describes using Charikar's SimHash to represent web documents as short fingerprints and fast nearest-fingerprint retrieval over 8 billion documents. The paper reports that 64 bits and Hamming distance <=3 were reasonable *for the evaluated corpus*, with approximately 0.75 precision and recall at that threshold [R006-S05]. This is **not** evidence that k=3 remains a live Google threshold.
4. **Separation of mechanisms:** Feature extraction, compact fingerprint computation, efficient candidate lookup, detailed similarity verification, clustering and canonical choice are distinct logical problems, regardless of whether Google's physical architecture partitions them this way.
5. **Current code:** A deterministic educational implementation is runnable without additional dependencies, with 21 new automated tests. All 47 project tests pass. No real Google index measurements are present.

## 1. Source ledger (primary sources only)

| Source | Source date | Directly supported statement | Important limit |
|---|---|---|---|
| R006-S01 — Google Search Central, *What is canonicalization* | page updated 2026 | Compare **primary content**; cluster identical/very similar pages; select representative | No feature vectors, similarity thresholds or algorithmic detail |
| R006-S02 — Google Search Central, *Understand JavaScript SEO basics* | current docs | 200 responses normally queued for headless Chromium rendering; rendered HTML used for indexing | Processing delay can vary; documentation is an external abstraction |
| R006-S03 — Google Search Central, *How Search works* | current docs | Crawling → indexing → serving; canonical clustering and collected signals | No exact internal deployment graph |
| R006-S04 — Google Search Central, *Mobile-first indexing best practices* | current docs | Mobile content is used for indexing/ranking, barring site-specific exceptions | No matching fingerprint details |
| R006-S05 — Manku, Jain & Das Sarma, *Detecting Near-Duplicates for Web Crawling*, WWW 2007, pp.141–150 | 2007 | Charikar SimHash, weighted feature vector, 64-bit fingerprint, k=3 experimental study, large-scale retrieval | Historical research, **not proof of 2026 production implementation** |
| R006-S06 — Google Search Central, *Fix canonicalization issues* | updated 2026-08-21 | Changes in primary content can cause duplicate cluster to be reconsidered; GSC is an external inspection tool | Does not expose stored fingerprints, exact clustering or reprocessing schedule |
| R006-S07 — Google Search Central, *Specify canonical* | current docs | Redirect/canonical are strong hints; sitemap is weak; signals can combine | Numeric weights and tie-break rules unknown |

**Direct primary URLs**

- R006-S01: https://developers.google.com/search/docs/crawling-indexing/canonicalization
- R006-S02: https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics
- R006-S03: https://developers.google.com/search/docs/fundamentals/how-search-works
- R006-S04: https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing
- R006-S05 paper: https://research.google.com/pubs/archive/33026.pdf
- R006-S05 publication catalog: https://research.google/pubs/detecting-near-duplicates-for-web-crawling/
- R006-S06: https://developers.google.com/search/docs/crawling-indexing/canonicalization-troubleshooting
- R006-S07: https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls

## 2. Proposed logical representations

1. **Fetch snapshot** — URL, HTTP status, received HTML, headers, timestamp, device class.
2. **Rendered snapshot** — optional post-JS HTML and observed rendering time. The local implementation *accepts* rendered HTML; it does **not execute JS**.
3. **Primary-content representation** — selected user-visible main/article text and extraction provenance.
4. **Exact content identity** — deterministic digest of normalized primary text (SHA-256 in our code, not claimed to be Google's digest).
5. **Approximate content fingerprint** — 64-bit SimHash created from weighted features. Our tokens + adjacent-token-pair weights are **locally invented**, not a recovered feature configuration.
6. **Candidate relation** — fingerprints that are near in Hamming space. We confirm with 3-word shingle Jaccard to avoid simple false positives in this small test corpus.
7. **Duplicate group** — complete-link experimental clusters: every cross-pair must pass the match predicate. This prevents a chain A~B and B~C from merging A and C when they are not similar; Google may do something else.
8. **Canonical decision** — receives groups and other signals (redirect, canonical annotations, sitemap, HTTPS, usefulness). This study **does not** guess Google-selected canonicals.
9. **Version history** — compare the same URL at two observed times to identify changes in the normalized primary text.

**Logical flow, not Google's confirmed topology:**

`fetch -> rendered document -> primary text -> (exact digest, approximate fingerprint) -> candidate lookup -> verification -> duplicate groups -> canonical selector -> indexed representation`

The public rendering docs also describe link extraction at multiple processing stages, so these modules may operate concurrently rather than in a single linear runtime.

## 3. SimHash mechanics

Given a set of features `f` with weights `w_f`, compute a stable 64-bit hash `h(f)` for each feature. For bit `i`, accumulate:

`v_i = Σ_f w_f * ( +1 when bit_i(h(f))=1, -1 otherwise )`

The final bit is 1 when `v_i > 0`, else 0. This compresses a high-dimensional bag of features into a 64-bit integer. Similar feature vectors *often* produce similar fingerprints; this is approximate and not guaranteed for individual examples.

For two fingerprints A and B:

`distance_H(A,B) = popcount(A XOR B)`

The 2007 paper describes the **algorithmic challenge** of finding matches with Hamming distance at most k among billions of fingerprints. Efficient table/permutation-based strategies are important: pairwise comparison of all documents is not web-scale.

**Historical research parameters:** `f=64`, `k=3`, 8 billion fingerprints; precision and recall around 0.75 in the reported study (figure and section 4.1). Do not transfer those numbers to 2026 Google Search or to a different feature extractor without validation.

## 4. Local implementation: exact behavior and omissions

| Component | Local implementation | Unknown / deliberately omitted |
|---|---|---|
| HTML processing | Python `HTMLParser`; main/article preferred; header/nav/footer/etc removed | Dynamic DOM, shadow DOM, JS, CSS visibility, real boilerplate extraction |
| Normalization | NFKC, casefold, Unicode word tokenization, whitespace collapse | Google's linguistic pipeline, stemming, segmentation, entity extraction |
| Exact fingerprint | SHA-256 of normalized primary text | Google's internal exact-hash method |
| Near fingerprint | 64-bit SimHash over weighted unigrams and bigrams | Google's feature selection, language-specific tokenization and weights |
| Candidate verification | Hamming <=3 **AND** 3-word shingle Jaccard >=0.75 by default | Real Google candidate thresholds and verification logic |
| Short text | Near matches suppressed by <12 tokens; exact hashes still considered | Real system's handling of thin documents |
| Languages | Explicit different languages block *near* matches, not equal primary texts | Language recognition; cross-lingual semantics; region variants |
| Clustering | Deterministic complete-link joining, O(N²) | Large-scale indexing structure and production cluster rules |
| Versioning | Primary text digest comparison for same URL | Real index recrawl intervals, history retention, revision graph |
| HTTP redirects | Status !=200 yields no fingerprint | Redirect identity lives in Research 005; do not conflate |
| Canonical choice | None | Research 005's rule-based toy canonical remains a separate model |

### 4.1 Important mismatch with Research 005

`implementations/canonical_graph_005.py` uses a simple trigram Jaccard >=0.82 and union-find grouping; *this can accidentally join A and C through B*. Research 006 introduces an explicit candidate/cluster interface and complete-link clustering. We should not claim the two modules are a single consistent Google-like canonical pipeline yet. Next integration pass should inject the 006 groups into the 005 representative selector (and test conflicts).

## 5. Experiments that can falsify our hypotheses

**Controlled pages only; do not expose private company data:**

- E006-01 boilerplate variance: change navigation/footer but not main content; observe whether Google-selected canonical grouping changes in GSC.
- E006-02 main-content variance: keep shell same and replace substantial article text; observe whether GSC eventually separates the cluster.
- E006-03 post-render changes: server HTML and JS-rendered body differ; measure GSC indexed page and rendered inspection.
- E006-04 language/region variation: same main body, locale-specific chrome; compare indexing decisions with localized pages and hreflang.
- E006-05 recrawl and history: change and restore primary content in controlled intervals; record crawl logs and canonical changes.
- E006-06 candidate accuracy: label a corpus of hundreds of document pairs; compute precision/recall for our fingerprints with a held-out test set. **Do not** compare our own labels to Google ground truth without independent GSC observations.

Required observations: snapshot time, URL, HTTP response, server-side HTML hash, rendered HTML hash, visible body digest, explicit canonical, language, sitemap inclusion, GSC user-declared canonical, GSC Google-selected canonical, recrawl time, observed cluster relation and study notes. Never infer Google's exact stored fingerprint from external results.

## 6. Success criteria and limits

- All code paths deterministic and accompanied by tests.
- Accuracy measured on independently labeled exact/near/different text pairs, reporting precision, recall and error breakdown.
- When testing Google behavior, distinguish visible signals (GSC inspection) from hidden operations (unknown fingerprints and clusters).
- For large datasets, candidate search must be replaced by a retrieval index instead of O(N²) comparisons. A future scaled module could implement the 2007 paper's table/permutation retrieval or other suitable algorithms, *clearly marked as our reconstruction*.
- Inputs must be access-controlled; do not upload copyright-protected corpora or user-sensitive material as public test fixtures.

## 7. Experiment demonstration (local, synthetic)

Two URLs with identical article content and different `header/nav/footer` receive the same normalized primary-content SHA-256 digest and SimHash. A third URL with unrelated main text receives a different digest and does not enter the duplicate group. This is a sanity check of **our** extraction logic and not a prediction of actual Google canonical selection.

## 8. Unresolved questions for Research 007

1. Can a scalable near-neighbor index preserve acceptable recall without brute-force pairwise comparison?
2. Can the canonical selection model consume *externally produced* duplicate groups rather than recomputing its own near-match relation?
3. How does a page with the same main content in two language-coded shells behave?
4. How to model rendering failures, fetch/render time lags and version histories without inventing Google-specific timings?
5. How should we distinguish duplicate clusters used for crawl deduplication from clusters used for indexing or SERP diversity? The historical 2007 paper focused on the crawling problem; the active index's internals remain undisclosed.

## Changelog

- 2026-11-03: Added Research 006, source ledger, exact/near fingerprints, version-comparison model, 21 tests, falsification plan. No GSC production measurements claimed.

# Research 004 — PageRank, Link Graph, Link Qualification, and Quality

**Project:** Google Search Reconstruction  
**Research date:** 2026-11-03  
**Status:** primary-source review + runnable mathematical reproductions. **Not** Google's production ranking implementation.  
**Scope:** document-level graph structure and its conceptual interfaces with anchor topicality, Q* and link-spam handling.  
**Methods:** Google/Stanford historical research, Google patents, Search Central documentation and US DOJ 2025 exhibits; toy graph solver with automated tests.

## Executive findings

1. **PageRank is still used.** Google's current public ranking systems guide lists PageRank among evolved core ranking systems. That establishes continuity of the technology name, not continuity of 1998 weights or physical infrastructure. [R004-S01]
2. **The historical numerical recurrence can be reproduced.** The original paper and patent specify a random-surfer/eigenvector link importance model that discounts outgoing links by their number. Our implementation uses the normalized Markov-chain form with dangling-node mass redistribution. The paper's displayed formula and probability-distribution discussion use different normalization conventions; our code uses an explicitly normalized N-node version. [R004-S02, S03]
3. **The 2025 testimony gives a different and crucial architectural clue.** Hyung-Jin Kim's call summary calls PageRank a signal about distance from a known good source and a Q* input. Pandu Nayak's separate January 2025 summary likewise describes PageRank as part of page quality signals. The words do **not** disclose a seed-selection rule, distance formula or active executable implementation. [R004-S05, S06]
4. **A patented link-weighted random surfer is a documented *design*, not proof of present deployment.** US9305099B1 describes link features, probabilities of choosing links, and document ranks conditioned on link weights. It supports studying this mathematical family. It does not establish that exact model as a deployed 2026 system. [R004-S04]
5. **Link attributes and spam decisions must not be silently converted into fixed PageRank weights.** Google treats `nofollow`, `ugc` and `sponsored` as hints; its Dec. 2022 announcement confirms SpamBrain can neutralize artificial-link impact. No public numeric weights exist for such links. [R004-S07, S08, S09]
6. **TrustRank is not verified as a named Google production system.** The 2004 paper *Combating Web Spam with TrustRank* is by researchers from Stanford and Yahoo! and tested on AltaVista-indexed pages. We may study its mathematics but cannot label it Google's current TrustRank. [R004-S10]

## 1. Key primary-source record (dated)

| ID | Publication/event | Disclosure | What it does NOT disclose |
|---|---|---|---|
| R004-S01 | Google Search Central, ranking systems guide, accessed 2026-11-03 | PageRank remains part of evolving core ranking systems | Current numerical formulation, graph source and all inputs |
| R004-S02 | Brin & Page, *The Anatomy of a Large-Scale Hypertextual Web Search Engine* (1998), §2.1–2.2 | Recursion, typically d=0.85 in historical prototype, anchor text handled as target description | Present-day PageRank algorithm |
| R004-S03 | L. Page, US6285999B1, filed 1998, issued 2001 | Node ranking and differential link influence | Present-day thresholds, active deployment |
| R004-S04 | Dean, Anderson, Battle, US9305099B1 (patent family priority 2004, grant 2016) | Link choice probabilities and link-weighted document rank | That modern Google uses the exact disclosed weights |
| R004-S05 | DOJ PXR0356, 2025-02-18, p.3 | Kim: PageRank signal related to distance from known good source and quality input | Seeds, distance function, Q* formula |
| R004-S06 | DOJ PXR0357, 2025-01-31, p.1 | Nayak: PageRank among quality signals | Numerical mapping of PageRank into Q* |
| R004-S07 | Google Search Central Blog, 2019-09-10 | Link rel values are hints about which links to consider/exclude | Fixed relative weight or automatic zero treatment |
| R004-S08 | Search Central, outbound link qualifications | Official semantics of `sponsored`, `ugc`, `nofollow` | Exact transfer algorithm |
| R004-S09 | Search Central Blog, 2022-12-14 | SpamBrain can neutralize impact of unnatural links | How Google classifies each edge, temporal half-life |
| R004-S10 | Gyöngyi, Garcia-Molina, Pedersen, *Combating Web Spam with TrustRank*, VLDB 2004 | Seed-based trust-propagation concept | Evidence Google operates a system called TrustRank |

## 2. Mathematical models reconstructed

### 2.1 Classic normalized PageRank (historical algorithm family)

Let G=(V,E), N=|V|, p_i=1/N, damping d in (0,1), and out(j) the distinct linked target URLs of j. Define a column-stochastic transition M where M_ij=1/|out(j)| if j links to i. For dangling nodes, use M_ij=p_i. The stationary distribution satisfies:

\[
\pi_i = (1-d)p_i + d\sum_j M_{ij}\pi_j.
\]

This model is computed by power iteration. For uniform p, if the graph is finite and 0<d<1, a unique stationary distribution exists. This code is a faithful mathematical implementation of *a classic normalised random-surfer model*, not a statement that contemporary Google's internal PageRank obeys the same transition rules.

### 2.2 Weighted random surfer (patent-inspired model class)

Replace equal transitions by nonnegative weights w_{ji} on each source's outgoing links:

\[
M_{ij}=\frac{w_{ji}}{\sum_{k\in out(j)}w_{jk}},\qquad \sum_i M_{ij}=1.
\]

Where a node has no positive outgoing weights, treat it as dangling. Our weights are **experimenter-specified inputs**, without any asserted mapping from anchor, placement, clickstream, rel value or page authority to weights. This distinction matters: US9305099B1 provides examples of feature-driven weights, not their deployment or our particular values.

### 2.3 Seeded / personalized PageRank (research hypothesis)

Use a nonuniform teleport vector p concentrated on chosen sources. With damping otherwise unchanged, influence travels over the link graph from the selected sources. This provides a way to study the 2025 *distance from known good source* clue.

**Caution:** The 2025 court notes do not claim Google's current PageRank equals personalized PageRank. The vector p and seed list are unknown. The closest mathematical concept is a family resemblance, not a verified product implementation.

### 2.4 Graph algorithm behavior versus ranking signal

The output pi_i is a stationary probability. It is **not** a direct search position or a Q* score. A future adapter may provide a `link_importance` feature to Q*, but neither transformation nor relative weight is known. This is deliberately unimplemented.

## 3. Separation of link-related subsystems

```
Crawl / HTML / outgoing anchors
               |
         extracted link edge ----> Anchor text to target-term index ---> T* topicality
               |
    edge features and rel metadata
               |
      graph extraction / graph revision
               |
         graph importance -------?----------> Q* quality
               |
     link spam neutralization / eligibility [logical dependency, order unknown]

Canonical clusters / redirects ------?------> graph identity and edge aggregation
```

Question marks designate unknown exact interfaces and processing order. It is especially unsafe to assume a 301 automatically creates an edge of the same strength, that a canonical always transfers all graph importance, or that `nofollow` entails zero PageRank in every case.

## 4. Critical distinctions

- **Page-level importance is not DR.** Ahrefs DR, number of referring domains, and the age of a domain are not Google's PageRank values.
- **Node and edge units are unknown.** We use individual explicit document nodes. Google's internal graph can include canonicalized representations and other indexing artifacts, but the exact production graph scheme is undisclosed.
- **Inbound link count is not PageRank.** A high-rank referring page can have a different marginal contribution than several low-rank referring pages; source outdegree matters in the historical model.
- **Host-vs-document collapse is an experimental design choice.** We will measure with and without host aggregation; no host multiplier is assumed.
- **TrustRank attribution.** The 2004 Stanford/Yahoo paper is real, but its existence is not proof of a live Google TrustRank component.
- **Patents describe possibilities, not execution traces.** Treat them as B-grade technical designs with unknown current deployment, even if the owner is Google.

## 5. Runnable reconstruction

Files:
- `implementations/link_graph_004.py` — classic, weighted, seeded; clear metadata treatment; numerical convergence trace.
- `tests/test_link_graph_004.py` — eight tests of graph conservation, symmetry, seed behavior, weighted branch selection, attribute caution, duplicate handling, validation and deterministic iteration.
- Existing Research 003 files continue to run; current suite: 13 tests.

Reproduce:

```bash
python3 -m unittest discover -s tests -v
python3 implementations/link_graph_004.py
```

All demonstration labels, link weights and seeds are invented for computation tests. They are NOT real sites, observed rankings, or Google scores.

### Synthetic execution snapshot

| Node | classic | weighted | seeded |
|---|---:|---:|---:|
| guide | 0.424108 | 0.429821 | 0.396368 |
| isolated | 0.029126 | 0.029126 | 0.000000 |
| portal | 0.046766 | 0.038823 | 0.052753 |
| product | 0.429369 | 0.427473 | 0.381753 |
| reference | 0.029126 | 0.029126 | 0.045000 |
| trusted | 0.041505 | 0.045631 | 0.124125 |

Each model's scores sum to 1 (within numerical tolerance). The seeded scenario's zero score for `isolated` reflects the one-sided seed-conditioned random-surfer graph, not Google's treatment of isolated pages.

## 6. Open problems and experiment protocol

### R004-Q01 — What is the modern PageRank measure?
- **Evidence:** PXR0356 calls it a signal related to distance from a known good source.
- **Unknown:** graph direction, distance metric, seed curation, hop discount, graph filtering, time window, numerical mapping into Q*.
- **Method:** compare families of seeded-propagation/distance models on synthetic graph configurations. This tests structural implications, **not** which formulation Google deploys.

### R004-Q02 — How are links weighted?
- **Evidence:** reasonable-surfer patent provides link-choice model family; Google rel= hints are documented.
- **Unknown:** features, weights, eligibility classifiers, how often weights refresh.
- **Method:** retain edge-feature schema with declared provenance; compare classic and synthetic weighted models. Do not fit fake 'Google weights'.

### R004-Q03 — How does link filtering interact with PageRank?
- **Evidence:** SpamBrain link neutralization is officially acknowledged.
- **Unknown:** whether before/after importance propagation, graph removal vs edge suppression, restoration lag.
- **Method:** construct link-filter models as independent toggles; compare mathematical consequences, marking exact interaction unverified.

### R004-Q04 — How do canonical/redirect clusters affect graph identity?
- **Evidence:** Search Central describes URL canonicalization and signals, not exact link-score transport.
- **Unknown:** edge normalization across duplicates, PageRank before/after canonicalization, graph refresh behavior.
- **Method:** separately compare graph built from URL nodes vs cluster-representative nodes under identical synthetic inputs, retain both results. No transfer-percentage claims.

### R004-Q05 — How does link importance feed Q*?
- **Evidence:** PXR0356/PXR0357 explicitly link PageRank and quality.
- **Unknown:** monotone transform, calibration, Q* granularity, nonlinear saturation.
- **Method:** keep interface `graph_rank_output` -> `quality_feature_input` abstract until stronger evidence.

## 7. Source URLs

- R004-S01: https://developers.google.com/search/docs/appearance/ranking-systems-guide
- R004-S02: https://research.google.com/pubs/archive/334.pdf (text mirror: https://archives.iw3c2.org/www7/proceedings/1921/com1921.htm)
- R004-S03: https://patents.google.com/patent/US6285999B1/en
- R004-S04: https://patents.google.com/patent/US9305099B1/en
- R004-S05: https://www.justice.gov/atr/media/1398871/dl (PXR0356, pp. 2–3)
- R004-S06: https://www.justice.gov/atr/media/1398866/dl (PXR0357, p. 1)
- R004-S07: https://developers.google.com/search/blog/2019/09/evolving-nofollow-new-ways-to-identify
- R004-S08: https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links
- R004-S09: https://developers.google.com/search/blog/2022/12/december-22-link-spam-update
- R004-S10: https://snap.stanford.edu/class/cs224w-readings/gyongyi04trustrank.pdf
- R004-S11: https://developers.google.com/search/docs/crawling-indexing/canonicalization
- R004-S12: https://developers.google.com/search/docs/crawling-indexing/301-redirects

**Next research:** Research 005 should test canonical/redirect graph-construction hypotheses as cleanly separated *architectural possibilities*, not assert a known redirect-to-PageRank inheritance percentage. Alternately, Link Spam/SpamBrain filtering can be researched as a separate source-provenance module.

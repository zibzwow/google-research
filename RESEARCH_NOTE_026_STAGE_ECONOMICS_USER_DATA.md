# Research 026 — Search stage economics, candidate survival and user-data dependencies

Date: 2026-11-03
Status: **source-forensic synthesis complete; Google Web serving weights, current thresholds and candidate traces unknown.**
Companion: [RESEARCH_NOTE_025](RESEARCH_NOTE_025_CANDIDATE_FILTERING_SEMANTIC_RETRIEVAL.md), [ROADMAP_SEO_v20](ROADMAP_SEO_v20.md).

## Executive findings

1. In a recorded interview published **2026-02-12**, Google's Jeff Dean describes a coarse-to-fine Search ranking **cascade**: cheap methods narrow a large index to a candidate set described illustratively as "like 30,000", followed by progressively more expensive scoring and a small result set. The 30,000 figure is **an informal illustration**, not an authenticated November 2026 constant or disclosure of a Google production gate. [SRC-026-01]
2. The 2024 US v. Google court decision and DOJ closing presentation support historical multi-stage reduction and late costly RankBrain evaluation on roughly 20–30 candidates **in a described historical configuration**. Different stages and evidence dates must not be merged into a claimed live fixed pipeline. Cross-ref R024–R025. [SRC-026-02]
3. Google Research (ICTIR 2022) examines **retrieval-conditioned reranking** and shows that the quality of the initial retrieval population changes what later models can accomplish. This is Google-affiliated research, **not a deployment attestation**. [SRC-026-03]
4. The SIGIR 2022 **RankFlow** paper (researchers outside Google) studies selection bias from separately trained cascade stages. It is a general IR mechanism class, **not evidence that Google's pipeline trains with RankFlow**. [SRC-026-04]
5. The UK's CMA **2025-10-10** final decision (paras. 5.194–5.198) reports user/query-data use beyond final rank: crawl prioritization, index inclusion/tier organization, and training/support of query understanding. These are regulatory findings drawing partly on Google's submissions, not a public API exposing per-URL treatment. [SRC-026-05]
6. CMA para. 5.198(b) says a Google 2022 experiment retrained only a **subset** of ranking components, described as responsible for approximately **82% of ranking impact** in that study. It is **not** an 82% click/CTR or behavior weight and cannot identify Navboost or any individual signal's coefficient. [SRC-026-05]

## Source boundary and methodological hierarchy

| Source | What is directly supported | What is *not* supported |
|---|---|---|
| Jeff Dean interview, 2026 | Coarse-to-fine cascade design, latency/cost motivation | 30k as a universal current threshold |
| Court 2024 + DOJ exhibit | Historical multi-stage Search testimony | Exact contemporary stage order or population size |
| Google Research ICTIR paper | Retrieval-conditioned reranking is a useful design formulation | Confirmed main-web deployment |
| RankFlow SIGIR | Stage-selection bias in generic cascades | Google's chosen training architecture |
| CMA 2025 findings | Data usage across crawling/index/query matching | Per-query click effects, algorithm coefficients |
| R025 deployed Voice S2R | Embedding candidate retrieval in voice | General typed-text Web retrieval implementation |

## Defensible analytical model (not Google code)

```text
eligible_docs = ProcessIndex(crawl, render, canonical, policies, history)
Q = Interpret(query, locale, device, language, intent)
C0 = Retrieve(eligible_docs, Q)                  # unknown actual retrieval methods
C1 = BudgetedSelect(C0, inexpensive_signals)      # abstraction, not known API stage
C2 = CostlyRerank(C1, learned_and_other_signals)  # unknown order and scores
SERP = Compose(C2, diversity, alternate_urls, features)
```

For known judged-relevant set R and candidate set C, recall is `|C∩R|/|R|`. If a genuinely relevant document is absent from the candidates presented to a downstream reranker, the reranker cannot itself recover that document unless another pathway introduces it. A full *untruncated* union of candidates cannot reduce recall; **a fixed-k post-fusion truncation can** (R025 proof). The cost budget trade-off can be modeled pedagogically as `sum(stage_cost) <= latency_budget`, with no assumed Google numeric budget.

## Implications for SEO hypotheses — not proven ranking recipes

- A URL absent from a SERP might fail crawl/index/canonical/eligibility, retrieval, preliminary ranking, late scoring, or presentation. Its observed rank alone cannot distinguish these.
- User behavior is not safely described as `ranking_score += CTR * weight`; data can influence query models and earlier lifecycle decisions.
- Additional links or text may fail to affect the observed SERP if the relevant barrier is in another stage; absence of lift does not isolate a hidden threshold.
- Competitive ranking inversions between queries do not identify a universal Google score vector.
- SEO interventions must hold country, device, precise query, URL identity and measurement time constant; user-facing CTR cannot proxy for an undisclosed Navboost feature.

## Falsification / future source tasks

1. Audit any newer authentic Google employee testimony against the stage evidence by modality, date and product.
2. Collect matched query/locale/device SERP snapshots and classify missing/alternate URLs; these **cannot** directly expose candidate membership.
3. Conduct controlled changes only on stabilized, owned sites with dated crawl/index evidence and untreated comparators.
4. Separate index-inclusion outcomes from rank-position outcomes and document null results.
5. Track deployed **Web** evidence separately from Google **Voice**, ads, YouTube and general academic papers.

## Source ledger

- [SRC-026-01] Jeff Dean on Latent Space (2026-02-12; transcript near 00:20:47): https://www.latent.space/p/jeffdean
- [SRC-026-02] DOJ 2024 slide B-57 testimony context: https://www.justice.gov/d9/2024-05/421633.pdf ; see [R025](RESEARCH_NOTE_025_CANDIDATE_FILTERING_SEMANTIC_RETRIEVAL.md) for exact limitations.
- [SRC-026-03] Zamani et al., *Stochastic Retrieval-Conditioned Reranking*, Google Research / ICTIR 2022: https://research.google/pubs/stochastic-retrieval-conditioned-reranking/
- [SRC-026-04] Qin et al., *RankFlow*, SIGIR 2022 DOI: https://doi.org/10.1145/3477495.3532050
- [SRC-026-05] UK CMA, *Final decision — strategic market status investigation*, 2025-10-10, §§5.194–5.198 (PDF pp.125–127): https://assets.publishing.service.gov.uk/media/68e8b643cf65bd04bad76724/Final_decision_-_strategic_market_status_investigation_into_Google_s_general_search_services.pdf

No user GSC, Ahrefs, Topvisor, conversions, private site logs or synthetic production-score claims were used.

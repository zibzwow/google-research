# Research 011 — Hybrid Candidate Retrieval Implementation

**Date:** 2026-11-03  
**State:** implemented offline prototype, not Google's code or a reconstructed production neural model.  
**Baseline:** 138 Research 003–010 tests. Current: **187/187 locally passed**, with 49 new Research 011 tests.

## Purpose

An inspectable experiment that connects the Research 010 **positional lexical CandidateIndex** to transparent one-hop query rewriting, an optional independently supplied vector candidate source, constraint filtering, and provenance-bearing candidate union. The code is NOT called "RankBrain", "Neural Matching" or "BERT" because those deployed Google systems were not obtained or reproduced.

## Primary-source boundaries

- [Google Search Central ranking systems](https://developers.google.com/search/docs/appearance/ranking-systems-guide): Google publicly describes BERT, RankBrain, Neural Matching, passage ranking, and MUM. The descriptions do not disclose live model parameters or service boundaries.
- [Pandu Nayak, February 3 2022](https://blog.google/products-and-platforms/products/search/how-ai-powers-great-search-results/): Neural Matching helps retrieval; RankBrain helps rank; BERT helps both. This is evidence as of the publication date, not proof of identical deployment in 2026.
- [BERT original paper](https://research.google/pubs/bert-pre-training-of-deep-bidirectional-transformers-for-language-understanding/): published transformer pretraining method; does not identify live Google Search checkpoints.
- [LaBSE Google Research, August 18 2020](https://research.google/blog/language-agnostic-bert-sentence-embedding/): embeddings across 109 languages, open research model. Its use in this project is a potential FUTURE baseline, not a claim that Search uses LaBSE.
- [Research 010 lexical engine](implementations/candidate_retrieval_010.py): local BM25-like proxy, not a published Google ranking formula.

Evidence grade A applies to Google's public behavioral descriptions; B to original research; D-local to tests of our code; E to any proposed interface or fusion policy. The original Search R011 analysis is preserved in `RESEARCH_SCOPING_011_QUERY_UNDERSTANDING.md`.

## Component contracts

`QueryPlanner.plan(query, locale=None)` returns:
- original text (never overwritten), tokens, script hints, exact protected identifiers (`ALPHA-1` remains distinguishable from `ALPHA-11`), immediately negated English tokens (limited heuristic), and a list of source-attributed variants;
- a single original lexical variant and up to `max_variants` total; no automatic chaining, remote rewriting or pretrained model;
- rewrite rules only when explicitly provided, each with a distinct ID and provenance label. Rewrites that remove/change the original protected identifier are rejected.

`HybridCandidateRetriever.search(query, ...)`:
- calls unmodified R010 lexical retrieval for original and any curated variants;
- **optionally** calls `InjectedVectorSource` with precomputed query/document vectors and an explicit `model_id`;
- takes a union by canonical URL already present in R010. A vector for an unknown/noindex/duplicate URL cannot create an independent candidate;
- stores scores **separately** (R010 BM25-like domain and cosine domain); never adds or calibrates the two raw scores;
- applies explicit language/tags/identifier gates. An opt-in `block_negated_terms` filters a narrow English pattern, not meaningful logical semantics;
- sorts diagnostically by original lexical source first, curated rewrite second, vectors third, then each source rank; this order is **not** a calibrated ranking and may harm top-k recall;
- emits returned and excluded trace objects including source IDs, model labels, variants and reasons for exclusions.

`InjectedVectorSource` performs cosine similarity only. It **does not contain an embedding generator**. No third-party API, network access, model downloads, or private data processing occurs.

## Synthetic benchmark results: constructed fixtures (not generalization)

Run:

```bash
python -m benchmarks.run_semantic_011 > BENCHMARK_RESULTS_011.json
python -m unittest discover -s tests -v
python -m implementations.semantic_retrieval_011
```

Data: 15 manufactured documents and 15 constructed queries (English, Korean, Indonesian, Vietnamese, named identifiers, role and negation examples). Human-judged independent relevance labels: **none**. Curated rewrite rules and document tags are intentionally derived from the same synthetic fixture, so the comparison includes label leakage and demonstrates only controlled mechanics.

| Ablation | Constructed Recall@10 | Hard-negative inclusions | Meaning |
|---|---:|---:|---|
| A: R010 lexical | 13/15 | 11 | Baseline OR candidate union, no semantic expansion |
| B: lexical + manual rewrites | 15/15 | 11 | Hand-authored rewrites recover two missing constructed positives |
| D: manual rewrites + hand-annotated constraints | 15/15 | 2 | Explicit metadata and language gates remove most manufactured negatives |

**No numerical C/vector row is reported**: no independently trained or validated multilingual embeddings have been supplied. A manually authored cosine fixture is unit-tested, but reporting its retrieval accuracy would be scientifically misleading.

### Examples

- `nginx permanent move configuration`: an explicit rule `permanent move -> 301 permanent redirect` adds candidate source evidence; lexical baseline remains available.
- `ALPHA-1 login`: candidate mentioning only `ALPHA-11` is excluded by exact protected-identifier gate, even if it is retrieved lexically.
- `temporary not permanent redirect`: enabling the limited negation gate excludes a document whose token set contains `permanent`; this is not a complete natural-language negation solution.
- Korean/Indonesian/Vietnamese phrase rewrites are **manually curated examples**, not learned translations or generalized CJK/Thai tokenization.

## Evaluation risks and follow-up

1. Add independently labeled, held-out multilingual examples; hold dictionary/rewrite development separate from evaluation. Real Recall@K requires gold labels independent from the system under test.
2. Implement actual encoder adapters in an *optional dependency* (LaBSE or another explicitly versioned public model), with local caching and privacy controls. Do not infer Google Search deployment.
3. Separate candidate recall from ranking. Research 012 can add context-sensitive reranking and source-aware feature traces; do not sum raw BM25 and cosine scores.
4. Test negation, subject–object roles and exact entity matching against verified human annotations rather than only manually provided tags.
5. Add phrase-aware tokenization for Thai/Chinese/Japanese and Korean morphology; current R010 regex segmentation is not adequate.
6. Improve candidate source priority to a documented, evaluated fusion baseline, with explicit latency/recall trade-offs. No Google fusion coefficients are known.
7. Validate performance and stage behavior against observable Search results only with careful provenance, date and uncertainty; causal inference from ranking alone is weak.

## Files

- `implementations/semantic_retrieval_011.py`: QueryPlan, RewriteRule, InjectedVectorSource, HybridCandidateRetriever, per-candidate provenance and recall_at_k.
- `tests/test_semantic_retrieval_011.py`: 45 new unit tests.
- `benchmarks/semantic_011_fixture.json`: 15 synthetic documents, queries, manual rules, labels and hard negatives.
- `benchmarks/run_semantic_011.py`: three-mode lexical/manual ablation.
- `tests/test_semantic_benchmark_011.py`: four benchmark integrity tests.
- `BENCHMARK_RESULTS_011.json`: generated metrics with explicit no-generalization warnings.
- `TEST_RESULTS_011.txt`: actual complete unittest output.
- `EVIDENCE_REGISTER_011_IMPLEMENTATION.csv`: claim/source/hypothesis trace.

**Conclusion:** we have a working, auditable **interface for hybrid candidate sourcing**, not a faithful implementation of Google's proprietary query understanding, neural matching, or BERT weights.

# Research 025 — Candidate recall, score access and latency: rigorous mathematics

**Date 2026-11-03.** This document proves elementary properties of multi-stage retrieval and distinguishes them from Google-specific internal code.

## 1. Retrieval recall versus ranking precision

Let R(q) be the set of all query-relevant documents in an *evaluated corpus* (defined by explicit human relevance labels). Let C(q) be the candidate set returned by a retrieval method.

```math
Recall(C;q)=\frac{|C(q)\cap R(q)|}{|R(q)|}
```

This is **retrieval recall**, not Google's search Console CTR, not organic traffic and not Search's secret quality score. The denominator is itself unavailable for the entire open web; research datasets approximate it using judgments.

Let L(q) be lexically retrieved candidates and V(q) be semantic vector candidates. Before any truncation:

```math
R(q)\cap L(q)\subseteq R(q)\cap(L(q)\cup V(q))
```

and similarly for V, so

```math
Recall(L\cup V;q)\geq \max(Recall(L;q),Recall(V;q))
```

**Formal set-inclusion theorem.** This is one reason hybrid candidate retrieval is attractive, and aligns with Google Research 2020 TREC experiments: https://research.google/pubs/leveraging-semantic-and-lexical-matching-to-improve-the-recall-of-retrieval-systems-a-hybrid-approach/.

### Critical exception: budgeted top-k fusion

If the combined list is truncated to a fixed k (e.g. 3), that lower-bound guarantee **does not follow**.

Synthetic example: relevant documents = {A,B,C}. Lexical L={A,B,C}, semantic V={X,Y,Z}, and an ill-calibrated fusion selects top3 = {X,Y,A}. The union before truncation has recall 3/3. The final top3 has recall 1/3, worse than lexical top3 3/3. Different methods of fusion may avoid the error. **These are invented numbers, not Google.**

## 2. Expensive late scorers and candidate misses

Suppose a detailed model F is evaluated only on candidate pool C. If relevant document d is not in C, evaluating F on C cannot resurrect d:

```text
d ∉ C ⇒ d ∉ top_k_F(C)
```

This logical implication holds when **there is no other retrieval pathway that adds d**. It establishes that candidate recall can limit the achievable recall of a later model, even if that model is excellent.

Historical DOJ testimony on RankBrain describes costly evaluation after selection to **20–30** documents; the number is historical serving context, not a guaranteed constant across present query types: https://www.justice.gov/d9/2024-05/421633.pdf.

## 3. Computational rationale

If N = number of documents and an expensive model costs c per document, evaluating every document has rough cost O(Nc), whereas using it after a candidate filter to K items costs O(Kc). A fast first-stage retrieval cost must be added separately, so this is not a full latency formula.

MUVERA research (Google Research, June 2025) studies a principled fast approximate candidate retrieval + exact multi-vector reranking approach: https://research.google/blog/muvera-making-multi-vector-retrieval-as-fast-as-single-vector-search/.

No Google Search current k, query-per-second budget, index size ratio or actual per-document cost was inferred.

## 4. Rank only partially identifies inclusion

A visible SERP only reveals that some final result representation was included. Not shown could mean no crawl, no index, canonical alternate, failed early retrieval, dropped in later candidate pruning, scored too low, filtered for spam or dedup/diversity. The same final order is compatible with different internal traces. **No inference of Q*, PageRank or ranker failure from absence alone.**

## 5. Exactness of source classes

- Voice S2R is *live in Google voice search* and describes a query embedding retrieving initial candidates, followed by other ranking signals.
- RankBrain is *historically shown to be late and costly* based on sworn testimony cited in a litigant's closing slide, not a verified runtime trace.
- Lexical+semantic hybrid (2020 TREC) and MUVERA (2025) are *research results*, with no primary claim they constitute main typed-text Google Web Search production.
- Official indexing/noindex/robots semantics are Google Search behavior.

No mathematical example supplies or estimates actual Google scoring coefficients.

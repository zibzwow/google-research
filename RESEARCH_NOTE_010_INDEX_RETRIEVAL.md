# Research 010 — Canonical Document Index & Lexical Candidate Retrieval

**Date:** 2026-11-03  
**Status:** reproducible, offline prototype; verified with unit tests.  
**Do not interpret as:** Google production retrieval architecture, Google's BM25 settings, live ranking weights, or a SERP predictor.

## Research question

What changes when the Research 004–009 processed canonical-document representation is connected to an explicit **query-time candidate retrieval stage**? The reconstruction has handled URLs, rendered content, duplicate clusters, canonical selection and a synthetic link graph; the missing interface was `query -> potentially matching documents`. This phase establishes a mechanically inspectable retrieval stage before we investigate semantic query understanding in Research 011.

## Evidence and provenance

| ID | Source | What it supports | Evidence grade | Boundary |
|---|---|---|---|---|
| RET-010-01 | [Google Search Central: How Search Works](https://developers.google.com/search/docs/fundamentals/how-search-works) | Google stores processed page information in an index, then identifies relevant pages for queries | A | No schema, postings implementation or retrieval algorithm disclosed |
| RET-010-02 | [Brin & Page, *The Anatomy of a Large-Scale Hypertextual Web Search Engine* (1998)](https://research.google.com/pubs/the-anatomy-of-a-large-scale-hypertextual-web-search-engine/) ([original paper PDF](https://research.google.com/pubs/archive/334.pdf)) | Historical Google prototype indexed term occurrences, docIDs and positions, built an **inverted index**, and associated anchor text with target docIDs | B-historical | Does **not** establish how modern 2026 Google indexing/retrieval is implemented |
| RET-010-03 | [Google: How Search ranks results](https://www.google.com/search/howsearchworks/how-search-works/ranking-results/) | Matching query words against page text is a basic signal; query meaning, location and language can matter | A | Not a prescription for a retrieval score |
| RET-010-04 | [Google Search Help: Your search & this result](https://support.google.com/websearch/answer/134479) | Anchor text pointing to a page and related terms can explain query/result relationships | A | Does not disclose current anchor weighting |
| RET-010-05 | [Google Ranking Systems Guide](https://developers.google.com/search/docs/appearance/ranking-systems-guide) | Neural matching, RankBrain and BERT are described systems; Google supports semantic matches beyond literal words | A | We **do not** claim these systems are reconstructed here |
| RET-010-06 | [Robertson & Zaragoza, *The Probabilistic Relevance Framework: BM25 and Beyond*](https://doi.org/10.1561/1500000019) | BM25 is a published, broadly used lexical retrieval baseline | B-academic | Authors/paper are **not Google implementation documentation**; no Google BM25 k1/b/weights disclosed |
| RET-010-07 | Existing [Research 007](RESEARCH_NOTE_007_INDEXING_PIPELINE_LIFECYCLE.md) and [Research 008](RESEARCH_NOTE_008_CRAWLING_RENDERING_FRESHNESS.md) | Local `IndexState.graph_nodes`, `fingerprints`, `aliases`, `graph_edges`, `page_rank` | D-local | Toy canonicalization and crawling mechanisms are not proven Google internals |
| RET-010-08 | Local tests, `tests/test_candidate_retrieval_010.py` | Tests that **our** positional index, scores, URL gating, matching and updates behave consistently | D-local | No validation against proprietary Google rankings |

### Source caution

In the historical 1998 architecture, the inverted index mapped terms to lists of document IDs and occurrence information, with separate treatment of higher-signal locations such as titles and anchors. This is **direct historical evidence** of the prototype, not a promise of a current Google inverted-index representation.

## Implemented architecture

```text
Research 008/009 simulated HTTP, WRS input, rendered HTML
       -> Research 007 processed IndexState
           -> canonical `graph_nodes` / aliases / 200-status fingerprints
           -> CanonicalDocumentStore
                title (optional caller-supplied; not invented from R007)
                body (R006 main-content text)
                inbound anchor segments (projected R007 link edges)
                language (supplied metadata)
                PageRank proxy (DIAGNOSTIC ONLY)
           -> normalized token index + positional inverted postings
           -> query tokenizer
           -> OR/AND candidate generation; optional phrase/language gate
           -> field-weighted BM25-like lexical score + per-term trace
           -> top-k retrieval candidates
           -> [future R011 query understanding / R012 ranking]
```

The program indexes **only known 200-response canonical representatives**. Duplicates and permanent redirect aliases are not separate retrievable documents, even if their historical URLs have links. `noindex` documents excluded from R007 cannot be independently reintroduced. One limitation: the original 1998 paper describes anchor-based retrieval of URLs that are not crawled; our closed-corpus baseline **deliberately does not** implement that behavior.

## Mathematical baseline: NOT Google coefficients

Field-wise BM25-like score (weighted sum of individual field scores, **not** a full BM25F implementation):

\[
\operatorname{IDF}(t)=\ln\left(1+\frac{N-\operatorname{df}(t)+0.5}{\operatorname{df}(t)+0.5}\right)
\]

\[
S(d,q)=\sum_{t\in\operatorname{unique}(q)}\sum_{f\in\{\mathrm{title,body,anchor}\}}
  w_f\,\operatorname{IDF}(t)\frac{tf_{t,d,f}(k_1+1)}
  {tf_{t,d,f}+k_1(1-b+b\,|d_f|/\overline{|d_f|})}
\]

Experimental defaults: `k1=1.2`, `b=0.75`, title weight `2.0`, body weight `1.0`, anchor weight `0.5`; all are configurable, **none represents a recovered Google parameter**. IDF uses document-frequency across all fields, rather than per-field DF. The formula is a transparent convenience to compare lexically relevant candidates, **not a unified Google ranking formula**.

The exposed PageRank proxy is never added to this retrieval score. Separating them lets Research 012 test ranking aggregation and reranking independently.

## Testable behaviors

- Unicode NFKC casefold/token matching (English/Russian/Korean exact tokens; **no** Russian morphology or Korean/Japanese compound segmentation).
- Separate title/body/anchor postings with positions; phrase matching never crosses field boundaries or different inbound anchors.
- OR union / AND intersection / phrase filtering and exact language filter (the language decision is a supplied label, not a Google locale model).
- Per-term, per-field trace (`frequency`, `df`, `idf`, contribution) and deterministically sorted results.
- Rare-term IDF, term frequency saturation, document-length normalization, explicit parameter sensitivity.
- Rebuilds remove stale terms after a changed document; invalid duplicate canonical IDs fail without mutating prior corpus.
- R007 integration excludes 301 aliases and duplicate content; R008 render lag means content cannot be retrieved until processed.
- `recall_at_k` supports user-supplied judgments only; synthetic benchmark scores must not be reported as Google relevance accuracy.

## Example synthetic results

`python -m implementations.candidate_retrieval_010` against four invented documents yields:

| Query | Candidate URL | BM25-like lexical proxy |
|---|---|---:|
| `canonical redirect` | `/canonical` | 4.67856 |
| `link graph` | `/pagerank` | 2.65955 |
| `indexing` | `/index` | 3.39769 |
| `quantum refrigerator` | none | — |

These values depend entirely on our four fictional documents and invented weights. The **absence** of a candidate for synonym-only matches is an explicit current limitation; Google describes matching related terms with neural/semantic systems.

## Validation and remaining unknowns

**Automated tests:** 138 passing = 107 previous + 31 R010. This demonstrates local deterministic behavior, not Google API parity. No real search results, user data or external site content were collected.

Unknowns / out-of-scope:

- Modern Google index shards, candidate generation stages and actual posting representation.
- Query expansion, spelling/intent disambiguation, neural matching, lexical/semantic fusion and entity lookup.
- Phrase ranking beyond exact normalized token sequences; CJK morphological segmentation.
- Passage-level retrieval and passage scoring; multimodal/specialized indexes.
- Selection probability and candidate cutoff in Google's actual serving system.
- Calibration of candidate coverage against real Google Search; ranking coefficients.

## Proposed Research 011

Prioritize **Query Understanding and Semantic Candidate Expansion**. Make query rewrites explicit and attributable, compare lexical-only candidate recall against separate semantic/related-term hypotheses, and never silently credit actual BERT, RankBrain or neural matching for a homemade model. Each benchmark needs explicit human relevance labels and should report candidate coverage separately from result ordering.

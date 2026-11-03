# Google Search Reconstruction — Roadmap v3

Updated: 2026-11-03
Repository baseline: Research 010 implemented, 138 local tests previously reported. Research 011 is **analysis only**; no new module or tests have been added.

| Stage | Status | Deliverable |
|---|---|---|
| R001–R009 | Historical research & synthetic modules | crawling, rendering, fingerprints, canonical identity, PageRank, Googlebot protocol |
| R010 | Implemented | lexical canonical-document index and positional/BM25-like candidate retrieval |
| R011-A | **Analyzed / committed** | source audit: RankBrain vs Neural Matching vs BERT; MUM separation; multilingual constraints; benchmark specification |
| R011-B | Next implementation gate | auditable QueryPlan, spelling/rewrite provenance, lexical/semantic candidate union, optional multilingual baseline, benchmark tests |
| R012 | Not started | relevance/ranking interface: R003 T*/Q* hypotheses and link graph features kept separate; contextual reranking |
| R013 | Not started | site diversity, query-dependent demotions, spam systems, SERP dedup |
| R014 | Cross-cutting | validation against responsibly collected observable Google Search behavior, independent of local unit test accuracy |

### Most important architectural boundary

Query Understanding → multiple independent retrieval sources (including R010 lexical) → candidate union/provenance → contextual relevance → ranking features → reranking/serving.

The public Google source (Pandu Nayak, 2022) describes RankBrain primarily in ranking, Neural Matching primarily in retrieval, and BERT in both. The architecture above is an **experimental interface model**, not Google's disclosed service graph.

### First priorities for R011 implementation

1. Preserve R010 lexical baseline and original query text.
2. Add rewrite candidates with provenance; special handling for negation, role, proper nouns, number and brand constraints.
3. Audit English, Korean, Indonesian, Vietnamese and cross-language cases with labelled hard negatives.
4. Optional multilingual vector source as a pluggable baseline. Google Research LaBSE is **not** confirmed deployed in Search.
5. Compare candidate recall and error rates; test latency separately.
6. Maintain all 138 existing tests and add new deterministic tests. Do not claim R011 implementation until executed.

### Research files

- RESEARCH_SCOPING_011_QUERY_UNDERSTANDING.md
- EVIDENCE_REGISTER_011.csv
- BENCHMARK_DESIGN_011.md

Public-source claims and local hypotheses must remain separated; absent numbers and serving details are intentionally unknown.

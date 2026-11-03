# SEO Research Roadmap v19 — after Research 025

Updated 2026-11-03. Goal: Google Web Search mechanism evidence from primary public sources, not fake numerical formula reconstruction.

| Phase | Status | Support |
|---|---|---|
| R001–R011 | Archived synthetic search tools | 187 previously reported unit checks, not Google fidelity |
| R012–R024 | Completed source forensics | T*, Q*, log aggregation, RankEmbed, patents, canonical/QBST and generic retrieval |
| **R025** | **Completed evidence audit** | 59 statements; 12 source descriptors; RankBrain late ~20–30 historical testimony, S2R 2025 **live voice** semantic candidate retrieval, 2020 TREC hybrid, 2025 MUVERA **research**, official index/noindex/robots eligibility |
| R026 | Next independent study | Search ranking stage economics and retrieval quality measures (recall vs precision vs runtime); inspect Google paper deployments by product and query modality |
| R027 | Next independent study | Canonical/near-duplicate, multilingual retrieval identity and site diversity vs ranked score evidence |
| R028 | Eventually | Evidence-weighted unified architecture atlas and constraint-based hypotheses without fictitious Google weights |

## Essential new constraints

1. RankBrain was expensive and historically run on ~20–30 late-stage results **according to 2024 DOJ slide quoting Nayak**, not a 2026 universal stage cardinality.
2. Google S2R (announced October 7, 2025) explicitly performs **deployed semantic retrieval for voice queries**, not proof of the main typed-text retrieval method.
3. Google Research hybrid lexical/semantic TREC work and MUVERA are **research**, not authenticated generic Google Web Search installations.
4. Noindex requires crawl; a robots.txt block can prevent Google from seeing it, while a URL can still be indexed via link-only knowledge.
5. Candidate recall bounds late reranker success. Full untruncated candidate union cannot decrease recall, but fixed-k truncation/fusion can.
6. Search Console URL Inspection can diagnose owner index/canonical state, not internal candidate selection traces.
7. No 2026 Google Web private score, RankBrain k, thresholds or retrieval embeddings were recovered.

No code changes, site interventions, user private data or new old-test claims.

# Google Search Reverse Engineering — Roadmap v17 (Research 023)

Updated 2026-11-03. Work solely from public sources and verifiable primary evidence, not individual client sites.

| Research | State | Deliverable |
|---|---|---|
| R001–R011 | Archived | Synthetic engine and previously reported 187 tests; not fidelity to Google |
| R012–R015 | Complete | Historical T*, Q*, PageRank, link analysis, Content Warehouse |
| R016–R020 | Complete | Update studies, real brand SERP observations (prior phases) |
| R021 | Complete | Top-level log aggregation, RankEmbed dot product, Final IR constraints |
| R022 | Complete | Sigmoid/threshold/regression historical testimony and provenance-checked patents |
| **R023** | **Complete public-document dependency analysis** | 50 source-graded assertions, 24 directed/dependency entries, query-context Q* and memory+generalization coexistence, strict mathematical unknowns |
| R024-A | Next | Audit evidence for query rewrite/QBST vs candidate generation and document identity before scoring |
| R024-B | Next | Google 2024–2026 court records on interaction debiasing and signal-version retirement |
| R025 | Later | Build unified evidence-level architecture graph, not a fake numeric Google formula |

## New constraints

- Q* is generally query-stable yet sometimes computed online with query inputs.
- T* has ABC inputs, of which C is historic click behavior; not equal to GSC CTR.
- Link graph can affect both T* Anchors and Q* via PageRank, but details of overlap are unknown.
- ML generalization fills data gaps; 2024 court documents expressly state Navboost and QBST were not displaced.
- Traditional and ML predictions combined historically; no public interpolation equation or fallback threshold.
- Query-dependent factor emphasis also exists at broader Search level; rank inversions do not reveal why.
- Current official Search Central calls MUM a non-general-ranking system; don't assume court lists are current general-purpose production features.
- Final IR debugger is not an unrestricted total order over all Web URLs; dedup, diversity and feature ranking matter.
- No private data used; no code deployment or synthetic test rerun.

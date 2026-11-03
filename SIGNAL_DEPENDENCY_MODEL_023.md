# Research 023 — Evidence-graded signal dependency model

Date 2026-11-03. This is a **dependency map of historically reported mechanism families**, not Google's production call graph.

## Layers and evidence

```text
INDEXED PAGE / SITE ATTRIBUTES                 REQUEST QUERY + CONTEXT
 |                                               |
 |---- page text, link graph -------------------> T*(q,d) ABC topicality [Kim 2025]
 |               |                 ↑         |
 |               +--> PageRank --> Q* quality   | 
 |                                stable + sometimes online query component
 |                                [Kim 2025]     |
 |                                               |
 |---- query/document interactions [Navboost lookup by geo/device, Nayak]
 |                                               |
 |---- semantic query + document --> RankEmbed dot product [Nayak]
 |---- ML predicted features + traditional features combined [Nayak]
 |                                               |
 +-----------------------------------------------+
                         |
                 raw signals --> top-level aggregates
                 [reported log-linear shape; Nayak 2025]
                         |
                 internal Final IR score
                 [exact algebra redacted]
                         |
                 selected result reranking / Twiddlers [Nayak]
                         |
                 SERP features / Tangram [Kim] + site diversity/dedup [official]
                         |
                     DISPLAYED RESULT
```

**The vertical order is explanatory**, not a validated serial order. Data may be cached/looked up, and some ranking/feature steps can be separate or parallel.

## Directed confirmed edges

- Link graph/PageRank → quality-score input: Kim PXR0356 p3.
- Link source pointing to target / body / historical clicks → ABC topicality inputs: Kim p1.
- Query → T* and sometimes Q*: Kim pp1,3-4.
- Query×document interaction history → Navboost QD lookup: Nayak p1,3; court 2024 finding 96.
- Raw signals → top-level log-linear aggregation → internal Final IR score: Nayak pp1–2.
- ML predicted and traditional signal families combined: Nayak p2; court 2024 findings 102–103.
- Selected result set → Twiddlers: Nayak p1; SERP features have their own ranks/Tangram: Kim p4.
- Page and site factors coexist; dedup/site diversity constraints affect presentation: current official Google guide.

## Ambiguities that must remain unresolved

1. **T* clicks C versus Navboost:** Kim mentions both historical clicked-document behavior and 'things like Navboost' but doesn't give a direct equality mapping.
2. **Link Anchor A versus PageRank quality input:** both ultimately draw from link graph classes; whether same numeric features or distinct processing is unknown.
3. **Popularity/Chrome P* versus Navboost:** both relate to human activity but neither has a disclosed equality mapping.
4. **Generalization on sparse history:** court says learned systems fill holes in click data, not that a specific threshold invokes RankEmbed as a hard fallback.
5. **Q* static and online:** Kim confirms some query-conditioned quality, but neither Q* segmentation nor combined equations are public.
6. **Final IR versus visible ranking:** Twiddlers and search-feature composition are separate described mechanisms; we cannot position every actual postprocessing call.
7. **2026 product status:** 2025 engineering documents and 2024 judicial historical findings are not guaranteed to expose all current feature families.

See `SIGNAL_DEPENDENCY_EDGES_023.csv` for every edge with grade and original source locator.

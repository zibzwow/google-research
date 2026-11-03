# Research 021 — Evidence-graded Google Search scoring pipeline

**This is a graph of documented mechanism *classes*, not a recovered source code call graph or the true 2026 evaluation order.**

```text
USER QUERY q
    |
    |  [B-call PXR0357 p1] interpretation, expansion, decomposition
    v
RETRIEVAL: indexed candidates C(q) <---- corpus, indexing, doc IDs, canonical identity
    |                            (exact selection/gating undisclosed)
    |
    +-> term/body/anchor evidence [B PXR0356: ABC/T*]
    +-> query-doc ML features     [B PXR0357: RankEmbed dual encoder dot product]
    +-> historical interaction    [B PXR0357: Navboost QD table by GEO/device]
    +-> quality features          [B PXR0356: Q*; PageRank is an input]
    +-> other popularity/context  [B PXR0356: P* uses Chrome; court warns unknown]
    |
    v
RAW -> TOP-LEVEL SIGNAL AGGREGATION
    [B PXR0357 p2: top-level signals described as
     linear combination of logs of raw signals, designed monotonic]
    |
    v
FINAL IR SCORE (visible in 2025 internal debugger)
    [B PXR0357 p1; REDACTED scoring values and exact combiner]
    |
    v
RE-RANK / EXCEPTIONS (Twiddlers)
    [B PXR0357 p1; A Search Central: site diversity & dedup]
    |
    v
FEATURE MIX / SERP ASSEMBLY
    [B PXR0356 p4: Tangram/Tetris, feature-specific ranking]
    |
    v
VISIBLE ORGANIC ORDER + AIO / KNOWLEDGE / OTHER FEATURES
```

## Critical cautions

1. The vertical arrows encode **an explanatory sequence** from candidate generation to presentation. They do NOT prove actual Google's production DAG, exact stage boundaries, or a fixed order; functions may be nested and processed asynchronously.
2. `Final IR` is an internal score shown in 2025 debugger. The public notes say it combines signals but **do not disclose its exact algebra**. Don't set `FinalIR = T* + Q* + P* + Navboost`.
3. Top-level log aggregation is strongly supported **as a class**, not necessarily all systems or every 2026 signal.
4. Different candidate lists, selected canonicals, eligibility and SERP surfaces mean a page can be missing without its score being low.
5. Re-ranking and feature composition can change observed order without changing a hypothetical initial per-doc score.
6. The model is **not a Google rank predictor**, no trained weights, no fabricated logs or proprietary data.

Primary: https://www.justice.gov/atr/media/1398866/dl, https://www.justice.gov/atr/media/1398871/dl, https://www.govinfo.gov/content/pkg/USCOURTS-dcd-1_20-cv-03010/pdf/USCOURTS-dcd-1_20-cv-03010-3.pdf; official: https://developers.google.com/search/docs/appearance/ranking-systems-guide, https://developers.google.com/search/docs/crawling-indexing/canonicalization.

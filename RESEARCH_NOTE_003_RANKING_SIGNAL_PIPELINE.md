# Google Search Reconstruction — Research Note 003

**Subject:** Mathematical reconstruction of the ranking signal pipeline (raw signals → top-level signals → Final IR → reranking)  
**Version:** 1.0  
**Compiled:** 2026-11-03  
**Status:** Primary-source review + explicitly synthetic working model; **not** Google's formula or a claim about the live 2026 stack.

## Executive findings

1. **Hierarchical scoring is documented:** Google engineer Pandu Nayak's January 31, 2025 interview summary distinguishes over 100 raw signals from aggregated top-level signals. An internal debugger showed scores for individual top-level signals and a composite "Final IR" for ten blue links. [PXR0357, pp. 1–2](https://www.justice.gov/atr/media/1398866/dl).
2. **One mathematical pattern is disclosed:** the same document says top-level signals are a **linear combination of logarithms of individual raw signals**, and that signal impact is designed to be monotonic. It does **not** identify inputs, intercepts, coefficients, zero-value handling, domain constraints, or the complete Final IR aggregation rule. [PXR0357, p. 2](https://www.justice.gov/atr/media/1398866/dl).
3. **Signal curves are engineering objects:** Hyung-Jin Kim's February 18, 2025 notes describe curves, sigmoids, thresholds and regressions, with tuning and inspection across signal levels. Redactions hide the specific curves. [PXR0356, pp. 1–2](https://www.justice.gov/atr/media/1398871/dl).
4. **At least three broad buckets are named:** ABC/Topicality, Navboost, Quality. Anchors (A), Body (B) and Clicks (C) contribute to topicality (T*). Quality (Q*) is largely query-independent but can be query-conditioned. PageRank is an input to quality. [PXR0356, pp. 1–3](https://www.justice.gov/atr/media/1398871/dl).
5. **The observed web-result score is not the entire SERP:** Nayak describes Twiddlers reranking selected results. Kim describes independently ranked features and Tangram/Tetris. [PXR0357, p. 1](https://www.justice.gov/atr/media/1398866/dl); [PXR0356, p. 4](https://www.justice.gov/atr/media/1398871/dl).

**Provenance:** PXR0356 and PXR0357 are redacted, court-published *summaries of discussions*, not unredacted algorithm specifications or verbatim code. All contemporaneous assertions apply to the systems described in 2025, not independently to November 2026.

## 1. Mathematical statements: proved versus hypothetical

### 1.1 Source-backed mathematical form

The PXR0357 summary states in words that top-level signals combine logs of raw signals linearly. A generic mathematical way to represent **the structure of that statement**, without imputing Google's choice of raw features or domains, is:

\[
  h_j(x) = b_j + \sum_{i \in I_j} a_{ji}\log x_i.
\]

This is a **formalization of a reported family of transformations**, not a recovered production equation. It is only defined for positive \(x_i\). We do not know whether Google employs offsets, clipping, signed transforms, normalization, special handling for missing values or independent transforms in any particular implementation. In particular, \(\log(1+x)\) is a *convenient experimental substitute*, **not** a leaked Google operation. A negative coefficient can still yield monotone decreasing response; the sign and sign conventions are unknown.

The notes report monotonic response to individual signals. That is a design property of the described signal construction, **not** proof that the full ranked order is monotonic in every raw field after all other stages. Gating, reranking and interactions can break simplistic intuitions.

### 1.2 Engineer-tuned curves

PXR0356 mentions sigmoids, thresholds, and regressions. A standard illustrative sigmoid is:

\[
  \sigma(z) = \frac{1}{1+e^{-z}}, \qquad z = k(x-t).
\]

Here \(k\) (steepness) and \(t\) (threshold) are **our explanatory variables**. We do not know the true curve types, breakpoints, signs, or parameters used in any particular Google system. A model can use splines, lookup tables, quantization, clipping, isotonic regression or other mechanisms without contradicting the public statements.

### 1.3 ABC → T*

The source supports the **existence** of a relevance/topicality score and the **participation of at least** Anchors, Body and Clicks. It does *not* support a specific function such as \(T^*=\alpha A+\beta B+\gamma C\), nor does it prove whether individual components are independent of Navboost.

We therefore record the only justified formal interface as:

\[
  T^* = f_T(q,d,A,B,C,\dots),
\]

where \(f_T\) is unknown; \(q\) is query context; \(d\) is document context; additional inputs exist or may exist.

### 1.4 PageRank → Q* and query-conditional quality

The court notes explicitly identify PageRank as one of the inputs to quality and emphasize that Q* is **usually** static across queries but sometimes query-dependent or computed online. A type-level representation is:

\[
  Q^*(q,d) = f_Q(\mathrm{PageRank}(d),\mathrm{document/site\ context},q?,\dots).
\]

This is deliberately not a sum or multiplication. We have no weights and no confidence that a single scalar fully represents site quality across every query. PageRank in the 2025 notes should not be replaced with the original 1998 PageRank numerical output.

### 1.5 Navboost → contextual lookup

Nayak describes a query-to-document lookup table containing counts/frequencies of user query activity by document; he also describes location and device stratification and a recent 13-month window at the time of the interview. Minimal interface:

\[
  N(q,d,g,v,t)=f_N(\mathrm{aggregated\ interactions}(q,d,g,v,t\! -\! \Delta:t),\dots).
\]

This is **not** a simple observed CTR formula. A historical example in PXR0357 warns that click/show ratios can be biased by existing result position, and says Google developed a correction (redacted). We do not know the correction formula, smoothed counts, thresholds, decay, or current window.

### 1.6 Final IR, candidate selection and later modifications

The debugger showed a Final IR associated with top-level signals. A conservative representational contract is:

\[
  S_{\mathrm{IR}}(q,d) = F(T^*,Q^*,N,M_1,\dots,M_k; q,d).
\]

**Unknown:** The complete family \(M\), signs, scales, interaction terms and the function \(F\). **Not supported:** asserting that \(F\) is always a weighted sum, a fixed universal vector or that Final IR alone determines every visible position. Twiddlers can rerank selected results; specialized SERP features have their own ranking mechanisms. The precise topology and timing remain undisclosed.

## 2. One plausible logical DAG (NOT confirmed internal service topology)

```text
Offline / document features      Query-time context        Interaction history
  body, anchors, graph             query, geo, device           query–doc aggregates
           |                              |                           |
    document-side inputs ----> query–document feature computation <-----+
                       |             |             |
                       v             v             v
                   T* topicality   Q* quality    Navboost lookup
                       \             |             /
                        +-- other top-level/model scores --+
                                        |
                                 Final IR (blue links)
                                        |
                            selected-result reranking?
                                        |
                             SERP feature composition
```

Notes: (a) T* includes an interaction-derived input C, so arrows must not imply independence from Navboost. (b) Some Q* values are computed/adjusted at query time. (c) document features may live in side tables or the main index, per Kim, not necessarily the schema drawn above. (d) the physical execution order is not established.

## 3. What cannot be inferred from available documents

| Question | Current finding | Why not identifiable |
|---|---|---|
| Exact coefficients of top-level aggregation | **Unknown** | None released; source is redacted prose |
| Mathematical form of Final IR | **Unknown** | Only composite display is described |
| Sigmoid steepness / decision thresholds | **Unknown** | Curve examples redacted |
| Whether the log inputs are all strictly positive | **Unknown** | Zero/null/negative handling not published |
| Whether click and Navboost features are double-counted | **Unknown** | ABC/C versus Navboost dependencies are unspecified |
| Full site-wide quality function | **Unknown** | Q* granularities and other inputs hidden |
| Exactly which signals run in November 2026 | **Unknown** | Historical evidence is not live configuration |
| How much Final IR predicts the visible SERP | **Unknown** | Twiddlers, deduplication, verticals, localization |
| Exact clicks-to-score transform | **Unknown** | Position-bias adjustment is redacted |

### Identifiability: an unavoidable mathematical obstacle

If only order is observed, any strictly increasing transformation \(g(S)\) of latent scores produces **the same order**. Scaling all latent scores by a positive constant also preserves ranks. Therefore output rankings alone cannot determine the true units, intercepts, weight magnitudes or even the precise functional form. Separately, correlated raw features can admit several equivalent parameterizations. A close SERP match is **not** proof of recovered Google internals.

## 4. Synthetic executable reference model

The source code under `implementations/trace_003.py` is an **explicitly invented toy model** that implements separate layers: raw numeric inputs, log1p transforms, sigmoid-shaped T* and Q* buckets, an independent synthetic Navboost input, a deliberately arbitrary Final IR weighted blend, and a post-score reranking adjustment. The code prints an auditable score trace. Tests live under `tests/test_trace_003.py`.

**All coefficients are synthetic and were chosen for pedagogy, not estimated from Google.** `log1p`, a single sigmoid per bucket and the weighted Final IR blend are **not** attributed to Google. Do not use these scores as a production SEO ranking estimator.

Run from project root:

```bash
python3 -m unittest discover -s tests -v
python3 implementations/trace_003.py
```

Verification targets:
- deterministic output on a fixed synthetic dataset;
- strictly bounded sigmoid score;
- monotonicity of an illustrative positive-weight input when all others are frozen;
- type-safe rejection of missing/negative raw features, avoiding silent zero imputation;
- clear separation of Final IR order from reranked order.

## 5. A testable research program, not factor folklore

**SIG-MATH-01 — interpret source notation.** Create a source-to-equation map with each mathematical claim tied to exact page and whether it is literal, a standard mathematical translation, or invented. This note is the baseline.

**SIG-MATH-02 — transformation library.** Implement candidate transformations with strictly typed and separately validated domains: raw log, log1p, sigmoid, capped linear, piecewise thresholds, and isotonic curves. Compare only *their behavior*, not claims about Google deployment.

**SIG-MATH-03 — dependency graph.** Define `RawSignal`, `TopLevelSignal`, `InteractionAggregate`, `RankScore`, and `PostRankAdjustment` separately. Where C/Clicks might overlap with Navboost, annotate `shared_provenance` to avoid double counting in empirical analysis.

**SIG-MATH-04 — external observations.** Collect date-stamped, geo/device-specific, publicly visible ranking snapshots plus independent text/link features for carefully separated queries. Never claim to observe Q*, Final IR or raw Navboost: those are internal and unavailable.

**SIG-MATH-05 — negative controls.** Benchmark a naive textual relevance baseline and shuffles of historical data. If the synthetic architecture only fits selected cases, do not promote it to B-grade evidence.

**SIG-MATH-06 — historical versioning.** Each account of Google internal behavior should carry a `source_date`, `publication_date`, `last_verified`, `current_deployment_evidence`, and explicit unknowns.

## 6. Updated evidence checklist

- `MAT-001` Raw vs top-level signals, >100 raw: B, PXR0357 p.1.
- `MAT-002` Top-level linear combinations of logarithms: B, PXR0357 p.2.
- `MAT-003` Monotonic impact (source wording): B, PXR0357 p.2.
- `MAT-004` Sigmoid, thresholds, regression and curve fitting: B, PXR0356 pp.1–2.
- `MAT-005` T* combines at least ABC: B, PXR0356 p.1.
- `MAT-006` Q* largely static, sometimes query-conditioned: B, PXR0356 pp.2–4.
- `MAT-007` PageRank feeds quality: B, PXR0356 p.3 and PXR0357 p.1.
- `MAT-008` Navboost is query-document interaction lookup: B, PXR0357 pp.1,3.
- `MAT-009` Position bias and correction are explicitly raised: B, PXR0357 pp.3–4.
- `MAT-010` Final IR in internal debugger: B, PXR0357 pp.1–2.
- `MAT-011` Twiddlers rerank already selected results: B, PXR0357 p.1.
- `MAT-012` RankEmbed dual encoder / dot product: B, PXR0357 p.2.
- `MAT-013` Google publicly reports multi-signal ranking, page- and site-level signals: A, ranking-systems guide.
- `MAT-014` True score weights/thresholds: **Unknown**; any proposed numeric values are E, not evidence.

## Sources

1. PXR0357, 2025-01-31, Pandu Nayak call summary, pp. 1–4: https://www.justice.gov/atr/media/1398866/dl
2. PXR0356, 2025-02-18, Hyung-Jin Kim call summary, pp. 1–5: https://www.justice.gov/atr/media/1398871/dl
3. Google Search Central, ranking systems guide (accessed 2026-11-03): https://developers.google.com/search/docs/appearance/ranking-systems-guide

## Change log

- 2026-11-03: v1.0 — primary-exhibit verification; mathematical scope and non-identifiability analysis; reproducible synthetic trace plan.

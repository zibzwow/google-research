# Research 022 — Audited mathematical families and conditional effects

Date: 2026-11-03. This file distinguishes **(A)** primary historical statements about Google Web Search signals, **(P)** Google-owned patented *possible* embodiments, **(G)** other Google research/product deployments, **(M)** elementary mathematical derivations.

## A. Firsthand 2025 Google engineer evidence

PXR0356 [Kim p1–2](https://www.justice.gov/atr/media/1398871/dl):
- Engineers use **sigmoids or other functions**, thresholds and **regression** to calibrate signals. Curve fitting occurs at **multiple levels**.
- Examples, fitted values and special cases are redacted; exact feature mapping unknown.

PXR0357 [Nayak p2](https://www.justice.gov/atr/media/1398866/dl):
- Top-level signals are described as **linear combinations of logs of individual raw signals**, designed with monotonic influence relative to each signal. No intercept, coefficients, clipping, transforms or final combining expression is public.

## P1. Site quality ratio with damping (US9760641B1)

https://patents.google.com/patent/US9760641B1/en

```
S = count of distinct queries categorized as directed at specific site
U = count of distinct queries associated with site via user selection
T = empirical offset/threshold (patent lists illustrative candidate numbers)
L = optional numerator lower bound
B = positive smoothing base
n ∈ (0,1) damping exponent
```

An **alternative patented embodiment** (NOT actual 2026 production formula):

```math
Q_{site} = \frac{\max(L,S-T)}{B+U^n}
```

Properties:
- With S, U positive fixed, increasing S above T increases patented score in this formula.
- Holding S fixed, more U can reduce score if n>0; therefore not raw popularity monotonicity in every observed variable.
- Threshold for the *numerator* creates a floor, not universal Google page-rank threshold.
- Definition of a "site" in patent may be domain, subdomain or subdirectory; exact current chunk grouping unknown.
- The values 2, 3, 5, 10, 20, 30 are **examples in patent drafting, not ranking cutoffs**.

**Pure mathematical demonstration**, parameters chosen only for arithmetic: L=0, T=10, B=10, n=0.5.
- S=20, U=100 → 10/(10+10)=0.5
- S=40, U=100 → 30/20=1.5
- S=20, U=400 → 10/(10+20)=0.3333
- S=5, U=100 → 0/20=0

These invented counts/parameters are **NOT inferred Google thresholds**.

## P2. Sigmoid definition from freshness patent

https://patents.google.com/patent/US9189526B1/en

```math
\sigma(x)=\mathrm{raise}+\frac{\mathrm{magnitude}}{1+e^{-\mathrm{slope}(x-\mathrm{mid})}}
```

For positive magnitude and positive slope, derivative of logistic component is maximal near x=mid and tapers towards both ends. Parameters are tunable and **not disclosed for current SEO signals**.

This patent's separate hypothetical boost model:

```math
S'=S\cdot Q^D
```

Q relates to query's freshness preference; D includes the resource's freshness/age, potentially other quality variables. Depending on Q,D the multiplier can be below/equal/above one. A content timestamp update does **not** guarantee positive D or ranking rise.

## P3. Local-distance sigmoid demotion

https://patents.google.com/patent/US9262541B2/en

```math
S_{demoted}=S\cdot DC\cdot DCS
```

This is a **local-search-specialized example**. DC<1 as a demotion component, DCS from sigmoid mapping to local intent; an eligibility gate may preserve a strong non-local result. Not generic organic spam penalty architecture.

## P4. Conditional quality-based reranking

https://patents.google.com/patent/US20190155948A1/en (abandoned Google application; priority 2014)

The procedure describes first retrieving/sorting results, checking if a proper subset meets **quality conditions**, then re-ranking only if conditions hold. Example features: navigational score for resource, query topicality, result selection behavior, navigation score of query. A strongly navigational query can **reduce re-ranking eligibility**. Implementation/active version NOT verified.

## P5. Robust visit-duration quality aggregators

https://patents.google.com/patent/US9195944B1/en

Patent allows site quality to use arithmetic/geometric/harmonic mean, median/mode of duration, cap outliers, drop suspicious sessions and optionally adjust resource-type categories. A high dwell-time value is not automatically positive accepted credit; malicious and abnormal input can be filtered. Even the reported patent's use of dwell time does not identify live current Google Q*.

## G. Research about position bias and score calibration

- [Google Research personal search 2018](https://research.google/pubs/position-bias-estimation-for-unbiased-learning-to-rank-in-personal-search/): regression EM can estimate position bias from sparse natural clicks; **not a disclosure of Navboost correction formula**.
- [Google Research personal search 2019](https://research.google/pubs/addressing-trust-bias-for-unbiased-learning-to-rank/): position-dependent trust bias adds click noise and affects unbiased LTR; **not confirmed general web Search**.
- [Google Research 2022 KDD](https://research.google/pubs/scale-calibration-of-deep-ranking-models/): score calibration is distinct from sorting; experiments include **sponsored search ads**.
- [Google Research 2023 CIKM](https://research.google/pubs/regression-compatible-listwise-objectives-for-calibrated-ranking-with-binary-relevance/): calibrated ranking objective deployed in **YouTube Search**, not general Google Search Web.

## Mathematically meaningful distinction

`H = Σ w_i log f_i(x_i)` (analytical form inspired by 2025 notes) is a transformation *inside* a score pipeline. `S'=S·Q^D` is a patented optional *post/side score adjustment*. `S'=S·DC·DCS` is a patented optional *local demotion*. They cannot be automatically multiplied into one supposedly authentic live Google Web ranking equation.

The final Google Web Search ranking is affected by retrieval eligibility, canonicals, quality and topical features, feature composition, policy gates and other sources. The general production-stage order remains unknown.

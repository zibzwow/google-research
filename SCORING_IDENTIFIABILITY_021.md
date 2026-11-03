# Research 021 — Mathematical limits of reconstructing Google scoring from rankings

The reverse-engineering target has three distinct levels:

- **Structural identification:** classes of features, transforms, retrieval, re-ranking — achievable in part from public sources.
- **Order identification:** constraints on relative scores for observed pairs — possible for a fixed query/context/candidate set.
- **Metric / parametric identification:** values of weights, calibration functions, thresholds and interactions — generally **not obtainable** from ranks without measured signal values and stronger interventions.

## 1. Monotone score equivalence

For a fixed query and identical candidate set, if score `S(d)` orders the pages, any strictly increasing `g` makes `S'(d)=g(S(d))` give **exactly the same order**. E.g.:

```
page     model A score      model B score = exp(model A)
A           3.00                 20.09
B           2.00                  7.39
C           1.00                  2.72

Ranking is A > B > C under both; scale and numerical differences are not identifiable.
```

Thus ranks cannot identify the absolute score or whether a shift from 2 to 3 corresponds to one latent signal's change.

## 2. Unobserved features make weights non-identifiable

Even if a model is additive `S = a*T + b*Q`, observed rank A > B yields only the inequality `a*(T_A-T_B)+b*(Q_A-Q_B)>0`. Without knowing both differences, infinitely many `(a,b)` satisfy it. Worse: unknown nonlinear maps and hidden eligibility make it not even a two-variable linear-inverse problem.

**Two factor sets can explain the same ordering:** if A has high quality but weaker topicality, one model can assign stronger quality and another stronger topicality while keeping the net ordering after adjusting hidden signals. A single top10 cannot distinguish these models.

## 3. Candidate generation vs scoring

Missing from top10 can mean:
- URL not discovered or not indexed;
- duplicate/canonical selection;
- candidate retrieved but removed by dedup/site diversity;
- score lower than 10th result;
- source routed into a different SERP module;
- geo/device/intent-specific treatment.

The same visible ranking is compatible with fundamentally different candidate sets. Hence `ranking rank=11` is not equivalent to a known low Q*.

## 4. Logs and monotonicity do not supply coefficients

PXR0357 page 2 says **top-level signals** are a linear combination of logs of raw signals. A mathematical **illustration**, *not Google's formula*:
```math
H = 0.7 ln(x_1) + 1.2 ln(x_2)
```

This creates diminishing *marginal change in H* from `x_1` **only if** x1 positive, untransformed, and its coefficient/context fixed. Real signals can be clipped, shifted, transformed, rank-normalized or interacted with other stages; no monotonic performance increase for raw Ahrefs RD or words follows.

## 5. Head-tail model tension is a study limitation, not a contradiction proof

PXR0357 says the dual-encoder RankEmbed is fast and strong on common queries but can perform poorly on tail. The Sept 2025 court quotes earlier 2023 testimony that **RankEmbedBERT** helped long-tail queries substantially. Versions/models/training conditions and evaluated tasks can differ. We cannot infer that one of these statements is false or that all semantic ranking is best on either head or tail.

## 6. What external evidence would help

- **Public primary-source structural constraints:** higher confidence; the 2025 debugger description is unusually valuable.
- **Repeated fixed query/geo/device SERP panels:** better observational measurement of ordering but still no direct score scale.
- **Controlled, legitimate interventions:** identify *treatment effects* on ranking/traffic with controls; hidden Google's internal feature weight remains unknown.
- **Authorized site index/canonical inspection:** removes candidate identity uncertainty.
- **Third-party DR/UR, impressions, clicks:** proxy values; they cannot substitute for PageRank, Q*, Navboost or P*.

No code or simulated ranking prediction was created in R021, since more toy weights would give an illusion of precision.

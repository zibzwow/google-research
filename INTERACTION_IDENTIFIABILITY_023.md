# Research 023 — Signal interaction mathematics: what the sources do and do not identify

## 1. Conceptual score functions are underdetermined

A general *research abstraction*, not a Google formula:

```text
Qeff(q,d) = FQ(Qbase(d), Qcontext(q,d))
Hj(q,d)   = sum_i w_ji * log(positive_transformed_xji(q,d))
Sbase(q,d)= F(H1,...,Hk)                [unknown]
Visible   = Compose(ReRank(Candidates,Sbase), constraints, features)
```

Kim PXR0356 says Q* largely static but can use query-specific components; Nayak PXR0357 says a *class* of top-level aggregates uses linear combinations of logs of raw signals and debugger shows a Final IR. Neither specifies FQ, F, w, transformations, candidate eligibility or order.

## 2. Changing queries can invert rank order WITHOUT changing weights

A completely synthetic mathematical counterexample with fixed S(q,d) = Relevance(q,d) + Qbase(d):

| Document | Quality Qbase | Relevance to broad query | Relevance to technical query |
|---|---:|---:|---:|
| General guide A | 0.90 | 0.80 | 0.25 |
| Specialist B | 0.85 | 0.60 | 0.90 |

Broad: A=1.70, B=1.45 → A higher. Technical: A=1.15, B=1.75 → B higher.

All weights remained **1**. Thus a cross-query rank inversion does *not* itself prove Google's weights were changed. Conversely, [How Search Works](https://www.google.com/search/howsearchworks/how-search-works/ranking-results/) says relative factor weight CAN depend on query nature; both varying input values and weights may operate.

**Numbers are selected solely to demonstrate identifiability**, not to approximate true Google signals.

## 3. Overlapping upstream information defeats naive independent SEO weights

Kim says PageRank contributes to Q*. A toy analyst model `S = T* + Q* + 0.4*PageRank` may count part of PR twice. But this is a **risk**, not proof Google lacks any separate link-related score term.

Likewise ABC topicality mentions historical Clicks C, and Nayak describes Navboost separately. The records do **not** establish that C and Navboost are the same feature. It is unsound to set `C=Navboost=GSC CTR`, or to assign independent SEO coefficients as if their data were uncorrelated.

If a hypothetical raw variable x enters two differentiable aggregates H1 and H2, the chain rule gives:

```math
\frac{dS}{dx}=\frac{\partial F}{\partial H_1}\frac{\partial H_1}{\partial x}+\frac{\partial F}{\partial H_2}\frac{\partial H_2}{\partial x}
```

Those are *influence paths*, not two independently purchased factors. F, H, and derivatives are not recovered from Google Web Search.

## 4. Strict gates can defeat compensation by a stronger base score

Suppose d has excellent hypothetical Sbase but is ineligible because Google selected another canonical or because a policy removes it. It can be absent from visible top10 even with Sbase > competitor's. Re-ranking and site diversity can also alter the observed ordering, subject to exceptions.

Thus SERP top10 is not a direct numeric sorting of all indexed documents by one known additive expression.

## 5. Sparse click data and learned generalization: no proven hard switch

The 2024 court says generalization signals fill holes where memorized click data are thin, while newer ML signals do not replace Navboost/QBST. This is consistent with:
- a soft weighted blend of many features;
- nonuniform access to lookup data;
- learned scores that generalize from training examples.

But the court does **not** establish a rule such as `if clicks<100 then use RankEmbed else use Navboost`. Threshold 100 would be invented. Nor does it establish a universal head/tail threshold.

## 6. Query-dependent Q* and relative factor weights are distinct ideas

There are at least two separable ways for the relevance of quality to change by query:
1. Q* itself receives a query-conditioned input (documented by Kim).
2. The wider ranking pipeline changes emphasis on quality/freshness/relevance based on query nature (Google public description).

One SERP inversion cannot identify which of these produced the effect. Distinguishing these may require hidden scores or carefully controlled interventions unavailable externally.

## 7. Versioning limitations

Historic 2024 and 2025 records cannot be extrapolated into fixed Nov 2026 coefficients. Google engineers report discontinuing or replacing signals when they degrade; Google itself lists incorporated, retired and specialized ranking systems. A count of named features does not equal count of independently operating live score terms.

**Result:** a *dependency/constraint* architecture is defensible; a calibrated Google 2026 equation is not.

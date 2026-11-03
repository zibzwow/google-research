# Research 023 — Falsification and evidence boundary checklist

These are **research hypotheses only**. No SEO interventions or private analytics were performed in R023.

| Hypothesis | Public observation that can test a weak version | Stronger evidence needed | What would falsify simplistic claim |
|---|---|---|---|
| Only one static site quality score determines rankings | Compare matched site pages across very different query types | Direct debug high-level scores unavailable | Same site's high-/low-performing pages across matched queries |
| PageRank and anchors are independent additive factors | Query-link context cross-check | Internal component ancestry or truly controlled link interventions | Documented PR→Q* and A→T* already refute independence assumption |
| Navboost is just Search Console CTR | Inspect court's QD historic memory and bias language | Internal QD and debias parameters | No definition matches CTR |
| Neural models replaced all memorized click signals | Court 2024 fact 102 | 2026 architecture proof | Historical court testimony explicitly says they coexisted |
| Rare queries have a fixed RankEmbed-only fallback | Collect repeated rare/common query-type patterns | Internal fallback/ensemble weights | No public threshold; learned generalization isn't an explicit hard switch |
| Cross-query ranking reversal proves dynamic factor coefficients | Basic fixed-weight counterexample | Isolated signal changes with known values | Fixed weight values can still invert on changing query relevance |
| More high-authority links always overcome quality deficits | Controlled editorial link cohorts | Internal gating and quality scores | Eligibility, spam neutralization and relevance can prevent uplift |
| All 2024-named models remain general-purpose in 2026 | Check official current product scope | Actual internal system inventory | Current Google states MUM not used for general Search ranking |
| A site with >2 top URLs violates diversity system | Official guide allows exceptions | Repeated verified SERP samples | More than two explicitly possible |

## Audit approach

For each future R024 mechanism, record: input source, receiving score family, whether relation is explicit or only inferred, granularity (query-document / document / site / device / GEO), when evaluated (stored/lookup/online/unknown), source date, product scope, and proof needed to identify actual effect.

**Avoid:** fabricated weight multipliers, manufactured clicks, manipulative links, assigning Q* from vendor DR/CTR, or assuming every leaked field is a live feature.

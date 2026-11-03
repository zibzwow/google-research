# Google Search Reverse Engineering — Roadmap v18 (after Research 024)

Updated 2026-11-03

| Phase | Status | Publicly established outcome |
|---|---|---|
| R001–R011 | historical toy system | 187 previously reported synthetic tests, not Google fidelity |
| R012–R023 | complete desk/source research | signals, T*/Q*, log-linear aggregates, learned/retrieval models, court and patents |
| **R024** | **completed** | 47 graded statements; factual 2024 candidate funnel, QBST salience vs query rewrites, canonical alt serving, authentic Google expired rewrite patent and selection-bias proof |
| R025 | next | Retrieval candidate discrimination: indexability vs semantic retrieval vs post-rank omission; source audit of Google's newer official/Search Central disclosures |
| R026 | later | Search-feature assembly / dedup / site diversity dependency analysis |
| R027 | when stronger evidence | unified source-to-inference atlas; no fake numerical weights |

## Research 024 corrections to earlier work

- The court's approximate `millions → tens of thousands → hundreds → visible ten` is a 2024 *generalized scale description*, NOT guaranteed 2026 stage sizes.
- QBST teaches query-dependent salient words/word-pairs; do not equate it to a published first-stage query filter.
- Query reformulation (synonyms, spell, segmentation) can alter candidate pool; exact rewrite rules unknown.
- Canonicalization occurs in indexing; Google chooses representative content clusters, but an alternate may be served if better for a specific user context.
- Index eligibility, candidate selection, detailed scoring and visible SERP composition are different latent causes.
- 2004 Google query rewrite patent and cache design are not deployed-code evidence.
- Even an indexed, high-quality document can be absent from top10 for many causes other than Q* demotion.
- Avoid using example stage cardinalities, page titles or Ahrefs scores as Google coefficient measurements.

No private user data required, no site modifications and no old tests rerun.

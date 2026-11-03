# SEO Research Roadmap v20 — R026 and R027 integrated

Updated: 2026-11-03. **Source-based study is not a reconstruction of live proprietary Google weights.**

| Phase | Current status | Source boundary |
|---|---|---|
| R001–R011 | Archived, synthetic modules | Local tests demonstrate our code, not Google model fidelity |
| R012–R025 | Source-research notes in existing Atlas v3.3 | Mixed historical documents, Google production docs, research and hypotheses |
| **R026** | **Documentary synthesis recorded** | Cascade economics, Jeff Dean 2026 interview, retrieval-conditioned work, CMA 2025 upstream data use; 2026 thresholds unknown |
| **R027** | **Documentary synthesis recorded** | Canonical vs alternate names vs serving-time dedup vs site diversity; leaked schema usage unknown |
| R028 | Next: temporal identity and signal lifecycle | When crawl/reprocess/canonical/redirect/history changes rankings; sources + clean dated studies |
| R029 | Next: query-context, user-history, link/quality interactions | Falsifiable comparisons; no fictitious hidden coefficients |
| R030 | Integration and wiki-quality synthesis | Evidence-weighted mechanism map and decision tree; distinguish source statements from causal experiments |

## High-value questions remaining

1. Does modern typed-text Web Search ever use the specific serving-time cluster metadata revealed in the 2024 leaked schema, and with what query-dependent exceptions?
2. Can an alternate displayed URL be distinguished from independently ranked canonical using authorized GSC and same-context SERP snapshots? What remains unidentifiable?
3. What are contemporary Web candidate-stage constraints and query-dependent retrieval channels? Jeff Dean's 30k is **illustrative**.
4. How do redirects, canonical changes and content differentiation alter document identity across time without confusing correlation and causation?
5. How does source type/intent mix explain same-site multi-slot outcomes or regional language anomalies?

## Decision policy for applied SEO

Before attributing visibility change to a ranking signal, check in order:
- measurement comparability (query/GEO/device/mode/date/actual clicked URL);
- crawl/index/selected canonical and redirect change history;
- candidate and intent plausibility (not directly observable);
- competitor and source-type composition;
- signals and intervention timing with controls;
- serving diversity / duplicate alternative explanations.

Do **not** publish user-private GSC, Ahrefs raw exports, Topvisor, logs, conversions or identifiable corporate metrics. Current repo is private; protect these data independently. Web-visible observations may be summarized with date and limitations, not copied from raw private exports.

See [R026](RESEARCH_NOTE_026_STAGE_ECONOMICS_USER_DATA.md), [R027](RESEARCH_NOTE_027_CANONICAL_SERVING_IDENTITY.md), [Evidence register](EVIDENCE_REGISTER_026_027.csv), [Wiki root](wiki/README.md).

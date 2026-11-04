# Evidence and confidence policy

**We use every verifiable source class; Google Search Central is important but not the sole authority.** A public official help page can be a high-confidence description of user-facing behavior while remaining incomplete about internal mechanics. An internal schema can be evidence that a field existed, without proving its deployment or ranking impact.

| Label | Class | What it permits |
|---|---|---|
| A | Official product behavior docs with clear feature scope | State documented behavior; no hidden weights |
| B | Authenticated primary legal documents, employee testimony and exhibits | State what was attested **at that date**, with scope |
| C | Leaked API/schema/code descriptions with incomplete provenance or implementation state | State field and comment semantics; no assumed production use |
| D | Reproducible experiments with controls, timestamps and raw methods | State observed local effect, not universal factor |
| R | Peer-reviewed/general IR or Google Research | Show architectural feasibility or model results; distinguish deployments |
| P | Authenticated patent | Describe proposed historical method; not production |
| M | Mathematical consequence with explicit assumptions | State conditional theorem; not Google-specific measurement |
| E | Unsupported working hypothesis | State how to falsify and what would upgrade evidence |

Assign *separately*: (1) quality of the source, (2) product scope, (3) date/current deployment, (4) causal identifiability, and (5) confidence in the specific claim. A source grade **is not** a percentage or ranking-score weight.

## Example

**Claim:** some translations can have independent searchable document content but be linked via a serving-time duplicate cluster.

- Evidence: leaked `IndexingDocjoinerServingTimeClusterId` description; grade C.
- Scope: potential serving infrastructure described in leaked docs.
- Unknown: active 2026 Web production usage, locale conditions, full implementation.
- Prohibited leap: "Google always permits one translated URL per SERP."

## Operational review checklist

- Exact URL and source title, timestamp of statement, and retrieval date.
- Claim paraphrased accurately; quoted snippets remain minimal.
- What would falsify the mechanism? What evidence would distinguish alternatives?
- If measuring SERP, log exact query, GEO, device, language, account/mode, time and clicked URL.
- If testing a site, separate own GSC selected canonical from declared canonical and SERP displayed URL.
- New theories do not overwrite evidence; add a new record with revision and downgrade/supersede tags.


## R030: separate five dimensions for every claim

1. **Source provenance** — official product, historical sworn testimony, leaked schema, patent, paper, experiment.
2. **Date and product scope** — typed Google Web vs Voice/Ads/YouTube, historic vs contemporary.
3. **Claim type** — field existence, proposed method, deployed behavior, observed outcome, causal effect.
4. **Observability** — measurable via authorized HTTP/GSC/SERP or internal-only.
5. **Uncertainty** — strongest alternative explanation and falsifying observation.

A vendor-reported SEO test is not automatically independently replicated evidence. An authentic Google patent is not evidence of 2026 deployment. A Search Central rule can be correct about user-facing behavior without exposing the scoring equation. See [R030 audit](../CONTRADICTION_AUDIT_030.csv).


## R044 addendum (2026-11-04): claim-level verdict gate

Every archived claim should specify **five separate axes**: evidence type (A/B/C/P/R/D/M/E), product and locale scope, source/event date versus current deployment status, causal identifiability, and owner/third-party observability.

A **court source B** may strongly support historical existence but does **not** certify 2026 active implementation. A **technical schema C** says a field existed, not that it affects rank. A **patent P** means the method was proposed, not deployed. A **vendor intervention D** may show local traffic change and still fail to identify Google score. A **synthetic test** checks only our code and authored scenarios, not Google's ranking. A **Google product doc A** confirms a stated user-facing behavior but normally not its numeric weight.

When GSC/vendor observations are missing same query, GEO, device, actual vendor measurement time, language and search surface, **abstain from controlled-rank comparison**, and never infer which hidden Google stage rejected a document.

[35 R044 knowledge verdicts](../KNOWLEDGE_VERDICTS_044.csv) · [28 reconciling apparent conflicts](../RECONCILIATION_LEDGER_044.csv) · [R044 full audit](../RESEARCH_NOTE_044_GLOBAL_EVIDENCE_AUDIT.md).

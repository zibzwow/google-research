# Research 031 — Synthetic diagnostic abstention validation
Date: **2026-11-03**. Scope: validation of **our R030 diagnostic question order**, not Google rank correctness.

## Tested artifacts
- [Implementation](implementations/serp_triage_031.mjs) — deterministic, no external dependencies.
- [32 fictional scenarios](fixtures/triage_scenarios_031.json) — no private site data or actual Google scores.
- [Test harness](tests/test_serp_triage_031.mjs) — node:test, includes negative/abstention and mutation tests.
- [Wiki application guide](wiki/DIAGNOSTIC_VALIDATION_031.md).

## Result
All **32 of 32 fixtures passed in a V8 in-process verification** on 2026-11-03 using the exact function serialized into the implementation file. Five additional mutation/guard invariants were specified for the Node test runner. This **does not** measure accuracy against Google's internal stages; corpus is authored to the rules and is not independent empirical validation. Run full Node suite locally with:
```sh
node --test tests/test_serp_triage_031.mjs
```

## Why abstention matters
- An indexed URL absent from top100 **does not** expose candidate rejection versus low final ranking/serving filters (D06).
- A competitor's Google-selected canonical is unknown unless authorized in GSC (D04 owner-only).
- Stale vendor exports need measurement timestamp, not only export date (D00).
- A GSC missing query row might be anonymized or truncated; do not infer zero demand.
- A URL shown after 301 can be an alternate name; not proof of standalone old-domain scoring.
- A coincidence between a core update and decline does not establish causation.
- Ahrefs RD growth without rank response cannot identify a Google link-value threshold.
- A CTR change never recovers a private Navboost value.

## Diagnostic logic and limits
The code returns only `rule`, `status`, competing `hypotheses`, `checks`, cautious `guards`, and explicit `hiddenStage:"unknown"`, `hiddenGoogleScore:null`, `causalClaim:false`. It is **not** a production incident diagnostic service: no native GSC data adapter, no interactive API, no learned feature weights, no model confidence or test of SEO interventions. Conditions are intentionally simplified, and **priority of one primary rule is authored policy, not Google code**.

### Priority and rule precedence
1. Missing/noncomparable measurement → stop.
2. Owner-verified absent index or conflicting canonical → direct observable state.
3. Concurrent migration or multiple edits → separate confounded causality.
4. Owner-verified index but not topN → explicitly unknown hidden stages.
5. Observed traffic/CTR, ranking, sitewide, link, source-mix patterns → suggest next checks.
6. All other situations → `UNKNOWN`.

### Specific weakness deliberately exposed
Only one **primary** rule is emitted, so a directly observed D03 may suppress a simultaneous migration D05. Real investigations should track both index state and migration history; the fixture covering both documents this precedence. The model currently accepts simple trend labels instead of independently recomputing them from dated measurements; a real data ingest layer must validate those labels.

## Source basis / non-Google scoring
- [Indexing eligibility not guarantee](https://developers.google.com/search/docs/essentials/technical)
- [Redirect alternate names](https://developers.google.com/search/docs/crawling-indexing/301-redirects)
- [GSC anonymized queries and row limits](https://developers.google.com/search/blog/2022/10/performance-data-deep-dive)
- [R030 decision rules](DECISION_RULES_030.csv) and [earlier mechanism model](RESEARCH_NOTE_030_UNIFIED_DIAGNOSTIC_FRAMEWORK.md)

## Next R032
Use an independent, privately held, permissioned query×URL×GEO×device dataset to measure **observational branch calibration** and abstention. Do not commit company metrics, screenshots, live account IDs or raw domain panels. R031 alone proves our implementation follows our policies, nothing about ranking lift.

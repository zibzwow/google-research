# SEO Research Roadmap v24 — After R031 synthetic validation

Updated **2026-11-03**. R031 tested **our triage code**, not Google ranking fidelity.

| Stage | State | Outcome |
|---|---|---|
| R001–R011 | Archived synthetic models | No live Google score reconstruction |
| R012–R029 | Forensic theory and limited SERP observations | Sources have scope/date constraints |
| R030 | Integrated decision framework | 25 mechanisms, 28 reconciliations, 16 triage rules |
| **R031** | **In-process synthetic fixtures validated** | 32 fictional cases passed; Node harness authored; hidden mechanism is always unknown |
| **R032** | Next | Test observational branch calibration on authorized, private owned-site evidence, including negative cases |
| R033 | Future | External independent SERP validation across GEO/devices and source-type mixes |

## What we do not claim
No supervised benchmark of actual Google internal stage classifications; no live site fixes, no randomized ranking outcomes, no current Google weights. An in-process test of the authored decision function is less than an independent product validation. Node tests available: `node --test tests/test_serp_triage_031.mjs`.

## Next technical improvements
1. Support multiple simultaneously valid findings rather than only one primary branch.
2. Validate observed trends from dated raw measurement rows; distinguish absent rows from zero.
3. Add data-provenance and permission checks for external adapters.
4. Create a private corpus of blinded, independently adjudicated cases for R032.
5. Assess whether rule-coverage and abstention remain safe when input is noisy or incomplete.

[Research R031](RESEARCH_NOTE_031_DIAGNOSTIC_VALIDATION.md) · [Wiki R031](wiki/DIAGNOSTIC_VALIDATION_031.md) · [Atlas v3.8](RESEARCH_ATLAS_v3.8.md).

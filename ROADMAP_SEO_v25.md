# SEO Research Roadmap v25 — R032 vendor observations integrated

**2026-11-03.** R032 **Phase A completed** (historical vendor data ingestion); R032 **Phase B pending** (independent owned-site diagnostic validation).

| Research | State | Verified output |
|---|---|---|
| R001–R029 | Earlier forensic and synthetic archive | Source evidence, not Google Web formula |
| R030 | Evidence-weighted diagnostic framework | 25 mechanisms, 16 rules |
| R031 | Synthetic consistency audit | 32 authored cases, no real Google-stage labels |
| **R032 Phase A** | **Completed** | 4 historical GEO snapshots; 44 rows, 40 organic, 4 SERP features; 10 parser tests passed; all 4 fail complete device/mode gate |
| **R032 Phase B** | **Next** | At least 10 independently adjudicated owned-site GSC+SERP incidents with dated identity, rank, and index truth; evaluate false positives and abstention |
| R033 | Planned | Cross-GEO external SERP validity and source-type diversity |
| R034 | Planned | Reproducible editorial wiki with claim cards, versioning and applicability checks |

## Research upgrades

- Separate vendor **measurement date** from file **export date**, with timestamp/timezone integrity checks.
- SERP-feature rows (e.g. PAA) may not be organic links, even if they use numeric positions.
- Duplicate exact hosts do not establish Google canonical or serving policy.
- The absence of known device or GSC index state **must not** be filled in with guesses or synthetic values.
- To test ranking decisions, need real longitudinal owned-site GSC and controls, not just one keyword snapshot.

[R032 report](RESEARCH_NOTE_032_VENDOR_OBSERVATIONAL_AUDIT.md) · [Code](implementations/ahrefs_serp_observation_032.py) · [Wiki](wiki/REAL_SERP_OBSERVATIONS_032.md) · [Atlas v3.9](RESEARCH_ATLAS_v3.9.md).

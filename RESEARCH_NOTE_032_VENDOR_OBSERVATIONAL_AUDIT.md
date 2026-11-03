# Research 032 — First historical vendor SERP observation audit (not causal Google validation)

**Date:** 2026-11-03  
**Status:** **Phase A complete: real vendor-data ingestion and measurement integrity**, 4 historical GEO snapshots. **Phase B pending:** independent owned-site GSC and indexed/canonical longitudinal truth; no Google hidden-stage ground truth.

## What we examined privately

Four prior user-supplied *Ahrefs SERP Overview* CSV exports for one exact brand query in **KR, ID, PH and BD**, all exported on 2026-11-03. The original data includes named domain URLs, title strings and raw vendor metrics. **Raw data and full URLs were not committed.**

The 4 raw files were available in the user's private file library and were programmatically inspected with Python; no public Google live SERP fetch or index inspection was performed. This is a vendor historical observation, not a direct Google Search request. Export timestamp does **not** equal measurement timestamp.

### Verified aggregation

| GEO | Vendor Last Update date | Calendar days earlier than 2026-11-03 export | Total rows | Organic rows | Feature rows | Organic rows with position ≤10 | Repeated exact-host multiplicities |
|---|---|---:|---:|---:|---:|---:|---|
| BD | 2026-10-26 | 8 | 10 | 10 | 0 | 10 | [2] |
| ID | 2026-10-31 | 3 | 10 | 10 | 0 | 10 | [] |
| KR | 2026-10-28 | 6 | 10 | 10 | 0 | 10 | [4,2] |
| PH | 2026-10-29 | 5 | 14 | 10 | 4 People also ask | 9 | [2] |

**Across files:** 44 raw SERP rows; **40 Organic** and **4 People also ask**. Vendor rank types/position numbers are not guaranteed contiguous *organic-only ordinal rank*. PH organic rows carried numeric positions 1,3,...11 while four feature rows were stamped at position 2. There are only 9 organic rows with numeric position ≤10 in PH.

Four file exports were made 2026-11-03, but **none** contained an underlying 2026-11-03 SERP measurement. Ahrefs official API documents `update_date` as when it checked results, separate from the date of a request/export: https://docs.ahrefs.com/en/api/reference/serp-overview/get-serp-overview ; Ahrefs SERP Overview help explains older saved snapshots: https://help.ahrefs.com/en/articles/9063645-what-are-all-the-things-i-can-do-in-serp-overview .

## Three genuinely useful observations — no invented causation

1. **Same-host multi-result visibility:** the KR vendor SERP contains 4 distinct URLs on one exact host and 2 on another. BD contains a pair on one exact host. This is compatible with non-absolute Site Diversity and does **not** reveal serving cluster IDs, PageRank weights or the reason those URLs were selected.
2. **SERP features break naïve ranking arithmetic:** PH CSV contains four `People also ask` rows with blank URL. Counting CSV rows as if all were organic produces wrong organic coverage.
3. **Different SERP source types co-exist:** a *coarse, URL-host-based* grouping found social, wiki, app-listing and other web pages. This is an analyst classification, not Google's exact internal source-type labels, and cannot isolate query intent scoring.

Additional observation from private analysis: top-two ID records have vendor RD counts inconsistent with the simplistic rule “higher raw referring-domain count must rank first.” This is a **single observational counterexample to a naïve deterministic proxy**, not evidence of negative link effects or a causal Google formula.

## What failed the strict R031 measurement gate

All four exports lack independently verified **SERP device, language, search/session mode and logged-in state**. The `Mobile`/`Desktop` numeric columns are not reliable labels for the device on which Ahrefs obtained each Google SERP. Consequently **4/4 fail R031 D00** for controlled comparisons of mobile/desktop, locale or temporal ranking change. This is an **appropriately conservative abstention**, not a model failure.

Other unknowns:
- No authorized GSC URL Inspection canonical for the competitor records;
- no indexed/eligibility history for precisely the vendors' measurement dates;
- no direct Google user-log or candidate-stage data;
- no stable owned-site GSC query×URL×GEO×device panel for calibrating site diagnosis;
- timezone is not included in `Last Update`; date lag is **calendar days**, not exact elapsed hours;
- `Referring Domains` / `Domain rating` are vendor fields, not accepted Google PageRank.

**Do not label R032 a successful ground-truth accuracy study of Google search ranking or a verified technical cause of any site's position.**

## Reproducible audit code and tests

- [UTF-16 TSV + UTF-8 reader and privacy-safe exporter](implementations/ahrefs_serp_observation_032.py)
- [10 synthetic parser tests](tests/test_ahrefs_serp_observation_032.py)
- [Aggregate-only 4-GEO summary](R032_VENDOR_SNAPSHOT_SUMMARY.json)
- Command: `python -m unittest discover -s tests -p 'test_ahrefs_serp_observation_032.py' -v` when running from repo root, using only stdlib.
- Actual tests executed in a local isolated directory for the source-matched files: **10 of 10 passed**. The four real vendor files were separately processed; no private source files are included in GitHub.

## Engineering insights and next changes

1. Split `InstrumentGate` from `ObservationFacts` and `CausalDiagnosis`: device unknown does not prevent auditable facts like dates, duplicate hosts and feature row types, but it does prevent controlled cross-device rankings.
2. Preserve `vendor_measured_at` separate from `exported_at` and log missing timezone.
3. Treat `rank` as `numeric_vendor_position` with feature type, **not** automatically "Nth organic blue link".
4. Preserve `owner-verified canonical` as null for all competitor entries; never fill it by reading `rel=canonical`.
5. Rank co-occurrence across locales as *observations*, not as exact internal Site Diversity exceptions.
6. Need privately held owned-site GSC/Topvisor and dated change log for the **next** real ground-truth validation step; use held-out independently adjudicated cases and report false positives/abstention rates.

## R032 study success criteria for next Phase B

At least 10 independent, time-anchored owned-site query×URL incidents with reproducible HTTP/GSC and SERP records, 2+ independent reviewers labeling **observable** failure modes, and a pre-registered scoring rule for measurement/index/identity classification. **No label about an unobservable internal Google stage can be objectively scored**. Avoid forcing a misleading overall accuracy % when labels are uncertain.

## Privacy boundary

Private raw CSVs, exact business-related URLs, proprietary keyword volumes, referrers, backlink tables and account identifiers remain **outside GitHub**. This publication includes only structural aggregates by GEO and generic parsing software. It does not publish private GSC, Topvisor, conversion data or screenshots.

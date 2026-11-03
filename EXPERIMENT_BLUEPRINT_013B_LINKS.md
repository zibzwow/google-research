# Research 013B — Link experiment and observation protocol

Date: 2026-11-03 | STATUS: PLAN, NOT EXECUTED.

## Experiment A: user-helpful internal linking

- Eligibility: site-owned, stable canonical 200 pages; no current indexing failures, security incidents, server instability or ongoing migration.
- Pre-register target and control URLs before changing any anchor. Control page pairs matched for query intent, rank pretrend, topicality and site section.
- Randomize within matched pairs where feasible.
- Intervention: add 1–3 **genuinely useful** contextual links in existing relevant articles; anchor text naturally describes destination; keep target HTML, external promotion and titles fixed. The number is operational, **not a Google ideal number**.
- Fix baseline query-country-device list and at least one unrelated-query placebo group.
- Timestamp: source update, verified source fetch where available, target reprocessing, ranking measurement.
- Predefine outcomes separately: crawl/discovery, canonical selection, fixed-query visibility, GSC impressions and genuine navigation traffic.
- Analyze pairwise relative change + pretrend / difference-in-differences with URL-level clustering. If only a handful of pairs, call it exploratory.
- Causal claim upper bound: effect of a **specific natural internal-link change**, not direct measurement of T* A or PageRank.

## Experiment B: earned editorial citations (descriptive)

- Observe genuine inbound citations arising from helpful content. Don't manufacture them.
- Label source topic, context, source purpose, target content, rel and source canonical.
- Vendor discovered_at is not Google's seen_at.
- Report rank/traffic correlations with co-occurring content changes, competitor events and demand, without claiming link-induced rank causality.

## Experiment C: legitimate migration/canonical quality assurance

- Map old pages to relevant new equivalents. Redirect with permanent server-side status where legitimate.
- No bulk redirection of unrelated pages to a different-topic homepage. Avoid confusing technical site move with policy-risky repurposing of an expired domain.
- Verify source status, target 200, canonical, page content, internal links, XML sitemap, Google-selected canonical and indexed URL by GSC.
- Report old/new impressions and clicks by page/query/geo/device separately. Expect per-URL processing and temporary fluctuation; don't assume fixed completion window.
- Interpret success as correct index identity, not a PageRank score increase.

## Experiment D: neutralization/risk audit

- Keep classification separate: organically editorial, sponsored-qualified, UGC, suspicious paid exchange, unrelated domain revival, doorway/low-value network, unknown.
- Document objective examples and source URLs. No invented numerical probabilities or scores of Google acceptance.
- Examine updates and observed SERP behavior with controls; neutralization vs penalty vs technical problems require independent checks.
- Produce risk and remediation recommendations, not tactics to evade SpamBrain.

## Data columns

See `LINK_OBSERVATION_TEMPLATE_013B.csv`, which is intentionally blank except for headers. Populate only from consented/authorized site records; store private data outside this research repository.

## Exclusion and stopping criteria

- No baseline or no sufficiently comparable controls: descriptive only.
- Canonical changed mid-experiment: split cohort/exclude affected URL.
- Core/spam update, host outage, hack or global redirect changes coincide: label confounded.
- Marketing campaign, paid placements or other backlink campaigns occur simultaneously: can't isolate internal-link effect.
- GSC URL/Property aggregation mixed: invalid time series until reconciled.
- Sudden large CTR movement without stable ranking: investigate SERP layout and query demand first.
- No ethically or policy-compliant treatment available: **audit only**, no intervention.

## Evidence labels for final report

`official_mechanism` (direct docs), `court_2025` (historical notes), `observed_association`, `local_causal_if_supported`, `unknown`. Never use `observed_google_pagerank`, `accepted_link` or `measured_Qstar` as a field unless first-party Google officially publishes that measurement.

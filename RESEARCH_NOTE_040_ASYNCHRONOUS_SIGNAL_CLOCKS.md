# Research 040 — Multiple asynchronous Google Search clocks: recrawl, render, index, quality, links, rollouts, serving and reporting

**Date:** 2026-11-03. **Mode:** theory/source forensics only; **no new user SEO data**, no live-site changes, no causal validation or privileged Google traces.

**Earlier material:** [R016 public update observations](RESEARCH_NOTE_016_PUBLIC_UPDATE_NATURAL_EXPERIMENTS.md), [R027 canonical/serving](RESEARCH_NOTE_027_CANONICAL_SERVING_IDENTITY.md), [R028 temporal history](RESEARCH_NOTE_028_TEMPORAL_HISTORY_SIGNALS.md), [R029 signal interactions](RESEARCH_NOTE_029_QUERY_CONDITIONED_SIGNAL_INTERACTIONS.md), [R030 diagnostic framework](RESEARCH_NOTE_030_UNIFIED_DIAGNOSTIC_FRAMEWORK.md), [R032 observations](RESEARCH_NOTE_032_VENDOR_OBSERVATIONAL_AUDIT.md), [R035 neutralization](RESEARCH_NOTE_035_LINK_NEUTRALIZATION_ENFORCEMENT.md), [R039 SERP composition](RESEARCH_NOTE_039_SERP_COMPOSITION_SOURCE_TYPES.md).

## Executive: why previous R028 was not enough

R028 already described **historical link dates, source provenance, URL migration and the historical domain repurposing patent**. R040 adds **operational propagation and observational clocks**, explicitly separating the *moment an owner edits a page* from *when a Google crawler fetches*, *when rendering/indexed content changes*, *when a group/canonical/quality estimate changes*, *when links are processed independently*, *when a query-specific result is served*, and *when GSC reporting makes it visible*.

**Main conclusion:** a single SEO action does **not** start a universal "Google 14-day timer". Google documents materially different processing windows, and some *lost artificial advantages are not recoverable at all*. Waiting can be appropriate only after confirming the prerequisite event/observation; it is not a substitute for knowing what changed.

## 1. Evidence ladder: what Google actually says about latency

| Process | Official description / examples | Do NOT infer |
|---|---|---|
| **Crawl** | Minutes for high-priority news pages, about a month for some long-unchanged pages; a user requested recrawl can take **days–weeks**. | Every URL crawled within N days or submitting ten indexing requests helps |
| **Rendering** | Pages enter rendering queue, seconds or longer; JS content is processed after fetch. | Googlebot HTTP hit proves full JS read/index |
| **Document indexing** | Recrawl may or may not lead to indexing/serving. | Crawled = indexable = ranked |
| **Canonical cluster** | After fixing content, duplicate cluster may persist **up to ~2 weeks**. | Every link/quality change processed within 14 days |
| **Redirect migration** | Small/medium site typically **weeks**, processed per URL; redirects recommended **≥1 year**. | Need to wait a year for any positive transfer; or new indexed = all signals transferred |
| **Title/snippet/site name** | Recrawl/reprocessing can take days or weeks, and the resulting display text is chosen automatically. | New SERP title means Q* or organic ordinal changed |
| **Core quality** | Some improvements seen in days; **sustained site-level trust/quality can take months**; some smaller unannounced updates also act. | Site automatically recovers on next announced update date |
| **Automatic spam** | Systems may recognize compliance over months, but artificial link credits lost in link spam neutralization might **never return as that benefit**. | A penalty automatically expires after 30/60/90 days |
| **Manual action** | Owner-visible GSC report and human review/reconsideration process. | Lifting it restores artificially inflated link credit |
| **Reporting** | GSC newest data preliminary, missing values can export as numeric zero; query/page/property aggregations differ. | GSC chart timestamp equals internal Google ranker event |

Official sources:
- [Recrawl guide](https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl)
- [Google crawling infrastructure](https://developers.google.com/crawling/docs/about-crawling), [crawl budget](https://developers.google.com/crawling/docs/crawl-budget), [JavaScript queue](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics)
- [Canonical troubleshooting](https://developers.google.com/search/docs/crawling-indexing/canonicalization-troubleshooting), [site moves](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes)
- [Core updates](https://developers.google.com/search/docs/appearance/core-updates), [spam updates](https://developers.google.com/search/docs/appearance/spam-updates)
- [GSC Performance data freshness](https://support.google.com/webmasters/answer/17011364).

## 2. Four especially interesting source corrections

### 2.1 `304 Not Modified` does not mean all ranking signals freeze

[Google's HTTP status guide](https://developers.google.com/crawling/docs/troubleshooting/http-status-codes) says that when Google receives `304`, the crawler can reuse the previous content snapshot **but the Search indexing pipeline may nevertheless recalculate URL signals**. This is **a direct counterexample** to a simplistic "content updated only after 200 fetch" theory. It does **not** prove a particular Q*, link score, user history or feature was recomputed in any observed case.

A **false** `304` after editing a page may suppress recognition of updated body content. Accurate cache validators therefore matter to indexing correctness, independently from possible recalculation of other signals.

### 2.2 Canonical selection belongs to indexed data, not a live inspection

[URL Inspection Help](https://support.google.com/webmasters/answer/9012289): "Test Live" tests current indexability/rendering but **cannot predict Google-selected canonical** and does not test all quality/canonical criteria. The **indexed** view gives Google's selected representative and a last crawl. A live pass followed by an unchanged indexed canonical is not a contradiction or proof Google's systems have evaluated the change. This is not a ranking-factor time estimate.

### 2.3 A rollout's end is not a page's re-evaluation event

Google [core update help](https://developers.google.com/search/docs/appearance/core-updates) recommends analyzing performance **at least one full week after** an announced core update *has completed*. This is an **analytics interpretation convention**, not a "wait one week to rank" or "recovery always next update" rule. Improvements might be reflected in days or **months**; smaller changes are unannounced.

The latest ranking update on [Google's published Ranking incident timeline](https://status.search.google.com/products/rGHU1u87FJnkP6W2GwMi/history) as of 2026-11-03 is the [September 2026 spam update](https://status.search.google.com/incidents/XhUDXP7A67iHCD2kmbVu), from **2026-09-24 09:15 US/Pacific to 2026-10-08 01:00 US/Pacific** (global, all languages). Its interval is the **rollout window**, not a timestamp of any particular site's re-evaluation. Thus even with perfect event-window overlap, a SERP fall isn't proof that spam update caused it.

### 2.4 Googlebot priority and visibility have additional clocks

[Google crawl infra guide](https://developers.google.com/crawling/docs/about-crawling) gives **news homepages recrawled every few minutes** versus some unchanged pages around **a month**; the current [crawl budget guide](https://developers.google.com/crawling/docs/crawl-budget) bases scheduling on size/inventory, popularity, staleness, quality, capacity and more. Site owners can submit accurate sitemap `lastmod`; [Google SEO Office Hours](https://developers.google.com/search/help/office-hours/2023/january) says it should represent a **significant** content change, not cosmetically refreshed timestamps.

[Google's recrawl guide](https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl) says requests don't force indexing and repeating the request doesn't speed crawling. The official [Indexing API](https://developers.google.com/search/apis/indexing-api/v3/using-api) is **restricted to `JobPosting` and `BroadcastEvent` livestream pages**. No generic indexing API can be assumed for a normal blog or commercial URL.

## 3. Formal model: a partial order of event times, not one giant linear pipeline

Define distinct timestamps:
`t_edit` owner revision; `t_discover` Google learns URL; `t_fetch` crawler response; `t_render` rendered parse; `t_index` accepted indexed document; `t_canonical` representative decision; `t_source_fetch` link-source recrawl; `t_credit` effective link influence; `t_quality` site/section quality reassessment; `t_rollout` algorithm version rollout state; `t_serve(q,c)` query/context SERP result; `t_report` aggregate GSC availability.

For *one qualifying path*, its dependencies form a directed acyclic **partial order** (not a universal internal Google DAG). E.g. a substantive JS-generated page change **requires its new content to be obtained and represented** before it can affect ranking through **that particular content channel**. But a query's ranking could change *earlier* due to competitors or an algorithm rollout independent of the page edit.

Possible toy dependency sketch — **illustrative, not Google's code**:

```mermaid
flowchart LR
 A["Owner publishes"] --> B["Fetch / HTTP response"]
 B --> C["Render / extract"]
 C --> D["Index / canonical candidate"]
 D --> E["Query SERP serving"]
 F["External link source recrawl"] --> G["Link processing"]
 G --> E
 H["Site/section quality update"] --> E
 I["Algorithm rollout / query changes"] --> E
 E --> J["GSC capture / aggregation"]
 J --> K["GSC report observed"]
```

**Parallel dependencies:** `t_source_fetch` need not occur after `t_fetch`; `t_quality` may refresh without a page content edit; `t_rollout` can change query outcome independent of all these. Thus **`total_latency = sum(stage_latencies)` is not a valid general law**.

Instead for a specifically defined output channel and known prerequisite set `P`, the earliest possible effect satisfies *conceptually*:

```text
t_effect(channel) >= max( t_p for required prerequisites p in P )
```

This is only a **logical constraint**; even when prerequisites occurred, Google may choose not to change its results. There may be unknown necessary conditions or scores. **No publicly identified universal maximum propagation time exists.**

### Non-identifiability from observed ranks

Suppose an otherwise matched SERP is unchanged at `t_a` but has changed at `t_b`. Then the **first detectable visible change** is *interval-censored* within `(t_a,t_b]` only if state change persists, observations comparable and no unobserved reversing transitions; otherwise even this bound can mislead. It **does not identify** `t_index`, `t_quality` or causal source.

For sparse or mixed-provider observations (R032), `t_first_changed` may be a vendor crawl time before the file export. GSC's report timestamp is downstream aggregation and can't substitute for event time. A set of query×locale×device SERP snapshots also differs from aggregated site traffic.

### Recovery is not a single-clock process

A genuine fix can remove a manual action and return page eligibility, but spam-derived old link credit may remain nullified. A legitimate new URL may be indexed before all link sources are recrawled, and a site may gain/lose positions because competitors, query intent or SERP visual features changed. **Waiting alone does not reconstruct any lost artificial credit**.

## 4. Distinguish different Google "when" statements

Official durations answer **different questions**:

- "Days–weeks" on recrawl: **how long until Google may fetch** changed URL.
- "Up to two weeks" on corrected duplicate cluster: **how long a previous grouping may persist** after content changes.
- "Few weeks" on site move: **rough time to process most URL mappings**, dependent on size, not all signal conditions.
- "Keep redirects at least a year": **maintenance/continuity recommendation**, not a recovery clock.
- "Wait full week after core rollout": **analysis-date selection** to reduce rollout confound.
- "Months" on sustained quality or automatic spam: **system-wide learning/reassessment**; no upper bound.
- "Lost link-spam credit can't be regained": **nonrecoverability of artificial positive effect**; not time-to-lift.
- "GSC preliminary": **metric publication state**, not Search quality.
- "Not modified 304": **content snapshot reused**, yet some signals may update.

These are not a sortable numeric list of SEO interventions by speed. Each duration measures a different event, with different denominators and conditions.

## 5. Historical examples — thought experiments, NOT simulated Google ranking weights

**Case A — corrected canonical.** On Tuesday owner corrects a cross-language canonical and passes live GSC inspection. On Friday indexed GSC still selects old representative. The correct status is **live corrected, indexed representative not yet verified updated**, not "Google rejects change permanently" or "quality penalty". Even after ~two weeks, further diagnostics are necessary; the docs' specific period is not an SLA.

**Case B — topic rewrite plus redirects.** A legitimate relevant site migration moves page A→B; B is indexed within weeks; some old source links and redirect-alternate names remain visible. Multiple clocks are involved. There is no basis to infer old links all transfer instantly, nor that old URL shown means old canonical remains primary. For unrelated topical repurposing Google has separate policy/history (R028), not a guaranteed migration credit recipe.

**Case C — core rollout window.** A publisher's clicks decline during Sep 24–Oct 8 spam rollout while its query ranks remain stable. Alternative explanations include SERP features, demand and instrumentation. An update coincidence does not prove spam. Re-check per-query observed ranks and manual action rather than assigning a fake update score.

**Case D — repaired manipulated links.** Google had neutralized artificial link advantage; owner removes bad placements. Site can become more policy-compliant, but historically artificially earned positive credit doesn't revive as a benefit. *This is not a time delay* (R035).

**Case E — owner changes title.** A new title may take days–weeks for Google to recrawl/reprocess, and Google may choose a different generated title link than the provided title. A visible snippet change can affect CTR while ordinal rank remains stable (R039).

**Case F — no-content-change 304.** Correct response tells Google to reuse cached content, yet its indexing pipeline may recalculate some URL signals. Treating page-content freshness and rank recalculation as identical would miss this case.

See [16 case types](TEMPORAL_CASES_040.csv) and [25 common myths](TEMPORAL_MYTHS_040.csv).

## 6. Diagnostics and stopping rule

Before saying "Google has not yet processed the change", determine:
- Which **exact artifact** changed (body, title, link, redirect, canonical, site-quality policy, SERP feature).
- Which **Google event is necessary** (source URL fetch vs target fetch, render, index, cluster, sitewide learning, manual review or public rollout).
- Whether there is **observable confirmation** for that event (verified logs, indexed GSC canonical, comparable SERP captures), and what remains hidden.
- Whether a separate **instrument clock** (GSC preliminary, vendor export vs last-update, wrong locale/device, feature position) explains the delay.
- Whether **legitimate non-recovery** is possible (link neutralization, competing pages, absent demand) rather than mere pending processing.

**Stopping classification:**
1. `Not observed in index yet` — prerequisite absent or unconfirmed; no rank causality.
2. `Indexed/current page verified but no rank gain` — hidden score/intent/surface and competitor confounds remain; do not label "recalc delay".
3. `Visible rank changed; why unknown` — set competing causes, note event overlap.
4. `Old artificial benefit was nullified` — not a restore-on-timer process.
5. `Reporting provisional` — measurement not final.

## 7. Source hierarchy and new contribution relative to archive

A = official Search Central and Search Console help, with **product/date scope**. P = historical [US7346839B2](https://patents.google.com/patent/US7346839B2/en) historical document/link focus-change discount **proposal only**. C = circulated Content Warehouse last significant update schema **representational only**, not deployed 2026. M = analytic partial order, interval censoring, and diagnostic abstention; not implementation proof.

**R040 differs from R028** by explicitly mapping **14 distinct operational/observation clocks**, including browser/render queue, 304 content reuse with possible signal recalculation, live vs indexed inspection canonical, site quality vs rollout, and GSC preliminary/reporting time. R028 focused on temporal historical signals, link identity and domain repurposing. The studies are complementary.

**Unanswered:** any 2026 live per-edge accepted link age, exact source-to-target credit transfer, timestamp of internal quality reevaluation, actual core deployment per site, hidden status of SpamBrain, signal recomputation based on 304, or upper-bound SEO-effect latency.

No user data were requested or used, no site modified, no numeric Google score invented.

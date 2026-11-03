# Google Ranking Research 2.0 — Pilot PH-001: 1win-bet.ph

**Draft created:** 2026-11-03  
**Current phase:** data collection design and retrospective diagnosis; **no real experiment has run**.  
**Target:** Google's Philippine web search (country=PH), separated mobile and desktop, brand intent and subintent.  
**Privacy:** publish only the protocol and blank templates here. **Never commit private GSC, Topvisor, Ahrefs exports, business conversions, URL-access logs or raw user-specific company data to this public repository.** Use private local working files for analysis.

## Executive decision

The correct order is **(0) reconcile measurement and possible site migration, (1) reconstruct the fall, (2) stable site technical/intent audit, (3) pre-registered legitimate changes with controls**. Moving the site to a subdomain (if done) is a confounding structural event and cannot simultaneously count as a clean test of content, internal links or link acquisition.

### Public facts, not ranking measurements

Accessible site pages at study preparation: https://1win-bet.ph/, https://1win-bet.ph/ph/, https://1win-bet.ph/login, https://1win-bet.ph/sign-up, https://1win-bet.ph/bonuses, https://1win-bet.ph/deposit-and-withdrawals, https://1win-bet.ph/mobile-app and https://1win-bet.ph/responsible-gaming. Both root and /ph/ currently have English Philippines-oriented brand content with differing headings. Whether they have distinct Google-selected canonicals is **unknown**. An older public crawl of /app/ indicated transition to /mobile-app, but live status/header and historic timing are **unverified**. robots.txt and sitemap.xml could not be fetched reliably by the public inspection tool; absence of parsed data **does not establish that they are missing**. Public website text is unverified marketing content, not proof of any claimed license or brand ownership.

Previous Research 018's Ahrefs desktop **2026-10-29 PH** snapshot reported `/ph/` #1 for exact keyword `1win`. A loss of *other* head queries or a different device/date can coexist; one old Ahrefs row does not disprove a ranking decline. **First project question: where/when/by which exact query/device/URL did the fall occur?**

## Data request: collection priority

| ID | Mandatory now? | Dataset | Period | Preferred output | Key dimensions |
|---|---|---|---|---|---|
| D01 | Yes | Search Console PH Web performance | 2026-04-01–2026-10-31, plus later finalized daily dates | Excel/CSV UI export | queries, pages, dates, devices; separate page vs property aggregation |
| D02 | Yes | Keyword rank history | Best 2026-05-01–2026-11-02, 30d minimum | Topvisor CSV/Excel | exact keyword, PH, mobile/desktop where measured, date, rank, ranking URL |
| D03 | Yes | SEO event / migration change log | 2026-09-01–2026-11-03 or earlier known change | filled `CHANGE_LOG_TEMPLATE.csv` | exact UTC/local day/time, change type, source/target URL, state, proof |
| D04 | Yes | GSC page indexing evidence | current + old screenshots if available | screenshots or exported coverage | /, /ph/, /login, /sign-up, new host if moved: indexed state, selected canonical, crawl and rendered information |
| D05 | Conditional | old-to-new host URL map | Only if move deployed / staged | CSV | old URL, new URL, HTTP redirect type, final 200, self canonical, inspection |
| D06 | Later | Ahrefs links / ref domains | 2026-08-01–latest; historical new/lost view | CSV | URL, source RD, first seen and last seen interpreted as vendor dates |
| D07 | Later | Googlebot server logs and availability | around changepoint and migration | sanitized aggregate | Googlebot visits, 3xx/4xx/5xx, content processing, security |
| D08 | Optional/private | business conversion metric series | 2026-08-01–latest | private table only | date, landing URL/intent, validated acquisition/conversion, no PII |

**Minimum to initiate:** D01 + D02 + D03 (a rough change log is sufficient). D04 follows as soon as first query-URL discrepancy is established.

### GSC export exact UI instructions (NO API required)

1. Open GSC property covering current site; if host changed, include BOTH old and new verified properties as separate datasets. Select **Performance → Search results**, search type **Web**, **Country → Philippines** (PH), date **Custom 2026-04-01 through 2026-10-31**. If the finalized end day differs, record it. Avoid the most recent preliminary dotted-line data.
2. Use **Export → Excel or Google Sheets** so the export includes available Queries, Pages, Dates, Devices and other tabs for this exact filter; name `gsc_PH_web_2026-04-01_2026-10-31.xlsx`. Do not sum Queries table rows to match page-based total without accounting for anonymization and aggregation.
3. Export a second **short-range** version for **2026-10-15 through latest finalized date**, with same country/type, to inspect the fall window more closely.
4. Select **Pages → /ph/** as a page filter (exact URL) and export its **Queries** for the same 6mo range; repeat for root `/` (other priority pages after first audit). This provides query-to-URL associations not present as an all-dimensions daily joined table in the regular UI export.
5. For detailed daily `date × page × query × device × country` use the authorized [Search Console API](https://developers.google.com/webmaster-tools/v1/searchanalytics/query) if available. It is **optional**; request 1 day at a time, `dimensions=["date","page","query","device","country"]`, `type="web"`, filter PH, `dataState="final"`, paginate `rowLimit<=25000`. Google warns rows can be omitted/anonymized and the API is **not a complete census**. Never invent missing query rows as zero.
6. Device segmentation: after all-device export, export **Device=Mobile** and **Device=Desktop** separately if sufficiently populated; tablet optional. **Historical mobile ranks cannot be reconstructed from volume-share percentages**.
7. If already migrated, label all observations by **property + actual URL**; don't add old and new host clicks without a deduplication/aggregation audit.

Official references: [GSC report](https://support.google.com/webmasters/answer/7576553?hl=en), [Search Analytics API](https://developers.google.com/webmaster-tools/v1/searchanalytics/query), [API limits](https://developers.google.com/webmaster-tools/v1/how-tos/all-your-data).

### Topvisor rank history

Export all available exact PH tracking for priority fixed queries, with date, device and ranking URL if stored. Do not request nonexistent mobile history as a backfill. Preserve rank not-found as missing/out-of-observed-top-N rather than rank=101.

Use `QUERY_PANEL.csv` as the initial monitored keywords and append already tracked variants from Topvisor without altering historic measured queries. Keep **keyword variants and locales separated**.

### Changes / migration log

If full root→subdomain move was already launched: record exact **T_migration**, old/new URL map, HTTP 301/308 status, self canonicals on new host, redirect chain hops, sitemap versions, DNS/SSL, Google Search Console Change of Address where eligible, and dated Google-selected canonical. Google instructs site moves per URL and recommends keeping permanent redirects ≥1 year. Treat effects as **migration-monitoring observations, NOT treatment effects of a content test**.

If migration has not been launched: preserve baseline and record the migration as a future planned event; do not change site as part of PH-001 diagnosis. Existing decisions to move are not permission to deploy or reverse the move on the user's behalf.

Google official [site-move guide](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes) recommends one change at a time, URL-equivalent redirects and monitoring both hosts; transient rank volatility is possible.

## Stage 0 — Measurement reconciliation / freeze

**Output:** `PH_MEASUREMENT_RECONCILIATION` internal (not published), with query/device/date/rankURL and whether historic loss observed.

Checks:
- Oct 29 Ahrefs desktop `1win` /ph/ #1 vs any user-reported high-volume loss by same date; compare **exact keyword**, **device**, **search engine/country**, **time**, **URL**, and **tool**.
- Split fixed terms: head brand, brand+PH, navigational/login, app/bonus, legitimacy/payments, sports.
- Separate **URL switching** root↔/ph/↔subdomain from genuine **site presence loss**.
- Identify change-point range from actual data; **do not pre-declare** a proven Google update or penalty.
- Record site updates and planned/actual move, as separate causal events.

## Stage 1 — Retrospective diagnosis, not an A/B trial

Prespecified windows (initial; refine only using explicit treatment log and data availability):
- `baseline_long`: 2026-04-01–2026-09-30, optionally monthly views to expose seasonality.
- `pre_drop`: 2026-10-01–2026-10-20.
- `drop_window`: 2026-10-21–2026-10-31; **candidate interval, not a confirmed date**.
- `post`: 2026-11-01 onward finalized data, marking any migration separately.

Outcomes:
- Query × date × device, fixed-keyword **Top1/3/10 presence** from rank tracker (when available), exact ranking URL.
- GSC query-level impressions, clicks, average position with **query and property filters**, not unfiltered site averages. Query rows are sometimes omitted.
- URL-specific GSC share and canonical: does `/ph/` lose positions while `/` gains? Do different URLs appear for same term? Do not infer internal candidate membership.
- SERP top10 source types (brand page, social, app listing, independent review/guide), competitor entrants, date/mode/device.
- Secondary business metrics, if provided, may support business impact analysis but do not substitute for measured search ranking outcome.

Decision rules:
- **Measurement mismatch**: if alleged collapse can't be reproduced for the exact query/device/date, fix instrumentation/definition before any SEO hypothesis.
- **URL reallocation**: if root and /ph/ trade impressions/URL ranks with stable combined property presence, investigate canonical/intent, not necessarily domain demotion.
- **Real lost fixed-query ranks**: if no replacement URL fills positions, check competitor/source mix, update timing, site technical and index, content, links in that order.
- **Migration confounding**: if changed hostname/301/canonicals overlap drop or recovery, only report descriptive time-series results; no claim that an onpage change caused it.
- **Underpowered**: if only 1 high-volume page, no A/B inference; compare query cohorts and monitor process instead.

## Stage 2 — Technical/URL identity audit

Initial URLs: `/`, `/ph/`, `/login`, `/sign-up`, `/bonuses`, `/deposit-and-withdrawals`, `/mobile-app`, `/responsible-gaming`. Check also old `/app/` against any current redirect, **never infer status from a stale indexed fetch**.

For each URL record: live HTTP chain/code, HTTPS, canonical declaration, robots/meta/indexability, Google-selected canonical if owned, GSC page indexing status, internal linking, hreflang where used, title/H1, near-duplication and actual processed date. Do not treat an HTTP 200 as proof of Google indexing.

Two particularly informative contrasts: `/` vs `/ph/` (both localized to PH in public text), and `/login` vs `/sign-up` (separate user tasks).

## Stage 3 — Ranking research hypotheses (initial, NOT accepted conclusions)

| H | Explanation | Discriminant |
|---|---|---|
| H0 | The "drop" mixes different keywords, dates, devices or tools | Reconcile exact same query/device/country and ranking URL |
| H1 | Query cannibalization or canonical/URL reallocation | GSC query-to-URL history + Google selected canonical per property |
| H2 | Migration/301/canonical event confounds visibility | Event chronology + both old/new properties + 301 map |
| H3 | SERP intent/source-type mix shifted | Before/after fixed-keyword top10 snapshots and classes |
| H4 | Content/factual quality and intent fit changed | Dated content revisions vs query-cluster outcomes and controls |
| H5 | Links gained/lost or neutralized | Ahrefs new/lost + controls; no direct inference of Google's accepted link weight |
| H6 | Crawl, indexability, server instability or security event | GSC indexing + server logs + live HTTP + security record |

These hypotheses are **not equivalent in priors**; investigate H0→H1/H2→H3→H4/H5/H6 based on observed evidence.

## Stage 4 — First prospective experimental program

No treatment starts until we have confirmed index and URL identity and chosen clean stable cohorts.

**E1 (observational only): Root /ph/ URL intent partition and migration continuity.** Freeze page changes. Track query→URL attribution, selected canonical and old/new host rank traces. Not a randomized experiment; avoid claims about causal PageRank transfer.

**E2 (P0 eligible matched test): Original task-useful content / intent coverage.** Select 3–5 *matched treatment-control page pairs* if inventory supports it; otherwise 1–2 pilot pairs and label underpowered. Improve accuracy and user utility in one task cluster; hold links, canonical and titles fixed. Predefine target + placebo queries; compare rank, impression and crawl reprocessing after site stable.

**E3 (P1 eligible matched test): Natural internal links.** On a separate cohort from E2, add contextually useful links with descriptive anchors and unchanged content. Do not co-run if sitewide nav update or migration active.

**E4 (observational): Link timing and quality.** Characterize real editorial citations and lost links; compare trajectory with unrelated pages and competitors. Without controlled link treatment, label correlation only; no manufactured links/clicks.

**E5 (descriptive): SERP source-type and country relevance panel.** Same GEO, same device, same query variants, dated top10. The object is to learn when Google selects branded pages vs guides/apps/community rather than to assert hidden T*/Q* weights.

### Experimental stop / graduation criteria

- If migration/redirect or canonical state is changing during a cohort, pause causal interpretation.
- Minimum for a meaningful treatment: verified Google processed updated content, stable index/canonical, comparable control pages, fixed query set and enough observations; no universal "14-day index" assumption.
- A controlled trial reports local **effect of an intervention**, not a change in Google's unknown Q*, T*, Navboost score.
- Explicitly report no-result/negative cases rather than selecting only wins.

## Outputs

1. PH-001 baseline and measurements discrepancy report.
2. Site URL/canonical and migration continuity map (if deployed).
3. Fixed PH keyword and source-type SERP panel.
4. Ranked hypotheses with data discriminants, not speculative scores.
5. Pre-registered E2/E3 treatments only after stabilization and sufficient page pairs.
6. Private experiment results and reusable aggregate SEO decisions; public GitHub stores **only sanitized protocols**.

**No production site changes are authorized by this plan.**

# Open questions to turn into falsifiable research

| ID | Priority | Question | Minimum discriminating evidence |
|---|---|---|---|
| Q27-01 | P0 | When is an alternate URL displayed instead of a canonical? | Matched dated SERP + own GSC selected/declared canonical + redirect/hreflang |
| Q27-02 | P0 | When do translated pages co-occur vs suppress one another? | Same-query controlled multi-country snapshots + indexing evidence; internal ID remains unseen |
| Q27-03 | P0 | How do 301 and canonical changes evolve document identity over time? | Timestamped old/new HTTP graph, both GSC properties, query→URL trajectory |
| Q26-01 | P0 | Does nonappearance reflect index eligibility, candidate retrieval or SERP suppression? | First separate knowable URL/index facts; remaining retrieval unknown |
| Q26-02 | P1 | Can stage-dependent retrieval effects be inferred in controlled tests? | Pre-registered matched treatment/control, own data, stable technical identity |
| Q28-01 | P0 | How long do identity and link-related signals persist after content/host transitions? | Longitudinal evidence; alternative causes and confounders |

See [Roadmap v20](../ROADMAP_SEO_v20.md). Avoid testing several changes simultaneously and claiming a recovered Google coefficient.


## R028 temporal questions (added 2026-11-03)

- **Q28-02 (P0):** Can repurposed domains be distinguished from legitimate relevant site migrations through independent observations? Avoid treating mere historical backlink count as accepted Google credit.
- **Q28-03 (P0):** Does a topical discontinuity in old document content and inbound anchors predict weaker post-transition visibility after controlling index/redirect changes and ranking updates?
- **Q28-04 (P1):** Can significant main-body revision be distinguished from date-only changes under fixed query intent and index recrawl evidence?
- **Q28-05 (P1):** Can observed link-source history and deletion events explain loss better than aggregate RD metrics?
- **Q28-06 (P0):** What can be observed about migration propagation time without inventing universal signal-transfer windows?

See [R028 source note](../RESEARCH_NOTE_028_TEMPORAL_HISTORY_SIGNALS.md) and [matrix](../TEMPORAL_IDENTITY_DIAGNOSTIC_028.csv).


## R029 — Signal interactions (added 2026-11-03)

- **Q29-01 (P0):** Can rank changes across brand/navigation/review query classes be explained by observed relevance and URL identity rather than assumed changing Google weights?
- **Q29-02 (P0):** Do topical internal-link improvements have measurably different effects for recipient pages with different baseline coverage while excluding donor/recipient network spillovers?
- **Q29-03 (P0):** Can a 2×2 content × link intervention establish a joint *organic outcome* effect beyond the sum of individual interventions? Requires power and network-safe allocation.
- **Q29-04 (P1):** Can a title/snippet improvement lift clicks with stable query rank, with exposures correctly matched?
- **Q29-05 (P1):** How does query intent change the observed relevance of specialized vs general quality without asserting a live Q* coefficient?
- **Q29-06 (P0):** What non-CTR measurement can assess user satisfaction without claiming observable Navboost? Position bias remains a hard confounder.

See [R029](../RESEARCH_NOTE_029_QUERY_CONDITIONED_SIGNAL_INTERACTIONS.md), [model limits](../MODEL_IDENTIFIABILITY_029.md), [factorial protocol](../EXPERIMENT_PROTOCOL_029_FACTORIAL.md).


## R030 / R031 validation backlog (2026-11-03)

- Can the same diagnostic tree distinguish traffic decline from exact-keyword ranking decline and URL substitution?
- Do it and the observation schema **abstain** from attributing indexed-but-not-topN results to a hidden candidate/score stage?
- Does it handle missing/anonymous GSC query rows and stale Ahrefs measurements without inventing zeros or current ranks?
- Can a structured report keep a permanent-redirect case distinct from off-topic expired-domain reuse and an update-date confound?
- Are all future wiki pages source-graded, dated, product-scoped and reviewed against conflicting evidence?

[Tree](../DIAGNOSTIC_DECISION_TREE_030.md) · [Rules](../DECISION_RULES_030.csv) · [Roadmap v23](../ROADMAP_SEO_v23.md).


## R031 open validation issues (2026-11-03)

1. Multiple simultaneous observed findings need a multi-label result; single primary branch may hide relevant secondary facts.
2. Ingest actual dated series and validate trend assertions instead of trusting user-provided `rankTrend` labels.
3. Test public and private measurements on an independently adjudicated corpus, without publishing owner-only data.
4. Distinguish missing GSC query row, censored vendor ranks, and rank itself, using unit-safe input types.
5. Assess rule robustness and calibrated abstention under noisy or contradictory evidence.

[Research R031](../RESEARCH_NOTE_031_DIAGNOSTIC_VALIDATION.md) · [Roadmap v24](../ROADMAP_SEO_v24.md).


## R032 open issues after historical SERP audit (2026-11-03)

- Need explicit SERP device, query language, mode and source measurement timestamps for true cross-geo comparisons.
- Need owned-site GSC selected canonical and dated index status; vendor CSVs cannot reveal these.
- Should organic rank be normalized from feature-mixed SERP positions? Preserve vendor ordinal and separately score top-N organic counting.
- Can a multi-label diagnosis report observed host diversity while abstaining from unverified cause attribution?
- What is the observed false-positive and abstention rate on independently labeled real incidents? **Not yet measured**.

[R032 Phase A report](../RESEARCH_NOTE_032_VENDOR_OBSERVATIONAL_AUDIT.md).


## R033 — Pure theory backlog while private data is paused

1. What site/entity grouping controls page quality inheritance; when do sections get independently evaluated (not necessarily demoted)?
2. How do link-credit nullification, manual action, algorithmic quality reassessment and relevance loss differ, including recovery implications?
3. Why do mixed navigational brand queries select first-party, apps, affiliates, social, knowledge and language variants?
4. How do detected content language, hreflang/ccTLD, translated snippets and serving alternate names interact without implying a language penalty?
5. Which distinct systems evaluate originality, scaled content, thin affiliation and review specificity?
6. How do classic organic, PAA and AI Mode fan-out differ in candidate sourcing and metrics?

[R033 theory audit](../RESEARCH_NOTE_033_THEORY_GAP_AUDIT.md) · [Roadmap v26](../ROADMAP_SEO_v26.md).


## R034 — Site/section identity scope: unresolved theoretical questions (2026-11-03)

- **Q34-01 P0:** Is 2026 non-punitive independent section classification connected to archived NSR `siteChunk` / `secondarySiteChunk`, or a wholly separate system?
- **Q34-02 P0:** What precise site signals are subject to the documented general quality presumption for new pages? What effects are gradual vs immediate?
- **Q34-03 P0:** Which part of a domain is treated independently under policy, and how does that differ from canonical, site-name and Site Diversity grouping?
- **Q34-04 P0:** How does the 2026-08-30 EEA site reputation enforcement difference interact with ordinary query/GEO relevance without being misattributed?
- **Q34-05 P1:** Is the archived NSR fallback path used online for sparse quality groups in current Google Web Search?
- **Q34-06 P1:** Could an otherwise strong page outperform a weak sitewide prior; how to distinguish this from direct links and intent?
- **Q34-07 P1:** What external independent observations support section-level loss of inherited quality, without falsely proving manual action or NSR values?

[Research R034](../RESEARCH_NOTE_034_SITE_SECTION_IDENTITY_INHERITANCE.md) · [Roadmap v27](../ROADMAP_SEO_v27.md).


## R035 — Link neutralization vs anti-spam enforcement (2026-11-03)

- **Q35-01 P0:** Can any authentic Google production evidence map anti-spam nullification to per-edge/per-source/per-target site outcomes? None recovered yet.
- **Q35-02 P0:** Which spam procedures are manual and owner-observable vs entirely automated, and which documented appeal paths are applicable?
- **Q35-03 P0:** Are roles of a single link (discovery/anchor relevance/PageRank/canonical forwarding) independently eligible or neutralized together? No current source specifies exact role map.
- **Q35-04 P0:** How are claimed link-spam recoveries contaminated by simultaneous helpful/core updates, domain moves and SERP instrument changes?
- **Q35-05 P1:** Can a controlled voluntary disavow study distinguish link weight from CTR/query demand without unsafe/irreversible harm?
- **Q35-06 P1:** Which publisher section quality vs link credit-loss scenarios can be distinguished from a domain-level vendor visibility chart?
- **Q35-07 P1:** Why does a historical 2016 Penguin per-page granularity statement not map directly to all 2026 SpamBrain and manual action cases?

[Research R035](../RESEARCH_NOTE_035_LINK_NEUTRALIZATION_ENFORCEMENT.md) · [Roadmap v28](../ROADMAP_SEO_v28.md).


## R036 — Brand/site/intent questions (2026-11-03)

- **Q36-01 (P0)** Is a given brand-headed query genuinely site-seeking, informational or mixed? The GSC branded label is **not** navigational ground truth.
- **Q36-02 (P0)** What historic/independent evidence can distinguish real first-party brand ownership from self-asserted "official" titles and brand-matching EMD domains?
- **Q36-03 (P0)** Is US9760641B1's site-seeking unique-query ratio active in any 2026 Google Web feature? Currently no production confirmation.
- **Q36-04 (P0)** How much of source-type mix is due to query intent, document quality, candidate retrieval and serving rather than any brand bonus?
- **Q36-05 (P0)** Can site name, knowledge panel and sitelinks be causally shown to alter organic rank, rather than appearance and CTR? The official docs do not claim direct rank bonuses.
- **Q36-06 (P1)** Are aliases and cross-script query variants associated with one entity in current 2026 search? No exact query→entity trace public.
- **Q36-07 (P1)** How does user history from prior DOJ documents interact with local navigational tasks without conflating raw GSC CTR and Navboost?
- **Q36-08 (P0)** What distinguishes a country brand request from requests for brand service in that country, language and regulatory context (to be researched R037)?

[R036 full theory](../RESEARCH_NOTE_036_BRAND_NAVIGATIONAL_SITE_IDENTITY.md) · [Roadmap v29](../ROADMAP_SEO_v29.md).


## R037 — multilingual GEO unknowns (2026-11-03)

- When does a contextual English result better satisfy a Korean head-brand query than a full Korean text? No generalized Google-language weight available.
- Does a selected canonical/alternate vary by query locale, device and same-language regional duplicate grouping? Owner GSC would be required, intentionally paused.
- What Google Web production retriever provides cross-lingual candidates, and does first-stage recall differ by scripts? Papers prove only general IR possibility.
- How frequently does Translated Results change apparent SERP language without changing indexed original or organic position?
- What is the actual treatment of conflicting canonical and hreflang annotations for fully translated content?
- Which user-location and language signals outweigh nominal ccTLD targeting for specific intents? No published threshold or weight.
- Can content served via IP-based adaptation hide local pages from Googlebot despite geo-distributed crawling? Supported risk but not known individual effect.

[R037](../RESEARCH_NOTE_037_MULTILINGUAL_GEO_SERVING.md) · [Roadmap v30](../ROADMAP_SEO_v30.md).


## R038 — Value/Originality unanswered questions (2026-11-03)

- Can any authentic deployed 2026 Google Web source connect archival `contentEffort` to quality factor Q*, beyond the semantic resemblance to rater Effort? Not yet.
- Is contextual US11354342B2 Information Gain used in classic organic SERP or only some assistant/search interfaces? Patent alone cannot establish use.
- How do original-reporting and canonical duplicate systems distinguish genuine reporting from licensed syndicated copies with legitimate content?
- Under what circumstances can useful **non-text main content** satisfy queries with minimal prose; which page types and user needs matter?
- Where is boundary between legitimate scaled content and scaled abuse when technology and templates are identical but real user value differs?
- Can query-specific incremental value be assessed without inventing a universal originality score or a preferred word count?
- How does the Reviews System interact with general quality for first-party standalone review pages in languages outside its listed scope?
- What do SEO controlled outcomes measure — organic traffic, fixed-query rank or CTR — and why can't they be equated to Q*?
- What real-world evidence would distinguish content improvement re-evaluation from index/canonical, competitor, rank mix and core update changes? User empirical phase remains paused.

[R038 theory](../RESEARCH_NOTE_038_CONTENT_ORIGINALITY_VALUE.md) · [Roadmap v31](../ROADMAP_SEO_v31.md).


## R039 — SERP source mix, features, measurement 2026-11-03

- **Q39-01 P0:** Do Google Web and AI surfaces use fixed source quotas or dynamically choose among candidates through relevance/intent/diversity? Public docs do not reveal execution order.
- **Q39-02 P0:** Which subset of social/video/forum/app URLs appears as ordinary text results versus specialized feature cards, and can one source appear in both?
- **Q39-03 P0:** Are SERP child links, parent-position measurement and ordinary organic ordinals correctly separated in analytic tools? Need time-anchored source-specific instrument provenance.
- **Q39-04 P0:** How many rank/CTR changes follow appearance changes alone, e.g. retiring rich-result enhancements, without any page-score change?
- **Q39-05 P0:** How does site diversity interact with localized URL alternate names, canonical, site-name and source-type grouping?
- **Q39-06 P1:** Do Preferred Sources personalize only Top Stories and AI presentation, or do they lead to any additional measurable downstream content discovery effects?
- **Q39-07 P1:** Can 2026 separate AI performance/impression reports truly isolate feature CTR vs regular Web totals for a particular owner? Do not infer fields not announced.
- **Q39-08 P1:** Which parts of a different source-type distribution are query-intent composition versus actual ranking score changes? Observations alone underidentify.
- **Q39-09 P1:** Do multimodal input and video-mode eligibility have independent recall constraints from typed classic Web? Product rules support scope difference, pipeline unknown.
- **Q39-10 P1:** How could one evaluate diversity across source topics without falsely assuming Google uses academic xQuAD?

[R039 full](../RESEARCH_NOTE_039_SERP_COMPOSITION_SOURCE_TYPES.md) · [Roadmap v32](../ROADMAP_SEO_v32.md).


## R040 — Asynchronous clocks and recovery, theoretical gaps (2026-11-03)

- **Q40-01 P0:** Which signals does the current Google Search indexing pipeline actually recalculate after a 304 response? Documentation confirms possibility, not field set or coefficients.
- **Q40-02 P0:** How do URL indexed content, canonical representative, link source recrawl and accepted link credit propagate asynchronously? No public current trace.
- **Q40-03 P0:** Can a content edit influence outcome via query-dependent signals only after new render/index state, while other ranking changes occur earlier? Separate causal channel.
- **Q40-04 P0:** Do sitewide quality systems require epochs or background retraining and how are they timestamped (not inferred from March/May core rollout)?
- **Q40-05 P0:** How can two matched SERP observations bound visible event time without falsely identifying the time or cause of an internal ranking signal?
- **Q40-06 P0:** Are status dashboard rollout boundaries per system deployment or per-query effects? No site-specific attribution.
- **Q40-07 P1:** What part of migrations recrawls outside source linking documents, and when do redirect alternate names fade?
- **Q40-08 P1:** What is the minimum source-consistent event schema for public update analysis, separating official rollout, source fetch, indexed state, SERP and GSC finalization?
- **Q40-09 P1:** How much delay can appear in title/snippet/site-name updates independent of core scoring?
- **Q40-10 P1:** Which events are irreversible as old credited benefits (spam link nullification), versus merely delayed (canonical, recrawl)?
- **Q40-11 P1:** How should missing/zero GSC exports and preliminary data be handled before outcome comparisons?
- **Q40-12 P0:** Can any authentic production source identify time to re-evaluate a live 2026 per-URL Q*, T*, or link contribution? No, still unknown.

[R040 research](../RESEARCH_NOTE_040_ASYNCHRONOUS_SIGNAL_CLOCKS.md) · [Roadmap v33](../ROADMAP_SEO_v33.md). All user-owned empirical work paused.


## R041 — Unresolved Reviews System questions (2026-11-03)

- **Q41-01:** What exact classifier distinguishes publisher-authored editorial reviews from publisher promotion, sales pages and third-party UGC? Not publicly given.
- **Q41-02:** What is the real substantial-review-share threshold for sitewide evaluation? No published numeric boundary.
- **Q41-03:** Does an English review about KR get the same treatment as reviews in English-native GEOs? Language support yes, rank effect not proven.
- **Q41-04:** How do named Reviews System and general page/site quality combine on unsupported local-language sites?
- **Q41-05:** Why does Japanese editorial Product pros/cons visual support not match Japanese absence in named Reviews System? Different product scopes confirmed, pipeline unknown.
- **Q41-06:** Can Review/AggregateRating markup influence identification only, without a rank boost? Google says Product markup may aid detection, not necessarily current scoring.
- **Q41-07:** When are rich-result formatting violations merely ineligible, when enforced by separate structured-data manual action? Self-serving alone not automatic 2019.
- **Q41-08:** How do gambling-related Product rich-result exclusions interact with other organic informational ranking formats? Not blanket Web ban.
- **Q41-09:** Can 2023 review rollout effects be isolated from simultaneous core changes? Historical SISTRIX panel cannot.
- **Q41-10:** Can any 2026 current rank traces identify a Reviews System quality weight or recovery schedule? No private/Google instrumentation available now.

[R041](../RESEARCH_NOTE_041_REVIEWS_SYSTEM_SCOPE_AND_RICH_RESULTS.md) · [Roadmap v34](../ROADMAP_SEO_v34.md).


## Scope correction (2026-11-04): R042 AI Search deferred

User stated that AI Search is not used in current SEO operations. **R042 (AI Overviews/AI Mode) is NOT completed and NOT in active work.** R043 completed next. R044 should audit all actual completed phases with R042 skipped. Do not generate AI traffic advice unless user changes scope.

## R043 — Page Experience / Mobile / JS / CWV unknowns

- **Q43-01 P0:** How much influence do current real-user LCP/INP/CLS features have on Web rank conditional on content relevance, accepted links and other factors? No disclosed coefficients.
- **Q43-02 P0:** Which performance units does Google use: URL, origin, section or device/country? GSC CWV grouping and CrUX do not prove internal ranking aggregation.
- **Q43-03 P0:** Can a page lose organic visibility because mobile primary content is absent while Lighthouse looks fast? Mobile-first docs support, real case attribution requires owner indexed DOM.
- **Q43-04 P0:** What fetch/render failure patterns occur after WRS statelessness, blocked JS, aggressive cache and onclick-only navigation? Need dated GSC/mobile-render checks when user provides data.
- **Q43-05 P0:** Does 2026 standard Googlebot 2MB URL fetch cutoff truncate essential metadata/content on any page? Only actual response-byte traces answer, not theoretical.
- **Q43-06 P0:** How to separate content access from Page Experience rank signal: an explicit diagnosis class in R030 would help; this theory provides the distinction, no production diagnosis applied.
- **Q43-07 P1:** Does the mandatory age gate preserve lawful visitor checks and still allow search content accessibility? Official doc describes examples, actual legal jurisdiction unknown.
- **Q43-08 P1:** What rank effects vs conversion effects would survive an isolated field CWV intervention, without removing content/feature usefulness at same time?
- **Q43-09 P1:** How to distinguish field CrUX 28-day reporting lag from Google core technical ranking update clock and GSC group metrics?
- **Q43-10 P1:** Are there Google historical implementations of a sitewide performance score? Current Page Experience FAQ says no single signal; do not invent one.
- **Q43-11 P1:** How to prioritize genuinely broken mobile indexing ahead of cosmetic 100/100 Lighthouse chasing in real projects? P0/P1/P2 engineering methodology, not Google internal cascade.
- **Q43-12 P1:** Can heavy media removal experiments isolate LCP/CLS as the causal channel? SearchPilot intervention changed more than field performance.

[R043 detailed](../RESEARCH_NOTE_043_PAGE_EXPERIENCE_CWV_RENDERING.md) · [Roadmap v35](../ROADMAP_SEO_v35.md).


## R044 — cross-archive audit and active question authority (2026-11-04)

The **current prioritized gaps** are now the machine-readable [R044 unresolved register](../UNRESOLVED_GAPS_044.csv): 17 unresolved items within classic Google Web and one AI Search question **deferred by explicit user choice**.

**P0 conceptual impossibilities from public SERP alone:** current candidate membership, live T*/Q*/PageRank/Navboost weights, accepted link edge contributions, site/section scoring group assignments, exact source-type quota/arbitration if any, and timestamps of internal ranking effects. Data from external SEO vendors cannot be relabeled as Google score evidence.

**P0 empirical evaluation deferred:** [R032 Phase B](../RESEARCH_NOTE_032_VENDOR_OBSERVATIONAL_AUDIT.md) requires owner-verified GSC indexed/canonical/query/device/time and independent labels when the user chooses to provide them. R031 synthetic fixtures and R032 Phase A vendor structural analysis **do not validate causal diagnostics**.

**Research discipline:** refrain from adding new factor claims without new authenticated source or a genuinely discriminating research design. R045 is a potential **junior/middle handbook consolidation** stage; not a secret Google formula stage.

[R044 full audit](../RESEARCH_NOTE_044_GLOBAL_EVIDENCE_AUDIT.md) · [Roadmap v36](../ROADMAP_SEO_v36.md).


## R045 — Educational release, not a newly validated ranking model (2026-11-04)

[Russian junior/middle handbook](../HANDBOOK_045_GOOGLE_SEARCH_SEO_RU.md) consolidates R044 without claiming newly discovered hidden ranking weights or private Google data. [24 answered quiz questions](../SEO_TRAINING_QUIZ_045.md) and [16 training lessons](../LEARNING_PATH_045.csv) are **pedagogical artifacts**, not independently validated learning-effectiveness measures. The 17 active classic Web unknowns in [R044 gaps](../UNRESOLVED_GAPS_044.csv) remain open. R042 AI Search deferred by user, R032 Phase B paused until user changes requirements.


## R046 — Applied Senior SEO experiments are designs, not verified ranking changes (2026-11-04)

The [14 scheme implementation playbook](SENIOR_SEO_PLAYBOOK_046.md) and [experiment backlog](../EXPERIMENT_BACKLOG_046.csv) translate prior Google source classes into candidate local controlled tests. No user-owned data or production changes were used. The biggest open empirical questions remain whether **a correctly indexed URL gains measurable visibility because of a specific intervention** after adjusting for query/GEO/device/feature mix and rival/update changes. The actual accepted Google link credit and 2026 Q*/T*/Navboost values remain unknowable from these designs. **R032 Phase B paused**, R042 AI Search deferred.


## R048 — Mapping interventions to mechanism classes, not known weights (2026-11-04)

[The R048 18-direction map](DIRECTION_SIGNAL_MAP_048.md) enumerates **96 mechanisms-to-direction relationships**, most of which are documented mechanism existence, hypothetical accepted input, serving/measurement change or policy risk rather than proven rank changes.

Still unresolved: exact Google accepted link credit for any network or expired domain; live T*, Q*, Navboost values/weights; historical domain-age contribution; whether an official-looking site is truly owned or merely displayed with a generated name; the genuine causal ranking effect of any specific intervention; the conditionals for section/site grouping.

**No original R047 competitor examples were converted to factual cases**; R048's 15 cross-mechanism cases are labeled synthetic, and no company-owned SEO material was newly accessed. The previously deferred empirical R032 Phase B and AI Search R042 remain paused/deferred.

[96 entries](../DIRECTION_MECHANISM_EDGES_048.csv) · [false-claim corrections](../FALSE_FACTOR_CLAIMS_048.csv) · [Roadmap v40](../ROADMAP_SEO_v40.md).

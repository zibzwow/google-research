# Research 015 — Differential diagnostic matrix for SEO quality signals

**Status:** methodological guidance, NOT a classifier identifying Q*, NSR, siteChunk, SpamBrain or manual demotion from SERP outcomes.

| Observable symptom | Candidate explanations | First verification | Unsupported inference |
|---|---|---|---|
| 30+ pages drop together during core update | Broad ranking reevaluation, quality, competitor gains, query shift | Search Status rollout, query classes, same-GEO controls, index coverage | Q* domain was reduced by a known coefficient |
| Only a low-utility template section drops | Section-level topicality or page utility, de-dup, query mismatch | Index canonical, unique value, same-page query breadth and controls | secondarySiteChunk penalized that folder |
| Homepage remains while posts drop | Query intent differences, link/quality, page indexing, snippet | Page-type cohorts, cannibalization, canonical and competitors | site-level score irrelevant |
| Single page drops on one keyword | Candidate competition, query meaning, SERP features | Same URL neighboring queries/device/country | site-wide demotion happened |
| All pages disappear from indexed results | robots/noindex/404/canonical, manual action, compromised site | URL Inspection, GSC Manual Actions and Security Issues | Q* secretly zeroed |
| Quality score vendor rises but rank flat | Vendor score is not Q*, intent mismatch, link credit unknown | Real content/index/logs and controls | Google ignores all authority signals |
| Site with many off-topic sections ranks well | Topic mix not an automatic penalty | Relevant page classes, quality of each section | siteQualityStddev boost/penalty absent by proof |
| Clutter reduced, CTR rises, rank stable | Better usability/snippet/demand and no ranking effect | Field UX, SERP rank stability, independent cohorts | Official Q* clutterScore measured |
| Search demand falls, position steady | Seasonality, SERP clicks shifted, brand demand | Fixed rank tracking and query trends | Panda demotion |
| Link profile improves but no rank uplift | Link neutralization, quality deficits, crawl timing | Source context/canonical, update history | sourceType low, exact PR weight inferred |
| Only KR mobile changes, desktop stable | Device/local SERP and mobile content, regional intent | Country×device keyword panel and mobile rendered HTML | Site quality globally fell |
| Google removes a site section for policy | Spam or removal-based action distinct from normal relevance | Official notices, policy scope, GSC Manual Actions | Specific historic `serpDemotion` field fired |

### Evidence threshold

Grade each finding **A** official mechanism, **B** historic court, **C** historic API schema, **D** externally observed association, **E** hypothesis. An association can be highly replicated without proving which undisclosed Google signal caused it.

### Practical sequencing

1. Confirm current indexability and Google-selected canonical.
2. Partition URL and query types by GEO and device.
3. Mark update/security/technical windows.
4. Examine original value and user goal, not just word counts or backlink totals.
5. Identify matched controls and pre-trends.
6. Form at least two rival explanations before inferring a quality mechanism.
7. If inference remains non-identifiable, explicitly classify as **inconclusive**.

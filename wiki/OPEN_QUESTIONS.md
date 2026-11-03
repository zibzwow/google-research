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

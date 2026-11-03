# Research 025 — Index eligibility and candidate inclusion: differential diagnosis

**Goal:** distinguish document-level crawl/index/canonical/policy failures from query-specific retrieval/ranking failures. This is not a technique to reverse-engineer hidden internal candidate IDs.

| Observation | Officially possible cause | Required evidence | Not proven |
|---|---|---|---|
| URL returns 200 publicly, not in Google | Crawl undiscovered, low quality, canonical, noindex, policy, query mismatch | GSC URL Inspection for verified property; index report and rendered view | Page must be in candidate set because it returns 200 |
| URL blocked by robots.txt but appears in Search | Discovered URL via outside links; no content crawling | Indexing report 'indexed though blocked', server rules | robots block failed to stop crawl of page |
| noindex on page, robots.txt blocks fetching | Googlebot may not see the noindex | Crawl accessibility and actual meta/header | Page universally removed due to noindex |
| noindex read by Googlebot | Removal from index when processing directive | URL Inspection / crawl history | Low Q* or weak PageRank |
| Page marked duplicate/canonical different | Google grouped duplicates and selected representative | GSC Google-selected canonical / declared canonical | SEO penalty or site demotion |
| Page indexed but not ranking for one query | Candidate mismatch, topicality, quality, intent, spam or rerank | Query-specific SERP and property status | Its site has zero quality |
| Page ranked for phrase but not paraphrase | Lexical/semantic recall variation or changed intent | Matched query, device, locale; content checks | BERT/RankBrain disabled |
| Huge drop after JS change | Main content may be inaccessible in Google rendered snapshot | Rendered HTML and page-index diagnostics | Google uniformly prefers static HTML in all cases |
| Result omitted while other same-host URLs appear | Site diversity, canonical, document rank or query fit | Query-level results + GSC on owned pages | Sitewide Q* penalty |
| Visibility down while GSC shows indexed | Rank, query mix, SERP presentation, selection and competition | Fixed query panel, device, time | Index loss is the cause |

## Sequence for controlled validation

1. Confirm URL discovery and Googlebot accessibility.
2. Check HTTP, rendered indexable content, and reachable robots/noindex directives.
3. Separate Google-selected canonical from declared canonical and from displayed SERP URL.
4. Check whether missing result is query-specific or global using a controlled query set, without inventing internal rank score.
5. Check manual/security issues and official policy context if relevant.
6. Examine lexical versus semantic topicality hypotheses, but label underlying candidate-set traces **unobserved**.
7. Keep voice Search and typed-text Search as different product/mode pathways where relevant.

Primary: https://developers.google.com/search/docs/fundamentals/how-search-works, https://developers.google.com/search/docs/essentials/technical, https://support.google.com/webmasters/answer/7440203, https://developers.google.com/search/docs/crawling-indexing/block-indexing, https://developers.google.com/search/docs/appearance/ranking-systems-guide, https://developers.google.com/search/docs/essentials/spam-policies. Research-only: https://research.google/pubs/leveraging-semantic-and-lexical-matching-to-improve-the-recall-of-retrieval-systems-a-hybrid-approach/.

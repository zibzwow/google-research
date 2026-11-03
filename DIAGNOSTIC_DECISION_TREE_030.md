# R030 — Decision tree for interpreting Google SERP visibility

**This is an evidence-first observation triage, not a Google internal-stage detector or ranking predictor.**

```
                        MEASURED SYMPTOM
                              |
             Same query, GEO, device, date, URL? -- NO --> D00/D07: stop
                              |
                              YES
           +------------------+------------------+
           |                  |                  |
       clicks ↓         fixed query rank ↓    URL absent
           |                  |                  |
     rank stable?       URL/canonical          owner GSC
       /    \           changed?               indexed?
     YES     NO          /    \                 /    \
     D01    D10         YES   NO               NO   YES
     CTR/   rank        D04/  D10              D03  D06
   snippet  audit       D05   compare          index unknown
                          identity            audit stage
```

## Branch order

1. **D00/D07 measurement:** one exact query, country, language, device, search type/mode, logged-in state where known, date, provider, rank depth and exact URL. If mismatch: stop attribution.
2. **D01/D02 metric decomposition:** compare clicks, impressions, CTR, fixed-query rank and query mix separately; GSC average position is not an exact rank. [Metrics](wiki/METRICS_AND_GSC_LIMITS.md).
3. **D03 indexing:** own GSC indexing and HTTP/robots/noindex/security; 200 alone is insufficient.
4. **D04/D05 URL identity:** redirect chain, declared vs selected canonical (owner only), root/folder/hostname. A shown old URL can be an alternate name.
5. **D06 candidates uncertain:** indexed but absent in topN is **stage UNKNOWN**; never claim a measured Q*, missed candidate selection or PageRank penalty.
6. **D08/D09 SERP mix:** classify source types and query intent. Site Diversity is flexible, not a two-result absolute.
7. **D10–D13 actual ranking and links:** compare content utility, competitors, timeline, link-source relevance, algorithm rollout; vendor DR/RD and GSC CTR are not hidden scores.
8. **D14/D15 causal gate:** if migration/three simultaneous changes/one unit, descriptive only. If stable matched cohorts exist, pre-register treatments, control and metrics.

## Output format

`Observed fact (dated) → competing hypotheses → discriminating next measurement → permitted intervention (if any) → observable success condition → uncertainty.`

**Three fictional examples:**
- Old.example redirects to new.example while the old URL is still displayed: evaluate alias/canonical before assuming a separately ranked old document.
- Impressions and fixed ranks stable, clicks down: inspect snippet, SERP features and changing CTR, not assume quality-score loss.
- GSC indexed but vendor sees no URL in top100: mark `not_found_at_depth=100`; candidate selection, score and presentation remain competing explanations.

Sources: [Search eligibility](https://developers.google.com/search/docs/essentials/technical), [Canonicalization](https://developers.google.com/search/docs/crawling-indexing/canonicalization), [Redirects](https://developers.google.com/search/docs/crawling-indexing/301-redirects), [Traffic drops](https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops), [Research R030](RESEARCH_NOTE_030_UNIFIED_DIAGNOSTIC_FRAMEWORK.md), [machine rules](DECISION_RULES_030.csv).

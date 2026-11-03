# Google Ranking Research Roadmap v33 — after R040 independent temporal clocks

**2026-11-03.** Theory only: no new owned GSC, Ahrefs, Topvisor, client-site intervention or private data.

| Phase | Status | Focus |
|---|---|---|
| R001–R039 | Existing cumulative archive | Ranking evidence, site/section scope, link history, language, SERP composition |
| **R040** | **Documentary theory complete; causal Google event times unknown** | 43 source-graded statements, 14 temporal clocks, 25 myths, 16 synthetic situations, 16 hypotheses; partial-order and interval-censoring distinction |
| **R041** | **Next P1** | Review-specific system applicability: real standalone reviews vs user reviews vs aggregate affiliate, language scope and purpose |
| R042 | P2 | AI Overview/Mode query fan-out, cited-source eligibility and ranking vs citation |
| R043 | P2 | Page experience/JavaScript render/mobile vs content and score |
| R032 Phase B | Paused by user | Independent owned site event-grounded empirical validation when user wishes |

## New R040 source corrections

1. Changing page content, Googlebot fetch, JS rendering, index content, canonical cluster, link source recrawl, link scoring, site-quality learning, SERP serving, report availability are **different events**.
2. Google HTTP documentation permits **signal recalculation after 304 Not Modified**, even when cached text remains unchanged. It does NOT disclose features/weights.
3. Live URL Inspection cannot reveal or predict **Google-selected canonical**; indexed inspection is distinct.
4. Crawl frequency ranges from very frequent news to rare stable URLs; resubmitting a URL doesn't accelerate crawl; Indexing API restricted to job postings and live events.
5. Canonical issues may remain clustered **up to two weeks** after a fix; specific troubleshooting interval not a general SEO ranking SLA.
6. Medium site moves **may take weeks**, old/new URLs per-URL; retain 301 generally at least a year (maintenance, not recovery).
7. Core quality improvements may appear days/months; the Google rule **wait one full week after rollout before analysis** is not a promise of ranking recovery.
8. Spam compliance can be learned over months; artificial link benefit nullification is not a temporary penalty that must expire.
9. September 2026 latest completed Ranking update 24 Sep–8 Oct is a rollout, not each URL treatment moment. Check [official status](https://status.search.google.com/incidents/XhUDXP7A67iHCD2kmbVu).
10. GSC Performance data most recent may be **preliminary**, and unavailable values export as zeros. Instrument time ≠ internal rank event.
11. Observational rank changes are **interval-censored** at best and cannot timestamp Q*, accepted PageRank or SpamBrain.
12. R040 is distinct from R028's historical links/patents by focusing on **processing lifecycle and measurement**.

[R040](RESEARCH_NOTE_040_ASYNCHRONOUS_SIGNAL_CLOCKS.md) · [43 evidence](EVIDENCE_REGISTER_040.csv) · [14 clock states](TEMPORAL_CLOCKS_040.csv) · [25 myths](TEMPORAL_MYTHS_040.csv) · [wiki](wiki/TEMPORAL_GOOGLE_CLOCKS_040.md) · [Atlas v4.7](RESEARCH_ATLAS_v4.7.md).

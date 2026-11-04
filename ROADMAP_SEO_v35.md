# Google Ranking Research Roadmap v35 — classic organic Web focus, after R043

**Date: 2026-11-04. Explicit user decision:** We do not participate in AI Search. Remove AI Overviews / AI Mode **R042 from active research**. **Do not mark it complete**; retain as **DEFERRED / OUT OF CURRENT SCOPE** for historical roadmap continuity. Continue directly to **R043**, then **R044 whole-theory review**.

| Stage | State | Purpose |
|---|---|---|
| R001–R041 | Complete as documented-source theory/previous synthetic studies | Preserve archived sources, evidence boundaries and contradictions |
| **R042 AI Search** | **DEFERRED — not conducted, not planned in current scope** | Not relevant to present classic organic SEO objective; reopen only if work scope changes |
| **R043 Page Experience / CWV / Mobile / WRS** | **COMPLETED: documented theoretical synthesis** | 43 evidence items, 7 measurement units, 20 rendering scenarios, 13 technical priorities and 20 hypotheses |
| **R044** | **NEXT / P0** | End-to-end audit across all completed R001–R041 and R043: evidence strengths, contradictions, missing ranking theory, stop rules and priority experiments |
| R032 Phase B | PAUSED | Real owned-site empirical validation when user chooses to provide data |

### Top findings R043

1. There is **no single Page Experience Score**; Core Web Vitals are used in ranking systems, but perfect metrics don't ensure top organic position.
2. Current CWV at 75th percentile: LCP ≤2.5 s, INP ≤200 ms, CLS ≤0.1. INP replaced FID March 12 2024.
3. CrUX/PSI field data use a 28-day rolling window; Lighthouse is synthetic. GSC groups similar indexed URLs, may have no data, and assigns CWV to actual (not canonical) URL.
4. Mobile-first: smartphone page supplies indexed/ranked content; post-July 5 2024 mobile crawler is Google Search baseline. Keep mobile main text, metadata, links, structured data available.
5. JavaScript Googlebot can render via WRS, but queue, statelessness, blocked resources, cookies/JS cache, and no user interactions may hide content.
6. Real internal `<a href>` links are essential; onclick-only buttons aren't reliably crawlable.
7. March 31 2026 Googlebot guidance, corrected Oct 29: up to **2MB per requested URL incl HTTP response headers**, separate asset caps, possible truncation. A cutoff is not a separate size penalty.
8. Necessary age verification for regulated content is exempt from ordinary intrusive interstitial rule, but redirecting all URLs to one age-gate risks index loss; respect laws for users.
9. Prioritize **P0 access/index and mobile parity → P1 rendering/identity → P2 actual field CWV → P3 cosmetic Lighthouse score**. This is an engineering diagnostic ordering, not Google's hidden ranking waterfall.
10. Vendor SearchPilot 2025 retail video carousel removal +4.1% organic traffic does **not** identify CWV rank coefficients, and a second retail template test was inconclusive.

### Artifacts

[R043 report](RESEARCH_NOTE_043_PAGE_EXPERIENCE_CWV_RENDERING.md) · [43 evidence claims](EVIDENCE_REGISTER_043.csv) · [CWV instruments](CWV_MEASUREMENT_MATRIX_043.csv) · [render/mobile scenarios](MOBILE_RENDERING_CASES_043.csv) · [engineering priorities](SEO_TECHNICAL_PRIORITY_043.csv) · [hypotheses](HYPOTHESIS_MATRIX_043.csv) · [Wiki](wiki/PAGE_EXPERIENCE_RENDERING_043.md) · [Research Atlas v4.9](RESEARCH_ATLAS_v4.9.md).

**No new client data requested or used, no real Google ranking causal tests or website modifications.**

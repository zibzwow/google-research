# R048 — Mechanism-level attribution map for SEO tactics

**Date:** 2026-11-04. **Scope:** classic Google Web Search; historical 2024/25 court evidence and archive vs public current documentation carefully separated. **R042 AI Search deferred.** No new owner GSC, third-party vendor exports or production actions.

## Purpose

User asks which **specific factors/mechanisms** are plausibly touched by PBN, expired domains, click manipulation and official-source spoofing, and what additional action directions merit attention. This is a **causal-channel audit**, not a statement that manipulative tactics reliably work or that a current proprietary scoring formula has been derived.

## Output

- [18-direction portfolio](DIRECTION_PORTFOLIO_048.csv): original 4 R047 directions plus 14 further directions, with allowed research/implementation mode and risk classification.
- [96 direction→mechanism edges](DIRECTION_MECHANISM_EDGES_048.csv): explicit source, relationship class, what can be observed, what cannot be concluded. M001–M025 are the existing R030/R044 research registry; X26–X34 are **new analyst topic labels**, not claimed internal Google variables.
- [25 disallowed factor inferences](FALSE_FACTOR_CLAIMS_048.csv).
- [15 synthetic cross-mechanism cases](CROSS_MECHANISM_CASES_048.csv), **not real Google experiments**.
- [Russian Middle+/Senior wiki](wiki/DIRECTION_SIGNAL_MAP_048.md), integrates R046 implementation and R047 competitor reconnaissance.

## Important source conclusions

1. Google [Ranking Systems](https://developers.google.com/search/docs/appearance/ranking-systems-guide) confirms PageRank, query semantic systems, Site Diversity and source-specific systems exist. It **does not disclose live coefficients** or an entire rank function.
2. Google [Link Spam / SpamBrain](https://developers.google.com/search/blog/2022/12/december-22-link-spam-update) explicitly acknowledges that unnatural link benefit can be **neutralized**; loss of positive credit ≠ automatic sitewide negative penalty.
3. Google [Canonical](https://developers.google.com/search/docs/crawling-indexing/canonicalization) says publisher hints aren't guaranteed; [Redirects](https://developers.google.com/search/docs/crawling-indexing/301-redirects) gives canonical signals, **not a disclosed link-equity percentage**.
4. Google's [Site Name](https://developers.google.com/search/docs/appearance/site-names) is an **automated appearance feature**, and publisher-preferred identity is not objective ownership or a direct Google ranking bonus.
5. Historical [H.J. Kim 2025 PXR0356](https://www.justice.gov/atr/media/1398871/dl) and [Pandu Nayak PXR0357](https://www.justice.gov/atr/media/1398866/dl) describe T*/Q*/ABC, click-history/Navboost and high-level scoring architecture. **A time-specific testimony about existence** is not proof of how artificial clicks would score in 2026.
6. [Helpful Content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content) says E-E-A-T is **not a specific ranking factor**; originality/accuracy/effort are content evaluation concepts. [Page Experience](https://developers.google.com/search/docs/appearance/page-experience) says CWV is used but not sufficient for top positions.
7. [Localized sites](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites) explicitly names ccTLD/locale URL/hreflang/local content as relevance/context signals; no universal English or Korean ranking boost.
8. [Spam Policies](https://developers.google.com/search/docs/essentials/spam-policies) includes machine-generated traffic, link spam, expired domain abuse, scaled content and deception. Distinguish **analysis of** those methods from **performing** them.
9. External competitor investigation cannot observe true Google accepted link credit, current Q*/T*/Navboost, the candidate list or Google-selected canonical of third parties without owner data.

## Reconciliation of four original gray directions

**PBN:** M014 (potential link credit if counted), M012 (historical Anchors), M013 (indirect site quality claims unproven), M023 (Google anti-link-spam and credit nullification), M018 (historical link time), M024 (vendor link counts). No formula for how many donors yield how much authority.

**Expired domains:** M018 (historical domain and topic), M005/M006/M007/M020 (identity, redirect, alternate shown URL), M014 (uncertain accepted backlinks), M004 (body similarity and index identity), M023 (expired-domain abuse). An old domain is not automatically a Google age bonus or authorized 301 credit source.

**Click manipulation:** M015 Navboost B historical; M012 ABC Clicks B historical; M024/25 CTR/exposure measurement; M008 demand/intent; M023 machine-generated traffic risk. No artificial search request instructions or fake user network.

**Official-source spoofing:** M008 query intent, M020/21/22 serving/source mix, X29 automated site name, M025 human CTR, M023 deception risk. Real brand ownership, source label, and organic rank are distinct.

## Priority recommendation

Focus on **directly observable, documented P0 defects** before hypothesizing latent PageRank/Q*: crawl/render/index, chosen canonical, mobile body, genuine language content. The top research-only value of suspicious PBN/drop/click/officialness strategies is **understanding competitor observable behavior**, not claiming causal effects from screenshots.

**Next:** if task changes to case-specific analysis, use actual dated public SERP and archive observations; no fabricated site owners or real link-credit values. In regulated sectors, verify applicable rights before market acquisition work.

[R044 audit](RESEARCH_NOTE_044_GLOBAL_EVIDENCE_AUDIT.md) · [R046 Senior](wiki/SENIOR_SEO_PLAYBOOK_046.md) · [R047 Competitive](wiki/COMPETITOR_ADVERSARIAL_SEO_047.md) · [R035 Link neutralization](RESEARCH_NOTE_035_LINK_NEUTRALIZATION_ENFORCEMENT.md) · [R036 Brand](RESEARCH_NOTE_036_BRAND_NAVIGATIONAL_SITE_IDENTITY.md) · [R043 Page experience](RESEARCH_NOTE_043_PAGE_EXPERIENCE_CWV_RENDERING.md).

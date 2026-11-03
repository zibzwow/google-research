# Research 018 — Real Ahrefs desktop SERP baseline: 1win, KR / ID / PH / BD

Research date: 2026-11-03. This report uses four user-provided Ahrefs SERP Overview exports for the SAME single head keyword "1win"; it is not a separately collected live or mobile Google SERP. Stored snapshots are different dates (BD Oct 26, KR Oct 28, PH Oct 29, ID Oct 31, 2026).

## Summary (data, not ranking algorithm weights)

| GEO | Ahrefs keyword volume | KD | Top organic URL | DR of URL host | URL referring domains | Extra features |
|---|---:|---:|---|---:|---:|---|
| KR | 34,000 | 68 | instagram.com/1win | 100 | 1,296 | none in export |
| ID | 87,000 | 60 | 1win.fyi/indonesia/ | 51 | 1,528 | none in export |
| PH | 16,000 | 52 | 1win-bet.ph/ph/ | 13 | 86 | four People Also Ask question rows at SERP position 2 |
| BD | 30,000 | 63 | 1win.ng/ | 53 | 2,398 | none in export |

Each GEO has exactly TEN organic URLs. The PH 14 exported lines comprise TEN organic URLs plus FOUR questions from the People Also Ask feature (NOT four extra organic results). The PH URL organic SERP positions 1,3,...,11 are retained; an additional organic_slot_index identifies #1..#10 ordinary organic slots.

## Source-type analysis across 40 organic URL rows

| Group inferred from URL/title | KR | ID | PH | BD | Total |
|---|---:|---:|---:|---:|---:|
| Brand-themed site — ownership not verified | 7 | 5 | 1 | 4 | 17 |
| Social profile | 2 | 1 | 2 | 2 | 7 |
| Encyclopedia | 1 | 0 | 1 | 1 | 3 |
| App and download-style page | 0 | 3 | 3 | 2 | 8 |
| Third-party branded content | 0 | 1 | 2 | 1 | 4 |
| Different entity with the same name | 0 | 0 | 1 | 0 | 1 |

Labels are **analyst URL/title heuristics, not Google-provided SERP classifications**. No brand-themed domain has independently verified ownership. Host, URL, exported title and metric provenance remain available in SERP_RESULTS_018.csv.

## Country evidence and limits

### Korea
Instagram #1, Wikipedia #2, Facebook #3. 1win.io/ko #4, 1win.lat/betting #5, 1win.io/betting #6; 1win.fyi/pt, /fr, /es, /ru occupy #7–#10. Ten URLs are hosted on only SIX distinct hosts. Repeated non-Korean language sections are present in KR results, but a 10-URL snapshot cannot establish Korean-language penalties, semantic score weights, or why a particular other site is missing.

### Indonesia
1win.fyi/indonesia/ #1, 1win.co.tz/ #2, Instagram #3. Tanzania-domain 1win.co.tz DR16, URL-RD1,889 outranks the DR100 social result in this observed desktop list. URL/country-name match is not a required top2 criterion in this snapshot; this cannot isolate T*, Q*, PageRank, ownership or redirect effects.

### Philippines
1win-bet.ph/ph/ #1 with DR13, UR4 and URL-RD86, while multiple high-DR domains rank lower. People Also Ask exposes authenticity, legality and withdrawal concerns. HLTV esports team named 1win #9 is a second possible meaning of the short query. Transfermarkt betting-hosted page #10 is a third-party branded page whose provenance should be verified before any policy conclusion.

### Bangladesh
1win.ng/ #1 despite Nigeria-labeled ccTLD and title, Instagram/Bengali-UI parameter #2, 1winsbd.com/en-in/ #3, 1winsbd.com/en-bd/app/ #10. An app-store-like page on appointment.ppa.gov.bd appears at #4. It is not verified as an official store or legitimate publisher; the URL alone does not justify accusing the host of a hack or policy violation.

### Cross-GEO common results
Instagram profile appears in all four GEOs at KR#1, ID#3, PH#4, BD#2. Wikipedia and Facebook pages appear in KR, PH, BD. 1win.io is present in KR/ID/BD; 1win.ng in ID/BD; 1win.fyi in KR/ID. Same Dailysports login URL appears in ID#5 and PH#8.

Cross-GEO URL overlap normalizes Instagram display-language query parameters but keeps distinct Google Play app IDs in their query string. Do not falsely merge different app listings simply because they share /store/apps/details pathname.

## What these real data establish and do not establish

- Disprove a deterministic sorting heuristic "Ahrefs DR highest means Google rank highest". **Does not prove DR, links, authority or quality irrelevant.**
- Disprove mandatory same-country ccTLD for high ranking. **Does not prove country or language signals irrelevant.**
- Show a mixed-intent ambiguous brand head SERP containing social, encyclopedia, app, review, brand websites and an unrelated esports entity. **Does not identify Google's internal intent classifier.**
- Provide one timestamp per country and just one query. **Cannot estimate causal weights or isolate T*, Q*, P*, Navboost, SpamBrain or EMD demotion.**

## Vital measurement rules

- Ahrefs Mobile/Desktop columns are keyword *search volume percentages*, not mobile/desktop positions. Mobile query demand shares: ID96%, BD93%, KR89%, PH82%. User has only desktop rankings. Therefore no historical mobile rank claims.
- Ahrefs First seen is when the *keyword* entered Ahrefs index, not age of every ranking domain. Ahrefs Last Update is last stored SERP pull for that keyword, not Nov 3.
- Ahrefs Traffic is page estimated total organic traffic across its ranking keywords, not per-query clicks. Referring Domains in a SERP row is URL-oriented, not an entire domain's number; empty metric cells are missing, not zero.
- Brand ownership cannot be certified by brand words in domain or title; third-party high-authority-host app-looking pages require independent verification. Google site-reputation abuse depends on documented intent to exploit host ranking signals, not merely having third-party content.

Ahrefs metric definitions:
https://docs.ahrefs.com/en/api/reference/keywords-explorer/get-overview
https://ahrefs.com/blog/whats-new-at-ahrefs-apr-2024/
https://help.ahrefs.com/en/articles/9063645-what-are-all-the-things-i-can-do-in-serp-overview
Google site reputation guidance:
https://developers.google.com/search/blog/2024/11/site-reputation-abuse

## Recommended Research 019

First, expand **desktop-only** SERPs by query class within the same GEO: brand-only, login/navigational, review, app, country and appropriate local-language equivalents. Alternatively obtain an extra historical **desktop** Ahrefs SERP snapshot (using date/location comparison when available). Record exact URL, country, device, feature and capture time; separate source ownership, content type and intent. Do not synthesize unavailable mobile history.

Files: SERP_RESULTS_018.csv (40 URLs), SERP_GEO_SUMMARY_018.csv (4 GEOs), SERP_HOST_OVERLAP_018.csv, SERP_URL_OVERLAP_018.csv, ROADMAP_SEO_v12.md. Local user-facing archive includes the full expanded report, original source filename manifest, JSON feature rows and reproducible Python conversion. Original Ahrefs raw vendor exports NOT copied into GitHub.

**Evidence conclusion:** these are genuine Ahrefs-reported positions in October 2026, not independently collected November 2026 Google rankings. SEO applications remain hypotheses, not factor-effect estimates.

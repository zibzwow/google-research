# Research 020 — Korean SERP: Language, Intent, Search Mode and Ahrefs Exact-URL Limitations

Study date: 2026-11-03. Four user-supplied desktop screenshots and two Ahrefs CSV files were read. Four screenshots are NOT a controlled language experiment. No live mobile results and no Google ranking coefficients were obtained.

## Executive findings

1. On the Russian-language Google Ads preview/testing view for **1win korea**, the visible first four organic hits are: 1win.fyi Korean signup, 1win.fyi Russian text, 1win.io, X. On a separate signed-in Korean-language normal Google search, the top five are: **1winko.kr**, 1win.fyi Korean signup, 1win.io, X, HackerOne. The two screenshots change **search mode and account state as well as language**, so the cause of the difference is not identified.
2. The Korean screenshot says **1winko.kr**, NOT **1winko.co.kr**. Both hostnames were independently readable on 2026-11-03 and served different English Korea-themed content. They must not be treated as one owned/canonical property without HTTP/canonical/ownership verification. The Search Console overlay is a separate owner-only property panel, not evidence that the first displayed competitor URL belongs to that property.
3. The visible 1win.fyi breadcrumb says **deunglog** and its snippet describes Korean signup. Public web search found a matching page at **https://1win.fyi/ko/deunglog**; the exact clicked destination is NOT established by screenshot breadcrumbs alone (attempted direct fetch returned 403). Do not silently replace this with /ko/ main page.
4. Search by intent produces different source mixes. For **1win login**, the preview has brand-domain homepages, login guides and independent articles. For **1win 후기** (Korean: reviews), all ten visible results are community, independent reputation/review and editorial content, including DC Inside, Reddit, Naver Knowledge, Trustpilot and independent articles. These are site-content/result classes; user accusations are not independently verified.
5. The Ahrefs KR Organic Keywords **Exact** export has only **three records** and ALL have exact current URL https://1win.fyi/ : 1win #1 (Oct 26); 1win korea #6 (Aug 28); 1win 공식 사이트 #2 (Aug 24). The latter two are stale relative to the new screenshots. An export created Nov 3 does not mean all vendor positions were measured Nov 3. A blank previous-position value plus vendor **New** label is not proof of new indexing.
6. The 5-year CSV has **1,827 daily samples from 2021-11-03 to 2026-11-03**, five organic keyword rank buckets, and latest 3 tracked keywords: 2 in ranks 1–3, 1 in ranks 4–10. Counts range 0–4 over this small EXACT URL keyword scope. **The historic CSV does not contain a GEO column**, so do not label all daily observations definitively South Korea. These are NOT whole-domain traffic or all language-page visibility.
7. The Ahrefs column called Current organic traffic is an estimate rather than verified GSC clicks; the 1win figure is even larger than the separately estimated search volume. No causal rankings conclusion was derived from that column.

## Why the Google screenshots cannot isolate the UI language effect

The first, third and fourth screenshots visibly include a yellow Google Ads preview/testing banner and a Russian Search UI. The second shows a Korean interface, a signed-in account and an owner-only Search Console performance card but no testing banner. Country is suggested as Korea in footers, yet exact geolocation, browser account state, query URL parameters and snapshot timestamp controls are incomplete. **Google language settings do not force a single language for results**. The Google Ads Preview tool is a separate diagnostic method that can display similar but non-equivalent search results.

Official sources:
- Google Ads preview: https://support.google.com/google-ads/answer/148778
- Search language and result selection: https://support.google.com/websearch/answer/13511324
- Search Central multilingual behavior: https://developers.google.com/search/blog/2023/09/multilingual-searches
- Owner-only GSC card: https://support.google.com/webmasters/answer/9419847
- Search Console metric semantics: https://support.google.com/webmasters/answer/7576553

**Privacy**: The signed-in screenshot contains actual owner-only Search Console performance data. Exact values and the screenshot were intentionally NOT saved in this public repository.

## Technical content observations independently supported by public page fetch

- **https://1winko.kr/**: live, English Korea-focused page; site includes a KR language alternative link pointing at another domain. This does not prove ownership of that other domain or a ranking transfer.
- **https://1winko.co.kr/**: separately live, English Korea-focused site with different structure/content; do not mistake for the visible #1 domain.
- **https://1win.fyi/ko/deunglog**: indexed web-search result identified with matching Korean registration title; a direct web page fetch was forbidden, so canonical, server response code and exact target of user's SERP click were not verified.
- Publicly accessible **https://1win.fyi/ko/** exists but is a different destination from the Korean registration URL candidate. Ranking eligibility of each URL is not shown by the narrow Ahrefs Exact root CSV.

## Key implications for Google Search reverse engineering

- Query task (website navigation vs login vs independent review) and source type must be held separately; a one-word brand popularity score cannot explain this dataset alone.
- To attribute RU-vs-KO differences to query language or interface language, use the same search mode, same account status, same country/device, near-identical timestamps and full clicked URLs. These data do not meet that criterion.
- To examine why /ko/deunglog or /ko/ ranks, obtain a **domain/subdomains-scope** Ahrefs Organic Keywords export with URL and last-observed rank date. Exact root URL gives no such coverage.
- To evaluate canonical or redirects, verify **server status and actual head tags**; Search Console Google-selected canonical requires authorized ownership.
- Brand-looking domains may be unrelated: **1winko.kr is not 1winko.co.kr**. An owner-only Search Console overlay in a screenshot does not transfer rank to a visually nearby URL.

## Derived, non-sensitive reproducibility artifacts

- KR_SCREENSHOT_SERP_020.csv: 29 manually transcribed visible organic slots across four screenshots; shortened link destinations left unverified.
- EXACT_ROOT_KR_KEYWORDS_020.csv: three Ahrefs exact-root keyword rows and their actual dates.
- EXACT_ROOT_HISTORY_MONTHLY_020.csv: monthly 2026 counts from exact-root series, no invented GEO.
- SERP_CONTEXT_PROTOCOL_020.md: design for matched conditions and controlled comparisons.

Original screenshots and unfiltered licensed CSV exports were intentionally not republished. No search manipulations, private performance data publication, new live SERP scraping or rerun of historical synthetic 187 tests.
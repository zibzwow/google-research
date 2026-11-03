# Research 019 — KR vs ID 1win: localized winners, cross-geo rankings, site diversity and technical identity

**Compiled 2026-11-03.** Real outcome data: **user-provided Ahrefs SERP exports** already normalized in Research 018. Reused exactly the same ten desktop organic URLs per KR/ID. **KR SERP capture 2026-10-28 10:44:36; ID 2026-10-31 00:09:44**. Public HTML/content checked 2026-11-03 (separate, later observation). No mobile rank samples, no independent new Google KR/ID SERP capture, no live canonical tags or HTTP status codes recovered.

## The result, not a guessed Google formula

**KR (head query `1win`)**: #1 Instagram /1win, #2 English Wikipedia /wiki/1win, #3 Facebook /1winglobal. #4 `1win.io/ko`, #5 `1win.lat/betting`, #6 `1win.io/betting`. **#7–10 four separate `1win.fyi` multilingual URLs: PT, FR, ES, RU**. Only 6 distinct hosts among 10 results. A public **Korean** `1win.fyi/ko/` exists, yet does not appear in those top 10.

**ID**: #1 `1win.fyi/indonesia/`, #2 `1win.co.tz/`, #3 Instagram, #4 Play Store listing, #5 independent Dailysports login page, #6 Uptodown, #7 `1win.io/`, #8 `1win.ng/`, #9 `1win.run/fr/`, #10 Softonic. **10 distinct hosts**. Indonesian top1 URL has Ahrefs **DR 51 / UR 5 / URL RD 1528 / 662 estimated words**. Tanzanian-oriented #2 has **DR 16 / UR 4 / URL RD 1889 / 3599 estimated words**. Counts and words are Ahrefs estimates for the exported URLs, not Google's feature values or present live text length.

**Observational lesson:** higher URL referring-domain count and longer words do not deterministically dictate the order of these two URLs. DR measures Ahrefs' domain graph, not Google's PageRank or Q*.

## Visible public site / content audit (November 3)

### 1. `1win.fyi`: template-based multilingual pages

URL examples independently opened:
- `/indonesia/` — Indonesian H1 "Main di 1win Indonesia", menu (casino/app/promo etc.), Indonesian body. It is the **ID head-query #1** in Oct 31 snapshot.
- `/ko/` — Korean H1 and main text, linked from language chooser on other localized pages. **Not KR top10** Oct 28.
- `/pt/`, `/fr/`, `/es/`, `/ru/` — Portuguese, French, Spanish, Russian main text, **the four KR #7–10 URLs**.

The pages repeat the **same broad chapter progression** across languages (casino/slots, sports betting, bonus and promo-code section, FAQ/brand information). Multiple locales repeat numerical marketing claims: **100+ providers, 11,000 games, 500% / $1,025 bonus, promo code CLUB3**. These are observed publisher claims only, **not independently verified accuracy or availability**. Repeated template does not by itself mean spam or Google duplicate-canonical: Google explicitly states multilingual main-content translations **are not duplicates** merely because sections/structure match.

**`/id/` → `/indonesia/`:** web.open observed redirect on 2026-11-03; HTTP status code was **not exposed**, and whether this redirect existed on the snapshot date is unknown.

**Research puzzle:** existence of Korean page plus appearance of four non-Korean pages is consistent with several disjoint explanations: site-diversity exception and independent page scoring, page-link patterns, indexing/canonical selection, language-variant selection, or SERP/vender snapshot anomalies. We **did not** directly inspect raw `rel=canonical`, `hreflang`, rendered head HTML or Google-selected canonical. No causal answer yet.

Sources: https://1win.fyi/indonesia/ , https://1win.fyi/ko/ , https://1win.fyi/pt/ , https://1win.fyi/fr/ , https://1win.fyi/es/ , https://1win.fyi/ru/ , https://1win.fyi/id/ .

### 2. `1win.co.tz`: Tanzania English page #2 ID

Site homepage has H1 "1Win Tanzania", an English-language, Tanzania-specific main body with local TZS amounts, FAQ/bonuses, registration and support sections. The top header publicly links to **15 different region-looking brand domains** (exact host list is visible in the web page). They include `1-win.cm`, `1-win.ci`, `1-win.net.br`, `1win-bet.am`, `1-win.com.mx`, `1win.tj`, `1win.ge`, `1-win.ng`; **`1-win.ng` and `1win.ng` are NOT the same domain**. A cross-site navigation cluster is documented; it is **not** evidence Google counted its links or that every site has the same owner.

What it does NOT establish:
- No Indonesian homepage or `/id/` main-body targeting found in the visible homepage extracted content;
- No proof of first-party brand ownership; the page calls itself official but we do not accept that claim automatically;
- No verified historical 301/canonical chain, Wayback snapshots or Googlebot discovered link dates;
- No explanation of why Indonesia #2 despite Tanzania topical framing.

In the homepage there are internally inconsistent publisher amounts across sections (e.g. minimum deposit reported as TZS 1,000 in the opening fact table and 300 TZS later; bonus amounts vary). These are **editorial consistency issues**, not measured lowQuality/Q* or Google spam penalty.

Source: https://1win.co.tz/ .

### 3. `1win.io`: two KR URLs, one ID root

The Ahrefs KR snapshot has `/ko` at #4 and `/betting` at #6. The ID snapshot has `/` at #7. Public HTML text fetch for these three URLs did not yield readable body contents; **this is an access limitation, not a 404 or proof of blank content**. Search-result titles identify apparent Korean route and English crypto betting products, but no actual lang/canonical/redirect has been independently verified.

Source URLs: https://1win.io/ko , https://1win.io/betting , https://1win.io/ .

### 4. Social, encyclopedia, and independent review

KR top3: social profile, Wikipedia, social profile. Instagram denied independent fetched content (HTTP 429), Wikipedia page was independently readable and contains content neutrality/coverage warnings, Facebook page was not independently evaluated. None of this reveals the proprietary influence of popularity P*, Q*, anchors or site diversity.

ID #5 Dailysports has independent login/registration guide (updated 2026-10-23 per page). It fulfills a distinct *login help* user task, but ranking for the one-token head query doesn't tell how many searchers have that intent.

Sources: https://en.wikipedia.org/wiki/1win , https://dailysports.net/bookmakers/1win/login/ .

### 5. Own-site redirect: `1win.kr` to `1winko.co.kr`

On November 3, public web open showed **`https://1win.kr/` redirects to `https://1winko.co.kr/`**. Current 1winko.co.kr content is an **English** long-form page with Korea/KRW information. Neither URL is in KR top10 as of Oct 28. A live **November** redirect may be newer than the **October** Ahrefs snapshot, so do not infer it was active at snapshot time. Web fetch did not establish 301 versus 302, nor Google-selected canonical.

Sources: https://1win.kr/ , https://1winko.co.kr/ .

## Counterexamples and quantitative patterns

| Question | KR | ID | What is justified |
|---|---|---|---|
| Distinct hosts / organic URLs | 6 / 10 | 10 / 10 | Source concentration differs |
| First ranked brand-themed URL | rank 4 (1win.io/ko) | rank 1 (1win.fyi/indonesia/) | Query result source type differs |
| Social and encyclopedia in top3 | 3 / 3 | 1 / 3 | Authority/source-type composition differs |
| Same-host 1win.fyi top10 listings | 4 | 1 | Google site diversity exceptions may be relevant |
| Ahrefs URL RD for ID head top1/2 | N/A | 1528 vs 1889 | Raw RD not deterministic order |
| Ahrefs words ID head top1/2 | N/A | 662 vs 3599 | Longer is not deterministic order |
| Local-language candidate absent in top10 | fyi/ko not listed despite public page | fyi/indonesia ranked #1 | Do not infer KO page is not indexed |

### Rank correlations — optional, descriptive only

From **20 URL results total** we calculated Spearman rank vs Ahrefs DR:
- KR: **rho −0.397**, n=10, two-sided unadjusted p≈0.257.
- ID: **rho −0.219**, n=10, p≈0.544.

Spearman rank vs *URL referring domains*:
- KR: **rho +0.152**, n=10.
- ID: **rho −0.583**, n=9 with one missing URL referring-domain field.

These numbers are highly unstable and biased: heterogeneous sources (Instagram, Wikipedia, brand sites, app listings), ranking-selection effects, DR duplicated across URLs from a host, many ties, and one missing URL RD. They **are not evidence** of any accepted-link PageRank factor magnitude, nor causal impact, and should not be used to choose a ranking formula. If in doubt, use qualitative matched-pair comparisons instead.

## Highest-priority hypotheses (NOT conclusions)

- H19-01 **Exception to usual site-diversity limit:** Google's public guide says usually ≤2 top web pages from a site, with relevance-based exceptions. The KR Ahrefs snapshot contains four distinct `1win.fyi` URLs. Need fresh directly verified Google SERP to separate a consistent exceptional composition from vendor artifact.
- H19-02 **Language and ccTLD are not hard gates** for the ambiguous head brand. Need same-date mobile/desktop queries `1win`, `1win korea`, `1win indonesia`, local-script and navigational variants to test the query-intent interaction.
- H19-03 **Link magnitude alone insufficient:** ID #1 fyi has fewer URL RDs than #2 co.tz in these snapshots, even though its DR is greater. Need accepted-link context, source quality, actual canonical mappings and independently dated link histories, not a DR-to-Q* regression.
- H19-04 **Main text length alone insufficient:** ID #1 has far fewer Ahrefs estimated words than ID #2. Check true content usefulness, wording and page-intent rather than padding.
- H19-05 **KO page eligibility/source choice:** Korean fyi page is publicly readable but not in snapshot top10; absent Google URL Inspection means not possible to distinguish canonical, indexability, site diversity or document relevance.
- H19-06 **Cross-link network:** co.tz publicly presents 15 geo links. Whether they add discovery or scoring is unknown; don't assume positive Google acceptance.
- H19-07 **Redirect timing:** own `1win.kr` redirect visible November 3; compare with Oct 28 after obtaining verified server historical logs or GSC; do not label it a causal explanation.

See `RANKING_HYPOTHESES_019.csv`.

## Google primary documents that constrain interpretation

- [Site diversity system](https://developers.google.com/search/docs/appearance/ranking-systems-guide): generally no more than 2 results per site, **explicit exceptions**.
- [Localized versions/hreflang](https://developers.google.com/search/docs/specialty/international/localized-versions): Google can discover language variants without hreflang; annotations help choose most appropriate; language detection based on content, not merely HTML lang.
- [Canonicalization](https://developers.google.com/search/docs/crawling-indexing/canonicalization): translations of main body are not considered duplicates merely because page templates look similar; selected canonical not necessarily declared canonical.
- [Managing multilingual sites](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites): local destination signals are conditional; ccTLD and language are not infallible hard gates.
- [Google canonical best practices](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls): hreflang pairs and canonical localization should be coherent.

## What remains unknown and explicitly NOT verified

1. Exact live HTTP response status codes, redirect chain hops and historical 301/302 from all competitors.
2. HTML head `rel=canonical`, `hreflang` reciprocity and their Google-selected canonicals.
3. True historical changes of competitor domains via archived snapshots; **no verified timestamped Wayback records** obtained.
4. Owner/operator authentication of each brand-looking domain and app listing.
5. Mobile Google rankings; Ahrefs device columns in R018 were search-demand distribution.
6. 2026 Google T*, Q*, PageRank, Navboost, Chrome P* or spam/demotion numeric scores.
7. Any causal explanation of KR/ID rank order or future Google rank outcomes.

**Do not fabricate technical headers, canonical/hreflang, Wayback chronology, published scores or ownership from a readable marketing site.** Public web extraction limitations must be recorded as 'not verified', not as 'missing metadata'.

## Operational next step, no new access required yet

Prioritize the **KR ko-fyi missing-in-top10 contrast** and the **ID fyi-vs-co.tz matched comparison**. A genuinely useful follow-up would add one consistent *same-country, same-device, same-day* sample of query variants, not more domain-level vendor scores. Independently verify active canonical/hreflang from source HTML or property GSC (if authorized), and compare URL-level backlinks with full quality/context rather than RD alone.

No user site changes were executed. `1win.kr` and `1winko.co.kr` live observations were used for timing context only, not treated as competitor evidence on the Oct 28 ranking snapshot.

## Artifacts

- `RESEARCH_NOTE_019_KR_ID_COMPETITORS.md` — full analysis.
- `KR_ID_RANKING_COMPARISON_019.csv` — 20 rank rows derived directly from R018, annotated with current extraction access and no hidden guesses.
- `KR_ID_PUBLIC_SITE_AUDIT_019.csv` — 17 independently classified page/URL check records, including redirects **without fabricated HTTP status codes**.
- `RANKING_HYPOTHESES_019.csv` — 9 falsifiable candidate explanations with needed discriminants.
- `ROADMAP_SEO_v13.md` — next research decisions.
- `RESEARCH_ATLAS_v2.7.md` — evidence atlas appendix.

**Research 019 is a public-facing desk audit and cross-sectional quantitative analysis, not a field experiment. Old 187 local synthetic unit tests not rerun.**

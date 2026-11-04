# R043 — Google Page Experience versus indexability, Core Web Vitals field metrics, mobile-first indexing and JavaScript accessibility

**Research date:** 2026-11-04. **User scope:** Classic Google Web organic SEO; **AI Overviews / AI Mode R042 moved to deferred backlog**, not completed, not in active plan. **No additional user/company SEO metrics, private sites, GSC connections or site deployments used.**
**Prior work:** [R030 diagnostic framework](RESEARCH_NOTE_030_UNIFIED_DIAGNOSTIC_FRAMEWORK.md), [R032 instrument and privacy](RESEARCH_NOTE_032_VENDOR_OBSERVATIONAL_AUDIT.md), [R037 language/GEO](RESEARCH_NOTE_037_MULTILINGUAL_GEO_SERVING.md), [R038 content value](RESEARCH_NOTE_038_CONTENT_ORIGINALITY_VALUE.md), [R039 SERP surfaces](RESEARCH_NOTE_039_SERP_COMPOSITION_SOURCE_TYPES.md), [R040 asynchronous clocks](RESEARCH_NOTE_040_ASYNCHRONOUS_SIGNAL_CLOCKS.md).

## Executive: four mechanisms that are easy to conflate

**A. Eligibility and information access.** Google must be able to fetch/understand the mobile document, follow links and see meaningful content. Missing server HTML and failing JS rendering can cause **non-indexed/incompletely understood content**. This is NOT a small page experience ranking reward. Google content discovery, mobile-first and link guidance provide direct support.

**B. CWV page experience contribution.** Google explicitly says **Core Web Vitals are used by its ranking systems** and there is **no single page experience signal**. Relevance and high content utility still dominate; great field metrics do not guarantee top positions or imply a published numerical score. Google says **other page-experience aspects beyond CWV do not directly help rank higher** though they can make the page satisfying and/or accessible. [Page Experience](https://developers.google.com/search/docs/appearance/page-experience).

**C. Presentation, action and conversion.** Age gates, intrusive app prompts and visual instability can obstruct both users and content processing. Non-intrusive design may help usability and conversion without necessarily changing the Google organic score. Traffic-to-conversion is distinct from query rank, and we have no user analytics for a measured effect.

**D. Instrumentation:** Chrome user experience data (CrUX, 28-day p75, URL/origin groups), PageSpeed Insights (field+lab), Lighthouse synthetic test, GSC indexed URL and CWV report grouped pages are distinct instruments, not a direct view of Google's proprietary ranking coefficient.

**Biggest newly dated discovery:** Google Search Central [March 31 2026 crawler blog, corrected October 29](https://developers.google.com/search/blog/2026/03/crawler-blog-post) says normal Googlebot fetches **up to 2 MB per URL including HTTP response headers** (PDF 64 MB). Bytes past this cutoff are ignored by indexing and WRS; referenced separate JavaScript/CSS each has **its own** independent cap. The blog warns massive inline base64 images/JS/CSS or too-large nav could place real body/meta content beyond fetched bytes. Not a 2MB ranking penalty.

## 1. How large are CWV metrics, and what are the *actual* thresholds?

| Metric | What it describes | Good at field p75 | Needs improvement | Poor |
|---|---|---:|---:|---:|
| **Largest Contentful Paint (LCP)** | loading of largest visible content | ≤2.5 s | (2.5,4.0] s | >4.0 s |
| **Interaction to Next Paint (INP)** | interaction responsiveness | ≤200 ms | (200,500] ms | >500 ms |
| **Cumulative Layout Shift (CLS)** | unexpected layout movement | ≤0.1 | (0.1,0.25] | >0.25 |

Official [Core Web Vitals for Search](https://developers.google.com/search/docs/appearance/core-web-vitals) and [75th percentile thresholds](https://web.dev/articles/defining-core-web-vitals-thresholds). Google announced [INP replaced FID on **2024-03-12**](https://developers.google.com/search/blog/2023/05/introducing-inp). A 2023 FID threshold is **obsolete** as a current CWV definition. Using current Google PageSpeed Lighthouse as a proxy for all country/device real users is inappropriate.

**Critical boundary:** Being at p75 good is a **performance classification**, not a Google Search score unit, no official CWV query-conditioned weighting or ranking multiplier is disclosed. Do not propose a conversion `0.5 seconds LCP improvement = X rank positions`.

## 2. Field vs lab: many SEO dashboards silently mix different units

### CrUX / PageSpeed Insights / Lighthouse

Chrome's [CrUX Tools methodology](https://developer.chrome.com/docs/crux/methodology/tools) states PageSpeed Insights field CrUX and CrUX API typically use **previous 28-day rolling samples**, with CrUX API refreshed daily. [Google PSI/CrUX codelab](https://developers.google.com/codelabs/chrome-web-vitals-psi-crux) distinguishes **real-user CrUX** from **synthetic lab Lighthouse**. One fast Lighthouse test does not rewrite the prior 28 days of real users or imply new CWV group status next day.

Chrome [threshold methodology](https://web.dev/articles/defining-core-web-vitals-thresholds) defines good/needs/poor classifications at **p75 across visits**, not average of speed scores or one URL observation.

### Search Console Core Web Vitals report

Google's [GSC CWV Help](https://support.google.com/webmasters/answer/9205520):
- Groups **similar indexed URLs** on a device; a group status is determined by the **worst** available metric.
- Only URLs with sufficient eligible data appear, with **minimum data privacy thresholds**. A new/low-traffic site can show **No data available**, which is **not good, bad, zero or not-indexed proof**.
- Field data assigned to **actual URL**, **not selected canonical** unlike most other Search Console reports. A URL parameter distinction may differ from PageSpeed Insights, which normalizes away URL parameters.
- Data mixes visits from **many countries**. One globally aggregated mobile p75 number doesn't establish user experience specifically for Korean or Indonesian searchers; device class and geography are confounds.
- An origin group may aggregate when URL groups lack sufficient data.

**Method:** A change in GSC CWV report at `t` is neither exact day of page speed fix nor date of a Google ranking recomputation (R040). The 28-day window is a **reporting period**, not an SEO update clock.

## 3. Mobile-first indexing is a content source, not just a cosmetic UX bonus

[Google Mobile-first Indexing Best Practices](https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing) says the **smartphone-crawled version** supplies content for Search **indexing and ranking**. [Final 2024 switch announcement](https://developers.google.com/search/blog/2024/06/mobile-indexing-vlast-final-final.doc) says as of July 5, 2024 Google Search would use Googlebot Smartphone for remaining Search-indexed sites; desktop crawler may remain for certain non-Web clients such as product listings and jobs.

For an organic site, the **content, links, robots, headings, canonical/metatags, images alt and structured data** should be available in mobile rendering. Responsive layout is recommended. If desktop has the full body but mobile serves only an app prompt or truncated content, indexing may lose relevance even with good CWV. The mobile/desktop **layout can differ**, including accordions, without requiring pixel-identical documents. The crucial issue is **substantively equivalent primary information and metadata**.

Google explicitly cautions: **don't require clicking, swiping or typing to load main content** — Googlebot does not necessarily interact. Accordions with content already in DOM are different from deferred click-to-fetch. Check not just visible layout but mobile **rendered document/DOM** and crawlable links.

The absence of a separate legacy Mobile Usability report after 2023 does not mean Google stopped mobile-first indexing or that mobile content parity is unimportant.

## 4. JavaScript: Google renders it, but JS remains a dependency and a temporal clock

[Google JS SEO basics](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics) documents **crawl → render → index** and an evergreen Chromium Web Rendering Service. Google parses server HTML for links, renders JavaScript and parses the rendered HTML. It is false that **all** JavaScript content is invisible. However a broken JS request, gated state, blocked script, rendering error or inaccurate cached bundle can prevent content appearing. Google recommends **SSR/pre-rendering** when feasible, because it simplifies speed and crawler compatibility. A **static HTML site gets no official automatic ranking bonus just for the framework**.

[Google JS troubleshooting](https://developers.google.com/search/docs/crawling-indexing/javascript/fix-search-javascript) describes:
- **Stateless WRS**: localStorage, sessionStorage and cookies reset between page loads.
- HTTP-based content fetching necessary: WebSockets/WebRTC not dependable for critical crawler content.
- Some permissions/API features unavailable; user camera/local user state must never be prerequisite for reading basic informational content.
- WRS may cache JS/CSS aggressively; **fingerprinted asset URLs** help it obtain updated resources.
- Use GSC URL Inspection rendered HTML / Rich Results Test to investigate (owner evidence is not provided now).

[Google Link Best Practices](https://developers.google.com/search/docs/crawling-indexing/links-crawlable) says **`<a href="/page">` is crawlable**, while buttons/onclick-only or empty `<a>` may fail link extraction. JavaScript-inserted `<a href>` can be parsed after rendering; **not all JS-generated links are forbidden**. For dynamic websites and static site generators, preserving real internal `href` and meaningful anchor text matters for discovery and relevance, independently of CWV.

## 5. Googlebot's 2 MB content boundary, dated carefully

[2026 Googlebot bytes article](https://developers.google.com/search/blog/2026/03/crawler-blog-post) and official 2026-10-29 correction:

- Standard Googlebot: fetch maximum **2 MB per individual URL, including HTTP **response** headers**; PDFs have an independent 64 MB limit.
- When HTML exceeds this limit, it is **not automatically rejected**. Only the first 2 MB are given to the Search indexing pipeline and WRS, leaving the remainder unseen.
- Separate JS/CSS resources have their own fetch caps and don't all share one 2MB total page limit.
- Large inline embedded images, scripts, style blocks or huge navigation may push `<title>`, canonical, structured data, core text or links after cutoff. Put essential metadata/content high enough and keep main HTML lean.
- This limit may change; article warns explicitly. **2MB is not a Search rank penalty threshold or a claim every file >2MB is bad**.

For quick static HTML projects, this is more important than whether PageSpeed reports 92 or 98: a cutoff that hides the main body is **discovery/indexing failure risk**, not a small speed issue. Many real pages remain far below 2MB, so don't claim it affects any actual owned site without measuring.

## 6. UX and legally necessary interstitials — distinguish content access from policy compliance

[Google Interstitials and Dialogs guidance](https://developers.google.com/search/docs/appearance/avoid-intrusive-interstitials):
- Fullscreen promotional app-install prompts and overlays obscuring content can harm comprehension by Google and frustrate users.
- A **mandatory** age gate (explicitly illustrated with a **casino**) is **exempt** from the generic intrusive-interstitial guidance.
- Google recommends preserving underlying crawled content, using an overlay rather than redirecting *every URL* to a separate `/age` URL. Redirecting every URL to age check can cause Google to index only that page.
- Google says to allow Googlebot access without triggering mandatory age gate where possible by verifying crawler requests. This is a technical Search accessibility pattern, **not permission to remove legally required verification for real people**.
- Legal/regulatory requirements take precedence; do not offer cloaking or bypass tactics based solely on SEO.

**Not a single "popup penalty":** legal-age checks, aggressive ad overlays, CLS from inserted UI and ordinary user conversion are different risks. Page Experience FAQ says UX aspects *beyond CWV* don't independently confer a guaranteed organic rank boost. Their impact on actual availability/indexing remains significant.

## 7. CWV engineering priorities when the URL is already indexed correctly

Real-user performance optimization is valuable, but treat the SEO impact as *possible*, not mechanical:
- [LCP optimization](https://web.dev/articles/optimize-lcp): avoid lazy-loading largest hero; discover hero/main image early in initial HTML or use appropriate preload. Responsive image sizes and compression can reduce transfer.
- [INP optimization](https://web.dev/articles/optimize-inp): limit main-thread blocking tasks, heavy event listeners, third-party JS and long synchronous handlers.
- [CLS optimization](https://web.dev/articles/optimize-cls): reserve dimensions/aspect ratios for images, banners, embeds, iframes and ads to prevent late layout jumping.
- CDN caching, response/asset weight and mobile device conditions can change the *real* field metrics, even when local desktop Chrome lab tests look fast.

**Important counterexample:** An extremely fast blank/low-value landing page may still be a poor answer to a brand query, whereas a slower page can remain most relevant. Google explicitly prioritizes helping users find relevant content even if page experience is less ideal.

## 8. Independent SEO A/B evidence (and why it does not reveal CWV rank weight)

[SearchPilot 2025-12-19 retrospective](https://www.searchpilot.com/resources/case-studies/a-look-back-at-the-most-surprising-tests-of-2025) describes a controlled split test removing a carousel of expert review videos from branded e-commerce product listing pages. **Organic traffic rose 4.1% (statistically significant)** for that template. A similar removal on class-based product listing pages was **inconclusive**.

The vendor interpreted heavy embedded video as possible page speed / CLS burden, but the test **changed actual media content**, layout and possibly page relevance too. The intervention did not independently fix just LCP, INP or CLS and report exact Google score changes. Therefore **4.1% is not a general CWV SEO gain**, cannot be extrapolated to single-brand satellite networks, and doesn't mean video is bad. CRO impact also not measured.

## 9. Applied theory for page generators and technically simple commercial sites

**This is a public-source design checklist, not a review of any specific user file.**

**P0 — Fix Search accessibility / identity first.**
- Full mobile primary body, headings/title/meta/canonical and genuine internal anchors in server HTML or consistently rendered Google-visible HTML.
- Googlebot Smartphone can fetch resources; no mobile noindex discrepancy, no click-to-load primary content; no reliance on localStorage, cookies, WebSockets for core content.
- Avoid accidental truncation beyond 2MB per Googlebot URL; verify server responses/content order. Check required legal age gates don't redirect *every* URL away from its own content.

**P1 — Reduce crawl/render fragility.**
- Static HTML or SSR for basic information where practical; asset cache fingerprinting, no broken CSS/JS blocking WRS, stable URLs and redirect/canonical identity.
- Real `<a href>` for internal links, not button-only links; use buttons for actual actions and links for navigation.
- No evidence Google has a framework-based preference for static generator over WordPress, MODX or another platform *conditional on identical user-visible content and technical state*.

**P2 — User field performance.**
- Investigate **poor GSC/CrUX p75** LCP/INP/CLS by device and relevant page group. Preserve content utility while optimizing assets, event handlers and layout slots.
- Avoid substituting Lighthouse single-run score for a site-specific CWV SEO effect.

**P3 — Cosmetic Lighthouse optimization.**
- Ranking gain from 90→100 score alone is unsupported; useful only after functional, index and field issues addressed.

[13-row source-scoped priorities](SEO_TECHNICAL_PRIORITY_043.csv), [20 case matrix](MOBILE_RENDERING_CASES_043.csv), [20 hypotheses](HYPOTHESIS_MATRIX_043.csv).

## 10. What we cannot know from theory alone

- Actual Core Web Vitals **rank coefficients**, thresholds used internally (not necessarily identical to published UX good cutoffs), query/device weighting and Google site-level aggregation.
- Whether page-specific performance fixes cause ranking changes in a specific market versus content/competition/intent noise. No clean empirical user data now.
- How Google updates quality and technical CWV features asynchronously; **CrUX 28-day window is NOT Google ranker refresh clock** (R040).
- WRS exact queue and failure rate for specific dynamically generated website without owner inspection.
- Whether a specific generated HTML payload crosses fetch cutoff (must measure real byte responses).
- Independent true conversion impact of an app install prompt or legal age gate.

## Evidence policy

A = Google Search Central primary docs; A Chrome = Chrome/web.dev/CrUX first-party technical docs; D vendor = SearchPilot one controlled retail outcome (not Google ranker internals); M = carefully bounded engineering inference.

**This research does not use AI Search.** R042 marked **deferred/removed from active queue** and not completed. Next active stage **R044 — comprehensive cross-audit of R001–R043**. All new empirical work R032 Phase B remains paused.

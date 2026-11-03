# Research 039 — SERP composition, source types, surface eligibility and position accounting

**Date:** 2026-11-03. **Status:** document-forensic theory; **not a reverse engineered 2026 serving algorithm**. No new user uploads, actual site tests, private GSC, or fresh vendor SERP calls.  
**Prior art:** [R017](RESEARCH_NOTE_017_BRAND_INTENT_SOURCE_TYPE.md), [R019](RESEARCH_NOTE_019_KR_ID_COMPETITORS.md), [R027](RESEARCH_NOTE_027_CANONICAL_SERVING_IDENTITY.md), [R030](RESEARCH_NOTE_030_UNIFIED_DIAGNOSTIC_FRAMEWORK.md), [R032](RESEARCH_NOTE_032_VENDOR_OBSERVATIONAL_AUDIT.md), [R036](RESEARCH_NOTE_036_BRAND_NAVIGATIONAL_SITE_IDENTITY.md), [R038](RESEARCH_NOTE_038_CONTENT_ORIGINALITY_VALUE.md).

## 1. Findings beyond R017: a result is not one URL, one rank and one click opportunity

**Main new insight:** separate **resource/source type**, **ranked document**, **SERP parent element**, **child links**, **surface/mode**, **display/visual treatment**, **user interaction**, and **metric definition**. One domain can occupy several visible places, several links can occupy one result-element position, and a visible question/refinement can count differently from an organic result.

Google introduced [Universal Search in 2007](https://blog.google/products-and-platforms/products/search/25-biggest-google-search-updates/) to blend verticals where helpful. Google's current [Visual Elements Gallery](https://developers.google.com/search/docs/appearance/visual-elements-gallery) distinguishes text/rich/image/video and exploration features. These are confirmed *product categories*, not disclosure of internal algorithmic “one forum + one app + one commercial” quotas.

**Site Diversity** [ranking systems guide](https://developers.google.com/search/docs/appearance/ranking-systems-guide) normally attempts two results from one site in upper SERP, but explicitly allows more, and normally groups root+subdomains with exceptions. **Featured snippet deduplication** means the same web page elevated as snippet generally isn't repeated in ordinary results on the first page. These are two **serving constraints** that can alter observed listings without a measurable decrement of the URL's core relevance score.

Google's [featured-snippet help](https://developers.google.com/search/docs/appearance/featured-snippets) says snippets are selected automatically; publisher cannot tag a page to force snippet placement. A People Also Ask feature combines *query exploration* with actual linked snippets after expansion. The [GSC position and impression definition](https://support.google.com/webmasters/answer/7042828) says those compound elements have their own impression and position logic.

## 2. Four axes of competition — analytic model, NOT disclosed Google stages

| Axis | Distinguish | Why it matters |
|---|---|---|
| **Query task** | navigation, compare, learn, social opinion, install, find video, local or new news | A one-token brand request can have multiple legitimate tasks |
| **Source/document** | genuine first-party page, independent editorial, real UGC forum, social/video post, app listing, encyclopedia, news | Source type describes what document is, not a numeric Q* factor |
| **Presentation surface** | Web blue link, featured snippet, question group, Top Stories, image/video carousel, Knowledge Panel, AI Overview, AI Mode | The same source can qualify for several features; each has rules |
| **Visibility accounting** | ranked element, child link, Google impression, click to publisher, CTR, pixels, above fold | A “position 2” does not imply one unique document or equal exposure |

Hypothetical explanation of mixed brand SERP: a user may seek official website, overview of organization, a video demonstration and community answers. Showing varied sources may cover potential intents. **But no Google document gives fixed source-type “slot” limits**, so do not describe actual SERPs as quota-based by platform.

The independent xQuAD [WWW 2010 paper](https://eprints.gla.ac.uk/44363/) illustrates how a general retrieval model can trade relevance against *aspects not yet represented*. A 2022 [information retrieval fairness/diversification study](https://link.springer.com/article/10.1007/s10791-021-09399-z) likewise builds on maximizing distinct subtopic/source coverage. These are **non-Google academic models** and do not show that Google deploys xQuAD or a particular formula.

## 3. The authoritative Google Search Console position semantics

[Google Search Console official Help](https://support.google.com/webmasters/answer/7042828) directly says:

- Each search result **element** occupies one position; child links generally inherit the parent's position. Exceptions exist for list/detail features.
- **AI Overview** occupies **one** search-results position, **all its links assigned that same position**. This is not an ordinal topN of blue links.
- **AI Mode** generally uses Search result position rules and a **follow-up counts as a new query**.
- **Ads occupy no organic position**. Pure query-refinement widgets with no external/non-refinement links may also occupy **no search position**.
- **PAA** external link *impression* can depend on the question being expanded; *expanding alone does not count as an external click*.
- **Property-level position** is the highest position of its links for that impression/query; multiple property URLs may appear further down without being reflected as additional positions in the property average.
- **Property-level and URL-level impressions differ**. One card with five URLs can be a single property impression but five page impressions (subject to report grouping).
- A carousel can include many pages at one position, and pages with no visible/expanded exposure may have no counted impression.

### Relation to the historical R032 sample — do not overstate

Prior R032 privately analyzed a 2026-10-29 PH Ahrefs vendor SERP: **14 rows (10 Organic, 4 People Also Ask at numeric position 2); Organic positions 1,3–11**. Those are **vendor file row types and positions**, not GSC values and not 14 independent Google organic positions. R039 did **not** reopen the raw user file. It uses the previously published anonymous aggregate in [R032](RESEARCH_NOTE_032_VENDOR_OBSERVATIONAL_AUDIT.md).

**Practical schema**: record (sample_time, query, country, device, language, mode, result_surface, parent_element_id, child_link_id, result_type, external_url, same_host, vendor_ordinal, provider_position, GSC grouping/impression/click), with unavailable fields null. Do not replace null by zero or assume GSC and vendors share semantics.

## 4. 2026 Google Search measurement expansion (new sources unavailable to older R017)

- **2026-06-03**: [separate generative AI performance reporting](https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports) launched; Google updated post says **rollout to all sites worldwide by 2026-08-31**. Reports summarize *impressions, URLs, countries, devices, dates* of AI Overview/AI Mode and generative Discover appearances. Overall totals also include these impressions. This is not yet evidence of full query-level AI click/position feature reporting.
- **2026-07-07**: Google launched [Search Console platform properties](https://developers.google.com/search/blog/2026/07/search-console-social-video-platforms) for authorized **Instagram, TikTok, X and YouTube** accounts, supporting query/post-level clicks and impressions on Search and Discover, gradual rollout. Their visibility is a separately measurable surface, **not evidence of a mandatory social source quota or social ranking bonus**.
- **2026-09-24**: [multimodal filter](https://developers.google.com/search/blog/2026/09/web-multimodal-in-sc) for Lens, Circle to Search, image uploads and Chrome image search within Search Console Search and AI performance reports. Treat *input modality* separate from typed Web queries.
- **2026-04-30**: [Preferred Sources went global across supported languages](https://blog.google/products-and-platforms/products/search/preferred-sources-language-expansion/). Verified [publisher docs](https://developers.google.com/search/docs/appearance/preferred-sources) say user-selected publishers are more likely to appear in **Top Stories**, can be highlighted in AI features, and the selection identity is **domain/subdomain**, not URL subfolder. This is **documented user-contextual presentation**, not universal “brand authority”.

**Temporal caveat:** Google's [older AI features page](https://developers.google.com/search/docs/appearance/ai-features) describes AI traffic included under Web totals. The 2026 **new dedicated report does not negate that inclusion**; it supplies an additional feature-specific view.

## 5. Eligibility constraints make source types different without an unpublished platform score

- Authentic forum discussions and profiles can become eligible for certain [Discussion and Forums rich features](https://developers.google.com/search/blog/2023/11/discussion-and-profile-markup), with current [DiscussionForumPosting guidelines](https://developers.google.com/search/docs/appearance/structured-data/discussion-forum): markup **only real UGC**, not publisher-authored articles with comments. Markup is **not a guarantee of appearance**.
- [Video mode 2023 change](https://developers.google.com/search/blog/2023/12/video-is-the-main-content) requires video to be the page's **main content**. The [video guidance](https://developers.google.com/search/docs/appearance/video) lists distinct Web, Video, Image and Discover surfaces. An article embedding a supplementary video does not thereby earn a Video-tab result.
- [Featured snippet selection](https://developers.google.com/search/docs/appearance/featured-snippets) is automatic, can show from regular webpage; it isn't a rank earned by applying a special tag.
- [June 12 2025 structured-data simplification](https://developers.google.com/search/blog/2025/06/simplifying-search-results): Google explicitly stated retirement of low-use rich-result visual enhancements **would not affect page ranking**. This is unusually direct evidence that *display appearance can change while ranking stays the same*. Visible CTR may change for reasons independent of the hidden document score.

These are **feature eligibility rules**, not a disclosed universal funnel ordering. For mixed SERPs, web/social/news/UGC/video pages may also compete as ordinary text links; a platform URL is not automatically in a reserved slot.

## 6. Does a new SERP feature change clicks? Independent evidence and limitations

[Pew Research Center, 2025-07-22](https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/) measured browsing behavior of **900 consenting US adults in March 2025** and recreated first-page SERPs in April 2025. For visits with an AI summary, a traditional link was clicked in **8%** of visits; without an AI summary, **15%**; AI-cited links were followed in **1%** of AI-summary visits. Findings show **observational association** between feature environment and users' next navigation, not randomized assignment to AIO. Query topic, length, underlying intent and the **March/April observation mismatch** confound causal interpretation. The sample cannot be generalized as an exact CTR for Korean, Indonesian or 2026 one-word brand heads.

Thus "CTR dropped" can mean user attention moved to another feature or fewer clicks occurred, without asserting that **Navboost** or Q* decreased. For a specific indexed URL, relative rank may be stable while pixels below fold and organic referrals change.

## 7. Measurement model to add to R030 (without falsely claiming Google internals)

A correct longitudinal report should keep these distinct:

1. **Ranked document / chosen canonical** (owner-only if Google-selected).
2. **Source type** (human-coded classification: first party / social / forum / app / encyclopedia / editorial / other; often ambiguous).
3. **Result surface and parent-child grouping** (blue link vs compound feature vs refinement).
4. **GSC metrics with their exact grouping and denominator** (query, page, property, search type/mode, date).
5. **Viewer context** (country, language, device, user sign-in and *preferred sources*, only if known).
6. **Result exposure** (scroll into view/expanded when necessary; vendor usually can't verify).
7. **Search modality** (typed keyword, Lens/image, AI Mode follow-up).
8. **Provider time** (real measurement timestamp, not just vendor export date).

**Stopping rule:** if only a vendor screenshot/flat rows exist and the surface shape cannot be reconstructed, label an ordinal or position **instrument-defined**, **not** “Google exact organic rank” and **do not** infer candidate-scoring system.

## 8. Questions for theoretical successor R040 and R042

- Is the SERP mix driven by explicit vertical quotas, candidate quality, coverage of latent query intents or historical user interactions? **Public evidence cannot distinguish their relative roles.**
- Are source selection and ordering independent operations, or part of a jointly trained reranker? Unknown production architecture.
- Are some brands recognized as an entity and highlighted by Knowledge Panels for some contexts while ordinary web-ranking position stays unchanged? Confirmed independent display features, mapping to rank unknown.
- Do 2026 feature-specific GSC reports expose enough metrics to separate a CTR drop from source displacement? Published fields don't claim complete per-result interventional counterfactuals.
- How do changes in Preferred Sources, localization and device interact with Site Diversity? No fixed weights or cross-system ordering available.
- How long does it take for deprecating a SERP feature to appear in analytics? No universal clock.

### Deliverables

[Evidence register](EVIDENCE_REGISTER_039.csv) · [18-surface taxonomy](SERP_SURFACE_TAXONOMY_039.csv) · [22 measurement traps](SERP_MEASUREMENT_TRAPS_039.csv) · [16 hypotheses](HYPOTHESIS_MATRIX_039.csv) · [Wiki](wiki/SERP_SOURCE_MIX_039.md).

**No new private user material accessed; earlier R032 historical aggregation only. No on-site edits and no current 2026 Google internal SERP-slot formula obtained.**

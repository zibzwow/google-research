# Research 024 — Query Understanding, QBST, Candidate Retrieval and Canonical Identity

**Research date: 2026-11-03. Status: completed open-source architecture audit**, not a reconstruction of live 2026 Google Web Search source code. No user-specific Ahrefs, GSC or domain performance data used.

## Executive findings

**New strongest evidence:** The **August 5 2024 US v. Google court opinion**, factual findings **30–31**, describes Google/Web Search as a **multi-stage candidate funnel**: query spelling/synonyms and multi-word interpretation, candidate retrieval narrowing an extremely large set to **tens of thousands**, then selecting a much smaller set (**hundreds**) for more detailed ranking, and presenting roughly top 10. These are **order-of-magnitude descriptions in 2024 testimony**, not a list of hard live 2026 Google stage-size constants or necessarily a sequential code call graph.

**Second new finding:** The court separately (finding **95**) identifies **QBST** as a memorization signal of terms and word pairs that *should be prominent in relevant documents*, with example **"1600 Pennsylvania Avenue" ↔ "White House"**. Thus QBST is **not simply exact keyword density** or directly established as a fixed candidate-retrieval gate. QBST and query rewriting/expansion are **different evidentiary concepts**; the court does not reveal whether QBST runs in retrieval, an initial relevance scorer or multiple stages.

**Third new finding:** Google's up-to-date [Search Central canonical docs](https://developers.google.com/search/docs/crawling-indexing/canonicalization) clarify that *duplicate or highly similar URLs are clustered* during indexing, a representative canonical is selected, but **an alternate URL may be served when it fits a user's particular context better**. Chosen canonical is not strictly immutable document identity for every query/device, and declaring canonical is a hint, not a command. Different-language main-content translations are **not merely duplicates**.

**Fourth new finding:** A **genuine Google LLC patent**, [US7840547B1, Methods and systems for efficient query rewriting](https://patents.google.com/patent/US7840547B1/en), priority 2004-03-31, published 2010, status expired, describes caching offline mappings for frequent queries/subqueries and using them before sending backend retrieval requests; if no mapping exists, original query can be used. This establishes *a documented historical proposed architecture for pre-retrieval rewriting*, NOT its use in 2026, nor the rewritten terms for any real query.

These findings refine our R021–R023 model: **the score of a document is only meaningful relative to its index eligibility, canonical cluster, interpreted query and chosen retrieval candidates.** Observed SERP rank cannot identify the score for documents never selected for detailed scoring.

## A. Grounded 2024 court evidence (facts 27–32, 90–97)

Original US district court memorandum decided 2024-08-05, docket 1033, [accessible case transcription](https://caselaw.findlaw.com/court/us-dis-crt-dis-col/116454429.html); [archival court PDF](https://appliedantitrust.com/16_foreclosure/cases_doj/google_DOJ2020/1_ddc/liability/google_ddc_opinion2024_08_05.pdf). The PDF is about **103 MB** and web screenshot tool returned **content length too large** when requesting pages 19 and 40; we therefore base the exact fact locators on the court's HTML text transcription, **not on a claimed visual PDF audit**.

- **Facts 27–29**: crawl web, build index; a document not indexed cannot normally be served as that document.
- **Fact 30**: spelling errors, synonyms, multi-word concepts, generated related terms, query clustering, segmentation and QBST are listed as query-understanding technologies.
- **Fact 31**: retrieve potentially responsive URLs; narrow **millions** toward **tens of thousands**; then use more granular scoring for **hundreds** to select roughly **ten** presented results. It is a broad explanation from testimony (not literal every-query stage counts).
- **Fact 92**: Google historically divides the index into tiers with different refresh frequencies; query data can affect index decisions. This is a document-availability/freshness mechanism, NOT evidence of a rank bonus for a higher "tier".
- **Fact 93**: behavior/logs help identify misspellings and reformulate with synonyms. Rewriting affects how the query is interpreted before or during retrieval/ranking.
- **Fact 95**: QBST memorizes salient query-dependent terms and pairs. It was reported trained on approximately **13 months of user data at trial**; do **not** transfer that horizon to 2026 or assume the same window as Navboost.
- **Fact 96**: Navboost separately memorizes query/document interaction history. It is **not** identical to QBST or proof that QBST is a click-rate scorer.

### Two important negative constraints

1. **QBST ≠ confirmed retrieval-stage Boolean term filter.** The court says it is a search signal that helps identify document language; not where it executes and not whether it is an explicit candidate gate. Describing the pair "QBST → first-stage cutoff" as proven would overstate evidence.
2. **"Tens of thousands → hundreds → ten" ≠ exact numeric pipeline constants.** This is sworn 2024 explanation of scale/retrieval economics; 2026 serving algorithms and query classes can vary.

## B. Google Search Central: stages and eligibility

[How Google Search works](https://developers.google.com/search/docs/fundamentals/how-search-works) (living official documentation) explicitly describes **crawling, indexing, serving**. Crawling discovers URLs through links/sitemaps and fetches or renders them; indexing processes content, language/location and canonical clustering; serving retrieves pages relevant to the query. **Even technical compliance does not guarantee crawl, index or visibility.**

[Technical requirements](https://developers.google.com/search/docs/essentials/technical) include access for Googlebot, a usable HTTP 200 for indexable content, and content worth indexing; these are minimum eligibility, not ranking guarantees. [JavaScript SEO guide](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics) shows that rendered content can be used to index, making raw HTML-only audits incomplete.

[Canonicalization](https://developers.google.com/search/docs/crawling-indexing/canonicalization) clarifies:
- clusters formed around matching or substantially similar **main body content**;
- Google selects its own representative; site-provided `rel=canonical` may be different;
- different-language main content **is not necessarily duplicate**, even when template/layout resemble;
- a duplicate alternate can be shown when specifically better suited (e.g., mobile) even if another version is canonical.

[Preferred canonical methods](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls) ranks **redirects / rel canonical strong**, **sitemap weak**. Methods stack as preference signals; they do not guarantee Google's choice. Consolidation can combine legitimate signals like links for duplicate URLs; this does not prove all links from any unrelated expired domain transfer positive ranking credit.

[Canonical troubleshooting](https://developers.google.com/search/docs/crawling-indexing/canonicalization-troubleshooting) says the owner's GSC URL Inspection can show Google-selected canonical. A third party cannot ordinarily inspect competitor selected canonical without authorized access. This is an **unobserved identity confounder** for SERP-based reverse-engineering.

## C. Official query understanding and semantic systems

[Google's How Search ranks](https://www.google.com/search/howsearchworks/how-search-works/ranking-results/) reports spelling correction, synonyms, concept relevance, language, localization, device/context and variable factor emphasis. It illustrates semantic equivalence with **"change laptop brightness" vs "adjust laptop brightness"**; literal exact word matching is insufficient for a complete Search model.

[Ranking systems guide](https://developers.google.com/search/docs/appearance/ranking-systems-guide) identifies:
- **BERT** as contextual word-combination understanding;
- **RankBrain** as relations between words and concepts;
- **Neural matching** as representations of concepts in queries/pages;
- **Passage ranking** as using document sections to assess page relevance;
- **Deduplication** and ranking diversity that affect visibility.

This **does not prove which particular model supplies first-stage candidates**. The official document groups notable ranking and understanding systems, not a verified internal execution graph. More importantly, *passage relevance* does not mean Google necessarily stores and ranks a separate URL for each paragraph.

## D. Google-owned patent: US7840547B1, efficient rewrite cache

Bibliographic details: Google LLC original/current assignee; priority March 31 2004; grant November 23 2010; patent catalog marks expired by lifetime in 2025. [Primary description](https://patents.google.com/patent/US7840547B1/en).

The **proposed method**:
1. Offline identify frequently seen queries or subqueries and construct useful rewrites.
2. Cache mappings between original fragments and rewrites.
3. At query time, try exact mapping or matching fragments.
4. Send rewritten query to retrieval backend, avoiding a duplicated serial backend search where possible.
5. If no rewrite mapping exists, use original query/backend as fallback.

A patent example maps `football coach training` fragments to related words such as coach/coaches/coaching and train/trained. This is concrete and technical, yet demonstrates only a **historical optional algorithm**. It is not proof Google still has this cache in November 2026 or that a specific SEO query is necessarily rewritten in this manner.

The patent also contemplates using user comparison of original/rewritten query results to determine the superior modification, not an authenticated description of a current Search training or Navboost formula.

## E. Candidate generation is a different problem from score calibration

A minimal **analytical** conceptual stack, NOT Google's confirmed code:

```text
q0 = user query
Q = InterpretOrRewrite(q0, context)                [unknown actual graph]
I = eligible indexed canonical clusters            [Google official]
C1 = RetrieveCandidates(I, Q)                      [court generic retrieval]
C2 = SelectForFineScoring(C1, cheap signals, ...)  [court staged granularity]
Score(c in C2) = Unknown2026RankModel(Q, c)
Visible = Compose(Score + rerank + dedup + surface context)
```

The above explicitly **does not** assert that actual Googlerank uses one fixed `C1` and `C2`, nor gives cardinality limits, and does not place BERT, QBST or Navboost in a specific stage without evidence.

### Formal observation gap

A missing URL could be:
- undiscovered; not crawled; raw HTML/JS not rendered as intended;
- crawled but not indexed;
- indexed but a different Google-selected canonical represents it;
- eligible but absent from a query-specific retrieved candidate pool;
- candidate retrieved but cut before finer scoring;
- scored but ranked below top results;
- selected but hidden by dedup/site diversity or replaced by another feature;
- localized alternate chosen instead of the expected URL.

External SERPs cannot alone distinguish these causes. Equating "not in top10" with "Google gave page low Q*" is **formally unjustified**.

## F. Mathematical identifiability: constrained filtering

Two wholly **synthetic** models can show the same observed SERP:
- Page A could have `fineScore = 100`, but A was never in `C2`; page B has `fineScore = 50` and is shown.
- Or both were in `C2`, with A's effective score below B's.
- Or A and B were duplicate variants and B was selected as representative.

Because SERP only reveals visible B, the internal reason is not identifiable without independent GSC index status or an internal candidate trace.

For **nested observational events** `I` indexed, `R` retrieved, `H` survived detailed selection and `V` visible, the chain rule gives:

```math
P(V)=P(I)\,P(R\mid I)\,P(H\mid R,I)\,P(V\mid H,R,I)
```

This is **a probability identity for nested events in a hypothetical observational population**, NOT a Google-calibrated probabilistic ranking equation. The values are unknown; the identity simply highlights multiple opportunities to be absent before numeric final scoring.

## G. Evidence grades and no fake "ranking formula"

- **A-official**: Search Central docs current as checked Nov 2026; definitive about product-public behavior, not proprietary weights.
- **B-court-2024**: adjudicated historical facts in 2024 antitrust case, broad process and QBST, not proof all details remain in 2026.
- **P-Google-patent**: owned historical implementation *proposal*, not deployment guarantee.
- **M-derived**: mathematical identity/counterexample, not empirical Google discovery.
- **E**: explicit testable hypothesis and caveat.

**Artifacts**: `RESEARCH_NOTE_024_QUERY_CANDIDATE_RETRIEVAL.md`, `RETRIEVAL_EVIDENCE_REGISTER_024.csv` (**47** entries), `RETRIEVAL_STAGE_MAP_024.csv`, `CANDIDATE_IDENTIFIABILITY_024.md`, `QUERY_REWRITE_PATENT_024.md`, `ROADMAP_SEO_v18.md`, `RESEARCH_ATLAS_v3.2.md`.

No personal uploads/connected analytics, no fabricated SERP capture, no private Google API access, no old code change, and **previous 187 synthetic tests were not rerun**.

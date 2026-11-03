# Research 025 — Candidate Filtering, Semantic Retrieval, RankBrain Late Evaluation and Live S2R

Date: **2026-11-03**. Goal: independently examine how Google Search might reach a *small, evaluable set of documents* before full rank scoring and distinguish source-supported mechanisms from adjacent research. **No user Ahrefs/GSC/SERP uploads used. No attempts to recreate confidential 2026 weights.**

## Executive summary

1. **Strong new primary testimony detail: RankBrain after 20–30 candidates.** A US Department of Justice May 2024 closing presentation, **slide B-57 (PDF page index 56)**, reproduces excerpts from Pandu Nayak's sworn testimony (Tr. 6431:15–24, 6452:15–24). He affirmed that RankBrain was computationally expensive and therefore was run only when candidates had narrowed to **roughly 20–30**, not hundreds/thousands. The PDF slide was *visually inspected*. This is a **historical case-specific testimony excerpt selected by litigants**, not a rule or maximum for all Google Search queries in 2026. Source: https://www.justice.gov/d9/2024-05/421633.pdf.
2. **Strong new live product disclosure: Speech-to-Retrieval.** Google Research **October 7, 2025** explicitly says its S2R architecture is **live in Google Voice Search for multiple languages**. Its audio encoder maps spoken queries directly to vector embeddings; a document encoder maps candidates into matching space; a similarity search finds initial documents in the index, **then a Search ranking system combines hundreds of other signals**. This confirms semantic embedding retrieval as a genuine Google Search product mechanism, **but only in the stated voice modality**, not universal typed-text Google Search. Source: https://research.google/blog/speech-to-retrieval-s2r-a-new-approach-to-voice-search/.
3. **Research rather than deployment: hybrid lexical + dense candidates.** Google's 2020 Li/Najork/Bendersky/Zhang/Kuzi work, evaluated on public TREC, merges lexical (e.g. BM25) and semantic retrieval results before reranking and found improved **recall** due to complementary relevant documents. No official production deployment in the main Google Web Search index is asserted by that paper. Source: https://research.google/pubs/leveraging-semantic-and-lexical-matching-to-improve-the-recall-of-retrieval-systems-a-hybrid-approach/.
4. **Modern research technical feasibility: MUVERA.** Google Research June 25, 2025 describes fixed-dimensional encodings (FDE), efficient MIPS candidate search and subsequent exact multi-vector similarity reranking. Its open-source publication **does not establish current Google Web Search deployment**. Source: https://research.google/blog/muvera-making-multi-vector-retrieval-as-fast-as-single-vector-search/.
5. **Important eligibility correction:** Google's public technical requirements are Googlebot access, successful page fetch, and indexable content; eligibility does not ensure indexing. Furthermore `robots.txt` disallow blocks fetching but may leave a **URL-only index entry** via backlinks. A `noindex` directive requires Googlebot to fetch the page to see it; hiding the page behind robots can prevent Google from processing the rule. Sources: https://developers.google.com/search/docs/essentials/technical, https://developers.google.com/search/docs/crawling-indexing/block-indexing, https://support.google.com/webmasters/answer/7440203.
6. **The limiting variable is candidate recall, not merely final score precision.** A highly accurate late expensive ranker can't rescue a relevant URL that never entered the set presented to it, *unless* another pathway introduces that URL. This follows by set theory and is **not Google's undisclosed score equation**.

## 1. Evidence grades, product and date constraints

- **A-official Web:** Google Search Central behaviors, crawl/index/serve, canonical, policy and semantic systems; direct current public product documentation.
- **A-live-voice:** Oct 2025 S2R directly described as LIVE Google Voice Search serving users; distinct from typed text queries.
- **B-historical:** May 2024 DOJ litigant closing slide quoting 2023 Nayak trial testimony; court fact 31 confirms coarse candidate reduction, but not internal code or permanent 2026 k.
- **R-Google-research:** publication by Google Research with explicit experimental retrieval and benchmarks, **not deployment** (hybrid BM25+dense, ICLR 2020 embeddings, MUVERA 2025).
- **M-mathematical:** set inclusion and retrieval recall properties independent of Google.
- **N-boundary:** negative evidence that prevents over-attributing voice/research/court figures as universal typed-text Search architecture.

## 2. RankBrain cost / late-stage candidate selectivity

The 2024 court decision fact 31 (https://caselaw.findlaw.com/court/us-dis-crt-dis-col/116454429.html) describes query-relevant document reduction from many potential results to tens of thousands, then to hundreds for more granular scoring, then ~10 displayed. The DOJ closing slide **B-57**, explicitly quoting Nayak, gives an additional late-stage detail:

- Question: why wait to run RankBrain until about **20–30** remaining documents? Nayak confirmed the computational-cost reasoning.
- Question: is RankBrain too expensive to use on 100s or 1000s? He affirmed.
- He further identified **serving latency and throughput** challenges as the principal constraints for larger AI models, beyond the literal monetary cost.

Therefore, a **historically evidenced constraint** is *some expensive ML computations were applied to a very small late subset*. It would be incorrect to conclude:
- Every Google semantic model runs only at rank 20–30.
- Google 2026 still uses exactly k=20 or k=30.
- Early candidate retrieval has no semantic component.
- RankBrain alone is responsible for all meaning matching.

Indeed, the S2R live voice feature demonstrates that **semantic vectors may also be used in initial retrieval**.

## 3. Voice Search S2R: genuine deployed semantic candidate generation

Google Research October 7, 2025, https://research.google/blog/speech-to-retrieval-s2r-a-new-approach-to-voice-search/ describes:
- Raw speech → **audio query embedding**, without obligatory intermediate word transcript;
- pretrained **document encoder** representations for index entries;
- semantic similarity to retrieve an *initial candidate set*;
- rank candidates with further signals via Search's ranking system;
- a live voice search launch for **multiple languages** (specific all-language coverage not listed in source);
- public benchmark SVQ: 17 languages / 26 locales for evaluation; **benchmark languages are not deployment count**.

Research abstraction (NOT internal formula):

```math
C_k(q_{audio})=TopK_{d\in I}(sim(E_a(q_{audio}),E_d(d)))
```

No embedding dimensions, similarity normalization, k, vector index algorithm or exact extra ranking terms are disclosed. The Google blog illustrates candidate similarity numbers 0.8/0.7 for example museums — **illustrative examples, not raw current Google Search scoring measurements**.

**Important transfer limit:** S2R is part of Google voice search. Google Search's text pathway might use distinct lexical, embedding or hybrid retrieval implementations. The S2R disclosure does not validate all possible typed-text ranker implementations.

## 4. Search semantics can arise in both retrieval and rerank

Google's official ranking systems guide https://developers.google.com/search/docs/appearance/ranking-systems-guide lists:
- RankBrain relates query words to concepts and can surface semantically related pages missing literal words;
- Neural matching forms concept representations of query/pages;
- BERT distinguishes contextual meaning of word combinations;
- passage ranking identifies relevant page sections;
- deduplication and site diversity modify displayed result selection.

Those product pages **do not reveal exact placement** of every model in retrieval or later rank processing. Nayak's historical RankBrain testimony is one concrete late use; live S2R is a concrete early semantic candidate use for voice. Both can coexist in the broader Search family without establishing a universal 2026 typed-text stage order.

## 5. Lexical/semantic hybrid: Google Research TREC, NOT Web serving disclosure

2020 Google-authored `Leveraging Semantic and Lexical Matching to Improve the Recall of Retrieval Systems` (https://research.google/pubs/leveraging-semantic-and-lexical-matching-to-improve-the-recall-of-retrieval-systems-a-hybrid-approach/) used parallel candidate generation:
- Lexical search captures documents with important query terms (BM25-style).
- Neural semantic retrieval finds additional relevant documents absent in lexical-only sets.
- The lists are merged to create candidates for expensive reranking.

The authors report significant robust recall improvement on the TREC collection. This is an empirical result **on research data**; it cannot be described as a measurement of Google's production index recall, nor can we infer live union weights.

Related research (https://research.google/pubs/pre-training-tasks-for-embedding-based-large-scale-retrieval/, ICLR 2020) studies inverse cloze, Body First Selection and Wiki Link Prediction pretraining for embedding retrieval. Such techniques demonstrate potential architectures but have **no established production claim** for main Web Search in the reviewed abstract.

## 6. MUVERA: approximate candidate generation and accurate late rerank

Google Research, June 25 2025 (https://research.google/blog/muvera-making-multi-vector-retrieval-as-fast-as-single-vector-search/):
1. Build Fixed Dimensional Encoding (FDE) from multi-vector token representations.
2. Search an index of FDEs using fast Maximum Inner Product Search (MIPS) to retrieve plausible candidates.
3. Rerank with a more exact multi-vector similarity, e.g. Chamfer-like matching.

This is a carefully described efficient high-recall algorithm, with open-source implementation. **Google Research publication is not an automatic Google Web Search deployment announcement.** It also differs technically from 2025 S2R audio-document dual encoder; we have not demonstrated that they are used together.

## 7. Official eligibility gates and common misconceptions

### Access, success, indexable content

Search Central technical requirements https://developers.google.com/search/docs/essentials/technical list three basic conditions: Googlebot able to access, successful HTTP 200 on the page, and indexable content. Meeting them establishes **eligibility**, not a promise of inclusion.

Google's Search Console Page indexing guide https://support.google.com/webmasters/answer/7440203 distinguishes:
- Discovered or crawled, not indexed;
- Duplicate/noncanonical and redirect URLs;
- `noindex` and soft 404;
- robots-blocked but **URL indexed by reference**;
- separately indexed pages that might not rank for a query.

### Why robots.txt and noindex are not the same gate

Official https://developers.google.com/search/docs/crawling-indexing/block-indexing:
- A fetched, respected `noindex` removes page indexing even when links point to it.
- If a robots rule prevents fetch, Google **cannot see the noindex**. A known URL may still appear in results by outside links, typically with limited snippet.
- Noindex entries in robots.txt are unsupported; noindex must be delivered in page meta or HTTP header and crawled.

Thus `robots.txt Disallow` does not mean `URL absolutely cannot be indexed`, and a visible URL whose page is blocked is not proof that Google ignored robots.

### Policy and duplicate conditions

Spam policies https://developers.google.com/search/docs/essentials/spam-policies state violating pages may rank lower or not appear, including automated and manual enforcement. Canonicalization https://developers.google.com/search/docs/crawling-indexing/canonicalization can select a different representative URL; their effects must not be mistaken for low relevance/quality of the specific submitted URL.

## 8. Mathematics: why candidate retrieval is an independent optimization target

Define R(q) as human-judged relevant documents among a **known evaluation corpus**, L(q) lexical set, V(q) semantic set. Recall:

```math
Recall(C)=|C\cap R|/|R|
```

If **no budgeted truncation** occurs, a union L∪V satisfies

```math
Recall(L\cup V)\geq max(Recall(L),Recall(V)).
```

This is **pure set inclusion**, not a disclosed Google score. It explains why lexical and semantic retrieval can complement each other.

Crucially, if merged candidates are **resorted and truncated** to fixed k, the guarantee can fail. A poorly calibrated fusion may return fewer relevant top-k than lexical alone, despite union retaining all relevant documents. See `CANDIDATE_RECALL_MATH_025.md` for a concrete counterexample.

## 9. One unified methodological correction

Do **not** infer `missing from Google top10` ⇒ `FinalIR weak`. Absence may reflect:
- no discovery, fetch or index inclusion;
- noindex/policy/canonical selection;
- missed lexical/semantic candidate retrieval;
- eliminated by early cheap scorer before costly late model;
- low late score;
- dedup, site diversity, SERP module selection.

Nor should presence of a page be used to recover one internal semantic similarity, since the visible URL may have multiple retrieval paths and post-processing stages.

This research adds strong evidence for at least **two distinct placements of semantic computation** in Google's Search family: late expensive RankBrain in historical testimony and early vector-based candidate retrieval in deployed 2025 Google Voice Search.

## 10. Deliverables and boundaries

- `RESEARCH_NOTE_025_CANDIDATE_FILTERING_SEMANTIC_RETRIEVAL.md` — complete dossier.
- `CANDIDATE_EVIDENCE_REGISTER_025.csv` — **59** evidence records with product/modality scope.
- `CANDIDATE_SOURCE_PROVENANCE_025.csv` — **12** canonical public source descriptors.
- `RETRIEVAL_STAGE_MODEL_025.csv` — **11** documented or research stages with caveats.
- `CANDIDATE_RECALL_MATH_025.md` — formal recall proof and counterexamples.
- `INDEX_ELIGIBILITY_DIAGNOSTIC_025.md` — differential evidence taxonomy.
- `ROADMAP_SEO_v19.md` and updated `RESEARCH_ATLAS_v3.3.md`.

No hidden Google rank weights, no internal 2026 stage-size constants, no universal typed-text retrieval method and **no additional user-provided files**. No site or link modifications. Historical 187 synthetic tests not rerun.

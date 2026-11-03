# Research 011 — Query Understanding, Neural Matching, BERT and Semantic Candidate Expansion

**Research date:** 2026-11-03  
**Status:** primary-source analysis / implementation specification. NO Research 011 semantic system implemented or tests added yet.  
**Baseline:** Research 010 lexical CandidateIndex; 138 existing tests.  
**Mission:** reconstruct distinguishable *behaviors* of Google Search semantic retrieval and ranking using evidence, while never equating open-source models with Google's confidential deployed systems.

## Executive findings

1. Google's February 3, 2022 first-party account gives a useful distinction: RankBrain helps **rank**; Neural Matching is a **retrieval** aid; BERT participates in **both** retrieval and ranking. These roles overlap in an ensemble, not three strict, serial pipeline nodes.
2. Current Google Search Central describes RankBrain as relating words and concepts, Neural Matching as comparing concept representations across queries and pages, BERT as interpreting word combinations and intent, and passage ranking as considering page sections. Public descriptions do NOT specify weights, encoders, embedding dimensions, selection thresholds, actual serving order, or whether any particular open model is in production.
3. Google Search Central states MUM is NOT used for general Search ranking, but is used in certain specialized applications. AI Mode's separately described **query fan-out** must not be silently attributed to classic blue-link retrieval.
4. Jeff Dean's February 12, 2026 original interview describes a multi-stage retrieval/ranking analogy: lightweight candidate selection, then progressively more computationally intensive refinement. His rough **30,000-document example** is illustrative, not the fixed Search candidate pool size, and much of the surrounding discussion concerns LLM-powered systems.
5. Google's published LaBSE model demonstrates a viable multilingual sentence-embedding *research baseline* across 109 languages, NOT LaBSE's presence in Google Search. Semantic similarity can broaden recall but create false positives and lose negation, role and entity constraints.

## Source map: original sources, scope, uncertainty

| Source | Published | Support | Evidence grade |
|---|---|---|---|
| [Search ranking systems guide](https://developers.google.com/search/docs/appearance/ranking-systems-guide) | Living documentation, verified 2026-11-03 | BERT/RankBrain/neural matching/MUM/passage descriptions | A; unspecified architecture |
| [Pandu Nayak: How AI powers great Search results](https://blog.google/products-and-platforms/products/search/how-ai-powers-great-search-results/) | 2022-02-03 | Explicit retrieval/ranking role distinction; 2022 deployment descriptions | A; historical scope |
| [Understanding searches better than ever before](https://blog.google/products-and-platforms/products/search/search-language-understanding-bert/) | 2019-10-25 | BERT example showing relational meaning; deployment history | A historical |
| [The ABCs of spelling in Google Search](https://blog.google/products-and-platforms/products/search/abcs-spelling-google-search/) | 2021 | Neural spelling correction, context-dependent repair and correction UI | A historical |
| [BERT original research paper](https://research.google/pubs/bert-pre-training-of-deep-bidirectional-transformers-for-language-understanding/) | 2018/2019 | Bidirectional transformer pretraining and fine-tuning; not Google's exact serving architecture | B academic |
| [LaBSE original Google Research explanation](https://www.research.google/blog/language-agnostic-bert-sentence-embedding/) | 2020-08-18 | Multilingual text embeddings, 109 languages, dual-encoder retrieval experiments | B academic, NOT Search deployment |
| [Jeff Dean original interview and transcript](https://www.latent.space/p/jeffdean) | 2026-02-12 | Staged candidate retrieval and increasingly costly evaluation | B direct interview, illustrative counts |
| [Google Search AI Mode launch](https://blog.google/products-and-platforms/products/search/google-search-ai-mode-update/) | 2025-05 | Query fan-out is documented for AI Mode; distinct product path | A, scoped |
| [Google: Search ranking details](https://www.google.com/search/howsearchworks/how-search-works/ranking-results/) | Living | Query meaning, relevance, context, locale | A, high-level |
| [Research 010 code](https://github.com/zibzwow/google-research/blob/main/implementations/candidate_retrieval_010.py) | 2026-11-03 local | Our lexical representation, BM25-like baseline and limitations | D-local, NOT evidence of Google |

**Version rule:** a source that says “almost every English query” in 2022 cannot establish the same exact coverage in 2026; neither can the historical 2019 BERT rollout establish current model versions.

## Functional decomposition (hypothetical interfaces, not internal Google services)

### QRY-011-01 — Lexical Query Interpretation

Inputs: original query, locale, device/context if explicitly observed. Output: Unicode-normalized tokens, exact phrases, protected entities/numbers, quoted segments and non-negotiable logical constraints.

Research 010 normalizes with Unicode NFKC/casefold and a generic regex of word characters. This lacks reliable Thai word segmentation, Korean morphological units, robust Japanese segmentation, spelling variants and brand preservation. A future interface must keep the unmodified query and token offset mapping for audits.

### QRY-011-02 — Spelling and variant hypotheses

Generate explicit candidate corrections and retain the source form. Avoid auto-correcting proper nouns, unfamiliar brands, product codes, quantities or country qualifiers without evidence. Google's public product describes both suggestions and automatic corrections, but confidence functions are unknown. A local candidate generator would be an independent baseline.

### QRY-011-03 — Intent and semantic constraints

Identify relations and restrictions that should survive expansion: negation (not X), subject/object roles (medicine for someone else), temporal requirements (latest/2025), jurisdiction/locale, entity identity and numeric ranges. A neural representation is not a guarantee of perfect semantic parsing.

### QRY-011-04 — Related concept retrieval

Use candidate-generating hypotheses separately from ranking. Plausible local baselines:
- lexical retrieval: existing R010 BM25-like index, unchanged;
- manually curated term/phrase expansion with provenance and strict constraints;
- optional bilingual / multilingual embedding retrieval through a *clearly named third-party or public research model* (e.g. LaBSE), disabled by default;
- optional synonym/paraphrase variants produced on a labeled dataset and never claimed to be Google's proprietary Neural Matching.

Model these as parallel candidate sources, not as replacements for the index. Candidate union and reciprocal-rank fusion (if used) are our engineering choices. No public Google source here identifies the live candidate fusion formula or thresholds.

### QRY-011-05 — Contextual relevance and passage matching

Apply contextual document/query evaluation to *already generated candidates*, or independently search selected passages, as separate experiments. BERT research describes a general encoder architecture; no public source identifies Google's active BERT checkpoint or exact intervention point. The currently described passage ranking system may consider sections of a page; do not assume passages are independent URLs in Search.

### QRY-011-06 — Specialized products

Keep AI Mode's multi-search query fan-out as a **separate optional investigation**. Its public design must NOT be retrofitted as proof that ordinary web results launch the same fan-out. Keep MUM as specialized, not general ranking, consistent with current Google documentation.

## Architecture proposal: independent probes

1. Existing R010 CanonicalDocumentStore and positional lexical index.
2. QueryPlan with original text, detected/script language (confidence/provenance), protected spans, spelling candidates, concept hypotheses, mandatory constraints.
3. Parallel CandidateSource interfaces: lexical, explicit rewrite, optional multilingual vector retrieval.
4. CandidateUnion with deduped canonical document identities and provenance: which source retrieved which document, score space and rank within source.
5. Semantic/constraint check (separate); preserve noindex/canonical gates from R007 and index freshness from R008.
6. Feature-trace export to R012 ranking experiment. Do not collapse independent raw scores into one pseudo-Google score.
7. Optional later reranking, separately tracked; never label it “RankBrain reproduction” absent private implementation evidence.

### Proposed typed output

QueryPlan fields: original_query, locale, language_hypotheses, normalized_tokens, protected_spans, interpretations, rewrites[], constraints[], model_or_rule_versions[], evidence_status[].

CandidateTrace fields: canonical_url, lexical_match, expansion_provenance, dense_match, candidate_sources[], source_ranks[], source_scores[], constraints_checked[], document_version, crawl_or_index_timestamp.

All numeric scores must declare their own domains. Cross-source raw score addition is disallowed unless separately justified and calibrated on an independent labeled benchmark.

## Evaluation and ablation design

**Question:** Does candidate expansion increase recall *without* making unacceptable semantic errors?

Record at least four modes:
A. lexical only (R010); B. lexical + hand-labeled rewrites; C. lexical + optional multilingual embeddings; D. union with explicit constraint gating.

For each query, capture gold relevant document IDs and hard negatives. Compute:
- candidate recall@10, recall@50 and recall@100 (relative to *explicit gold labels*, not Google results);
- zero-lexical-overlap recall, especially concept paraphrases;
- false-positive retrieval by source and constraint type;
- top-k candidate coverage by script/language and exact-name preservation;
- latency and memory cost per source; candidate-count budget;
- later ranking metrics (MRR, nDCG@10) ONLY when actual reranking is implemented and judged.

Separate improvements in recall from improvements in ranking; a larger set of poor candidates does not imply better results. Require negative examples: wrong company, reversed roles, negation, ambiguous Java/Jaguar-style queries, untranslated brand tokens.

### Minimum reproducible benchmark

See BENCHMARK_DESIGN_011.md. Use synthetic or consented documents, with query labels assigned *before* model runs, fixed train/test split, no leakage into rewrite dictionaries, and versioned model identifiers.

## Main findings for SEO-oriented hypothesis testing (not ranking advice)

1. Exact-query words alone are not sufficient to explain candidate inclusion, but still matter for independent lexical retrieval; do not infer that keyword placement is unimportant.
2. BERT-style context-sensitive matching could respond differently to role reversals/negation; this is a model-evaluation hypothesis, not a guarantee about specific 2026 SERPs.
3. Korean, Indonesian, Vietnamese, Thai and English may require different segmentation and normalization. “One universal tokenizer” is not a justified reconstruction.
4. Query-language/target-language mismatch and English/Korean content variants are separate retrieval questions from hreflang/canonical selection.
5. A relevant document may have low lexical match; equally, a high embedding similarity may be an entity-mismatched false positive. Ranking cannot be inferred merely from retrieval presence.

## Explicit open questions

- Which query rewrites are actually produced by Google, and with what confidence or intervention criteria?
- At which serving stages do RankBrain/BERT/neural matching supply features or candidates in 2026?
- Does Google use separate candidate pools for fields, language or topical partitions? Unknown.
- What is the real representation space, encoder architecture, dimensionality, and update cadence? Unknown.
- Are passages retrieved independently in every vertical, or scored only post-retrieval? Unknown.
- How are lexical and semantic scores calibrated/fused and how do index freshness, location and device interact?
- How do safety, spam, entity and brand constraints prevent excessive semantic expansion?

## Research 011 acceptance gate before declaring implementation complete

1. Minimal QueryPlan schema with immutable source text and provenance; no invisible rewrites.
2. Independent lexical / rewrite / optional semantic adapters; R010 behavior unchanged by default.
3. Multilingual, negation and named-entity benchmark with explicit hard negatives.
4. Trace of per-source candidate generation and filtering.
5. Controlled ablation and metrics, no synthetic result marketed as Google-accuracy.
6. Full existing 138 tests preserved plus new tests for R011; all tests actually executed.
7. Research Atlas increment only after implementation and validation.

**Conclusion:** the best next engineering target is **auditable hybrid candidate retrieval** with clean boundaries. We can reconstruct tested behavior classes, not authenticate Google's hidden neural weights from public product descriptions.

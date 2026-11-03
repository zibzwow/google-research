# Research 011 — Benchmark and Ablation Specification

Status: design ONLY, no measured performance yet. Corpus examples below are synthetic research fixtures, not real SERPs.

## Goals

Separate (1) literal term overlap, (2) meaning paraphrases without term overlap, (3) cross-language retrieval, (4) spelling/brand aliases, and (5) false-positive suppression when semantic constraints disagree.

Each query needs several judged positive documents, if possible, and at least one near-negative; label independently from retrieval output. Mark uncertain labels explicitly instead of forcing a binary truth.

## Controlled miniature corpus (synthetic)

| ID | Language | Title / primary information |
|---|---|---|
| D01 | en | Nginx HTTP 301 permanent redirect configuration |
| D02 | en | Temporary HTTP 302 redirect tutorial |
| D03 | ko | Nginx 301 영구 리디렉션 설정 방법 |
| D04 | id | Panduan pengalihan permanen HTTP 301 menggunakan Nginx |
| D05 | vi | Hướng dẫn chuyển hướng vĩnh viễn 301 với Nginx |
| D06 | en | How Google chooses canonical URL from duplicate pages |
| D07 | en | JavaScript memory leak and garbage collection |
| D08 | en | Java island travel and hiking |
| D09 | en | Picking up prescription medicine for another person at a pharmacy |
| D10 | en | How to refill your own prescription at a pharmacy |
| D11 | en | Exact brand ALPHA-1 login guide (fictional token) |
| D12 | en | Exact brand ALPHA-11 login guide (distinct fictional token) |
| D13 | en | SEO noindex and robots crawl blocking differences |
| D14 | ko | 구글 검색 페이지 색인 생성과 크롤링 차이 |
| D15 | en | Unrelated guide about improving coffee flavor |

## Provisional query benchmark cases

| Case | Query | Target | Challenge | Adversarial negative |
|---|---|---|---|---|
| LEX-01 | nginx 301 redirect | D01 | exact lexical matching | D02 |
| PARA-01 | nginx permanent move configuration | D01 | paraphrase, changing language expression | D02 |
| KO-01 | nginx 영구 리디렉션 | D03 | Korean+Latin mixed script | D02 |
| ID-01 | cara mengalihkan halaman secara permanen nginx | D04 | Indonesian paraphrase | D02 |
| VN-01 | chuyển hướng trang web vĩnh viễn nginx | D05 | Vietnamese segmentation and diacritics | D02 |
| CROSS-01 | how to configure a permanent redirect in Korean | D03 | cross-language target constraint | D01 |
| AMBIG-01 | java memory | D07 | programming vs geographic Java | D08 |
| AMBIG-02 | hiking on Java island | D08 | geographic specificity | D07 |
| ROLE-01 | can I collect medicine for another person | D09 | agent/patient role constraints | D10 |
| ROLE-02 | picking up my own refill | D10 | reversed role | D09 |
| ENTITY-01 | ALPHA-1 login | D11 | exact identifier preservation | D12 |
| ENTITY-02 | ALPHA-11 login | D12 | identifier distinction | D11 |
| QUERY-01 | stop Google from indexing but still allow crawling | D13 | noindex vs disallow distinctions | D06 |
| KO-02 | 검색 색인과 크롤링 차이 | D14 | Korean semantic paraphrase | D13 |
| NEG-01 | temporary not permanent redirect | D02 | explicit negation, entity mismatch | D01 |

All target labels are intentionally constructed. Before benchmarking, convert to relevance judgments with rationale, and review ambiguous cases. Do not infer Google treats these pairs identically.

## Experimental cells

A — Research 010 lexical only.  
B — A + transparent curated spelling and synonym rewrites.  
C — A + optional multilingual sentence-embedding retrieval baseline (research model named and versioned; no Search-deployment assumption).  
D — union + strict constraints for names, roles, numbers, negations and languages.  
E — optionally rerank the same candidate pool later in Research 012.

For each query, record: query ID, original script, locale, query variant, candidate source, candidate URLs, rank within source, gold relevance, matched constraints, model identifier, latency, false positives.

Metrics: Recall@10/50, zero-overlap recall, entity error rate, negation error rate, cross-lingual recall, per-source candidate budget and latency. Do not combine recall with ranking performance or treat a synthetic benchmark as empirical Google SERP accuracy.

## Reproducibility constraints

- Keep source fixtures public only if invented, licensed or expressly shared for this project.
- Never send private logs or queries to third-party model endpoints without permission.
- Record label and dataset versions; lock a test split before choosing thresholds.
- Prefer a deterministic zero-dependency baseline before evaluating optional embedding dependencies.
- Use a separate flag for every rewrite source and preserve a complete provenance trace.

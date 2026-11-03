# Research 005 — Canonicalization, Redirects & Link-Graph Identity

**Project:** Google Search Reconstruction  
**Date:** 2026-11-03  
**Status:** official-source synthesis + two competing toy graph projections + 13 new automated tests.  
**Scope:** evidence on duplicate grouping, canonical selection, 301/302, signal consolidation and effects of URL identity on link graphs.  
**Disclosure boundary:** No public source used here supplies Google's node representation, PageRank state transitions, redirect attenuation schedule, canonical-selection weights, or the current executable order of these subsystems.

## Executive summary

1. Google describes canonicalization as forming groups of duplicate or near-duplicate main content and selecting a representative using multiple signals; user-supplied canonical is a *hint*, not an instruction [R005-S01].
2. Canonicalization **can consolidate incoming link signals from duplicate URLs** onto the preferred URL. Google's documentation explicitly gives an example of links pointing to one duplicate consolidating with links pointing to its canonical [R005-S02].
3. Permanent 301 and 308 redirects are strong signals in favor of the destination becoming canonical; temporary 302/307 redirects do not, **by themselves**, provide that indexing-pipeline preference, although Googlebot follows them and the destination can still be selected based on other evidence [R005-S03].
4. Google explicitly says 301/other permanent redirects **do not cause PageRank loss**, and separately says ranking signals/incoming links are passed appropriately across 301 redirects [R005-S04, S05]. This does **not** prove a simple additive 100% flow in a publicly describable graph, or that every migration retains identical rankings.
5. A redirect source and destination may survive as distinct *identifiers*: Google says old URLs can be recorded as alternate names and even occasionally shown for relevant queries [R005-S03]. Thus treating an old URL as physically deleted in every backend is not justified.
6. Wrong-site/hacked cross-domain canonicals and content similarity can influence Google's choices; an annotation alone must not be modeled as an unconditional union of dissimilar pages [R005-S01, S06].
7. This research implements a **deliberately simplistic model** to explore the unknown step between URL/cluster identity and PageRank graph nodes. Neither of two competing projections has evidence of deployment.

## 1. Primary-source ledger

| Source ID | Publication | Verified claim | Unknown or caveat |
|---|---|---|---|
| R005-S01 | Google Search Central, *What is canonicalization?*, retrieved 2026-11-03 | near-duplicate clustering, representative choice, main content, quality/usefulness, crawl-frequency effect | exact cluster boundaries and internal scorer |
| R005-S02 | Google Search Central, *How to specify a canonical*, retrieved 2026-11-03 | redirect/canonical strong; sitemap weak; signals can stack; backlinks consolidate | numerical strength; identity of final link-graph nodes |
| R005-S03 | Google Search Central, *Redirects and Google Search*, retrieved 2026-11-03 | 301/308 permanent vs. 302/307 temporary semantics; alternate names | treatment of all ambiguous long-running temporary redirects |
| R005-S04 | Google Search Central, *Site moves*, retrieved 2026-11-03 | permanent redirects don't lose PageRank solely by redirect type; indexed URL changes may take weeks | exact signal transition calculation |
| R005-S05 | Google Search Central, *Crawling & Indexing FAQ*, retrieved 2026-11-03 | 301 passes PageRank/incoming links appropriately | exact per-signal treatment across redirects |
| R005-S06 | Google Search Central, *Canonicalization troubleshooting*, updated 2026-08-21 | user choice may differ from Google choice; GSC inspection; content and technical issues; documented re-evaluation delays | cannot observe hidden link graph states from GSC |
| R005-S07 | Google Crawling Infrastructure, *HTTP status codes*, retrieved 2026-11-03 | HTTP 301/308 strong vs 302/307 weak processing hints; redirect hop behavior | crawl hop limits aren't PageRank attenuation |

### Direct links

- R005-S01 https://developers.google.com/search/docs/crawling-indexing/canonicalization
- R005-S02 https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls
- R005-S03 https://developers.google.com/search/docs/crawling-indexing/301-redirects
- R005-S04 https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes
- R005-S05 https://developers.google.com/search/help/crawling-index-faq
- R005-S06 https://developers.google.com/search/docs/crawling-indexing/canonicalization-troubleshooting
- R005-S07 https://developers.google.com/crawling/docs/troubleshooting/http-status-codes

## 2. Required separation of representations

We cannot safely conflate these four logical representations:

- **URL resolution graph:** request address; HTTP status; redirect location; redirect chain; loop and error states.
- **Duplicate document relation:** groups of crawled pages with very similar *primary* content; language and content differencing influence eligibility.
- **Canonical representative map:** mapping from one or more known URL aliases to selected representative, plus changes over time and alternative names.
- **Hyperlink graph:** nodes representing some notion of document/page and edges representing observed hyperlinks/eligible link signals.

A fifth system, **search-result serving**, may use the selected canonical normally yet display an alternate address when it better matches user context. No assumption of physical co-location in Google infrastructure is required.

### Critical distinction: graph rewiring is not the same as numerical signal merging

An external link `donor -> old-URL`, a permanent redirect `old-URL -(301)-> new-URL`, and a canonical annotation `copy-URL --hint--> new-URL` are three **different kinds of edges**. The first is a hypertext citation; the latter two represent potential identity evidence. Conflating them into ordinary outgoing PageRank links would be an unjustified mathematical assumption.

Our toy model uses the canonical decision to transform hyperlink-edge endpoints; this is a **possible abstraction**, not proof that Google actually rewires its stored graph this way.

## 3. Minimal decision constraints (documented vs. invented)

| Feature | Google statement | Toy-model choice |
|---|---|---|
| Duplicate similarity | Same/very similar primary content | Trigram word-shingle Jaccard >= 0.82 (arbitrary) |
| Language | Different primary languages not duplicate just because translated boilerplate | Only auto-cluster when `language` matches (simplification) |
| Canonical annotation | Strong signal / hint | Prioritize in-cluster endorsements (arbitrary ordering) |
| Sitemap | Weak canonical signal | Break ties, after canonical endorsements (arbitrary ordering) |
| HTTPS | Preference with documented exceptions | Tie-break after sitemap (ignores real exceptions) |
| 301/308 | Strong evidence target canonical | Resolve to final 200 URL with no extra fixed attenuation |
| 302/307 | Not a canonical-target signal alone | Keep separate unresolved URL identity; *not* proof Google indexes it |
| Hreflang | Preferred membership in valid language-region clusters in some cases | Not implemented; requires dedicated study |
| Noindex, robots.txt, soft 404 | Different indexing/serving behaviors | Not implemented; not silently treated as canonicals |

There is **no legitimate reason** to interpret 0.82 or the priority order above as Google constants.

## 4. Competing graph projection hypotheses

Let `c(u)` be an experimentally selected representative URL for `u` (or `u` itself if no accepted alias exists), and let `E` be links extracted from source documents.

**H005-A: inbound-only projection**

- For crawled canonical source pages, create edges `source -> c(target)`.
- Ignore outgoing hyperlinks extracted from noncanonical duplicate copies.
- Explicit 301/308 response bodies contribute no outgoing links in this model.
- 302 URLs do not automatically collapse to the target.

**H005-B: both-endpoints projection**

- For an edge from a 200 HTML document `u -> v`, use `c(u) -> c(v)` even if `u` is a duplicate copy.
- Explicit 301/308 response bodies contribute no outgoing links here either.
- This captures the hypothesis that duplicate-copy outgoing hyperlink evidence might be consolidated into representative documents, rather than discarded.

**Strong limitation:** Both hypotheses are deliberately arbitrary. Google might use retained per-URL features, canonical cluster-level features, time-decayed signals, link-quality gates, differential treatment by source/target, or an entirely different architecture. Nothing here demonstrates that either H005-A or H005-B reflects production behavior.

### Mathematical interface to the Research 004 solver

Let `G_h = (V_h,E_h)` be a graph produced under hypothesis `h`. Solve a *classic normalized random-surfer model* independently for each `G_h`:

\[
\pi^{(h)}=(1-d)p+dM^{(h)}\pi^{(h)}.
\]

Using exactly the same damping, nodes/edges and normalization rules lets us compare differences caused by the projection policy. The resulting values are synthetic stationary probabilities, **not Google PageRank estimates**.

### Synthetic outcome from supplied demonstration

| Scenario | Graph nodes | Hyperlinks | Representative `main` (toy PageRank) |
|---|---:|---:|---:|
| Inbound-only | 5 | 5 | 0.409284 |
| Both-endpoints | 5 | 6 | 0.293930 |

The two variants rank the same chosen representative differently because of graph structure. The finding is **sensitivity to modeling assumptions**, not evidence of Google's specific consolidation policy. The unresolved 302 remains a distinct node in this toy projection and does not prove it would be an independently indexable Google Search result.

## 5. What the evidence rules out

- **False:** every 301 costs a fixed percentage of PageRank. Google's site-move documentation says permanent redirects do not inherently lose PageRank [R005-S04].
- **False:** any canonical annotation forces Google to select its target. Google treats it as a hint [R005-S01, S02].
- **False:** 302 has identical canonical-selection meaning to 301. Their described roles differ [R005-S03].
- **False:** Google guarantees a redirect migration will preserve SERP positions unchanged. It warns of temporary fluctuations during processing [R005-S04].
- **False:** consolidating incoming link signals necessarily means duplicate pages' **outgoing** links are fully merged. The documentation gives no such complete procedure [R005-S02].
- **False:** 10 redirect hops means 10 PageRank charges. Crawl hop budgets describe following HTTP requests, not numerical damping [R005-S07].

## 6. Validation design (requires future data; not yet executed on live Google)

Controlled domains/pages, independently verifiable in Google Search Console where accessible, using synthetic, legitimate content:

1. Create near-identical variants of a substantial informational page at two owned URLs with different canonical hints. Verify HTML, headers, status and language.
2. Observe changes in *Google-selected canonical* via URL Inspection (record `observed_at`, `last_crawl`, `submitted_canonical`, `google_canonical`). Never equate index choice to PageRank transfer.
3. Repeat with a permanent redirect vs temporary redirect to otherwise equivalent content; hold other factors fixed as far as possible, use separate cohorts.
4. Capture redirect and Googlebot fetch logs to isolate discovery lag from selection behavior; check soft 404, noindex, robots and fetch errors.
5. Compare to our predicted **identity** state first; do not fit PageRank coefficients to rankings until the canonical identity has been measured independently.
6. Compare before/after and control cohorts over time. No guarantees that timing or a single ranking change establishes causality.

Suggested observation schema (separate CSV/table):

`experiment_id,cohort,url,event_date,observed_at,http_status,redirect_target,declared_canonical,content_hash,language,google_selected_canonical,last_crawl,serp_device,geo,notes`

### Hard open questions

- Are retained hyperlink features on noncanonical duplicates ever consolidated at the source side (H005-A vs H005-B vs other)?
- Does Google perform link-scoring before or after the canonical representative decision, or both across update cycles?
- How much history is retained when content, hostname, owner, and intent change together?
- What determines convergence of canonical selection after contradictory hints or temporally unstable redirects?
- How do cross-language and `hreflang` groups affect index identity vs. locale-specific serving?
- How are soft-404 and spam classifications handled when permanent redirects are present?

## 7. Artifact index / reproducibility

- `implementations/canonical_graph_005.py`: synthetic URL entity resolver; duplicate clusters; redirect chains/cycles; two edge projections; PageRank adapter to Research 004.
- `tests/test_canonical_graph_005.py`: 13 tests (duplicate clustering, cross-language control, explicit 301 alias, 302 non-alias, chains, cycles, unrelated canonical, inbound links, conflicting projection, no fixed 301 penalty, cross-host matching, empty content, invalid input).
- `EVIDENCE_REGISTER_005.csv`: 13 source-linked claims and modeling limitations.
- `EXPERIMENT_TEMPLATE_005.csv`: observation columns, no fabricated real-world data.

```bash
python3 -m unittest discover -s tests -v
python3 -m implementations.canonical_graph_005
```

## 8. Interpretation and constraints

All API, source, and mathematical statements here are versioned to the retrieval date; source facts are not guarantees about internal 2026 Google code. Code contains no access to live rankings, GSC, or private site data. Even if a projection fits observed positions, SERP output alone cannot identify the underlying graph representation. Changes to hypotheses must be accompanied by a test, an explicit evidence upgrade or an assumption ledger entry.

# Research 024 — Candidate set identifiability and quantitative selection bias

## Core fact and citations

The [US antitrust 2024 opinion](https://caselaw.findlaw.com/court/us-dis-crt-dis-col/116454429.html) **fact 31** describes a retrieval funnel. It narrows a very large corpus to tens of thousands of candidates then hundreds for more detailed evaluation and finally approximately top10 shown. This is not an invariant production parameter. [Google Search Central](https://developers.google.com/search/docs/fundamentals/how-search-works) distinguishes crawl, index, serve and warns not all crawl/index/serve stages succeed. [Canonicalization docs](https://developers.google.com/search/docs/crawling-indexing/canonicalization) explicitly allow a chosen representative and, contextually, alternate URLs.

## A. Formal score inference fails without candidate set membership

Let hypothetical fine score `s(q,d)` be applied only to `C2(q)` selected from `C1(q)` retrieved from indexed documents.

```text
C1(q) = Retriever(q, index)
C2(q) = FilterForDetailedAssessment(q, C1(q))
Top(q) = Rank(C2(q), s(q,d), context, constraints)
```

A top-10 sample says nothing directly about `s(q,d)` for `d ∉ C2(q)`.

### Synthetic counterexample: selection vs scoring

| URL | Indexed? | In candidate C1? | In detailed set C2? | Hypothetical fine score | Visible top? |
|---|---|---|---|---:|---|
| A | Yes | No | No | 100 *if ever evaluated* | No |
| B | Yes | Yes | Yes | 50 | Yes |
| C | Yes | Yes | Yes | 40 | Yes |

A is *excluded before the score function is called*. Its conceptual high score does not guarantee visibility. In an alternative model with all documents retrieved but A receiving a low score, **the same visible B,C ranking can occur**. No actual Google score values were measured in this example.

## B. Query understanding can change the retrieved candidate set

The 2024 court notes spelling, synonyms, multiword segmentation and QBST salient term associations. The Google-owned [efficient query rewriting patent](https://patents.google.com/patent/US7840547B1/en) *proposes* caching frequent query fragment rewrites before sending to backend.

**Hypothetical:** a search for "adjust laptop brightness" may retrieve a guide using "change laptop brightness" through semantic matching despite no exact phrase in title/body; this is consistent with [Google's official example](https://www.google.com/search/howsearchworks/how-search-works/ranking-results/). It is not proof that a particular 2004 patent algorithm produced the match.

## C. Canonical clustering is a latent identity variable

Let duplicate URLs `a1,a2` belong to a Google-selected content cluster `K`. The result may show representative `a1` while `a2` doesn't show; `a2` did not necessarily receive a poor standalone score. Conversely, Google's docs allow `a2` to be served when context fits it better than `a1`.

Thus a SERP URL sample should be labeled `display_url`, `declared_canonical`, and `google_selected_canonical` separately. Third-party crawlers cannot verify the last field for competitor properties.

## D. Conditional probability illustration, not a secret rank formula

For nested inclusion stages in a proposed observational population:

```math
P(V)=P(I)P(R|I)P(H|R,I)P(V|H,R,I)
```

This is the elementary chain rule **if V ⊂ H ⊂ R ⊂ I**; no statistical independence is assumed. Google's exact real events may not be perfectly nested (e.g., canonical alternate serving), so this identity is deliberately illustrative of a simplified selection pipeline and not used to predict SEO results.

## E. What more data would identify?

- GSC URL Inspection for owned pages: index eligibility and **Google-selected canonical**; does not reveal candidate stage membership.
- Valid dated server logs: whether Googlebot fetched URL; does not prove indexing or scoring.
- Crawlable on-page HTML/JS: what can be discovered; not internal retrieval weights.
- Fixed query/device/geo SERP panel: visible outcomes and ranking; does not reveal missed candidates.
- Genuine independent Google-serving debug traces (not public): would be needed to identify QBST execution stages or candidate lists.
- Statistical natural experiments: can identify treatments under assumptions but NOT hidden private algorithm coefficients.

Never infer a numerical "recall threshold", QBST coefficient, index tier or a fixed 10000/500/10 architecture from these sources.

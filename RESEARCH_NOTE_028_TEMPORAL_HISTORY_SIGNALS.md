# Research 028 — Temporal signal lifecycle: document changes, domain repurposing, old links and URL migration

**Research date:** 2026-11-03  
**Status:** source-forensic phase completed; real-world causal tests **not performed**.  
**Research boundary:** no access to Google's live 2026 index, temporal feature values, scoring coefficients, backend traces or retained link graph. The note does not establish that historic patents run in production.

## Executive findings (not universal ranking recipes)

1. **US7346839B2 is the highest-value R028 source.** Google-owned historical patent *Information retrieval based on historical data* (priority **2003-09-30**, granted **2008-03-18**, Google Patents presently lists expired by lifetime) outlines query-conditioned use of document inception dates, substantive content change, link gain/loss, anchor edits, traffic, and topic changes. It **explicitly discusses expired domains repurposed by new owners** and proposes estimating the focus-change date and ignoring or discounting links/anchors from **before** that date. This proves a proposed technical mechanism, **not** Google Web 2026 implementation or a fixed discount rate. [R028-P01]
2. **Historical links are not necessarily timeless scalar equity.** Related Google-owned patent **US7797316B2** (2010 grant; common priority 2003) describes deriving document freshness from *referrer-document freshness* and link creation/removal intervals. This is a patent implementation class, not proof that today's Google grants a freshness bonus or uses this formula. [R028-P02]
3. **Leaked Content Warehouse schema exposes temporal/provenance attributes.** Publicly circulated schema describes `AnchorsAnchor.creationDate`, `deletionDate`, `sourceType`, `pagerankWeight`, `originalTargetDocid`, `forwardingTypes` and `expired`. It also contains `QualityTimebasedLastSignificantUpdate` date/source/uncertainty/adjustment descriptions. These fields indicate **representational capacity**; their population and effect on live ranking are unknown. The `expired` field should **not** be presented as proof that every old/expired link is discounted. [R028-L01, L02]
4. **Separate dates are available in leaked documentation:** `bylineDate`, `syntacticDate`, `semanticDate` refer to displayed, syntactic and semantic date concepts (documented by screenshots of the schema). A changed byline is not proof of a substantive content refresh or that Google updated its index. [R028-L03]
5. **Domain-registration history is a different feature family.** Leaked `RegistrationInfo` mentions `createdDate` and `expiredDate` as domain registration metadata; analyst explanations of a `hostAge` "sandbox fresh spam" field are **schema-derived and require cautious interpretation**. Neither provides a confirmed universal new-site sandbox duration nor proves an automatic penalty upon owner change. [R028-L04]
6. **Normal site migration and unrelated-domain repurposing are distinct tasks.** Current Google Search Central states permanent redirects are strong canonicalization hints and that *relevant* old-to-new URL mappings can transfer signals over recrawls. It advises keeping redirects generally >=1 year. But unrelated mass redirects can be treated as soft 404; old/redirected URLs may remain as alternate names. None of this guarantees that old off-topic links yield positive credit for arbitrary new content. [R028-A01, A02, A03]
7. **The Web spam policy is not an unconditional age ban.** Google explicitly defines expired-domain abuse as purchasing/repurposing primarily to manipulate ranking with little/no user value; it says using an old domain for a new, original user-first site is allowed. The category includes an example of casino content on a former elementary school domain. This is a policy classification, not a complete public description of algorithmic devaluation behavior. [R028-A04]
8. **Index/reprocess latency is real.** Google crawling documentation describes demand as a function of popularity, change, and other factors; new fetch or index request doesn't guarantee instant integration. Rankings after a change can lag because crawling, canonical updating, external-link recrawl and wider ranking systems run on different observable timescales. Specific asynchronous stages are a **plausible model**, not measured Google timers. [R028-A05, A06]
9. **Independent field observations are heterogeneous and weakly causal.** An Oct 2026 nonrandom single-owner study of 224 mostly idle aged domains reports median 251 referring domains but 96% with Semrush Authority Score <=2, **not a Google PageRank measure**. A 2020 one-domain redirect anecdote observed a rise in one term but lacks randomized controls and cannot establish broad persistence. They are useful *counterexamples to naive age/RD inference*, not validated weights. [R028-D01, D02]
10. Google Search Status history records 2026 core/spam updates and therefore must be included as an **independent time-varying confound** for retrospective changes. A date coincidence is not a proven causal attribution. [R028-A07]

## 1. Identity and signal lifecycle as a time-indexed model

We must track at least **six separate clocks**:
- **T_content:** actual server/main-body content change, title and outgoing links (verifiable via version snapshots).
- **T_fetch/render:** Googlebot's next verified fetch/render of relevant URLs, not HTTP deploy time.
- **T_index/canonical:** when the new document representation and selected canonical become visible to authorized inspection; not necessarily same day as fetch.
- **T_link_source:** when external sources changed and when Google could have discovered/recrawled them; *Ahrefs first/last-seen are third-party timestamps*.
- **T_rank_policy:** when ranking systems/models or spam/core systems changed at scale.
- **T_SERP:** country/device/query-specific observation time, including alternate-name serving and source-type composition.

**Toy decomposition (not a claim about Google's executable state):**

```text
DocumentState(t) = f(lastObservedContent, currentURLMap, canonicalGroup,
                     linkSnapshots, topicHistory, domainRegistrationHistory)
QueryState(t)    = g(query, locale, language, device, intent)
ObservedSERP(t)  = h(DocumentState(t), QueryState(t), competitors(t),
                     rankingSystemEpoch(t), displayPolicies(t))
```

The lack of actual `f,g,h` and unobserved candidate membership prevents recovering a proprietary signal-decay or migration-transfer formula from ranks.

### What "same domain" and "same document" do *not* guarantee

- A persistent **registrable domain name** can now point to new content, owner, IP or canonical identity.
- A persistent **URL path** can be crawled as a new content version; Google may re-evaluate whether links and anchors still describe it.
- A permanent 301 **is not** equivalent to independently validating all historical inbound links; the destination's relevance and index/quality eligibility remain constraints.
- An Ahrefs RD count **is not** an eligible-Google-link count. One domain can carry multiple versions, expired links, or neutralized anchors.
- A displayed old URL can be an *alternate name* to a new canonical and is not proof of separate old-document ranking.

## 2. What the 2003 patent actually proposes

Source: [US7346839B2](https://patents.google.com/patent/US7346839B2/en). Explicit mechanism classes:

- **Inception date** can be based on first discovery/registration/link observations, and is query-dependent: older may be preferred for some queries.
- **Content update score** can weigh changed *main-content portions* differently from boilerplate/navigation/date tags.
- **Link chronology** can consider inbound link velocity, appearance/loss, referrer reliability, link longevity, and legitimate-event spikes vs possible manufactured growth.
- **Anchor drift** can be evidence that the linked document's subject changed.
- **Expired domain repurposing** is explicitly named as a reason to find a *domain-focus change date* and potentially ignore/discount **pre-change links/anchors**.
- **Topic-set drift** can be interpreted as a change of owner/purpose and a reason to reassess historical evidence.
- An illustrative formula such as `H=L/log(F+2)` is **a patent example**, not a recovered Web Search ranking function.

**Important negative inferences:** Google's patent **does not** give a universal "X% topical similarity = 100% transfer" rule, a 2026 link-age decay curve, an operator to reset every domain on ownership change, or proof that all unrelated old links are ignored.

## 3. Leaked schema: exact fields vs unsupported extrapolations

Source: [third-party mirror of 2024 Content Warehouse API documentation](https://serpintelligence.io/google-leaked-api-reference-document/) (schema descriptions grade C; current rollout unknown).

| Field | What its documented description permits | Unsupported leap |
|---|---|---|
| `AnchorsAnchor.creationDate`, `deletionDate` | Record first/last anchor history and removal | "All link age boosts ranking" |
| `AnchorsAnchor.sourceType` | Distinguish quality classes of source documents | "Ahrefs DR directly maps to sourceType" |
| `AnchorsAnchor.pagerankWeight` | Store weight for linkmap pageranker | "We know final PageRank/Final IR" |
| `AnchorsAnchor.expired` | Boolean associated with expired-domain state | "Flag always sets weight to 0" |
| `AnchorsAnchor.forwardingTypes` | Indicate why anchor forwarded to canonical in certain docjoins | "Every redirect passes equal weight instantly" |
| `QualityTimebasedLastSignificantUpdate.date/source` | Timestamp and provenance of significant update | "Changing visible publication date resets trust" |
| `QualityTimebasedLastSignificantUpdateAdjustments` | Potential adjustment/upper bounds from passages, firstseen, content age | "Exact live content age and freshness boost recovered" |
| `RegistrationInfo` | Registration-related information attached to documents | "Domain age alone is Google authority" |

Do not convert schema attributes into claims of live production use without independent corroboration. Historical fields can be deprecated, debug-only or unpopulated; V1/V2 notes explicitly indicate uncertain rollout.

## 4. Transfer, memory and the 301/canonical paradox

Three separate mechanisms can coexist:
1. **Canonical and redirect signal consolidation:** Google supports legitimate migration of content, URL identity and relevant links without a fixed inherent PageRank-loss percentage on a 301.
2. **Historical link trust/topical continuity:** a *patented historical method* could disregard/dampen old anchors after a major topic change. This is NOT confirmed current implementation.
3. **Reprocessing delay:** Googlebot must discover relevant changes; old URL and links may continue to appear or be associated with alternate names during transition.

Therefore "`301` passes PageRank" and "a repurposed expired domain might not transmit old relevance" **are not contradictory statements**: the first describes migration mechanics and the second describes possible eligibility/history treatment. They do not imply a known exact combined weight.

**Scope contrast:**
- Same-site/same-topic one-to-one URL migration: strong public guidance that signals can consolidate over time.
- Repurposed unrelated expired domain: different intent/content/link-provenance conditions and explicit spam policy risk.
- Multiple old pages redirected to an unrelated homepage: official warning for soft-404 interpretation.
- Site-wide canonical across dissimilar main content: a preference hint, not guaranteed duplicate merging (R005/R027).

## 5. Falsifiable hypotheses (working, not findings)

- **H28-01 — Topical continuity:** after similar crawl/index history, more topically continuous URL changes retain relevant query visibility better than unrelated repurposing.
- **H28-02 — Legacy anchor discount:** legacy anchor text influence weakens following a sharp and independently observable subject/owner shift; may be confounded by policy, links and query changes.
- **H28-03 — Changed main content vs date-only:** substantive content revision yields different reprocessing/ranking than only changing byline/schema date; may vary by query-deserves-freshness.
- **H28-04 — Different clocks:** apparent "redirect failure" can precede full source/target/canonical recrawl integration; no universal recovery deadline.
- **H28-05 — Referrer lifecycle:** link losses, source-content rewrites and topic drift can change their value independently of raw RD counts.
- **H28-06 — Alternate name:** old domain in SERP after migration is compatible with new canonical, not necessarily historical scoring.
- **H28-07 — Update confounder:** simultaneous core/spam updates alter baseline and can mask or mimic site-intervention effects.
- **H28-08 — Host age metadata:** schema-exposed hostAge might interact with fresh-spam suppression, but no generic 6-month sandbox is established.

See [diagnostic matrix](TEMPORAL_IDENTITY_DIAGNOSTIC_028.csv) and [prospective protocol](EXPERIMENT_PROTOCOL_028_TEMPORAL.md) for competing explanations and observation requirements.

## 6. Independent studies: actual data but restricted inference

- [SEO Papers, 2026-10-17](https://www.seopapers.com/studies/do-old-domains-have-authority): 224 old domains, owned by one party and mostly idle; Semrush Authority Score used (not Google). Cross-sectional nonrandom study with no domain relaunch and no Google-rank outcome. Supports only that **age + vendor RD counts need not imply high vendor authority**.
- [Reputation X, retrospective account of 2020 redirect test](https://www.reputationx.com/blog/expired-domains): one test site, one expired-domain redirect and one keyword; reported beyond #100 -> #15 over two months, with content changes after early follow-up. It cannot separate the redirect from all temporal confounders or establish Google generally transfers old link equity. **Do not treat this as a controlled randomized experiment**.

Do not conflate this weak external evidence with the Court's engineering testimony or the patents.

## 7. Temporal research integrity

- Never label Ahrefs `first_seen` as Google's anchor creation date.
- Never interpret GSC's "last crawled" as "all scoring systems fully refreshed".
- Never assume a Google update caused a traffic fall because its dates overlap.
- Separate exact query/URL/device and old/new property views; do not equate property clicks with URL rank.
- Log whether a live URL is redirected, canonicalized, indexed, selected as an alternate, ranked, or omitted; these are different observed states.
- No universal 14-day transfer, 30-day penalty, 90-day freshness reset or one-year **maximum** exists in sources (one year is Google's **minimum redirect retention recommendation** for migrations).

## 8. What would upgrade the evidence

1. Independently replicated matched-cohort intervention with pre-registered comparisons of domain/content topical continuity and stable URL identity.
2. Same-query/device/GEO SERP panel plus dated crawl/index processing observations and no simultaneous unrelated edits.
3. Reliable old→new redirect maps, selected canonical and current vs historic source backlinks, without assuming vendor link-date equivalence.
4. Negative outcomes and source-type changes reported, not discarded.
5. New authenticated Google Web 2026 testimony on subject-shift treatment, **not** applying historical patent verbatim.

## Sources and provenance

- [R028-P01] Google LLC patent [US7346839B2](https://patents.google.com/patent/US7346839B2/en), priority 2003-09-30, grant 2008-03-18; specific sections *Content Updates/Changes*, *Link-Based Criteria*, *Anchor Text*, *Document Topics*.
- [R028-P02] Google LLC patent [US7797316B2](https://patents.google.com/patent/US7797316B2/en), priority 2003-09-30, grant 2010-09-14; freshness of linked document informed by referrer freshness and link lifespan.
- [R028-L01/02] [Content Warehouse API mirror](https://serpintelligence.io/google-leaked-api-reference-document/) — exact modules `AnchorsAnchor`, `QualityTimebasedLastSignificantUpdate`; internal field descriptions with uncertain provenance/current use.
- [R028-L03/04] [Michael King, iPullRank's 2024 schema review](https://ipullrank.com/google-algo-leak) — byline/syntactic/semantic dates, `RegistrationInfo`, reported `hostAge` comment; source is analyst review with embedded schema screenshots, not a ranking trace.
- [R028-A01] [Site moves with URL changes](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes), current public Google Search docs.
- [R028-A02] [Redirects and Google Search](https://developers.google.com/search/docs/crawling-indexing/301-redirects), current public Google Search docs.
- [R028-A03] [Specify canonical](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls), current public Google Search docs.
- [R028-A04] [Google expired domain abuse policy](https://developers.google.com/search/docs/essentials/spam-policies), current public docs, introduced 2024.
- [R028-A05] [Crawl budget management](https://developers.google.com/crawling/docs/crawl-budget), current crawling documentation.
- [R028-A06] [Ask Google to recrawl](https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl), current guidance, last updated 2025-12-10.
- [R028-A07] [Google Search Status Dashboard / Ranking history](https://status.search.google.com/products/rGHU1u87FJnkP6W2GwMi/history), chronological public update windows.
- [R028-D01] [SEO Papers nonrandom 224-domain audit, 2026-10-17](https://www.seopapers.com/studies/do-old-domains-have-authority).
- [R028-D02] [Reputation X account of one 2020 expired-redirect test](https://www.reputationx.com/blog/expired-domains).

**No private company domains, analytics, GSC, server logs, raw Ahrefs/Topvisor data or identifiable business metrics have been committed. No live SEO site was changed.**

# R028 — Retrospective and prospective temporal observation protocol

**Status: pre-registration template only; no ranking experiment has been run.**

## The unit of observation

`timestamp_local, timestamp_utc, query, country, language, device, search_mode, session_context, source_type, exact_ranking_url, target_rank, cohort_id, intent_class, event_id`

Maintain *separate tables* for:
- URL technical state: timestamp, HTTP status/redirect chain, rendered primary content hash, indexability, declared canonical, GSC-selected canonical (owned only), Googlebot last crawl when available.
- External link history: source exact URL/domain, target exact URL, anchor, surrounding topic, first/last seen **by the vendor**, change/disappearance, archive snapshot if legally available.
- Content edits: event type, timestamp, old/new versioned main-body text or fingerprints, title/meta differences, site-wide vs URL-specific changes.
- Algorithmic environment: official core/spam update start/end, other major search changes and SERP source-type entrants.
- Search outcomes: exact query rank URL, Top1/3/10/20 presence, country and device (do not invent missing positions).

## Phases

1. **Baseline:** freeze country/query/device/rank provider and derive the true pre-event trend; 8+ weeks are helpful but not a universal required threshold.
2. **Event:** separately timestamp each 301/canonical/content/link/host/owner event. Multiple simultaneous changes destroy most causal identifiability.
3. **Processing:** record when Googlebot recrawls affected URLs where logs or GSC can verify; check selected canonical, old/new URL and index coverage. Don't assume Google fully propagated signals.
4. **Post-event:** track matched queries and untreated comparable URL/page cohorts; mark official update windows and seasonality.
5. **Interpretation:** rank hypotheses according to reproducible measurements and explicit discriminants; publish negative results and alternative explanations.

## Optional comparisons

- Same-topic one-to-one migration versus unrelated repurposing: **observational** unless independently allocated/randomized; cannot force expired-domain abuse or artificial links as treatments.
- Substantive onpage update versus date-only change: compare matched evergreen and freshness-sensitive query clusters; hold site navigation, redirects and backlinks stable where possible.
- Historical link-source edit/deletion: timestamp source changes, target redirects and ranking URL changes in a controlled panel.
- Canonical cluster split/merge: compare selected canonical and indexed URL histories before inferring ranking-score change.

## Statistical caution

- Ranks are ordinal and bounded; vendor "not found" is censored at its scan depth, **not rank=101**.
- GSC impressions depend on query demand, SERP display eligibility and privacy/anonymization; do not sum omitted query rows as zero.
- Small numbers of domains cannot identify hidden coefficients; event studies with one treatment unit are descriptive.
- Same-date Google updates and competitor moves confound. Use difference-in-differences only when pre-trends and suitable controls support it, and report uncertainty.

## Output contract

`EVIDENCE -> OBSERVATION -> HYPOTHESIS -> DISCRIMINANT -> RESULT -> CONFIDENCE -> GENERALIZATION LIMIT`.

Private client/company GSC, Topvisor, Ahrefs and server logs remain out of this repository. Store protocols and sanitized aggregate examples only; use authorized secured environment for any real tests.

# Canonical is not the same thing as a displayed search URL

## Four distinct mechanisms

1. **HTTP URL resolution:** A URL can redirect or serve a document; redirect source can remain a known alias.
2. **Index-time canonical choice:** very similar primary content is clustered; Google selects a representative from several hints, sometimes differing from `rel=canonical`.
3. **Localized/alternate URL display:** an alternate URL may be displayed where it better suits a user's context even if the canonical document is another URL.
4. **Serving-time dedup + site diversity:** the set of displayed results can suppress similar docs or limit same-site appearances, subject to exceptions.

## Research beyond public help pages

Leaked Content Warehouse documentation contains `IndexingDocjoinerServingTimeClusterId` and `CompositeDocLocalizedVariations` fields for serving clusters and localized alternate names. It supports a **historical schema-level distinction** between independently searchable documents and results co-clustered for presentation. It does **not** show which production SERPs in 2026 use those fields.

Google employee Gary Illyes's explanation quoted in August 2026 discusses hreflang and canonical alternates, not a claim all hreflang pages must merge. Patent US8868559B2 describes one historical possible scoring-based representative choice; patent ownership is **not** deployment proof.

## Practical interpretation

If URL A appears in SERP and owned GSC selects URL B as canonical, don't automatically assign A an independent hidden score or all inbound links. Distinguish host names precisely, inspect redirects and main text, and record exact Google-selected canonical where ownership grants access. For competitor sites you usually **cannot** observe Google-selected canonical.

A same-domain count greater than two is compatible with Google's documented site-diversity exceptions; it does not by itself prove penalties were bypassed.

Full evidence, competing hypotheses and URLs: [R027](../RESEARCH_NOTE_027_CANONICAL_SERVING_IDENTITY.md).

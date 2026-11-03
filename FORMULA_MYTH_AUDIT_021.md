# Research 021 — Public 'Google ranking formula' claims: evidence audit

## Published 2024 'Full formula' is not an authenticated Google equation

An article in Search Engine Land, written by a third-party contributor on May 30, 2024, published a large illustrative expression `R=((w1*UgcScore+...)...)` with user-engagement, multimedia, links and site-quality terms. Its coefficients are denoted symbolically (w1, v1, x1, y1). Source: https://searchengineland.com/unpacking-googles-massive-search-documentation-leak-442716.

**Evidence status:** D-author-interpretation, NOT the 2024 Content Warehouse's released executable function, NOT court testimony and NOT an official Google Search scoring equation. Google spokesperson cautioned that the API material is incomplete/out of context and *did not disclose factor weights*. Source: https://searchengineland.com/google-responds-to-leak-documentation-lacks-context-442705.

Crucially, the 2025 original PXR0357 debugger notes give a **different, more reliable narrow mathematical clue**: top-level signals are linear combinations of logs of raw signals. This doesn't mean the 2024 contributor's expression is necessarily numerically impossible; it means one cannot claim that expression was *the* Google ranking function, and we cannot algebraically merge it with a private current score.

## Published 'pencil' pipeline illustration is not a measured 2026 ranking trace

Another Search Engine Land contributor article uses an imaginary pencil document traveling through QBST, Ascorer/Mustang, Superroot and Twiddlers, with convenient rank movements and toy multipliers (including 1.7), 1000 candidates and claims about 20 intermediate document versions. Source: https://searchengineland.com/how-google-search-ranking-works-445141.

**Source grade:** D-third-party illustration. The reported architecture names may be informed by the leak, but numeric examples, universal 1,000-to-10 counts, and 'expired domain topic change sets ALL signals to zero' are **not independently confirmed universal Google Web Search rules** in the audited 2025 DOJ exhibits. Do not use them as thresholds or guaranteed SEO tactics.

## Google Cloud ranking formulas belong to another product

Official Google Cloud Agent Search documentation *does* publish syntax for custom rank expressions, weighted combinations and `log`/`exp` functions. Source: https://docs.cloud.google.com/generative-ai-app-builder/docs/custom-ranking. That pertains to **Google Cloud Agent Search**, whose customers may customize ranking, NOT Google's proprietary **consumer Web Search** algorithm. Using it to validate a consumer Search formula is a category error.

## Core formula myth matrix

| Myth | Supported correction |
|---|---|
| 'Google's exact 2026 formula leaked in May 2024' | Leaked schema/field names, not source code/weights; 2025 exhibits expose partial aggregation principles |
| 'Every named API attribute contributes to ranks' | Some deprecated, unused, experimental, stored outside serving |
| 'Final IR = T* + Q* + Navboost + P*' | Overall combiner hidden; symbolic addition not disclosed |
| 'One new referring domain always increases Google score' | Actual accepted-link signals/filtering/calibration unknown |
| 'Exact word count 1500/3000 wins because log transformation' | Word count isn't identified as raw logged feature; no evidence |
| 'CTR = Navboost' | Navboost is query-doc historical interaction table; exposure/position bias and scoring unknown |
| 'RankEmbed semantic dot product is all of Google ranking' | RankEmbed one component among multiple traditional and ML features |
| 'Google site diversity always limits each host to two URLs' | Official docs explicitly allow exceptions |
| '20 intermediate versions neutralize dropped-domain penalty' | Anecdotal hypothetical number, not published required minimum |
| 'Google Cloud custom ranking expresses Google Web Search score' | Product category mismatch |

## Future evidence bar

Only label an equation `Google-reported` if it is quoted directly from a primary engineering court exhibit or official Google Web Search technical disclosure, with page and date, and only to the level of detail actually stated. Otherwise `analytical illustration` is required.

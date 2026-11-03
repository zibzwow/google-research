# Research 016 — Public SEO Study Quality Gates

Verified 2026-11-03. This is a **source-audit protocol** not a certification of causal update impacts.

## Gate 1 — Event and temporal provenance
- Official incident URL, type, precise start/end dates and timezone required.
- Treat rollout as exposure interval, not a single timestamp.
- For core updates wait at least a full week after completion to evaluate; the one-week pre/after windows generated in the CSV are a *proposed* design.
- **March 2026 core/spam are contaminated**: Mar 24–25 spam and Mar 27–Apr 8 core. Do not name a unique March cause from before/after aggregate snapshots.

## Gate 2 — Instrument integrity
- Name the vendor and metric: SISTRIX VI ≠ GSC clicks ≠ organic TOP3 share.
- GEO and language/device must be explicit. New York-only panel ≠ all US ≠ all web.
- Actual fixed keyword set/coverage documented; do not assume one vendor's "US" samples match another's.
- Record capture date and source verification time, especially after SISTRIX October 7 2026 disclosure of September divergent crawler SERPs.
- Top100 exit ≠ deindexing when deep organic result pages can be truncated or data stale.
- Explicitly distinguish organic links from videos, AI Overviews, ads, other features and destination redirects.

## Gate 3 — Selection and denominator
- Amsive = 2,076 extreme movers from four 500-domain lists; not representative of all domains.
- SISTRIX May = greatest 200 winners/losers per market; strong selection bias.
- SE Ranking = 100k fixed NYC queries across 20 niches; good consistency, one market.
- Raptive = >4,000 monetized network publishers; not representative of all sites or regulated affiliate GEOs.
- TJ Digital = primarily legitimate agency clients; 107 total, 100 valid, 77 clicks, 60 YoY and 71 ranking panels have **different denominators**.
- Never mix publisher GSC data, vendor VI, rank position and feature visibility as one score.

## Gate 4 — Alternative explanations / causal inference
- Contemporaneous site changes, migrations, robots/canonical changes, competing content and core/spam updates.
- Seasonality and genuine search interest, including brand demand.
- Query classification (navigation, information, transaction, local), not just website categories.
- Paid/AI Overview features changing click opportunity.
- Natural SEO actions/agency edits confounding before/after cohorts.
- T*, Q*, PageRank, Navboost and SpamBrain hidden variables are **not identified** by cohort aggregates.

## Gate 5 — Negative interpretation
- March YouTube loss, May YouTube gain -> cannot sustain a universal permanent 2026 YouTube penalty narrative.
- May SISTRIX YouTube VI gain, SE Ranking YouTube top3 share decline -> not a contradiction of private Google signal when denominators differ.
- Raptive ad-density resilience -> **not** a numerical Google clutterScore formula nor 1,200-word cut-off.
- Agency benign clients largely unaffected -> cannot conclude September spam update had no impact on spam sites.
- Query clicks down with stable rank -> cannot conclude ranking score dropped.

## Evidence scale
A = Google official rollout / general published behavior.
D-source = original publisher's self-reported measurement.
E = analyst hypothesis; not causal.
Keep source date and reporter incentives for each D-source entry.

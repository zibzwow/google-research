# PH-001 Data Export Quick Instructions — no paid API required

## Search Console UI (minimum)
- Property: include current original `https://1win-bet.ph/` and moved host if already verified. Avoid mixing Domain-property and URL-prefix-property aggregations without documenting scope.
- Performance → Search results → Web; Country: Philippines; Date custom **2026-04-01–2026-10-31** (or other fully finalized last date).
- Export → Excel (or Google Sheets/CSV equivalent); retain **Queries, Pages, Dates, Devices** tabs and the filter metadata. Suggested `gsc_PH_all_2026-04-01_2026-10-31.xlsx`.
- Make another export for **2026-10-15 through most recently finalized day**, same filters.
- Add **Page=exact URL /ph/** → Queries export; add **Page=exact URL /** → Queries export. These do NOT in general produce a daily joint query×page×device data cube.
- If moved, repeat for both old/new properties and mark dataset owner property.
- Optional authorized API: `dimensions=["date","page","query","device","country"]`; filter Philippines and Web, daily requests, finalized data, pagination. GSC anonymizes some queries, sorts by clicks, may truncate data. Google API documents max `rowLimit=25000` and further daily limits.
- **Please do not send API keys or account passwords**. Exported files are sufficient.

## Topvisor
- Export PH Google history for **2026-05-01–2026-11-02** as available.
- Required columns keyword, date, search engine, country, device if available, rank, **ranking URL if stored**; optional current SERP competitors.
- Export separate mobile and desktop tracked projects if both exist. Unknown historical mobile position stays unknown.

## Change log
- Use `CHANGE_LOG_TEMPLATE.csv` for 2026-09-01–2026-11-03 changes.
- Include migration decision as planned only if not implemented.
- If implemented, record first successful 301 and mapping, content change, hosting/Cloudflare, canonical, hreflang, sitemap, backlinks, security events and when Google started indexing new host.
- Record date and timezone; use "unknown" rather than guessed times.

## Index identity
- Screenshot for **root /** and **/ph/** from Google URL Inspection: on Google? Google-selected canonical? User canonical? Last crawl? Crawled as? Reason not indexed?
- If root→subdomain moved, collect same screenshots for a few matching old/new URLs.
- No need to send private account details or GSC ownership identity. Redact them.

## Next wave
- Ahrefs referring domains (1 domain = 1 example link) and new/lost per key URL, preferring source URL and last seen date.
- Server logs summarized by crawlers/status around suspected drop; redact IP and credentials.
- No revenue/FD/NGR required for identifying the ranking mechanism.

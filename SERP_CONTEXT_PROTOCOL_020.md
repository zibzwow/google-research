# Research 020 — SERP measurement protocol

Goal: Test the hypothesis that changing **only** Google Search interface language while keeping query, country, device, account and search mode fixed can change source/URL selection.

1. Select **ordinary Google Search** OR **Google Ads Ad Preview**, never mix the two as the intervention. Save search mode and complete query URL.
2. Keep South Korea target location, desktop, search query, account sign-in state, language filter setting, safe search and narrow capture time stable.
3. Make two near-synchronous captures with only interface language RU↔KO varied; repeat across multiple capture times and randomize first/second order.
4. Capture exact result URLs by inspecting link destinations (not Google truncated breadcrumbs), organic rank and SERP feature type.
5. Repeat with 1win korea, 1win login, 1win 후기 and 1win 공식 사이트, measuring whether result-source mix differs due to query task separately from language.
6. Check /ko/deunglog vs /ko/ and root URL exact indexability with publicly verifiable canonical/headers or authorized GSC URL Inspection.
7. Avoid using GSC owner card as a direct current ranking; it reports historical metrics for a property and is visible only to authorized users.
8. Exclude user-only GSC clicks, impressions, user profile or account screenshots from public-source archives without explicit permission.

Required output labels: query, capture_date_utc, country, device, search_mode, signed_in, interface_language, language_filter, rank, display_url, actual_url_verified, source_type, target_language, screenshot_id, notable_SERP_modules, measurement_limit.

Official docs: https://support.google.com/websearch/answer/13511324 ; https://support.google.com/google-ads/answer/148778 ; https://support.google.com/webmasters/answer/9419847
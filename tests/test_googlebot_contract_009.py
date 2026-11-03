"""Fixture-based protocol tests; they do not claim Google's internal implementation."""
import unittest
from datetime import datetime, timedelta, timezone

from implementations.googlebot_contract_009 import (
    RobotPolicy, RobotsPolicyStore, RobotsFetch, origin, encoded_path,
    ConditionalFetchCache, HTTPResponse, GOOGLEBOT_DOCUMENT_LIMIT, GOOGLEBOT_PDF_LIMIT,
    DeviceVariant, choose_rendered_document, verify_bot_fixture, feed_experiment_008,
)
from implementations.crawl_render_008 import CrawlRenderExperiment

A = 'https://example.test/a'
NOW = datetime(2026, 11, 3, tzinfo=timezone.utc)

class TestGooglebotProtocol009(unittest.TestCase):
    def test_origin_default_ports_and_protocol(self):
        self.assertEqual(origin('https://EXAMPLE.test:443/x'), origin('https://example.test/x'))
        self.assertNotEqual(origin('https://example.test/x'), origin('http://example.test/x'))
        self.assertNotEqual(origin('https://example.test:444/x'), origin(A))

    def test_invalid_urls_and_paths(self):
        for x in ('javascript:alert(1)', 'ftp://example.test/a', '/relative'):
            with self.assertRaises(ValueError):
                origin(x)
        with self.assertRaises(ValueError):
            encoded_path('relative', is_rule=True)

    def test_group_precedence_and_default(self):
        p = RobotPolicy.parse('User-agent: *\nDisallow: /\nUser-agent: Googlebot\nAllow: /open\nDisallow: /private')
        self.assertTrue(p.decision('https://e.test/open', 'googlebot').allowed)
        self.assertTrue(p.decision('https://e.test/random', 'googlebot').allowed)
        self.assertFalse(p.decision('https://e.test/private', 'googlebot').allowed)
        self.assertFalse(p.decision('https://e.test/open', 'otherbot').allowed)

    def test_merge_groups_and_no_sitemap_interruption(self):
        p = RobotPolicy.parse('User-agent: Googlebot\nDisallow: /alpha\nSitemap: https://e.test/map\n'
                              'User-agent: Googlebot\nDisallow: /beta\n')
        self.assertFalse(p.decision('https://e.test/alpha').allowed)
        self.assertFalse(p.decision('https://e.test/beta').allowed)

    def test_multiple_agents_in_group(self):
        p = RobotPolicy.parse('User-agent: Googlebot\nUser-agent: Custom\nDisallow: /private\n')
        self.assertFalse(p.decision('https://e.test/private', 'custom').allowed)

    def test_longest_rule_and_allow_tie(self):
        p = RobotPolicy.parse('User-agent:*\nDisallow:/private\nAllow:/private/public\nDisallow:/tie\nAllow:/tie')
        self.assertFalse(p.decision('https://e.test/private/x').allowed)
        self.assertTrue(p.decision('https://e.test/private/public/info').allowed)
        self.assertTrue(p.decision('https://e.test/tie').allowed)

    def test_wildcards_anchor_and_query(self):
        p = RobotPolicy.parse('User-agent:*\nDisallow: /*.php$\nAllow: /folder/public.php')
        self.assertFalse(p.decision('https://e.test/file.php').allowed)
        self.assertTrue(p.decision('https://e.test/file.php?a=1').allowed)
        self.assertTrue(p.decision('https://e.test/folder/public.php').allowed)
        self.assertTrue(p.decision('https://e.test/file.php7').allowed)

    def test_unicode_and_percent_path_equivalence(self):
        p = RobotPolicy.parse('User-agent: *\nDisallow: /информация')
        self.assertFalse(p.decision('https://e.test/%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D1%8F').allowed)
        self.assertFalse(p.decision('https://e.test/информация').allowed)

    def test_robots_cap(self):
        text = 'User-agent: *\nDisallow: /a\n' + ('#\n' * 260000) + 'Disallow: /b\n'
        p = RobotPolicy.parse(text)
        self.assertTrue(p.truncated)
        self.assertFalse(p.decision('https://e.test/a').allowed)
        self.assertTrue(p.decision('https://e.test/b').allowed)

    def test_unknown_policy_is_fail_closed(self):
        store = RobotsPolicyStore()
        self.assertFalse(store.decision(A, NOW).allowed)
        self.assertEqual(store.decision(A, NOW).reason, 'robots_not_observed_fail_closed')

    def test_cache_isolation_and_expiry(self):
        store = RobotsPolicyStore()
        store.observe(A, RobotsFetch(200,'User-agent: *\nDisallow: /a', ttl_hours=2), NOW)
        self.assertFalse(store.decision(A, NOW + timedelta(hours=1)).allowed)
        self.assertFalse(store.decision(A, NOW + timedelta(hours=3)).allowed)
        self.assertEqual(store.decision(A, NOW + timedelta(hours=3)).reason, 'robots_cache_expired_refresh_required')
        self.assertFalse(store.decision('http://example.test/a', NOW).allowed)
        self.assertFalse(store.decision('https://example.test:8181/a', NOW).allowed)

    def test_robots_4xx_is_open_not_restrict(self):
        store=RobotsPolicyStore(); store.observe(A,RobotsFetch(403),NOW)
        self.assertTrue(store.decision(A,NOW).allowed)

    def test_robots_5xx_initial_stop_and_fallback(self):
        store=RobotsPolicyStore()
        store.observe(A,RobotsFetch(200,'User-agent:*\nDisallow:/a'),NOW)
        start=NOW+timedelta(hours=1)
        store.observe(A,RobotsFetch(503),start)
        self.assertEqual(store.decision(A,start+timedelta(hours=11)).reason,'robots_5xx_initial_pause')
        self.assertFalse(store.decision(A,start+timedelta(hours=13)).allowed)
        self.assertTrue(store.decision(A,start+timedelta(days=32),site_available=True).allowed)
        self.assertFalse(store.decision(A,start+timedelta(days=32),site_available=False).allowed)

    def test_robots_429_and_no_cache(self):
        store=RobotsPolicyStore(); store.observe(A,RobotsFetch(429),NOW)
        self.assertFalse(store.decision(A,NOW).allowed)
        self.assertTrue(store.decision(A,NOW+timedelta(hours=13)).allowed)

    def test_robots_good_after_error_resets_failure(self):
        store=RobotsPolicyStore(); store.observe(A,RobotsFetch(503),NOW)
        store.observe(A,RobotsFetch(200,'User-agent:*\nDisallow:/private'),NOW+timedelta(hours=2))
        self.assertTrue(store.decision(A,NOW+timedelta(hours=3)).allowed)
        self.assertFalse(store.decision('https://example.test/private',NOW+timedelta(hours=3)).allowed)

    def test_etag_precedence_over_last_modified(self):
        cache=ConditionalFetchCache()
        cache.receive(A,HTTPResponse(200,b'body',{'ETag':'"v1"','Last-Modified':'Sun, 01 Nov 2026 12:00:00 GMT'}))
        self.assertEqual(cache.request_headers(A,conditional=True),{'If-None-Match':'"v1"'})
        self.assertEqual(cache.request_headers(A,conditional=False),{})

    def test_modified_since_if_etag_missing(self):
        c=ConditionalFetchCache(); c.receive(A,HTTPResponse(200,b'x',{'Last-Modified':'Sun'}))
        self.assertEqual(c.request_headers(A,conditional=True),{'If-Modified-Since':'Sun'})

    def test_304_reuses_body_and_refreshes_signal_possible(self):
        c=ConditionalFetchCache(); c.receive(A,HTTPResponse(200,b'original',{'ETag':'"e"'}))
        h=c.request_headers(A,conditional=True)
        r=c.receive(A,HTTPResponse(304),request_headers=h)
        self.assertEqual(r.effective_bytes,b'original')
        self.assertTrue(r.body_reused and r.signals_may_refresh)
        self.assertEqual(r.validator_used,'etag')

    def test_304_without_known_body_fails(self):
        with self.assertRaises(ValueError):
            ConditionalFetchCache().receive(A,HTTPResponse(304))

    def test_200_ordinary_byte_limit_and_header_budget(self):
        c=ConditionalFetchCache()
        r=c.receive(A,HTTPResponse(200,b'a'*(GOOGLEBOT_DOCUMENT_LIMIT+3)),header_bytes=500)
        self.assertEqual(len(r.effective_bytes),GOOGLEBOT_DOCUMENT_LIMIT-500)
        self.assertTrue(r.truncated)

    def test_pdf_special_limit(self):
        r=ConditionalFetchCache().receive(A,HTTPResponse(200,b'abc',content_type='application/pdf'))
        self.assertFalse(r.truncated)
        self.assertEqual(len(r.effective_bytes),3)
        self.assertGreater(GOOGLEBOT_PDF_LIMIT,GOOGLEBOT_DOCUMENT_LIMIT)

    def test_non_200_no_new_body_cache(self):
        c=ConditionalFetchCache(); r=c.receive(A,HTTPResponse(503,b'error'))
        self.assertEqual(r.effective_bytes,b'')
        self.assertNotIn(A,c.cache)

    def test_mobile_first_content_selection(self):
        v=DeviceVariant(A,'<main>mobile version</main>','<main>desktop only</main>')
        self.assertIn('mobile',choose_rendered_document(v).selected_html)
        self.assertIn('desktop',choose_rendered_document(v,device='desktop').selected_html)

    def test_supplied_rendered_html_no_js_simulated(self):
        v=DeviceVariant(A,'shell','desktop',supplied_mobile_render='<main>JS text</main>')
        r=choose_rendered_document(v)
        self.assertEqual(r.rendered_source,'supplied_rendered_html')
        self.assertIn('JS text',r.selected_html)

    def test_blocked_resources_fall_back(self):
        v=DeviceVariant(A,'raw','desktop',supplied_mobile_render='finished',blocked_resources=('main.js',))
        r=choose_rendered_document(v)
        self.assertEqual(r.selected_html,'raw')
        self.assertTrue(r.warnings)

    def test_user_interaction_never_auto_executed(self):
        v=DeviceVariant(A,'raw','desktop',requires_user_interaction=True)
        self.assertIn('interaction_required_not_simulated',choose_rendered_document(v).warnings)

    def test_verify_googlebot_fixture_checks_reverse_and_forward(self):
        self.assertTrue(verify_bot_fixture('2001:db8::1','crawl.googlebot.com',['2001:db8::1']))
        self.assertFalse(verify_bot_fixture('2001:db8::1','crawl.googlebot.com',['2001:db8::2']))
        self.assertFalse(verify_bot_fixture('192.0.2.1','fakegooglebot.com',['192.0.2.1']))
        self.assertFalse(verify_bot_fixture('192.0.2.1','crawler.google.com.evil.test',['192.0.2.1']))

    def test_r008_adapter_feeds_truncated_html_not_full_render(self):
        c=ConditionalFetchCache()
        r=c.receive(A,HTTPResponse(200,b'<main>original</main>' + b'!'*(GOOGLEBOT_DOCUMENT_LIMIT)))
        e=CrawlRenderExperiment()
        rendered=feed_experiment_008(e,DeviceVariant(A,'raw','desktop',supplied_mobile_render='<main>UNREACHABLE</main>'),r,
                                     robots_decision=RobotPolicy.parse('User-agent:*\nAllow:/').decision(A))
        self.assertEqual(rendered.rendered_source,'truncated_source_only')
        self.assertIsNone(e.fixtures[A].rendered_html)
        self.assertEqual(len(e.fixtures[A].html.encode('utf-8')),GOOGLEBOT_DOCUMENT_LIMIT)

    def test_adapter_unblocked_uses_supplied_render(self):
        c=ConditionalFetchCache()
        r=c.receive(A,HTTPResponse(200,b'<main>raw</main>'))
        e=CrawlRenderExperiment()
        v=DeviceVariant(A,'<main>raw</main>','desktop',supplied_mobile_render='<main>mobile</main>')
        feed_experiment_008(e,v,r,robots_decision=RobotPolicy.parse('User-agent:*\nAllow:/').decision(A))
        self.assertIn('mobile',e.fixtures[A].rendered_html)

if __name__=='__main__': unittest.main()

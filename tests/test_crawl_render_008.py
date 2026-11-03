"""Research 008: offline, deterministic scheduling laboratory, not Google internals."""
import unittest
from implementations.crawl_render_008 import (
    CrawlRenderExperiment, ResponseFixture, html_signals,
)

A = 'https://example.test/a'
B = 'https://example.test/b'
C = 'https://else.test/c'
BODY = '<html><body><main>Substantial and original example document about search indexing and crawling patterns</main></body></html>'


class CrawlRender008Tests(unittest.TestCase):
    def make(self, *, delay=1, render=2, fetch=3, host=2, recrawl=3):
        return CrawlRenderExperiment(render_delay=delay, render_capacity=render,
                                     fetch_budget=fetch, host_capacity=host,
                                     base_recrawl=recrawl)

    def test_render_queue_causes_lag(self):
        e = self.make(delay=2)
        e.set_fixture(ResponseFixture(A, html=BODY))
        e.discover(A)
        self.assertEqual(e.step(0).index_version, 0)
        self.assertEqual(e.step(1).visible_urls, ())
        result = e.step(2)
        self.assertEqual(result.visible_urls, (A,))
        self.assertEqual(result.index_updates, (A,))
        self.assertEqual(e.processed[A].processed_tick, 2)

    def test_robots_disallow_no_fetch_no_removal(self):
        e = self.make(recrawl=2)
        e.set_fixture(ResponseFixture(A, html=BODY))
        e.discover(A)
        e.step(0); e.step(1)
        e.set_fixture(ResponseFixture(A, html=BODY, robots_allowed=False, header_noindex=True))
        r = e.step(2)
        self.assertEqual(r.robots_blocked, (A,))
        self.assertNotIn(A, r.fetched)
        self.assertIn(A, r.visible_urls)

    def test_source_html_discovers_links_before_render(self):
        e = self.make()
        e.set_fixture(ResponseFixture(A, html=BODY+'<a href="/b">B</a>'))
        e.set_fixture(ResponseFixture(B, html=BODY+' plus extra content'))
        e.discover(A)
        e.step(0)
        self.assertIn(B, e.known)
        self.assertEqual(e.known[B].discovered_tick, 1)
        self.assertIn(B, e.step(1).fetched)

    def test_rendered_links_discovered_after_render(self):
        e = self.make(delay=2)
        e.set_fixture(ResponseFixture(A, html=BODY, rendered_html=BODY+'<a href="/b">B</a>'))
        e.set_fixture(ResponseFixture(B, html=BODY))
        e.discover(A)
        e.step(0)
        self.assertNotIn(B, e.known)
        e.step(1); e.step(2)
        self.assertIn(B, e.known)
        self.assertEqual(e.known[B].discovered_tick, 3)

    def test_304_reuses_previous_version(self):
        e = self.make(recrawl=2)
        e.set_fixture(ResponseFixture(A, html=BODY))
        e.discover(A); e.step(0); first=e.step(1)
        version=first.index_version
        e.set_fixture(ResponseFixture(A, status=304))
        r=e.step(2)
        self.assertEqual(r.not_modified, (A,))
        self.assertEqual(r.index_version, version)
        self.assertEqual(r.visible_urls, (A,))

    def test_304_during_pending_render_does_not_invalidate_work(self):
        e=self.make(delay=3,recrawl=2)
        e.set_fixture(ResponseFixture(A,html=BODY))
        e.discover(A);e.step(0)
        e.set_fixture(ResponseFixture(A,status=304))
        e.step(1);e.step(2)
        self.assertIn(A,e.step(3).visible_urls)

    def test_304_without_previous_cache_warns(self):
        e=self.make()
        e.set_fixture(ResponseFixture(A,status=304))
        e.discover(A)
        self.assertIn('304_without_cached_200:'+A, e.step(0).warnings)

    def test_noindex_header_skips_render(self):
        e=self.make()
        e.set_fixture(ResponseFixture(A,html=BODY,header_noindex=True))
        e.discover(A)
        r=e.step(0)
        self.assertNotIn(A,r.visible_urls)
        self.assertEqual(r.queued_render,0)
        self.assertEqual(e.processed[A].reason, 'noindex_before_render')

    def test_noindex_meta_after_render_removes_existing(self):
        e=self.make(recrawl=2)
        e.set_fixture(ResponseFixture(A, html=BODY))
        e.discover(A);e.step(0);e.step(1)
        e.set_fixture(ResponseFixture(A,html=BODY,
            rendered_html=BODY.replace('<main>', '<head><meta name="robots" content="noindex"></head><main>')))
        e.step(2)
        self.assertIn(A,e.step(3).index_updates)
        self.assertNotIn(A,e.index_state.graph_nodes if e.index_state else ())
        self.assertEqual(e.processed[A].reason, 'noindex_after_render')

    def test_404_removes_after_recrawl(self):
        e=self.make(recrawl=2)
        e.set_fixture(ResponseFixture(A,html=BODY))
        e.discover(A);e.step(0);e.step(1)
        e.set_fixture(ResponseFixture(A,status=404))
        r=e.step(2)
        self.assertNotIn(A,r.visible_urls)
        self.assertEqual(e.processed[A].reason, 'nonindexable_response')

    def test_503_backoff_and_keeps_previous_index(self):
        e=self.make(recrawl=2)
        e.set_fixture(ResponseFixture(A,html=BODY))
        e.discover(A);e.step(0);e.step(1)
        e.set_fixture(ResponseFixture(A,status=503))
        r=e.step(2)
        self.assertIn(A,r.visible_urls)
        self.assertEqual(e.known[A].next_due,6)

    def test_priority_with_fetch_budget(self):
        e=self.make(fetch=1,host=1)
        e.set_fixture(ResponseFixture(A,html=BODY))
        e.set_fixture(ResponseFixture(B,html=BODY))
        e.discover(A,demand=1)
        e.discover(B,demand=10)
        self.assertEqual(e.step(0).fetched,(B,))
        self.assertEqual(e.step(1).fetched,(A,))

    def test_capacity_per_host(self):
        e=self.make(fetch=3,host=1)
        for url in (A,B,C):
            e.set_fixture(ResponseFixture(url,html=BODY))
            e.discover(url)
        r=e.step(0)
        self.assertEqual(len(r.fetched),2)
        self.assertIn(C,r.fetched)

    def test_stale_render_generation_discarded(self):
        e=self.make(delay=3,recrawl=2)
        e.set_fixture(ResponseFixture(A,html=BODY))
        e.discover(A);e.step(0)
        e.set_fixture(ResponseFixture(A,html=BODY+' new'))
        e.step(1);e.step(2)
        r=e.step(3)
        self.assertTrue(any(x.startswith('stale_render_discarded:') for x in r.events))
        self.assertEqual(r.index_version,0)
        self.assertIn(A,e.step(5).visible_urls)

    def test_redirect_target_discovered_and_aliases_after_both_fetched(self):
        e=self.make(recrawl=4)
        e.set_fixture(ResponseFixture(A,status=301,redirect_to=B))
        e.set_fixture(ResponseFixture(B,html=BODY))
        e.discover(A)
        e.step(0)
        self.assertIn(B,e.known)
        e.step(1)
        r=e.step(2)
        self.assertEqual(r.visible_urls,(B,))
        self.assertEqual(e.index_state.aliases[A],B)

    def test_html_parser_ignores_javascript_string_hrefs(self):
        noindex, links=html_signals('<script>"<a href=\\"/fake\\">"</script><a href="/real">A</a>', A)
        self.assertFalse(noindex)
        self.assertIn('https://example.test/real',links)
        self.assertNotIn('https://example.test/fake',links)

    def test_invalid_fixtures_ticks_and_budget(self):
        with self.assertRaises(ValueError):
            ResponseFixture('invalid',status=200)
        with self.assertRaises(ValueError):
            ResponseFixture(A,status=301)
        with self.assertRaises(ValueError):
            CrawlRenderExperiment(fetch_budget=0)
        e=self.make()
        with self.assertRaises(ValueError):
            e.step(-1)
        e.step(0)
        with self.assertRaises(ValueError):
            e.step(0)
        with self.assertRaises(ValueError):
            e.discover('javascript:bad')


if __name__ == '__main__':
    unittest.main()

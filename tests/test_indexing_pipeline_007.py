"""Local integration experiments. Assertions test our hypotheses, not Google's internals."""
import unittest
from implementations.indexing_pipeline_007 import Batch, ObservedPage, IndexingExperiment
from implementations.link_graph_004 import Link

A = "https://demo.test/a"
B = "https://demo.test/b"
OLD = "http://demo.test/old"
DON = "https://external.test/donor"
OUT = "https://demo.test/ref"
TMP = "https://demo.test/temporary"
TEXT = ("A substantial original article about document processing and indexing for "
        "search engines, useful educational content and signals")
OTHER = ("An entirely different article covering marine mammals and coastal "
         "ecosystems with scientific details")
HTML = lambda x: "<html><body><main>" + x + "</main></body></html>"
T1 = "2026-11-01T10:00:00+00:00"
T2 = "2026-11-02T10:00:00+00:00"
T3 = "2026-11-03T10:00:00+00:00"


def initial(policy="incoming_only"):
    exp = IndexingExperiment(projection=policy)
    state = exp.ingest(Batch(T1, (
        ObservedPage(A, HTML(TEXT), canonical_to=A, in_sitemap=True),
        ObservedPage(B, HTML(TEXT), canonical_to=A),
        ObservedPage(OLD, status=301, redirect_to=A),
        ObservedPage(DON, HTML(OTHER)),
        ObservedPage(OUT, HTML("References and associated papers on another distinct topic")),
        ObservedPage(TMP, status=302, redirect_to=A),
    ), (
        Link(DON, OLD), Link(OUT, B), Link(B, OUT),
        Link(A, DON), Link(DON, TMP)
    )))
    return exp, state


class TestIndexingPipeline007(unittest.TestCase):
    def test_exact_duplicates_canonical_redirect(self):
        _, s = initial()
        self.assertIn((A, B), s.clusters)
        self.assertEqual(s.aliases[B], A)
        self.assertEqual(s.aliases[OLD], A)
        self.assertNotIn(TMP, s.aliases)

    def test_stale_records_not_implicitly_deleted(self):
        x, _ = initial()
        s = x.ingest(Batch(T2, (ObservedPage(B, HTML(OTHER), canonical_to=B),)))
        self.assertIn(A, s.fingerprints)
        self.assertEqual(s.crawled_at[A], T1)
        self.assertEqual(s.crawled_at[B], T2)
        self.assertTrue(any("retained" in w for w in s.warnings))

    def test_split_after_body_change(self):
        x, _ = initial()
        s = x.ingest(Batch(T2, (ObservedPage(B, HTML(OTHER), canonical_to=B),)))
        self.assertNotIn((A, B), s.clusters)
        self.assertEqual(s.aliases[B], B)
        self.assertTrue(any(
            e.kind == "canonical_alias_changed" and e.subject == B for e in s.events
        ))
        self.assertTrue(any(
            e.kind == "changed_primary_content" and e.subject == B for e in s.events
        ))
        self.assertTrue(any(e.kind == "cluster_membership_changed" for e in s.events))

    def test_redirect_chain_after_main_migration(self):
        x, _ = initial()
        x.ingest(Batch(T2, (ObservedPage(B, HTML(OTHER), canonical_to=B),)))
        s = x.ingest(Batch(T3, (ObservedPage(A, status=301, redirect_to=B),)))
        self.assertEqual(s.aliases[A], B)
        self.assertEqual(s.aliases[OLD], B)
        self.assertEqual(s.crawled_at[DON], T1)
        self.assertAlmostEqual(sum(s.page_rank.values()), 1.0)

    def test_graph_policies_differ(self):
        _, a = initial("incoming_only")
        _, b = initial("both_endpoints")
        ea = {(e.source, e.target) for e in a.graph_edges}
        eb = {(e.source, e.target) for e in b.graph_edges}
        self.assertNotIn((A, OUT), ea)
        self.assertIn((A, OUT), eb)
        self.assertNotEqual(a.page_rank, b.page_rank)

    def test_temp_and_missing_target_out_of_graph(self):
        _, s = initial()
        self.assertNotIn(TMP, s.graph_nodes)
        self.assertGreater(s.discarded_edges, 0)
        self.assertNotIn(
            (DON, TMP), {(e.source, e.target) for e in s.graph_edges}
        )

    def test_no_js_execution_html_and_rendered_inputs(self):
        url = "https://demo.test/render"
        x = IndexingExperiment()
        s = x.ingest(Batch(T1, (
            ObservedPage(
                url, HTML("Initial text"), rendered_html=HTML("Rendered text")
            ),
        )))
        self.assertEqual(s.fingerprints[url].text, "rendered text")
        self.assertEqual(s.fingerprints[url].source, "rendered_html")

    def test_timestamps_and_duplicate_urls_rejected(self):
        x, s = initial()
        with self.assertRaises(ValueError):
            x.ingest(Batch(T1, (ObservedPage(A),)))
        with self.assertRaises(ValueError):
            x.ingest(Batch("2026-11-02T10:00:00", (ObservedPage(A),)))
        with self.assertRaises(ValueError):
            x.ingest(Batch(T2, (ObservedPage(A), ObservedPage(A))))
        self.assertIs(x.state, s)

    def test_failed_batch_does_not_mutate_ledger(self):
        x, s = initial()
        with self.assertRaises(ValueError):
            x.ingest(Batch(T2, (ObservedPage(""),)))
        self.assertIs(x.state, s)
        self.assertEqual(x.crawled_at[A], T1)

    def test_graph_mass_across_all_stages(self):
        x, s1 = initial()
        s2 = x.ingest(Batch(T2, (ObservedPage(B, HTML(OTHER), canonical_to=B),)))
        s3 = x.ingest(Batch(T3, (ObservedPage(A, status=301, redirect_to=B),)))
        for s in (s1, s2, s3):
            self.assertAlmostEqual(sum(s.page_rank.values()), 1.0, places=10)
            self.assertTrue(all(p >= 0 for p in s.page_rank.values()))

    def test_unchanged_recrawl_does_not_change_content(self):
        x, _ = initial()
        s = x.ingest(Batch(T2, (
            ObservedPage(A, HTML(TEXT), canonical_to=A, in_sitemap=True),
        )))
        self.assertFalse(any(
            e.kind == "changed_primary_content" for e in s.events
        ))
        self.assertEqual(s.crawled_at[A], T2)

    def test_404_removes_live_document_and_redirects_cannot_target_it(self):
        x, _ = initial()
        s = x.ingest(Batch(T2, (ObservedPage(A, status=404),)))
        self.assertNotIn(A, s.graph_nodes)
        self.assertNotIn(OLD, s.aliases)
        self.assertTrue(any("ends at HTTP 404" in w for w in s.warnings))

    def test_experiment_validates_parameters(self):
        with self.assertRaises(ValueError):
            IndexingExperiment(projection="unknown")
        with self.assertRaises(ValueError):
            IndexingExperiment(max_hamming=65)
        with self.assertRaises(ValueError):
            IndexingExperiment(min_jaccard=-0.1)

    def test_reordered_input_deterministic(self):
        _, a = initial()
        pages = [
            ObservedPage(A, HTML(TEXT), canonical_to=A, in_sitemap=True),
            ObservedPage(B, HTML(TEXT), canonical_to=A),
            ObservedPage(OLD, status=301, redirect_to=A),
            ObservedPage(DON, HTML(OTHER)),
            ObservedPage(OUT, HTML("References and associated papers on another distinct topic")),
            ObservedPage(TMP, status=302, redirect_to=A),
        ]
        links = [
            Link(DON, OLD), Link(OUT, B), Link(B, OUT),
            Link(A, DON), Link(DON, TMP)
        ]
        b = IndexingExperiment().ingest(Batch(
            T1, tuple(reversed(pages)), tuple(reversed(links))
        ))
        self.assertEqual(a.aliases, b.aliases)
        self.assertEqual(a.clusters, b.clusters)
        self.assertEqual(a.page_rank, b.page_rank)


if __name__ == "__main__":
    unittest.main()

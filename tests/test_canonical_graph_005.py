import unittest
from implementations.canonical_graph_005 import (
    Page, Link, jaccard, resolve_identity, project_link_graph,
    rank_projection,
)

A = "https://unit.test/main"
B = "https://unit.test/variant"
OLD = "http://unit.test/old"
TMP = "https://unit.test/temporary"
DON = "https://unit.test/donor"
OUT = "https://unit.test/out"
BODY = "one two three four five six seven eight nine ten eleven twelve thirteen"


class CanonicalGraph005Tests(unittest.TestCase):
    def sample(self):
        docs = [Page(A, BODY, in_sitemap=True), Page(B, BODY, canonical_to=A),
                Page(OLD, status=301, redirect_to=A),
                Page(TMP, status=302, redirect_to=A),
                Page(DON, "nonmatching entirely different text content with many words"),
                Page(OUT, "another separate page with extra unrelated text content")]
        return docs

    def test_near_duplicate_clusters_and_canonical_hint(self):
        d = resolve_identity(self.sample())
        self.assertEqual(d.aliases[A], A)
        self.assertEqual(d.aliases[B], A)
        self.assertIn(tuple(sorted([A, B])), d.duplicate_groups)

    def test_permanent_redirect_alias(self):
        d = resolve_identity(self.sample())
        self.assertEqual(d.aliases[OLD], A)
        self.assertEqual(d.redirects[OLD], A)

    def test_temporary_redirect_not_automatically_aliased(self):
        d = resolve_identity(self.sample())
        self.assertNotIn(TMP, d.aliases)
        self.assertTrue(any("temporary redirect" in w for w in d.warnings))

    def test_redirect_chain(self):
        start = "https://unit.test/first"
        docs = self.sample() + [Page(start, status=308, redirect_to=OLD)]
        d = resolve_identity(docs)
        self.assertEqual(d.aliases[start], A)

    def test_redirect_cycle_not_merged(self):
        docs = [Page("x", status=301, redirect_to="y"),
                Page("y", status=308, redirect_to="x")]
        d = resolve_identity(docs)
        self.assertNotIn("x", d.aliases)
        self.assertNotIn("y", d.aliases)
        self.assertTrue(any("redirect cycle" in w for w in d.warnings))

    def test_unrelated_canonical_does_not_merge(self):
        docs = [Page(A, BODY, canonical_to=OUT), Page(OUT, "completely unrelated language and content about penguins marine life")]
        d = resolve_identity(docs)
        self.assertEqual(d.aliases[A], A)
        self.assertTrue(any("hint not used" in w for w in d.warnings))

    def test_cross_language_identical_body_not_auto_clustering(self):
        docs = [Page(A, BODY, language="en"), Page(B, BODY, language="ko")]
        d = resolve_identity(docs)
        self.assertEqual(d.aliases[A], A)
        self.assertEqual(d.aliases[B], B)

    def test_incoming_links_to_old_and_duplicate_map_to_canonical(self):
        docs = self.sample()
        links = [Link(DON, OLD), Link(OUT, B), Link(DON, TMP)]
        d = resolve_identity(docs)
        graph = project_link_graph(docs, links, d)
        self.assertIn((DON, A), {(e.source, e.target) for e in graph.edges})
        self.assertIn((OUT, A), {(e.source, e.target) for e in graph.edges})
        self.assertIn((DON, TMP), {(e.source, e.target) for e in graph.edges})
        self.assertNotIn(OLD, graph.nodes)
        self.assertIn(TMP, graph.nodes)

    def test_incoming_only_and_both_endpoints_differ_on_duplicate_outlinks(self):
        docs = self.sample()
        edges = [Link(B, OUT), Link(A, DON), Link(DON, OLD)]
        d = resolve_identity(docs)
        incoming = project_link_graph(docs, edges, d, policy="incoming_only")
        both = project_link_graph(docs, edges, d, policy="both_endpoints")
        self.assertNotIn((A, OUT), {(e.source, e.target) for e in incoming.edges})
        self.assertIn((A, OUT), {(e.source, e.target) for e in both.edges})
        self.assertNotEqual(rank_projection(incoming).scores, rank_projection(both).scores)
        self.assertAlmostEqual(sum(rank_projection(both).scores.values()), 1.0)

    def test_no_fixed_penalty_for_301_hops_in_projection(self):
        first = "https://unit.test/first"
        docs = self.sample() + [Page(first, status=301, redirect_to=OLD)]
        d = resolve_identity(docs)
        links = [Link(DON, first)]
        g = project_link_graph(docs, links, d)
        self.assertIn((DON, A), {(e.source, e.target) for e in g.edges})
        self.assertNotIn(first, g.nodes)
        # This is an absence of an artificial penalty, not proof of Google's internals.

    def test_same_language_same_body_can_cluster_across_hosts(self):
        docs = [Page(A, BODY, in_sitemap=True), Page("https://other.test/page", BODY, canonical_to=A)]
        d = resolve_identity(docs)
        self.assertEqual(d.aliases["https://other.test/page"], A)

    def test_empty_content_no_false_duplicate(self):
        self.assertEqual(jaccard("", ""), 0.0)
        docs = [Page(A, ""), Page(B, "")]
        d = resolve_identity(docs)
        self.assertEqual(d.aliases[A], A)
        self.assertEqual(d.aliases[B], B)

    def test_bad_input_validation(self):
        with self.assertRaises(ValueError):
            resolve_identity([Page(A, BODY), Page(A, BODY)])
        with self.assertRaises(ValueError):
            resolve_identity([Page(A, BODY)], similarity_threshold=1.1)
        with self.assertRaises(ValueError):
            project_link_graph(self.sample(), [Link(DON, "absent")], resolve_identity(self.sample()))
        with self.assertRaises(ValueError):
            project_link_graph(self.sample(), [], resolve_identity(self.sample()), policy="wrong")


if __name__ == '__main__':
    unittest.main()

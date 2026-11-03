import math
import unittest
from implementations.link_graph_004 import Link, compute_pagerank

class LinkGraph004Tests(unittest.TestCase):
    def test_symmetric_cycle_uniform(self):
        p = compute_pagerank("abc", [Link("a", "b"), Link("b", "c"), Link("c", "a")])
        self.assertTrue(all(abs(v - 1/3) < 1e-10 for v in p.scores.values()))
        self.assertAlmostEqual(sum(p.scores.values()), 1.0, places=11)

    def test_dangling_conserves_mass(self):
        p = compute_pagerank("abc", [Link("a", "b")])
        self.assertAlmostEqual(sum(p.scores.values()), 1.0, places=11)
        self.assertIn("b", p.dangling_nodes)
        self.assertIn("c", p.dangling_nodes)

    def test_seeded_teleport_on_all_dangling(self):
        p = compute_pagerank("abc", [], mode="seeded", teleport={"a": 3, "b": 1})
        self.assertAlmostEqual(p.scores["a"], 0.75, places=11)
        self.assertAlmostEqual(p.scores["b"], 0.25, places=11)
        self.assertAlmostEqual(p.scores["c"], 0, places=11)

    def test_weighted_transitions_alter_rank(self):
        links = [Link("a", "b", 10), Link("a", "c", 1), Link("b", "a"), Link("c", "a")]
        equal = compute_pagerank("abc", links, mode="classic")
        weighted = compute_pagerank("abc", links, mode="weighted")
        self.assertAlmostEqual(equal.scores["b"], equal.scores["c"], places=11)
        self.assertGreater(weighted.scores["b"], weighted.scores["c"])
        self.assertAlmostEqual(sum(weighted.scores.values()), 1, places=11)

    def test_nofollow_is_metadata_not_guessed_weight(self):
        a = compute_pagerank("ab", [Link("a", "b", rel="nofollow")])
        b = compute_pagerank("ab", [Link("a", "b")])
        self.assertEqual(a.scores, b.scores)

    def test_duplicate_unweighted_edges_do_not_multiply(self):
        a = compute_pagerank("abc", [Link("a", "b"), Link("a", "c")])
        b = compute_pagerank("abc", [Link("a", "b"), Link("a", "b"), Link("a", "c")])
        self.assertEqual(a.scores, b.scores)

    def test_invalid_edges_and_weights(self):
        with self.assertRaises(ValueError):
            compute_pagerank(["a"], [Link("a", "missing")])
        with self.assertRaises(ValueError):
            compute_pagerank(["a", "b"], [Link("a", "b", float('nan'))])
        with self.assertRaises(ValueError):
            compute_pagerank(["a"], [], teleport={"a": 0})

    def test_convergence_and_permutation_invariance(self):
        links = [Link("a", "b"), Link("b", "a"), Link("b", "c")]
        a = compute_pagerank(["a", "b", "c"], links)
        b = compute_pagerank(["c", "a", "b"], reversed(links))
        self.assertEqual(a.scores, b.scores)
        self.assertLessEqual(a.residual_l1, 1e-12)
        self.assertTrue(all(math.isfinite(v) for v in a.scores.values()))

if __name__ == '__main__':
    unittest.main()

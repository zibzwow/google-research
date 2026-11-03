"""Tests for a purely pedagogical, not Google-derived signal pipeline."""
import importlib.util
from pathlib import Path
import unittest

source = Path(__file__).resolve().parents[1] / "implementations" / "trace_003.py"
spec = importlib.util.spec_from_file_location("trace_003", source)
module = importlib.util.module_from_spec(spec)
import sys
sys.modules[spec.name] = module
spec.loader.exec_module(module)


def sample(**changes):
    data = dict(doc_id="test", domain="test.example", anchors=5, body=10,
                clicks_topic=1, pagerank_proxy=3, trust_proxy=4,
                navboost_proxy=10, rerank_delta=0.0)
    data.update(changes)
    return module.SyntheticDocument(**data)


class TestSyntheticTrace(unittest.TestCase):
    def test_deterministic(self):
        self.assertEqual(module.trace_one(sample()), module.trace_one(sample()))

    def test_score_bounds(self):
        trace = module.trace_one(sample())
        self.assertTrue(all(0 < v < 1 for v in trace["top_level"].values()))
        self.assertTrue(0 < trace["synthetic_final_ir"] < 1)

    def test_monotonic_body_when_others_fixed(self):
        low = module.trace_one(sample(body=1))["top_level"]["T_star"]
        high = module.trace_one(sample(body=25))["top_level"]["T_star"]
        self.assertLess(low, high)

    def test_invalid_missing_or_negative(self):
        with self.assertRaises(TypeError):
            module.trace_one(sample(body=None))
        with self.assertRaises(ValueError):
            module.trace_one(sample(body=-1))

    def test_postrank_is_separate(self):
        a = sample(doc_id="a", rerank_delta=-0.8)
        b = sample(doc_id="b", body=1, rerank_delta=0.8)
        order = module.trace_many([a, b])
        self.assertEqual(order["final_ir_order"], ["a", "b"])
        self.assertEqual(order["postrank_order"], ["b", "a"])


if __name__ == "__main__":
    unittest.main()

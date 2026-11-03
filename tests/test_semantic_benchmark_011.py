"""Research 011 synthetic benchmark integrity, not evaluation of real Google."""
import json
from pathlib import Path
import unittest

from benchmarks.run_semantic_011 import main


class SyntheticBenchmark011Tests(unittest.TestCase):
    def test_fixture_has_15_cases_and_15_documents(self):
        r = main()
        self.assertEqual(r['n_queries'], 15)
        self.assertEqual(r['n_documents'], 15)

    def test_rewrite_recall_may_increase_without_validity_claim(self):
        r = main()
        a = r['modes']['A_lexical']['constructed_recall_at_10']
        b = r['modes']['B_curated_rewrite']['constructed_recall_at_10']
        self.assertGreaterEqual(b, a)
        self.assertIn('NOT independent', r['warning'])

    def test_explicit_hard_negative_filter_reduces_false_hits(self):
        r = main()
        before = r['modes']['B_curated_rewrite']['hard_negative_inclusions']
        after = r['modes']['D_rewrite_constraints']['hard_negative_inclusions']
        self.assertLess(after,before)

    def test_fixture_labels_are_known_and_have_negatives(self):
        path=Path(__file__).resolve().parents[1]/'benchmarks'/'semantic_011_fixture.json'
        dataset=json.loads(path.read_text(encoding='utf-8'))
        ids={d['id'] for d in dataset['documents']}
        for case in dataset['queries']:
            self.assertTrue(set(case['positive']).issubset(ids))
            self.assertTrue(set(case['hard_negative']).issubset(ids))
            self.assertFalse(set(case['positive']) & set(case['hard_negative']))


if __name__ == '__main__':
    unittest.main()

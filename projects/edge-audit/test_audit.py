import unittest
from audit import evaluate, demo
class Tests(unittest.TestCase):
    def test_baseline(self):
        self.assertEqual(demo()['all_pairs']['retrieved_ap'],.5)
        self.assertEqual(demo()['tf_only']['lift'],1)
    def test_truncation(self):
        self.assertEqual(demo()['truncated']['recall'],.5)
        self.assertEqual(demo()['truncated']['retrieved_ap'],.5)
    def test_ties(self):
        self.assertEqual(evaluate({1,2},{1},{1:0,2:0}),evaluate({1,2},{1},{2:0,1:0}))
    def test_invalid(self):
        for scores in ({3:1},{1:float('nan')}):
            with self.assertRaises(ValueError): evaluate({1,2},{1},scores)
    def test_empty(self):
        self.assertEqual(evaluate({1,2},{1},{})['retrieved_ap'],0)
    def test_exhaustive_complete_rankings(self):
        from itertools import permutations
        for order in permutations(range(4)):
            scores = {e: 4-i for i,e in enumerate(order)}
            expected = sum(sum(x in {0,1} for x in order[:i+1])/(i+1) for i,e in enumerate(order) if e in {0,1})/2
            self.assertAlmostEqual(evaluate(range(4),{0,1},scores)['retrieved_ap'],expected)
    def test_coverage_and_recall(self):
        result = demo()['truncated']
        self.assertEqual(result['coverage'],.05)
        self.assertEqual(result['recall'],.5)

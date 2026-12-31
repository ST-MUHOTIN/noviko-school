import unittest
from competitors import rank_candidates


class CompetitorTests(unittest.TestCase):
    def test_rank_and_missing(self):
        result = rank_candidates([
            {"name": "Unknown"},
            {"name": "B", "reviewed_scores": {"audience_fit": 1, "offer_similarity": 2, "market_overlap": 1}},
            {"name": "A", "reviewed_scores": {"audience_fit": 5, "offer_similarity": 4, "market_overlap": 5}},
        ])
        self.assertEqual([r["name"] for r in result], ["A", "B", "Unknown"])
        self.assertIsNone(result[-1]["score"])

    def test_invalid_score(self):
        with self.assertRaises(ValueError):
            rank_candidates([{"name": "A", "reviewed_scores": {"audience_fit": 6}}])


if __name__ == "__main__":
    unittest.main()

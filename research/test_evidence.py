import unittest
from evidence import validate_evidence


class EvidenceTests(unittest.TestCase):
    def test_observation_requires_source(self):
        with self.assertRaises(ValueError):
            validate_evidence({"claim": "Demand increased", "kind": "observation"})

    def test_hypothesis_can_be_unsourced(self):
        result = validate_evidence({"claim": "Learners prefer videos", "kind": "hypothesis"})
        self.assertIsNone(result["source_url"])
        self.assertEqual(result["review_status"], "pending")

    def test_invalid_source(self):
        with self.assertRaises(ValueError):
            validate_evidence({"claim": "A claim", "kind": "observation",
                               "source_url": "file:///private"})

    def test_valid_source_does_not_mark_verified(self):
        result = validate_evidence({"claim": " Sample ", "kind": "observation",
                                    "source_url": "https://example.org/report",
                                    "review_status": "approved"})
        self.assertEqual(result["claim"], "Sample")
        self.assertEqual(result["review_status"], "pending")


if __name__ == "__main__":
    unittest.main()

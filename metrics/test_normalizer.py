import unittest
from normalizer import normalize


class NormalizerTests(unittest.TestCase):
    def setUp(self):
        self.record = {"platform": "tiktok", "source_id": "demo",
                       "observed_at": "2026-12-01T12:00:00Z",
                       "metrics": {"views": 12, "likes": 0}}

    def test_missing_and_zero_are_distinct(self):
        metrics = normalize(self.record)["metrics"]
        self.assertEqual(metrics["likes"], 0)
        self.assertIsNone(metrics["shares"])

    def test_invalid_count(self):
        for value in (-1, True, "12"):
            self.record["metrics"]["views"] = value
            with self.assertRaises(ValueError):
                normalize(self.record)

    def test_invalid_platform(self):
        self.record["platform"] = "unknown"
        with self.assertRaises(ValueError):
            normalize(self.record)

    def test_timezone_required(self):
        self.record["observed_at"] = "2026-12-01T12:00:00"
        with self.assertRaises(ValueError):
            normalize(self.record)


if __name__ == "__main__":
    unittest.main()

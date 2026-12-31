import unittest
from noviko_research import build_plan, normalize, rank_candidates, validate_evidence
from noviko_research.cli import make_report


class PackageTests(unittest.TestCase):
    def test_report_requires_review(self):
        result = make_report({"brief": {"goal": "Enroll learners"},
                              "evidence": [{"claim": "Short lessons help", "kind": "hypothesis"}]})
        self.assertTrue(result["requires_review"])
        self.assertEqual(result["evidence"][0]["review_status"], "pending")

    def test_invalid_brief(self):
        with self.assertRaises(ValueError):
            make_report({"brief": {}})

    def test_public_functions(self):
        self.assertTrue(build_plan({"goal": "Learn"})["questions"])
        self.assertEqual(rank_candidates([]), [])
        self.assertEqual(validate_evidence({"claim": "Example", "kind": "hypothesis"})["kind"], "hypothesis")
        self.assertIsNone(normalize({"platform": "tiktok", "source_id": "x",
                                     "observed_at": "2026-12-01T12:00:00Z"})["metrics"]["views"])


if __name__ == "__main__":
    unittest.main()

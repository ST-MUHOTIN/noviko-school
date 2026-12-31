import unittest
from planner import build_plan


class PlannerTests(unittest.TestCase):
    def test_plan_is_unanswered_and_requires_review(self):
        plan = build_plan({"goal": "Enroll learners", "audience_hypothesis": "Adults"})
        self.assertTrue(plan["requires_review"])
        self.assertEqual(plan["audience_hypothesis"], "Adults")
        self.assertEqual(len(plan["questions"]), 5)
        self.assertTrue(all(q["status"] == "unanswered" for q in plan["questions"]))

    def test_goal_required(self):
        for brief in ({}, {"goal": " "}, []):
            with self.assertRaises(ValueError):
                build_plan(brief)

    def test_region_validation(self):
        with self.assertRaises(ValueError):
            build_plan({"goal": "Enroll", "region": 42})


if __name__ == "__main__":
    unittest.main()

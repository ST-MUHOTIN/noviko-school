"""Build a reviewable research plan from a project brief."""
import argparse
import json
import sys


def build_plan(brief: dict) -> dict:
    if not isinstance(brief, dict):
        raise ValueError("brief must be an object")
    goal = brief.get("goal")
    if not isinstance(goal, str) or not goal.strip():
        raise ValueError("goal must be a nonempty string")
    region = brief.get("region")
    if region is not None and (not isinstance(region, str) or not region.strip()):
        raise ValueError("region must be a nonempty string or null")
    scope = region.strip() if region else "the target market"
    questions = [
        ("demand", f"What evidence describes demand in {scope}?"),
        ("audience", f"Which audience segments support the goal: {goal.strip()}?"),
        ("competition", f"Which direct competitors are active in {scope}, and why?"),
        ("channels", "Which acquisition channels have relevant evidence of effectiveness?"),
        ("content", "Which content formats address audience needs and objections?"),
    ]
    return {"schema_version": 1, "goal": goal.strip(), "region": region,
            "audience_hypothesis": brief.get("audience_hypothesis"),
            "questions": [{"topic": topic, "question": question,
                           "status": "unanswered"} for topic, question in questions],
            "requires_review": True}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("brief", help="Path to a JSON brief")
    args = parser.parse_args()
    try:
        with open(args.brief, encoding="utf-8") as stream:
            result = build_plan(json.load(stream))
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())

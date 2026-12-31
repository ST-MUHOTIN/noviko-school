"""Command line entry point for local NOVIKO research utilities."""
import argparse
import json
import sys
from . import build_plan, validate_evidence, rank_candidates, normalize


def make_report(data: dict) -> dict:
    if not isinstance(data, dict):
        raise ValueError("report input must be an object")
    evidence = data.get("evidence", [])
    candidates = data.get("candidates", [])
    if not isinstance(evidence, list) or not isinstance(candidates, list):
        raise ValueError("evidence and candidates must be arrays")
    return {
        "plan": build_plan(data.get("brief")),
        "evidence": [validate_evidence(item) for item in evidence],
        "candidates": rank_candidates(candidates),
        "requires_review": True,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("plan", "normalize", "report"))
    parser.add_argument("input", help="JSON file, or - for stdin")
    args = parser.parse_args()
    try:
        if args.input == "-":
            data = json.load(sys.stdin)
        else:
            with open(args.input, encoding="utf-8") as stream:
                data = json.load(stream)
        fn = {"plan": build_plan, "normalize": normalize, "report": make_report}[args.command]
        print(json.dumps(fn(data), indent=2, ensure_ascii=False))
        return 0
    except (OSError, ValueError, TypeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())

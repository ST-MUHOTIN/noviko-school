"""Normalize caller-mapped social metrics into a portable record."""
import argparse
import json
import sys
from datetime import datetime

METRICS = ("views", "likes", "comments", "shares")
PLATFORMS = ("instagram", "tiktok")


def normalize(record: dict) -> dict:
    """Validate a record. Missing metrics remain None, including unknown values."""
    if not isinstance(record, dict):
        raise ValueError("record must be an object")
    platform = record.get("platform")
    if platform not in PLATFORMS:
        raise ValueError("platform must be instagram or tiktok")
    source_id = record.get("source_id")
    if not isinstance(source_id, str) or not source_id.strip():
        raise ValueError("source_id must be a nonempty string")
    observed_at = record.get("observed_at")
    if not isinstance(observed_at, str):
        raise ValueError("observed_at must be an ISO 8601 timestamp")
    try:
        timestamp = datetime.fromisoformat(observed_at.replace("Z", "+00:00"))
    except ValueError as exc:
        raise ValueError("invalid observed_at") from exc
    if timestamp.tzinfo is None:
        raise ValueError("observed_at must include a timezone")
    values = record.get("metrics", {})
    if not isinstance(values, dict):
        raise ValueError("metrics must be an object")
    normalized = {}
    for key in METRICS:
        value = values.get(key)
        if value is not None and (type(value) is not int or value < 0):
            raise ValueError(f"{key} must be a nonnegative integer or null")
        normalized[key] = value
    return {"schema_version": 1, "platform": platform, "source_id": source_id,
            "observed_at": timestamp.isoformat(), "metrics": normalized}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", help="JSON input file; defaults to stdin")
    args = parser.parse_args()
    try:
        if args.file:
            with open(args.file, encoding="utf-8") as stream:
                record = json.load(stream)
        else:
            record = json.load(sys.stdin)
        print(json.dumps(normalize(record), ensure_ascii=False, indent=2))
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

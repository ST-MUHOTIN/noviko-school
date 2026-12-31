"""Normalize JSON Lines from stdin to stdout."""
import json
import sys
from normalizer import normalize


def process(source, destination, errors):
    """Write valid records, report invalid lines, and return an exit code."""
    failed = False
    for number, line in enumerate(source, 1):
        if not line.strip():
            continue
        try:
            result = normalize(json.loads(line))
        except ValueError as exc:
            print(f"line {number}: {exc}", file=errors)
            failed = True
            continue
        print(json.dumps(result, ensure_ascii=False), file=destination)
    return int(failed)


if __name__ == "__main__":
    sys.exit(process(sys.stdin, sys.stdout, sys.stderr))

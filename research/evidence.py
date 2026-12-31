"""Validate research evidence before a human reviews it."""
from urllib.parse import urlparse


def validate_evidence(record: dict) -> dict:
    """Return a normalized evidence record without asserting its truth."""
    if not isinstance(record, dict):
        raise ValueError("record must be an object")
    claim = record.get("claim")
    if not isinstance(claim, str) or not claim.strip():
        raise ValueError("claim must be a nonempty string")
    kind = record.get("kind")
    if kind not in ("observation", "hypothesis", "recommendation"):
        raise ValueError("invalid evidence kind")
    source = record.get("source_url")
    if source is not None:
        if not isinstance(source, str):
            raise ValueError("source_url must be a URL or null")
        parsed = urlparse(source)
        if parsed.scheme not in ("http", "https") or not parsed.hostname:
            raise ValueError("source_url must be an HTTP(S) URL")
    if kind == "observation" and not source:
        raise ValueError("observations require a source URL")
    return {"claim": claim.strip(), "kind": kind, "source_url": source,
            "review_status": "pending"}

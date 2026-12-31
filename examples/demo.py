"""Run a complete local demonstration using synthetic inputs."""
import json
from pathlib import Path
from noviko_research import normalize
from noviko_research.cli import make_report

ROOT = Path(__file__).resolve().parent


def main():
    report = make_report(json.loads((ROOT / "research-report.json").read_text(encoding="utf-8")))
    metric = normalize({
        "platform": "tiktok",
        "source_id": "synthetic-post",
        "observed_at": "2026-12-01T12:00:00Z",
        "metrics": {"views": 120, "likes": 9},
    })
    print(json.dumps({"synthetic_demo": True, "research": report, "metric": metric},
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

# NOVIKO Research 0.1.0

## Included

- Template-based research planning and reviewable evidence records.
- Ranking of manually scored competitor candidates.
- Validation and normalization of caller-mapped social metrics.
- Python API, CLI and a local synthetic demonstration.
- Unit tests and GitHub Actions package checks.

## Install

```bash
python -m pip install .
noviko-research report examples/research-report.json
python examples/demo.py
```

## Limitations

This release candidate does not browse the web, call an AI model or connect to social APIs. Reports require human review. The package is distributed from the repository under MIT; the proprietary NOVIKO application is excluded.

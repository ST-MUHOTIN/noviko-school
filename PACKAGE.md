# NOVIKO Research Python package

A local toolkit for planning research, reviewing evidence, ranking manually scored competitors and normalizing mapped social metrics. No API keys or network calls are required.

## Install from a checkout

```bash
python -m pip install .
noviko-research report examples/research-report.json
```

Other commands accept a JSON file or `-` for stdin.

```bash
noviko-research plan research/example.json
noviko-research normalize metrics/example.json
```

## Python API

```python
from noviko_research import build_plan
plan = build_plan({"goal": "Enroll learners"})
```

## Scope and limitations

Planning uses templates. Evidence checks URL format and records pending review; it does not verify claims. Competitor ranking uses reviewer-supplied scores. Metrics must already be mapped by the caller. No social API or AI service is called. Example data is synthetic.

## Development

```bash
python -m pip install -e .
python -m unittest discover -s tests
```

The package code is MIT licensed. The proprietary NOVIKO application is excluded.

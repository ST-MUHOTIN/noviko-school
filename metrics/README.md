# Social metrics normalizer

A dependency-free Python utility that validates caller-mapped Instagram and TikTok metrics and produces a common JSON record.

## Run

Requires Python 3.10 or newer.

```bash
cd metrics
python3 normalizer.py example.json
python3 -m unittest -v
```

## Input

Provide platform, source_id, an ISO 8601 timestamp with timezone, and a metrics object. Supported counts are views, likes, comments and shares. Missing values remain null. Counts must be nonnegative integers.

## Scope

This utility accepts already mapped data. It does not connect to platform APIs, authorize accounts or publish content. Metric meanings can differ between platforms and must be checked before comparing results.

## Example

The included example uses synthetic data.

## License

MIT. See [LICENSE](LICENSE).

# Hardware test run summaries

Use the summary utility to get a read-only overview of the evidence registry. It validates the registry before reporting counts, so malformed records are not silently included.

```bash
python scripts/test_run_summary.py
python scripts/test_run_summary.py --format json
python scripts/test_run_summary.py --registry /path/to/test_runs.json --format json
```

The report includes total, completed, passed, failed, inconclusive, and pending runs, plus counts by protocol and status. It intentionally reports aggregate counts rather than copying observations, evidence URLs, or potentially sensitive device details into terminal output.

An empty registry is a valid state and reports zero runs. It does not mean hardware has passed or failed; it means no test reports have been recorded yet.

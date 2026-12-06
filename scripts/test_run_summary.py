"""Summarize the hardware test registry without changing test records."""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

from notoryx_lab.test_runs import TEST_RUNS_PATH, load_test_runs, validate_registry


def build_summary(runs: list[dict]) -> dict:
    return {
        "total": len(runs),
        "by_status": dict(sorted(Counter(run.get("status", "invalid") for run in runs).items())),
        "by_protocol": dict(sorted(Counter(run.get("protocol", "unknown") for run in runs).items())),
        "completed": sum(run.get("status") in {"pass", "fail", "inconclusive"} for run in runs),
        "passed": sum(run.get("status") == "pass" for run in runs),
        "failed": sum(run.get("status") == "fail" for run in runs),
        "inconclusive": sum(run.get("status") == "inconclusive" for run in runs),
        "pending": sum(run.get("status") in {"planned", "in-progress"} for run in runs),
    }


def render_text(summary: dict) -> str:
    lines = [f"Hardware test runs: {summary['total']}", f"Completed: {summary['completed']}",
             f"Passed: {summary['passed']}", f"Failed: {summary['failed']}",
             f"Inconclusive: {summary['inconclusive']}", f"Pending: {summary['pending']}",
             "By status:"]
    lines.extend(f"  {key}: {value}" for key, value in summary["by_status"].items())
    lines.append("By protocol:")
    lines.extend(f"  {key}: {value}" for key, value in summary["by_protocol"].items())
    return "\\n".join(lines) + "\\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--registry", type=Path, default=TEST_RUNS_PATH)
    parser.add_argument("--format", choices=("text", "json"), default="text")
    args = parser.parse_args(argv)
    try:
        runs = load_test_runs(args.registry)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"error: cannot load test registry: {exc}", file=sys.stderr)
        return 2
    errors = validate_registry(runs)
    if errors:
        for error in errors:
            print(f"error: {error}", file=sys.stderr)
        return 1
    summary = build_summary(runs)
    if args.format == "json":
        print(json.dumps(summary, indent=2))
    else:
        print(render_text(summary), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

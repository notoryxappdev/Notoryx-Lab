"""Evidence-aware hardware test run registry and validation."""
from __future__ import annotations

import json
import re
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

VALID_PROTOCOLS = {"meshcore", "meshtastic", "reticulum", "unknown"}
VALID_STATUSES = {"planned", "in-progress", "pass", "fail", "inconclusive"}
VALID_STEP_RESULTS = {"pass", "fail", "blocked", "skipped"}
TEST_RUNS_PATH = Path("data/test_runs.json")


def load_test_runs(path: Path = TEST_RUNS_PATH) -> list[dict]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, list):
        raise ValueError("test-run registry root must be a JSON array")
    if not all(isinstance(item, dict) for item in payload):
        raise ValueError("every test-run entry must be a JSON object")
    return payload


def validate_test_run(run: dict) -> list[str]:
    errors: list[str] = []
    for field in ("test_id", "device", "firmware", "protocol", "test_case", "status"):
        if not isinstance(run.get(field), str) or not run[field].strip():
            errors.append(f"{field} is required")

    if run.get("protocol") not in VALID_PROTOCOLS:
        errors.append("protocol must be a known value")
    if run.get("status") not in VALID_STATUSES:
        errors.append("status must be a known value")

    steps = run.get("steps")
    if not isinstance(steps, list):
        errors.append("steps must be an array")
        steps = []
    for index, step in enumerate(steps, start=1):
        if not isinstance(step, dict):
            errors.append(f"step {index} must be an object")
            continue
        for field in ("name", "expected", "result"):
            if field not in step:
                errors.append(f"step {index} is missing {field}")
        if not isinstance(step.get("name"), str) or not step.get("name", "").strip():
            errors.append(f"step {index} name is required")
        if step.get("result") not in VALID_STEP_RESULTS:
            errors.append(f"step {index} result must be one of: {', '.join(sorted(VALID_STEP_RESULTS))}")

    evidence = run.get("evidence", [])
    if not isinstance(evidence, list):
        errors.append("evidence must be an array")
        evidence = []
    for index, url in enumerate(evidence, start=1):
        parsed = urlparse(url) if isinstance(url, str) else None
        if parsed is None or parsed.scheme not in {"http", "https"} or not parsed.netloc:
            errors.append(f"evidence {index} must be an absolute HTTP(S) URL")

    tested_at = run.get("tested_at")
    if tested_at is not None:
        try:
            date.fromisoformat(tested_at)
        except (TypeError, ValueError):
            errors.append("tested_at must use YYYY-MM-DD")

    status = run.get("status")
    if status in {"pass", "fail", "inconclusive"}:
        if not tested_at:
            errors.append("completed test runs require tested_at")
        if not evidence:
            errors.append("completed test runs require at least one evidence URL")
        if not steps:
            errors.append("completed test runs require at least one test step")
        results = {step.get("result") for step in steps if isinstance(step, dict)}
        if status == "pass" and results != {"pass"}:
            errors.append("pass requires every step to have a pass result")
        if status == "fail" and "fail" not in results:
            errors.append("fail requires at least one failed step")
        if status == "inconclusive" and not results.intersection({"blocked", "skipped"}):
            errors.append("inconclusive requires at least one blocked or skipped step")

    return errors


def validate_registry(runs: list[dict]) -> list[str]:
    errors: list[str] = []
    seen: set[str] = set()
    for index, run in enumerate(runs, start=1):
        test_id = run.get("test_id")
        if isinstance(test_id, str):
            if test_id in seen:
                errors.append(f"record {index}: duplicate test_id {test_id}")
            seen.add(test_id)
        errors.extend(f"record {index}: {error}" for error in validate_test_run(run))
    return errors


def write_test_runs(runs: list[dict], path: Path = TEST_RUNS_PATH) -> None:
    errors = validate_registry(runs)
    if errors:
        raise ValueError("; ".join(errors))
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(runs, indent=2) + "\n", encoding="utf-8")
    temporary.replace(path)


def make_test_id(device: str, test_case: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", f"{device}-{test_case}".lower()).strip("-")
    return f"lab-{slug[:48]}" if slug else "lab-test"

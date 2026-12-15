"""Validate checked-in JSON data against the repository's JSON Schemas."""
from __future__ import annotations

import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
CHECKS = (
    (ROOT / "data/compatibility.json", ROOT / "schemas/compatibility.schema.json"),
    (ROOT / "data/test_runs.json", ROOT / "schemas/test-run.schema.json"),
    (ROOT / "data/firmware_targets.json", ROOT / "schemas/firmware-targets.schema.json"),
    (ROOT / "data/hardware_assemblies.json", ROOT / "schemas/hardware-assemblies.schema.json"),
)


def validate_file(data_path: Path, schema_path: Path) -> list[str]:
    data = json.loads(data_path.read_text(encoding="utf-8"))
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    return [
        f"{data_path.relative_to(ROOT)}: {error.message} at {list(error.absolute_path)}"
        for error in sorted(validator.iter_errors(data), key=lambda item: list(item.absolute_path))
    ]


def main() -> int:
    failures: list[str] = []
    for data_path, schema_path in CHECKS:
        try:
            errors = validate_file(data_path, schema_path)
        except (OSError, json.JSONDecodeError, ValueError) as exc:
            failures.append(f"{data_path.relative_to(ROOT)}: {exc}")
            continue
        if errors:
            failures.extend(errors)
            print(f"[FAIL] {data_path.relative_to(ROOT)} ({len(errors)} issue(s))")
        else:
            print(f"[PASS] {data_path.relative_to(ROOT)}")
    for failure in failures:
        print(f"  - {failure}", file=sys.stderr)
    print(f"Validated {len(CHECKS)} data file(s); {len(failures)} error(s).")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Command-line interface for the NOTORYX LAB compatibility and test catalogs."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .catalog import validate
from .evidence_audit import audit_firmware_evidence
from datetime import date
from .firmware_targets import find_firmware_targets, load_firmware_targets, validate_firmware_targets
from .firmware_summary import summarize_firmware_targets
from .catalog_io import load_records
from .query import find
from .test_runs import (
    TEST_RUNS_PATH,
    load_test_runs,
    make_test_id,
    validate_registry,
    write_test_runs,
)

DEFAULT_CATALOG = Path("data/compatibility.json")


def _load(path: Path):
    try:
        return load_records(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError) as exc:
        print(f"error: could not load catalog {path}: {exc}", file=sys.stderr)
        return None


def _load_runs(path: Path):
    try:
        return load_test_runs(path)
    except (OSError, json.JSONDecodeError, TypeError, ValueError) as exc:
        print(f"error: could not load test registry {path}: {exc}", file=sys.stderr)
        return None


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="notoryx-lab",
        description="Inspect compatibility data and capture NOTORYX LAB hardware tests.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    validate_parser = subparsers.add_parser("validate", help="validate every compatibility record")
    validate_parser.add_argument("catalog", nargs="?", type=Path, default=DEFAULT_CATALOG)

    list_parser = subparsers.add_parser("list", help="list compatibility records")
    list_parser.add_argument("catalog", nargs="?", type=Path, default=DEFAULT_CATALOG)
    list_parser.add_argument("--protocol")
    list_parser.add_argument("--feature")


    firmware_validate = subparsers.add_parser("firmware-validate", help="validate the firmware target matrix")
    firmware_validate.add_argument("matrix", nargs="?", type=Path, default=Path("data/firmware_targets.json"))

    firmware_audit = subparsers.add_parser("firmware-audit", help="audit firmware evidence freshness metadata")
    firmware_audit.add_argument("matrix", nargs="?", type=Path, default=Path("data/firmware_targets.json"))
    firmware_audit.add_argument("--as-of", help="audit date in YYYY-MM-DD format; defaults to today")
    firmware_audit.add_argument("--stale-after-days", type=int, default=180)
    firmware_audit.add_argument("--json", action="store_true", help="emit findings as JSON")

    firmware_summary = subparsers.add_parser("firmware-summary", help="summarize firmware targets by protocol, role, and evidence status")
    firmware_summary.add_argument("matrix", nargs="?", type=Path, default=Path("data/firmware_targets.json"))
    firmware_summary.add_argument("--json", action="store_true", help="emit summary as JSON")

    firmware_list = subparsers.add_parser("firmware-list", help="list protocol-specific firmware targets")
    firmware_list.add_argument("matrix", nargs="?", type=Path, default=Path("data/firmware_targets.json"))
    firmware_list.add_argument("--protocol", choices=("meshcore", "meshtastic", "reticulum", "unknown"))
    firmware_list.add_argument("--role", choices=("mesh_node", "companion_radio", "repeater", "room_server", "sensor", "gateway", "other", "unknown"))
    firmware_list.add_argument("--status", choices=("documented", "reported", "bench-tested", "field-tested", "unknown", "incompatible"))
    firmware_list.add_argument("--json", action="store_true", help="emit matching records as JSON")

    test_validate = subparsers.add_parser("test-validate", help="validate the hardware test registry")
    test_validate.add_argument("registry", nargs="?", type=Path, default=TEST_RUNS_PATH)

    test_export = subparsers.add_parser("test-export", help="export hardware test runs as JSON or CSV")
    test_export.add_argument("registry", nargs="?", type=Path, default=TEST_RUNS_PATH)
    test_export.add_argument("--format", choices=("json", "csv"), default="json")

    test_list = subparsers.add_parser("test-list", help="list recorded hardware test runs")
    test_list.add_argument("registry", nargs="?", type=Path, default=TEST_RUNS_PATH)

    test_create = subparsers.add_parser("test-create", help="create a planned hardware test run")
    test_create.add_argument("--device", required=True)
    test_create.add_argument("--firmware", required=True)
    test_create.add_argument("--protocol", required=True, choices=("meshcore", "meshtastic", "reticulum", "unknown"))
    test_create.add_argument("--test-case", required=True)
    test_create.add_argument("--test-id")
    test_create.add_argument("--hardware-revision")
    test_create.add_argument("--region")
    test_create.add_argument("--frequency-mhz", type=float)
    test_create.add_argument("--power-source")
    test_create.add_argument("--antenna")
    test_create.add_argument("--setup", action="append", default=[])
    test_create.add_argument("--step", action="append", default=[], metavar="NAME::EXPECTED")
    test_create.add_argument("--registry", type=Path, default=TEST_RUNS_PATH)

    test_step = subparsers.add_parser("test-step", help="record the observed result for a test step")
    test_step.add_argument("test_id")
    test_step.add_argument("--name", required=True)
    test_step.add_argument("--result", required=True, choices=("pass", "fail", "blocked", "skipped"))
    test_step.add_argument("--observed", required=True)
    test_step.add_argument("--registry", type=Path, default=TEST_RUNS_PATH)

    test_finish = subparsers.add_parser("test-finish", help="complete a test run with date and evidence")
    test_finish.add_argument("test_id")
    test_finish.add_argument("--status", required=True, choices=("pass", "fail", "inconclusive"))
    test_finish.add_argument("--tested-at", required=True, help="actual test date in YYYY-MM-DD format")
    test_finish.add_argument("--evidence", action="append", required=True, help="HTTP(S) evidence URL; repeat as needed")
    test_finish.add_argument("--notes", default="")
    test_finish.add_argument("--registry", type=Path, default=TEST_RUNS_PATH)

    return parser


def _find_run(runs: list[dict], test_id: str) -> dict | None:
    return next((run for run in runs if run.get("test_id") == test_id), None)


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)

    if args.command in {"validate", "list"}:
        records = _load(args.catalog)
        if records is None:
            return 2
        if args.command == "validate":
            failures = 0
            for index, record in enumerate(records, start=1):
                errors = validate(record)
                print(f"[{'PASS' if not errors else 'FAIL'}] record {index}: {record.device}")
                for error in errors:
                    print(f"  - {error}")
                    failures += 1
            print(f"Validated {len(records)} record(s); {failures} error(s).")
            return 1 if failures else 0
        matches = find(records, protocol=args.protocol, feature=args.feature)
        if not matches:
            print("No matching records.")
            return 0
        for record in matches:
            print(f"{record.device} | {record.protocol} | {record.feature} | {record.firmware} | {record.verification.value}")
        print(f"{len(matches)} record(s).")
        return 0


    if args.command in {"firmware-list", "firmware-validate", "firmware-audit", "firmware-summary"}:
        try:
            firmware_records = load_firmware_targets(args.matrix)
        except (OSError, json.JSONDecodeError, ValueError) as exc:
            print(f"error: could not load firmware matrix {args.matrix}: {exc}", file=sys.stderr)
            return 2
        errors = validate_firmware_targets(firmware_records)
        if errors:
            for error in errors:
                print(f"[FAIL] {error}", file=sys.stderr)
            return 1
        if args.command == "firmware-validate":
            print(f"Validated {len(firmware_records)} firmware target(s); 0 error(s).")
            return 0
        if args.command == "firmware-summary":
            summary = summarize_firmware_targets(firmware_records)
            if args.json:
                print(json.dumps(summary, indent=2))
            else:
                print(f"Firmware targets: {summary['total']}")
                for dimension in ("by_protocol", "by_role", "by_status"):
                    print(f"{dimension.replace('_', ' ').title()}:")
                    for key, count in summary[dimension].items():
                        print(f"  {key}: {count}")
            return 0
        if args.command == "firmware-audit":
            try:
                audit_date = date.fromisoformat(args.as_of) if args.as_of else date.today()
                findings = audit_firmware_evidence(
                    firmware_records, as_of=audit_date, stale_after_days=args.stale_after_days
                )
            except ValueError as exc:
                print(f"error: invalid firmware audit options: {exc}", file=sys.stderr)
                return 2
            if args.json:
                print(json.dumps(findings, indent=2))
            else:
                for finding in findings:
                    age = f" ({finding['age_days']} days)" if "age_days" in finding else ""
                    print(f"[{finding['issue']}] {finding['target_id']}: {finding.get('source_url') or 'no source URL'}{age}")
                print(f"Audited {len(firmware_records)} firmware target(s); {len(findings)} finding(s).")
            return 1 if findings else 0
        matches = find_firmware_targets(firmware_records, protocol=args.protocol, role=args.role, status=args.status)
        if args.json:
            print(json.dumps(matches, indent=2))
        else:
            for record in matches:
                target = record.get("firmware_target") or "target unspecified"
                print(f"{record['target_id']} | {record['protocol']} | {record['firmware_role']} | {target} | {record['status']}")
            print(f"{len(matches)} firmware target(s).")
        return 0

    runs = _load_runs(args.registry) if hasattr(args, "registry") else None
    if hasattr(args, "registry") and runs is None:
        return 2

    if args.command == "test-validate":
        errors = validate_registry(runs)
        for error in errors:
            print(f"[FAIL] {error}")
        print(f"Validated {len(runs)} test run(s); {len(errors)} error(s).")
        return 1 if errors else 0

    if args.command == "test-export":
        import csv
        import io

        if args.format == "json":
            print(json.dumps(runs, indent=2))
        else:
            columns = (
                "test_id", "device", "hardware_revision", "firmware", "protocol",
                "test_case", "status", "tested_at", "region", "frequency_mhz",
                "power_source", "antenna", "notes",
            )
            output = io.StringIO(newline="")
            writer = csv.DictWriter(output, fieldnames=columns, extrasaction="ignore")
            writer.writeheader()
            for run in runs:
                row = dict(run)
                row["notes"] = row.get("notes") or ""
                writer.writerow(row)
            print(output.getvalue(), end="")
        return 0

    if args.command == "test-list":
        if not runs:
            print("No hardware test runs recorded.")
            return 0
        for run in runs:
            print(f"{run['test_id']} | {run['device']} | {run['protocol']} | {run['test_case']} | {run['status']}")
        print(f"{len(runs)} test run(s).")
        return 0

    if args.command == "test-create":
        test_id = args.test_id or make_test_id(args.device, args.test_case)
        if _find_run(runs, test_id):
            print(f"error: test_id already exists: {test_id}", file=sys.stderr)
            return 2
        steps = []
        for raw in args.step:
            if "::" not in raw:
                print("error: --step must use NAME::EXPECTED", file=sys.stderr)
                return 2
            name, expected = raw.split("::", 1)
            if not name.strip() or not expected.strip():
                print("error: --step name and expected result cannot be empty", file=sys.stderr)
                return 2
            steps.append({"name": name.strip(), "expected": expected.strip(), "observed": "", "result": "skipped"})
        run = {
            "test_id": test_id, "device": args.device, "hardware_revision": args.hardware_revision,
            "firmware": args.firmware, "protocol": args.protocol, "test_case": args.test_case,
            "status": "planned", "tested_at": None, "region": args.region,
            "frequency_mhz": args.frequency_mhz, "power_source": args.power_source,
            "antenna": args.antenna, "setup": args.setup, "steps": steps,
            "measurements": {}, "evidence": [], "notes": "",
        }
        runs.append(run)
        try:
            write_test_runs(runs, args.registry)
        except (OSError, ValueError) as exc:
            print(f"error: could not save test run: {exc}", file=sys.stderr)
            return 2
        print(f"Created planned test run: {test_id}")
        return 0

    if args.command == "test-step":
        run = _find_run(runs, args.test_id)
        if run is None:
            print(f"error: unknown test_id: {args.test_id}", file=sys.stderr)
            return 2
        step = next((item for item in run["steps"] if item.get("name") == args.name), None)
        if step is None:
            print(f"error: unknown step: {args.name}", file=sys.stderr)
            return 2
        step.update({"result": args.result, "observed": args.observed})
        if run["status"] == "planned":
            run["status"] = "in-progress"
        try:
            write_test_runs(runs, args.registry)
        except (OSError, ValueError) as exc:
            print(f"error: could not save step: {exc}", file=sys.stderr)
            return 2
        print(f"Updated {args.test_id} / {args.name}: {args.result}")
        return 0

    if args.command == "test-finish":
        run = _find_run(runs, args.test_id)
        if run is None:
            print(f"error: unknown test_id: {args.test_id}", file=sys.stderr)
            return 2
        run.update({"status": args.status, "tested_at": args.tested_at, "evidence": args.evidence, "notes": args.notes})
        try:
            write_test_runs(runs, args.registry)
        except (OSError, ValueError) as exc:
            print(f"error: test run remains unchanged by validation; {exc}", file=sys.stderr)
            return 2
        print(f"Completed test run {args.test_id}: {args.status}")
        return 0

    return 2


if __name__ == "__main__":
    raise SystemExit(main())

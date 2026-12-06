"""Command-line interface for inspecting and validating the LAB catalog."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .catalog import validate
from .catalog_io import load_records
from .query import find

DEFAULT_CATALOG = Path("data/compatibility.json")


def _load(path: Path):
    try:
        records = load_records(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError) as exc:
        print(f"error: could not load catalog {path}: {exc}", file=sys.stderr)
        return None
    return records


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="notoryx-lab",
        description="Inspect and validate the NOTORYX LAB hardware compatibility catalog.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    validate_parser = subparsers.add_parser("validate", help="validate every catalog record")
    validate_parser.add_argument("catalog", nargs="?", type=Path, default=DEFAULT_CATALOG)

    list_parser = subparsers.add_parser("list", help="list catalog records")
    list_parser.add_argument("catalog", nargs="?", type=Path, default=DEFAULT_CATALOG)
    list_parser.add_argument("--protocol")
    list_parser.add_argument("--feature")

    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    records = _load(args.catalog)
    if records is None:
        return 2

    if args.command == "validate":
        failures = 0
        for index, record in enumerate(records, start=1):
            errors = validate(record)
            status = "PASS" if not errors else "FAIL"
            print(f"[{status}] record {index}: {record.device}")
            for error in errors:
                print(f"  - {error}")
                failures += 1
        print(f"Validated {len(records)} record(s); {failures} error(s).")
        return 1 if failures else 0

    if args.command == "list":
        matches = find(records, protocol=args.protocol, feature=args.feature)
        if not matches:
            print("No matching records.")
            return 0
        for record in matches:
            print(
                f"{record.device} | {record.protocol} | {record.feature} | "
                f"{record.firmware} | {record.verification.value}"
            )
        print(f"{len(matches)} record(s).")
        return 0

    return 2


if __name__ == "__main__":
    raise SystemExit(main())

"""Export the compatibility catalog as portable JSON or CSV."""
from __future__ import annotations

import argparse
import csv
import json
import sys
from dataclasses import asdict
from pathlib import Path
from typing import TextIO

from notoryx_lab.catalog_io import load_records

DEFAULT_CATALOG = Path("data/compatibility.json")
CSV_FIELDS = (
    "device", "manufacturer", "hardware_family", "hardware_revision", "mcu",
    "radio", "interfaces", "firmware", "protocol", "feature", "verification",
    "evidence_urls", "limitations",
)


def export_records(records, output_format: str, stream: TextIO) -> None:
    rows = []
    for record in records:
        row = asdict(record)
        row["verification"] = record.verification.value
        row["evidence_urls"] = [item.source_url for item in record.evidence]
        rows.append(row)
    if output_format == "json":
        json.dump(rows, stream, indent=2)
        stream.write("\\n")
        return
    writer = csv.DictWriter(stream, fieldnames=CSV_FIELDS, extrasaction="ignore")
    writer.writeheader()
    for row in rows:
        flattened = dict(row)
        flattened["interfaces"] = "; ".join(row["interfaces"])
        flattened["evidence_urls"] = "; ".join(row["evidence_urls"])
        flattened["limitations"] = "; ".join(row["limitations"])
        writer.writerow(flattened)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog", type=Path, default=DEFAULT_CATALOG)
    parser.add_argument("--format", choices=("json", "csv"), default="json")
    parser.add_argument("--protocol", choices=("meshcore", "meshtastic", "reticulum", "unknown"))
    parser.add_argument("--verification", choices=("documented", "reported", "bench-tested", "field-tested", "unknown", "incompatible"))
    parser.add_argument("--output", type=Path, help="write to this path instead of stdout")
    args = parser.parse_args(argv)
    try:
        records = load_records(args.catalog.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        print(f"error: cannot load catalog: {exc}", file=sys.stderr)
        return 2
    records = [
        item for item in records
        if (args.protocol is None or item.protocol == args.protocol)
        and (args.verification is None or item.verification.value == args.verification)
    ]
    if args.output:
        try:
            with args.output.open("w", encoding="utf-8", newline="") as stream:
                export_records(records, args.format, stream)
        except OSError as exc:
            print(f"error: cannot write export: {exc}", file=sys.stderr)
            return 2
    else:
        export_records(records, args.format, sys.stdout)
    print(f"Exported {len(records)} record(s) as {args.format}.", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

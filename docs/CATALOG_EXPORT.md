# Exporting the compatibility catalog

The compatibility catalog can be exported for dashboards, analysis, or downstream NOTORYX tools without changing the canonical source data.

After installing the project in development mode, run:

```bash
python scripts/export_catalog.py --format json
python scripts/export_catalog.py --format csv --output /tmp/notoryx-compatibility.csv
python scripts/export_catalog.py --protocol meshcore --format json
python scripts/export_catalog.py --verification documented --format csv
```

Options:

- `--catalog PATH`: read a catalog other than `data/compatibility.json`.
- `--format json|csv`: choose the output representation (JSON is the default).
- `--protocol NAME`: include only records for one protocol.
- `--verification LEVEL`: include only records at one evidence level.
- `--output PATH`: write to a file; otherwise the export is written to stdout.

The export preserves the catalog's evidence URLs and limitations. CSV list fields are joined with semicolons; JSON retains them as arrays and includes evidence URLs as a dedicated array. The source catalog remains authoritative. Exporting does not change verification status or certify hardware.

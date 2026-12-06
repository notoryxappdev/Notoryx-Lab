# Hardware test registry exports

Export the hardware test registry without changing its source data:

```bash
notoryx-lab test-export
notoryx-lab test-export --format csv
```

JSON is the default and preserves complete registry records. CSV provides stable,
spreadsheet-friendly columns for test identity, hardware, firmware, protocol, status,
date, setup context, and notes. Nested measurements, setup lists, step results, and
evidence arrays remain available in JSON and are intentionally not flattened into
ambiguous CSV cells.

Exporting a planned or in-progress run does not imply that the test was executed.

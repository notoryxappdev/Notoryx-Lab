# Firmware evidence audit

Run the offline audit with:

```bash
notoryx-lab firmware-audit
notoryx-lab firmware-audit --stale-after-days 90
notoryx-lab firmware-audit --as-of 2026-12-06 --json
```

The default review window is 180 days. The command reports missing or malformed observation dates, invalid URL shapes, future-dated observations, and evidence older than the selected window. It exits with status 1 when findings exist, 0 when the metadata passes, and 2 when the matrix or command options cannot be loaded.

This is a metadata audit only. It does not make HTTP requests, confirm that a URL is reachable, re-evaluate the source's technical claims, or change a target's compatibility/verification status. Re-open sources and update their evidence records as described in [Source freshness metadata](SOURCE_FRESHNESS.md).

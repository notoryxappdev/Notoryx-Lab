# Firmware inventory summary

Use `notoryx-lab firmware-summary` to print firmware target totals grouped by protocol,
firmware role, and evidence status. Add `--json` for automation and downstream reporting.

The summary counts catalog records only. It does not infer device compatibility, combine
MeshCore and Meshtastic records, or convert documentation-derived entries into test results.

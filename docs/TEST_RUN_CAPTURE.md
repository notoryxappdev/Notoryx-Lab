# Capturing hardware test runs

The test-run registry is `data/test_runs.json`. It stores one record per exact device, firmware build, protocol, and test case. A planned record is not evidence of compatibility and does not count as a hardware test.

## Create a planned run

```bash
notoryx-lab test-create \
  --device "RAK4631 WisBlock" \
  --hardware-revision "record the board revision" \
  --firmware "exact firmware project, role, version, and build" \
  --protocol meshcore \
  --test-case "USB boot and serial access" \
  --power-source "USB power meter" \
  --antenna "disconnected for this non-RF test" \
  --step "boot::Device starts without errors" \
  --step "serial::Host can open the serial interface"
```

Use `--protocol meshtastic` for Meshtastic firmware. Do not combine MeshCore and Meshtastic results into one record. Add `--region` and `--frequency-mhz` only when applicable and actually configured.

The command creates a `planned` record. It never marks steps as passed. Each new step starts as `skipped` until an operator records an observation.

## Record each step

```bash
notoryx-lab test-step lab-rak4631-wisblock-usb-boot-and-serial-access \
  --name boot --result pass --observed "Boot completed; no error indicators"
```

Allowed step results are `pass`, `fail`, `blocked`, and `skipped`. The observation should describe what actually happened, not what was expected.

## Complete a run

```bash
notoryx-lab test-finish lab-rak4631-wisblock-usb-boot-and-serial-access \
  --status pass --tested-at 2026-12-05 \
  --evidence https://example.org/redacted-test-log.txt \
  --notes "Host OS, test fixture, and relevant conditions"
```

A completed run requires an explicit test date, at least one HTTP(S) evidence URL, and step outcomes consistent with the overall status:

- `pass`: every step passed.
- `fail`: at least one step failed.
- `inconclusive`: at least one step was blocked or skipped.

The CLI rejects inconsistent completed records and does not write them to disk. Preserve raw logs and screenshots in a durable location and link them; redact credentials, private keys, personal data, and sensitive location details before sharing.

## Inspect and validate

```bash
notoryx-lab test-list
notoryx-lab test-validate
```

Validation checks required metadata, protocol/status values, unique test IDs, dates, evidence URLs, and consistency between step outcomes and the overall result. Keep the original artifacts: a URL alone is not proof that a test was independently reviewed.

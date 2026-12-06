# Compatibility catalog methodology

The catalog is an evidence index, not a blanket certification of a board or protocol.

## What one record means

Each record describes one narrowly scoped device, firmware family, protocol, and feature claim. A device may therefore have multiple records across different firmware projects or feature variants.

Hardware metadata (manufacturer, family, MCU, radio, and interfaces) is descriptive. It does not independently prove that every firmware feature works.

## Verification levels

- `documented`: an authoritative manufacturer or upstream project source explicitly documents the exact claim.
- `reported`: a user or community report exists, but independent reproduction is not established.
- `bench-tested`: a dated, reproducible bench test has been completed on the identified hardware and firmware.
- `field-tested`: a dated, reproducible real-world deployment test has been completed.
- `unknown`: the evidence does not justify a compatibility conclusion.
- `incompatible`: authoritative documentation or a reproducible test demonstrates a specific incompatibility.

Only bench-tested and field-tested records require an observation date. All non-unknown records require at least one evidence URL. Evidence URLs must be absolute HTTP or HTTPS URLs.

## Evidence handling

1. Prefer official firmware/project documentation and manufacturer specifications.
2. Pin firmware versions when the source provides them. If it does not, say so explicitly; do not invent a version.
3. Keep protocol-specific records separate. Meshtastic support does not imply MeshCore support, or vice versa.
4. Record the complete hardware assembly when an add-on, base board, antenna, or regional variant is required.
5. Describe limitations and missing verification directly in each record.
6. Never upgrade a documented or reported record to bench-tested without a dated test report and reproducible procedure.

## Current starter records

The initial entries document:
- RAK4631 WisBlock Core as a Meshtastic-supported target.
- A RAK4631 + WisBlock base + RAK13800 Ethernet configuration documented for MeshCore Ethernet firmware variants.
- Heltec WiFi LoRa 32 V3 MeshCore companion firmware variants and ESP32 OTA guidance.

These are documentation-derived records, not NOTORYX hardware test results. Their firmware versions are not pinned where the upstream source does not provide a fixed version. Verify regional frequency, exact board revision, and the current firmware target before flashing.

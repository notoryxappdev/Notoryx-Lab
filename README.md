# NOTORYX LAB

**Status:** Early development / research foundation  
**Role:** Evidence-aware hardware, firmware, protocol, and compatibility knowledge base plus test bench.

NOTORYX LAB records what is documented, what is reported, and what has actually been reproduced for mesh hardware and firmware. It provides traceable compatibility data and repeatable test procedures for the wider NOTORYX ecosystem.

## Mission

- Maintain structured device, radio, MCU, board, antenna, accessory, firmware, and protocol records.
- Separate manufacturer specifications, community reports, and hands-on verification.
- Record exact hardware revisions, firmware versions, configuration, region, test date, and evidence.
- Track known limitations, recovery procedures, and interface differences.
- Provide reusable test fixtures and reproducible validation procedures.
- Publish machine-readable compatibility data for NOTORYX RANGE, GATEWAY, POWER, and related projects.

## Current capabilities

- Typed hardware and compatibility records, including manufacturer, hardware family, MCU, radio, and interfaces.
- Evidence validation for source URLs, evidence types, and observation dates.
- JSON catalog loading and protocol/feature filtering.
- CLI catalog listing and validation.
- JSON Schema validation for compatibility data and hardware test report registries.
- A documented, repeatable hardware test protocol.
- GitHub Actions CI.

## Verification labels

| Label | Meaning |
|---|---|
| `documented` | Supported by authoritative manufacturer or upstream material |
| `reported` | User/community report, not independently reproduced |
| `bench-tested` | Reproduced on identified hardware with dated evidence |
| `field-tested` | Verified in a documented real-world deployment |
| `unknown` | Evidence is insufficient to make a claim |
| `incompatible` | Evidence demonstrates a specific limitation |

A passing schema or software test does not certify a physical device. Compatibility claims remain scoped to the exact hardware, firmware, protocol, interface, and feature tested.

## Quick start

Requires Python 3.11 or newer.

```bash
python -m pip install -e ".[dev]"
notoryx-lab validate
notoryx-lab list
notoryx-lab list --protocol meshcore
pytest
```

Run the CLI as a module if you do not want to install its console script:

```bash
python -m notoryx_lab validate data/compatibility.json
```

## Repository layout

- `src/notoryx_lab/` — typed models, catalog loading, query helpers, and CLI.
- `data/compatibility.json` — evidence-backed starter records.
- `data/test_runs.json` — structured hardware test registry, currently empty.
- `data/hardware_assemblies.json` — evidence-backed modular hardware assembly registry.
- `schemas/compatibility.schema.json` — compatibility catalog schema.
- `schemas/test-run.schema.json` — reproducible hardware test report schema.
- `schemas/hardware-assemblies.schema.json` — modular hardware assembly schema.
- `tests/` — unit, CLI, and schema validation tests.
- `docs/` — contribution, testing, catalog methodology, and hardware test protocol.

## Evidence policy

Never label a device compatible solely from a product listing or an assumption that similar chipsets behave identically. Preserve version numbers and test conditions. Keep MeshCore and Meshtastic claims separate. Never invent test results or promote placeholders into compatibility claims.

## Development status

The catalog currently contains three documentation-derived starter records covering RAK4631/Meshtastic, RAK4631/MeshCore Ethernet, and Heltec V3/MeshCore. These are marked `documented`, not bench-tested. No physical hardware has been independently certified by this repository yet.

The hardware test registry and schema are ready for real test reports, but the registry is empty. Hardware test capture tooling, a larger device inventory, automated upstream link checks, and compatibility exports remain future work.

See [Contributing](docs/CONTRIBUTING.md), [Testing](docs/TESTING.md), [Catalog methodology](docs/COMPATIBILITY_CATALOG.md), and [Hardware test protocol](docs/HARDWARE_TEST_PROTOCOL.md).

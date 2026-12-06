# NOTORYX LAB

**Status:** Early development / research foundation  
**Role:** Evidence-aware hardware, firmware, protocol, and compatibility knowledge base plus test bench.

NOTORYX LAB records what is known, what is reported, and what has actually been reproduced for mesh hardware and firmware. It is intended to provide traceable compatibility data and repeatable test procedures for the wider NOTORYX ecosystem.

## Mission

- Maintain structured device, radio, MCU, board, antenna, accessory, firmware, and protocol records.
- Separate manufacturer specifications, community reports, and hands-on verification.
- Record exact hardware revisions, firmware versions, configuration, region, test date, and evidence.
- Track known limitations, recovery procedures, and interface differences.
- Provide reusable test fixtures and reproducible validation procedures.
- Publish machine-readable compatibility data for NOTORYX RANGE, GATEWAY, POWER, and related projects.

## Current capabilities

- Typed compatibility and evidence models.
- Application-level validation for evidence and verification status.
- JSON catalog loading.
- Protocol and feature filtering.
- Command-line catalog listing and validation.
- Automated tests and GitHub Actions CI.

## Verification labels

| Label | Meaning |
|---|---|
| `documented` | Supported by authoritative manufacturer or upstream material |
| `reported` | User/community report, not independently reproduced |
| `bench-tested` | Reproduced on identified hardware with dated evidence |
| `field-tested` | Verified in a documented real-world deployment |
| `unknown` | Evidence is insufficient to make a claim |
| `incompatible` | Evidence demonstrates a specific limitation |

A passing schema or software test does not certify a physical device. Compatibility claims must remain scoped to the exact hardware, firmware, protocol, interface, and feature tested.

## Quick start

Requires Python 3.11 or newer.

```bash
python -m pip install -e ".[dev]"
notoryx-lab validate
notoryx-lab list
notoryx-lab list --protocol meshcore
pytest
```

You can also run the CLI without installing its console script:

```bash
python -m notoryx_lab validate data/compatibility.json
```

## Repository layout

- `src/notoryx_lab/` — typed models, catalog loading, query helpers, and CLI.
- `data/compatibility.json` — initial catalog; current example is explicitly unverified.
- `schemas/compatibility.schema.json` — machine-readable JSON Schema.
- `tests/` — automated unit and integration tests.
- `docs/` — contribution and testing guidance.
- `.github/workflows/ci.yml` — automated lint and test checks.

## Evidence policy

Never label a device compatible solely from a product listing or an assumption that similar chipsets behave identically. Preserve version numbers and test conditions. Use upstream documentation as the authority for protocol behavior. Never invent test results or promote placeholders into compatibility claims.

## Development status

This is an early-stage foundation, not a finished hardware certification platform. There is currently one deliberately unverified placeholder record and no device independently certified by this repository. Hardware test capture, richer device inventory, automated upstream link checks, and compatibility exports remain future work.

See [Contributing](docs/CONTRIBUTING.md) and [Testing](docs/TESTING.md).

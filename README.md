# NOTORYX LAB

**Status:** Project foundation / research  
**Role:** Hardware, firmware, protocol, and compatibility knowledge base plus test bench.

## Mission

Create a traceable place to document mesh hardware and firmware compatibility, reproduce test setups, and record what has actually been verified.

## Design goals

- Maintain structured device, radio, MCU, board, firmware, and protocol records.
- Separate manufacturer specifications, community reports, and hands-on verification.
- Record exact firmware versions, configuration, region, and test date.
- Track known limitations, bootloader/recovery procedures, and interface differences.
- Provide reusable test fixtures and reproducible validation procedures.
- Publish machine-readable compatibility data for other NOTORYX projects.

## Initial architecture

1. **Catalog:** boards, modules, antennas, accessories, and firmware targets.
2. **Compatibility matrix:** protocol, firmware, interface, feature, and verification status.
3. **Test records:** procedure, hardware revision, firmware build, observations, logs, and evidence.
4. **Knowledge base:** setup notes, known issues, recovery guidance, and upstream references.
5. **Automation:** schema validation and checks for stale or incomplete records.

## Verification labels

- **Documented:** supported by authoritative upstream or manufacturer material.
- **Reported:** user or community report, not independently reproduced.
- **Bench-tested:** reproduced on identified hardware and firmware.
- **Field-tested:** verified in a documented real-world deployment.
- **Unknown / incompatible:** evidence is missing or testing demonstrates a limitation.

## Milestones

- [ ] Define device and compatibility schemas.
- [ ] Create contribution templates for hardware and firmware records.
- [ ] Add initial MeshCore and Meshtastic device inventories with source links.
- [ ] Establish a repeatable bench-test checklist.
- [ ] Add automated schema and link validation.
- [ ] Publish compatibility exports for RANGE, GATEWAY, and POWER.

## Evidence policy

Never label a device compatible solely from a product listing or an assumption that similar chipsets behave identically. Preserve version numbers and test conditions. Use upstream documentation as the authority for protocol behavior.

## Current state

This repository is a newly created project foundation. No device has been independently certified or verified by this repository yet.

# Firmware target matrix

This matrix records protocol-specific firmware targets, roles, and interface requirements. A target is not interchangeable with another firmware merely because two boards share an MCU or LoRa transceiver.

## Fields

- `target_id`: stable unique identifier for this protocol/device/role combination.
- `protocol`: MeshCore, Meshtastic, Reticulum, or unknown. Records never imply cross-protocol compatibility.
- `firmware_role`: mesh node, companion radio, repeater, room server, sensor, or gateway.
- `firmware_target`: exact upstream target/build identifier when published; otherwise null.
- `firmware_version`: exact release when pinned by source; otherwise null.
- `version_policy`: pinned, not pinned by source, or unknown.
- `status`: evidence level, not a blanket compatibility claim.
- `limitations`: assembly requirements and verification boundaries.

## Initial evidence-backed entries

The initial matrix includes the Meshtastic RAK4631 supported-device listing and three MeshCore RAK4631 Ethernet variants documented in the official MeshCore FAQ.

The MeshCore Ethernet assembly is RAK4631 WisBlock Core + RAK19007 or RAK19018 base board + RAK13800 Ethernet module. Repeater and room-server variants expose CLI on TCP port 23. The companion-radio variant uses TCP port 5000 and Ethernet instead of BLE.

The cited sources do not pin release versions for these entries, so `firmware_version` remains null. The Meshtastic hardware overview does not expose an exact build-target identifier, so `firmware_target` remains null there.

## Contribution rules

1. Add separate records for each protocol and firmware role.
2. Use exact board revisions and build identifiers only when upstream sources provide them.
3. Do not infer compatibility from MCU/radio similarity.
4. Keep versions null when upstream documentation does not pin them.
5. Do not claim bench or field testing without a dated NOTORYX test report.
6. Include evidence URLs and limitations for every documented claim.

## Validation

Run `pytest` and `python scripts/validate_schemas.py` to validate the matrix and its JSON Schema. The CLI commands are introduced in the companion firmware CLI pull request.

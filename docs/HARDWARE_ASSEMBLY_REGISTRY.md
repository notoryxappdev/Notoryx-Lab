# Hardware assembly registry

This registry captures the physical bill of materials needed to reproduce a documented device configuration. A board-level firmware target and a complete hardware assembly are related but distinct records.

## Rules

- Keep MeshCore and Meshtastic assemblies separate.
- Record each core, base board, add-on module, and required network/power dependency explicitly.
- Use exact revisions only when the source documents them; otherwise leave the revision null.
- Mark optional components as `required: false`; never imply an accessory is included.
- Include evidence and limitations. A documented assembly is not a NOTORYX bench test.
- Do not infer that a hardware assembly supports a firmware target unless the upstream source explicitly links them.

## Seed assemblies

The registry starts with the official Meshtastic RAK19007 + RAK4631 starter-kit pairing and the MeshCore RAK4631 + RAK19007/RAK19018 + RAK13800 Ethernet configuration. The MeshCore Ethernet configuration also requires an Ethernet network with DHCP.

These records do not specify antenna, regional frequency, enclosure, or power-system choices unless the source does so. Confirm those details for the deployment before assembly.

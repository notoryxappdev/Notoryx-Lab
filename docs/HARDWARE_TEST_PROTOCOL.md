# Hardware test protocol

This protocol defines the minimum information needed for a repeatable NOTORYX LAB hardware result. A test report is specific to one hardware configuration, firmware build, protocol, and test case. Passing one test does not certify the entire device.

## Before testing

Record:

- Exact board and module names, hardware revision, and regional SKU.
- MCU and radio module when known.
- Firmware project, role/build target, exact version, and build identifier.
- Protocol, region, configured frequency, and legal transmit-power configuration.
- Antenna model, connector, feedline, power source, and relevant peripherals.
- Host OS, app/client version, flashing tool, and connection method.

Do not infer the regional frequency from the antenna or product listing. Verify the device SKU and local regulatory requirements before transmitting.

## Baseline test sequence

1. **Identity:** Confirm the board marking, module, revision, and radio variant.
2. **Firmware installation:** Flash the intended target. Record the exact image filename and release/build identifier.
3. **Boot and recovery:** Confirm normal startup, serial/USB access, and a documented recovery path.
4. **Transport:** Test only the interfaces claimed for this firmware build (USB serial, BLE, Wi-Fi, or Ethernet).
5. **Application pairing:** Connect the intended companion application and confirm the device identity and protocol.
6. **Network discovery:** Confirm that the node advertises and discovers compatible peers on the same protocol and regional configuration.
7. **Messaging:** Send and receive a controlled test message with a second known-good node. Record direction, distance, antenna, and observed result.
8. **Role-specific behavior:** For repeater, room-server, gateway, or sensor builds, test the advertised role separately.
9. **Telemetry and peripherals:** Verify battery, GPS, environmental sensors, display, and other installed modules individually.
10. **Persistence:** Reboot and confirm that configuration and expected behavior persist.
11. **Failure recovery:** Record behavior after loss of power, transport disconnect, and a documented firmware recovery procedure.

## Recording results

- Use `planned` before a test, `in-progress` while running, and `pass`, `fail`, or `inconclusive` only after testing.
- A completed result must include a test date and at least one evidence URL or durable test artifact.
- Record actual observations. Do not replace missing measurements with estimates.
- Mark blocked or skipped steps explicitly and explain why.
- Keep logs, screenshots, packet captures, and photos free of private keys, credentials, personal data, and sensitive location details.
- Do not publish private network keys, device secrets, or unredacted identifiers.

## RF and regulatory discipline

Use the correct regional hardware and frequency configuration. Keep tests within applicable power, duty-cycle, antenna, and licensing rules. Do not use an amplifier or antenna combination unless its legal and hardware limits have been checked. Software test success is not authorization to transmit.

## What a pass means

A pass means only that the named test case passed under the recorded conditions. It does not imply universal range, interoperability, battery life, environmental durability, or support for other firmware builds.

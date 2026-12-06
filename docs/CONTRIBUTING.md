# Contributing to NOTORYX LAB

NOTORYX LAB is an evidence-aware hardware, firmware, protocol, and compatibility knowledge base. Contributions must make it easier for another person to reproduce a result.

## Evidence levels

- `documented`: supported by an authoritative manufacturer or upstream source.
- `reported`: reported by a user or community member, but not independently reproduced.
- `bench-tested`: reproduced on identified hardware under recorded bench conditions.
- `field-tested`: observed in a documented real-world deployment.
- `unknown`: evidence is not yet sufficient to make a compatibility claim.
- `incompatible`: a documented test or authoritative source demonstrates a limitation.

Never promote a record to bench-tested or field-tested without a dated observation and evidence.

## Required record details

Include the exact device and hardware revision when known, firmware version, protocol, feature, verification level, source links, test date for hands-on testing, and known limitations. Keep manufacturer specifications, community reports, and direct observations distinguishable.

## Before submitting

1. Keep claims narrow: identify the exact firmware, feature, and interface tested.
2. Add source URLs and preserve version numbers.
3. Do not treat chipset similarity or a product listing as proof of compatibility.
4. Run `notoryx-lab validate` and `pytest`.
5. Include reproduction steps and relevant logs with test changes.
6. Never commit credentials, private keys, personal data, or unredacted device identifiers.

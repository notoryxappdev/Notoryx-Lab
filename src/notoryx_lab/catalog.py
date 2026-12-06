from dataclasses import dataclass
from enum import StrEnum


class Verification(StrEnum):
    DOCUMENTED = "documented"
    REPORTED = "reported"
    BENCH_TESTED = "bench-tested"
    FIELD_TESTED = "field-tested"
    UNKNOWN = "unknown"
    INCOMPATIBLE = "incompatible"


@dataclass(frozen=True)
class Evidence:
    source_url: str
    source_type: str
    observed_at: str | None = None


@dataclass(frozen=True)
class Compatibility:
    device: str
    hardware_revision: str | None
    firmware: str
    protocol: str
    feature: str
    verification: Verification
    evidence: tuple[Evidence, ...] = ()
    limitations: tuple[str, ...] = ()


def validate(record: Compatibility) -> list[str]:
    errors = []

    if not record.device.strip():
        errors.append("device is required")
    if not record.firmware.strip():
        errors.append("firmware is required")
    if record.protocol not in {"meshcore", "meshtastic", "reticulum", "unknown"}:
        errors.append("protocol must be a known value")
    if record.verification is not Verification.UNKNOWN and not record.evidence:
        errors.append("verified records require evidence")
    if (
        record.verification in {Verification.BENCH_TESTED, Verification.FIELD_TESTED}
        and not any(evidence.observed_at for evidence in record.evidence)
    ):
        errors.append("tested records require an observation date")

    return errors

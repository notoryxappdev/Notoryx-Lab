from dataclasses import dataclass
from datetime import date
from enum import StrEnum
from urllib.parse import urlparse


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
    manufacturer: str | None = None
    hardware_family: str | None = None
    mcu: str | None = None
    radio: str | None = None
    interfaces: tuple[str, ...] = ()


def validate(record: Compatibility) -> list[str]:
    errors = []

    if not record.device.strip():
        errors.append("device is required")
    if not record.firmware.strip():
        errors.append("firmware is required")
    if not record.feature.strip():
        errors.append("feature is required")
    if record.protocol not in {"meshcore", "meshtastic", "reticulum", "unknown"}:
        errors.append("protocol must be a known value")

    if record.verification is not Verification.UNKNOWN and not record.evidence:
        errors.append("non-unknown records require evidence")

    has_observation_date = False
    for index, evidence in enumerate(record.evidence, start=1):
        parsed_url = urlparse(evidence.source_url)
        if parsed_url.scheme not in {"http", "https"} or not parsed_url.netloc:
            errors.append(f"evidence {index} must have an absolute HTTP(S) source URL")
        if not evidence.source_type.strip():
            errors.append(f"evidence {index} source_type is required")
        if evidence.observed_at:
            try:
                date.fromisoformat(evidence.observed_at)
                has_observation_date = True
            except ValueError:
                errors.append(f"evidence {index} observed_at must use YYYY-MM-DD")

    if (
        record.verification in {Verification.BENCH_TESTED, Verification.FIELD_TESTED}
        and not has_observation_date
    ):
        errors.append("tested records require a valid observation date")

    return errors

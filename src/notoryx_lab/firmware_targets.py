"""Read-only firmware target matrix loading, validation, and filtering."""
from __future__ import annotations
import json
from pathlib import Path
from urllib.parse import urlparse

FIRMWARE_TARGETS_PATH = Path("data/firmware_targets.json")
VALID_PROTOCOLS = {"meshcore", "meshtastic", "reticulum", "unknown"}
VALID_ROLES = {"mesh_node", "companion_radio", "repeater", "room_server", "sensor", "gateway", "other", "unknown"}
VALID_STATUSES = {"documented", "reported", "bench-tested", "field-tested", "unknown", "incompatible"}

def load_firmware_targets(path: Path = FIRMWARE_TARGETS_PATH) -> list[dict]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, list) or not all(isinstance(item, dict) for item in payload):
        raise ValueError("firmware target matrix root must be an array of objects")
    return payload

def validate_firmware_targets(records: list[dict]) -> list[str]:
    errors: list[str] = []
    seen: set[str] = set()
    required = ("target_id", "protocol", "device", "firmware_role", "firmware_target", "firmware_version", "version_policy", "interfaces", "status", "evidence", "limitations")
    for index, record in enumerate(records, start=1):
        prefix = f"record {index}: "
        for field in required:
            if field not in record:
                errors.append(prefix + f"{field} is required")
        target_id = record.get("target_id")
        if isinstance(target_id, str):
            if target_id in seen:
                errors.append(prefix + f"duplicate target_id {target_id}")
            seen.add(target_id)
        if record.get("protocol") not in VALID_PROTOCOLS:
            errors.append(prefix + "protocol must be a known value")
        if record.get("firmware_role") not in VALID_ROLES:
            errors.append(prefix + "firmware_role must be a known value")
        if record.get("status") not in VALID_STATUSES:
            errors.append(prefix + "status must be a known value")
        policy, version = record.get("version_policy"), record.get("firmware_version")
        if policy == "pinned" and (not isinstance(version, str) or not version.strip()):
            errors.append(prefix + "pinned firmware requires a non-empty firmware_version")
        if policy == "not_pinned_by_source" and version is not None:
            errors.append(prefix + "firmware_version must be null when not pinned by source")
        evidence = record.get("evidence", [])
        if not isinstance(evidence, list) or not evidence:
            errors.append(prefix + "at least one evidence item is required")
            evidence = []
        for evidence_index, item in enumerate(evidence, start=1):
            url = item.get("source_url") if isinstance(item, dict) else None
            parsed = urlparse(url) if isinstance(url, str) else None
            if parsed is None or parsed.scheme not in {"http", "https"} or not parsed.netloc:
                errors.append(prefix + f"evidence {evidence_index} must have an absolute HTTP(S) URL")
        if not isinstance(record.get("interfaces"), list):
            errors.append(prefix + "interfaces must be an array")
        if not isinstance(record.get("limitations"), list) or not record.get("limitations"):
            errors.append(prefix + "limitations must be a non-empty array")
    return errors

def find_firmware_targets(records: list[dict], *, protocol: str | None = None, role: str | None = None, status: str | None = None) -> list[dict]:
    return [record for record in records if (protocol is None or record.get("protocol") == protocol) and (role is None or record.get("firmware_role") == role) and (status is None or record.get("status") == status)]

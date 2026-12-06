from pathlib import Path
from notoryx_lab.firmware_targets import find_firmware_targets, load_firmware_targets, validate_firmware_targets

ROOT = Path(__file__).resolve().parents[1]

def test_checked_in_firmware_targets_validate():
    records = load_firmware_targets(ROOT / "data/firmware_targets.json")
    assert validate_firmware_targets(records) == []

def test_filters_are_protocol_and_role_scoped():
    records = load_firmware_targets(ROOT / "data/firmware_targets.json")
    assert len(find_firmware_targets(records, protocol="meshcore", role="repeater")) == 1
    assert len(find_firmware_targets(records, protocol="meshtastic")) == 1

def test_duplicate_target_ids_are_rejected():
    records = load_firmware_targets(ROOT / "data/firmware_targets.json")
    assert any("duplicate target_id" in error for error in validate_firmware_targets(records + [records[0]]))

def test_unpinned_version_must_remain_null():
    records = load_firmware_targets(ROOT / "data/firmware_targets.json")
    records[0]["firmware_version"] = "invented"
    assert any("must be null" in error for error in validate_firmware_targets(records))

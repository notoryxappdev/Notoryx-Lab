from notoryx_lab.firmware_targets import find_firmware_targets, validate_firmware_targets

SAMPLE = [
    {"target_id":"mc-repeater","protocol":"meshcore","device":"Board A","firmware_role":"repeater","firmware_target":"BOARD_A_repeater","firmware_version":None,"version_policy":"not_pinned_by_source","interfaces":["USB"],"status":"documented","evidence":[{"source_url":"https://docs.example.org/board-a","source_type":"official"}],"limitations":["Documentation only"]},
    {"target_id":"mt-node","protocol":"meshtastic","device":"Board B","firmware_role":"mesh_node","firmware_target":None,"firmware_version":None,"version_policy":"not_pinned_by_source","interfaces":["BLE"],"status":"documented","evidence":[{"source_url":"https://docs.example.org/board-b","source_type":"official"}],"limitations":["Target identifier not published"]}
]

def test_filters_are_protocol_and_role_scoped():
    assert len(find_firmware_targets(SAMPLE, protocol="meshcore", role="repeater")) == 1
    assert len(find_firmware_targets(SAMPLE, protocol="meshtastic")) == 1

def test_duplicate_target_ids_are_rejected():
    errors = validate_firmware_targets(SAMPLE + [SAMPLE[0]])
    assert any("duplicate target_id" in error for error in errors)

def test_unpinned_version_must_remain_null():
    invalid = [dict(item) for item in SAMPLE]
    invalid[0]["firmware_version"] = "invented"
    assert any("must be null" in error for error in validate_firmware_targets(invalid))

def test_missing_evidence_is_rejected():
    invalid = [dict(item) for item in SAMPLE]
    invalid[0]["evidence"] = []
    assert any("at least one evidence item" in error for error in validate_firmware_targets(invalid))

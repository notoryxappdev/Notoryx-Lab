from notoryx_lab.firmware_summary import summarize_firmware_targets


def test_summary_counts_protocol_roles_and_statuses():
    records = [
        {"protocol": "meshcore", "firmware_role": "repeater", "status": "documented"},
        {"protocol": "meshcore", "firmware_role": "room_server", "status": "documented"},
        {"protocol": "meshtastic", "firmware_role": "mesh_node", "status": "bench-tested"},
    ]
    assert summarize_firmware_targets(records) == {
        "total": 3,
        "by_protocol": {"meshcore": 2, "meshtastic": 1},
        "by_role": {"mesh_node": 1, "repeater": 1, "room_server": 1},
        "by_status": {"bench-tested": 1, "documented": 2},
    }


def test_empty_inventory_has_empty_buckets():
    assert summarize_firmware_targets([]) == {
        "total": 0, "by_protocol": {}, "by_role": {}, "by_status": {}
    }

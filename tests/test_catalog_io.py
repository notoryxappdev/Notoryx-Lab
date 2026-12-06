import json

from notoryx_lab.catalog_io import load_records, validation_report


def test_catalog_round_trip_shape():
    payload = [
        {
            "device": "board",
            "firmware": "1.0",
            "protocol": "unknown",
            "feature": "radio",
            "verification": "unknown",
            "evidence": [],
        }
    ]
    records = load_records(json.dumps(payload))
    assert records[0].device == "board"
    assert validation_report(records) == {"board": []}

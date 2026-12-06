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
            "manufacturer": "Example",
            "mcu": "nRF52840",
            "interfaces": ["USB"],
        }
    ]
    records = load_records(json.dumps(payload))
    assert records[0].device == "board"
    assert records[0].manufacturer == "Example"
    assert records[0].interfaces == ("USB",)
    assert validation_report(records) == [
        {"device": "board", "protocol": "unknown", "errors": []}
    ]


def test_catalog_root_must_be_array():
    try:
        load_records('{"device":"board"}')
    except ValueError as exc:
        assert "JSON array" in str(exc)
    else:
        raise AssertionError("expected a catalog root validation error")

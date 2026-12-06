import json
from io import StringIO

from notoryx_lab.catalog_io import load_records
from scripts.export_catalog import export_records


def test_json_export_is_parseable_and_keeps_evidence():
    records = load_records(open("data/compatibility.json", encoding="utf-8").read())
    output = StringIO()
    export_records(records, "json", output)
    payload = json.loads(output.getvalue())
    assert len(payload) == 3
    assert payload[0]["evidence_urls"]
    assert output.getvalue().endswith("\n")


def test_csv_export_includes_protocol_and_evidence_headers():
    records = load_records(open("data/compatibility.json", encoding="utf-8").read())
    output = StringIO()
    export_records(records, "csv", output)
    header = output.getvalue().splitlines()[0]
    assert "protocol" in header
    assert "evidence_urls" in header

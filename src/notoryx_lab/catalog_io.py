import json
from .catalog import Compatibility, Evidence, Verification

def load_records(text: str) -> list[Compatibility]:
    records = []
    for item in json.loads(text):
        records.append(Compatibility(
            item["device"],
            item.get("hardware_revision"),
            item["firmware"],
            item["protocol"],
            item["feature"],
            Verification(item["verification"]),
            tuple(Evidence(**evidence) for evidence in item.get("evidence", [])),
            tuple(item.get("limitations", [])),
        ))
    return records

def validation_report(records: list[Compatibility]) -> dict:
    from .catalog import validate
    return {record.device: validate(record) for record in records}

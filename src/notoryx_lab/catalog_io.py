import json

from .catalog import Compatibility, Evidence, Verification, validate


def load_records(text: str) -> list[Compatibility]:
    payload = json.loads(text)
    if not isinstance(payload, list):
        raise ValueError("catalog root must be a JSON array")

    records = []
    for index, item in enumerate(payload, start=1):
        if not isinstance(item, dict):
            raise ValueError(f"catalog record {index} must be a JSON object")
        try:
            records.append(
                Compatibility(
                    device=item["device"],
                    hardware_revision=item.get("hardware_revision"),
                    firmware=item["firmware"],
                    protocol=item["protocol"],
                    feature=item["feature"],
                    verification=Verification(item["verification"]),
                    evidence=tuple(Evidence(**entry) for entry in item.get("evidence", [])),
                    limitations=tuple(item.get("limitations", [])),
                    manufacturer=item.get("manufacturer"),
                    hardware_family=item.get("hardware_family"),
                    mcu=item.get("mcu"),
                    radio=item.get("radio"),
                    interfaces=tuple(item.get("interfaces", [])),
                )
            )
        except (KeyError, TypeError, ValueError) as exc:
            raise ValueError(f"invalid catalog record {index}: {exc}") from exc
    return records


def validation_report(records: list[Compatibility]) -> list[dict[str, object]]:
    return [
        {"device": record.device, "protocol": record.protocol, "errors": validate(record)}
        for record in records
    ]

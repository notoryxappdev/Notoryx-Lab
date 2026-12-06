from .catalog import Compatibility


def find(
    records: list[Compatibility],
    protocol: str | None = None,
    feature: str | None = None,
) -> list[Compatibility]:
    return [
        record
        for record in records
        if (protocol is None or record.protocol == protocol)
        and (feature is None or record.feature == feature)
    ]

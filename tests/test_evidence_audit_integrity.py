from datetime import date

from notoryx_lab.evidence_audit import audit_firmware_evidence


def record(observed_at="2026-01-01", source_url="https://docs.example.org/device"):
    return {
        "target_id": "meshcore-board-repeater",
        "evidence": [{"source_url": source_url, "source_type": "official_docs", "observed_at": observed_at}],
        "status": "documented",
    }


def test_duplicate_source_urls_are_reported():
    item = record()
    item["evidence"].append(dict(item["evidence"][0]))
    findings = audit_firmware_evidence([item], as_of=date(2026, 1, 2))
    assert [finding["issue"] for finding in findings] == ["duplicate_source_url"]


def test_blank_source_type_is_reported():
    item = record()
    item["evidence"][0]["source_type"] = " "
    findings = audit_firmware_evidence([item], as_of=date(2026, 1, 2))
    assert findings[0]["issue"] == "missing_source_type"


def test_invalid_url_and_future_date_are_both_reported():
    findings = audit_firmware_evidence(
        [record("2027-01-01", "file:///tmp/source")], as_of=date(2026, 12, 6)
    )
    assert {finding["issue"] for finding in findings} == {"invalid_source_url", "future_observed_at"}


def test_audit_does_not_mutate_records_or_upgrade_status():
    item = record()
    before = repr(item)
    audit_firmware_evidence([item], as_of=date(2026, 12, 6))
    assert repr(item) == before
    assert item["status"] == "documented"

from datetime import date

from notoryx_lab.evidence_audit import audit_firmware_evidence


def make_record():
    return {
        "target_id": "meshcore-board-repeater",
        "status": "documented",
        "evidence": [{
            "source_url": "https://docs.example.org/device",
            "source_type": "official_docs",
            "observed_at": "2026-01-01",
        }],
    }


def test_duplicate_source_url_is_reported_once_per_duplicate():
    record = make_record()
    record["evidence"].append(dict(record["evidence"][0]))
    findings = audit_firmware_evidence([record], as_of=date(2026, 1, 2))
    assert [item["issue"] for item in findings] == ["duplicate_source_url"]


def test_blank_source_type_is_reported():
    record = make_record()
    record["evidence"][0]["source_type"] = "  "
    findings = audit_firmware_evidence([record], as_of=date(2026, 1, 2))
    assert [item["issue"] for item in findings] == ["missing_source_type"]


def test_audit_does_not_mutate_compatibility_status():
    record = make_record()
    audit_firmware_evidence([record], as_of=date(2026, 12, 6))
    assert record["status"] == "documented"

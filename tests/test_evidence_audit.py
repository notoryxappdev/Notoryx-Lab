from datetime import date

import pytest

from notoryx_lab.evidence_audit import audit_firmware_evidence


def record(observed_at="2026-01-01", source_url="https://docs.example.org/device"):
    return {
        "target_id": "meshcore-board-repeater",
        "evidence": [{"source_url": source_url, "source_type": "official_docs", "observed_at": observed_at}],
        "status": "documented",
    }


def test_fresh_evidence_has_no_findings():
    assert audit_firmware_evidence([record()], as_of=date(2026, 1, 30), stale_after_days=180) == []


def test_stale_evidence_is_reported_without_changing_record():
    item = record()
    findings = audit_firmware_evidence([item], as_of=date(2026, 12, 6), stale_after_days=180)
    assert len(findings) == 1
    assert findings[0]["issue"] == "stale_evidence"
    assert findings[0]["age_days"] == 339
    assert item["status"] == "documented"


def test_missing_and_invalid_dates_are_distinguished():
    findings = audit_firmware_evidence(
        [record(None), record("not-a-date")],
        as_of=date(2026, 12, 6),
    )
    assert {item["issue"] for item in findings} == {"missing_observed_at", "invalid_observed_at"}


def test_future_date_and_invalid_url_are_reported():
    findings = audit_firmware_evidence(
        [record("2027-01-01", "file:///tmp/source")],
        as_of=date(2026, 12, 6),
    )
    assert {item["issue"] for item in findings} == {"invalid_source_url", "future_observed_at"}


def test_negative_staleness_window_is_rejected():
    with pytest.raises(ValueError):
        audit_firmware_evidence([], stale_after_days=-1)


def test_missing_evidence_is_reported():
    assert audit_firmware_evidence([{"target_id": "empty", "evidence": []}])[0]["issue"] == "missing_evidence"

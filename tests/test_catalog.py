from notoryx_lab.catalog import Compatibility, Evidence, Verification, validate


def test_unknown_record_can_be_empty():
    record = Compatibility(
        "board", None, "unknown", "unknown", "radio", Verification.UNKNOWN
    )
    assert validate(record) == []


def test_tested_record_requires_dated_evidence():
    evidence = (Evidence("https://example.test", "upstream"),)
    record = Compatibility(
        "board", "rev-a", "1.0", "meshcore", "radio", Verification.BENCH_TESTED, evidence
    )
    assert "tested records require a valid observation date" in validate(record)


def test_documented_record_requires_evidence():
    record = Compatibility(
        "board", None, "1.0", "meshtastic", "radio", Verification.DOCUMENTED
    )
    assert "non-unknown records require evidence" in validate(record)


def test_evidence_requires_absolute_http_url():
    record = Compatibility(
        "board",
        None,
        "1.0",
        "meshcore",
        "radio",
        Verification.DOCUMENTED,
        (Evidence("not-a-url", "official"),),
    )
    assert any("absolute HTTP(S)" in error for error in validate(record))


def test_tested_record_rejects_invalid_date():
    record = Compatibility(
        "board",
        None,
        "1.0",
        "meshcore",
        "radio",
        Verification.BENCH_TESTED,
        (Evidence("https://example.test", "bench", "2026-99-99"),),
    )
    assert any("YYYY-MM-DD" in error for error in validate(record))

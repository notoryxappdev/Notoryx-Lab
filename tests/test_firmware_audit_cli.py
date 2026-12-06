import json

from notoryx_lab.cli import main


def record(target_id, observed_at):
    return {
        "target_id": target_id,
        "protocol": "meshcore",
        "device": "Example board",
        "firmware_role": "repeater",
        "firmware_target": "EXAMPLE_repeater",
        "firmware_version": None,
        "version_policy": "not_pinned_by_source",
        "interfaces": ["USB"],
        "status": "documented",
        "limitations": ["Metadata-only test fixture"],
        "evidence": [{"source_url": "https://docs.example.org/device", "source_type": "official", "observed_at": observed_at}],
    }


def test_firmware_audit_cli_reports_stale_metadata(tmp_path, capsys):
    matrix = tmp_path / "firmware.json"
    matrix.write_text(json.dumps([record("meshcore-test", "2025-01-01")]), encoding="utf-8")
    assert main(["firmware-audit", str(matrix), "--as-of", "2026-12-06"]) == 1
    output = capsys.readouterr().out
    assert "[stale_evidence]" in output
    assert "meshcore-test" in output


def test_firmware_audit_cli_json_and_fresh_result(tmp_path, capsys):
    matrix = tmp_path / "firmware.json"
    matrix.write_text(json.dumps([record("meshcore-fresh", "2026-12-01")]), encoding="utf-8")
    assert main(["firmware-audit", str(matrix), "--as-of", "2026-12-06", "--json"]) == 0
    assert json.loads(capsys.readouterr().out) == []


def test_firmware_audit_cli_rejects_invalid_date(tmp_path, capsys):
    matrix = tmp_path / "firmware.json"
    matrix.write_text("[]", encoding="utf-8")
    assert main(["firmware-audit", str(matrix), "--as-of", "not-a-date"]) == 2
    assert "invalid firmware audit options" in capsys.readouterr().err

import json

from notoryx_lab.cli import main


def test_firmware_audit_cli_reports_stale_metadata(tmp_path, capsys):
    matrix = tmp_path / "firmware.json"
    matrix.write_text(json.dumps([{
        "target_id": "meshcore-test",
        "evidence": [{"source_url": "https://docs.example.org/device", "observed_at": "2025-01-01"}],
    }]), encoding="utf-8")
    assert main(["firmware-audit", str(matrix), "--as-of", "2026-12-06"]) == 1
    output = capsys.readouterr().out
    assert "[stale_evidence]" in output
    assert "meshcore-test" in output


def test_firmware_audit_cli_json_and_fresh_result(tmp_path, capsys):
    matrix = tmp_path / "firmware.json"
    matrix.write_text(json.dumps([{
        "target_id": "meshcore-fresh",
        "evidence": [{"source_url": "https://docs.example.org/device", "observed_at": "2026-12-01"}],
    }]), encoding="utf-8")
    assert main(["firmware-audit", str(matrix), "--as-of", "2026-12-06", "--json"]) == 0
    assert json.loads(capsys.readouterr().out) == []


def test_firmware_audit_cli_rejects_invalid_date(tmp_path, capsys):
    matrix = tmp_path / "firmware.json"
    matrix.write_text("[]", encoding="utf-8")
    assert main(["firmware-audit", str(matrix), "--as-of", "not-a-date"]) == 2
    assert "invalid firmware audit options" in capsys.readouterr().err

import csv
import json

from notoryx_lab.cli import main


def test_test_export_json(tmp_path, capsys):
    registry = tmp_path / "runs.json"
    registry.write_text(json.dumps([{
        "test_id": "sample-1", "device": "RAK4631", "protocol": "meshcore",
        "status": "planned", "test_case": "boot",
    }]))
    assert main(["test-export", str(registry), "--format", "json"]) == 0
    assert json.loads(capsys.readouterr().out)[0]["test_id"] == "sample-1"


def test_test_export_csv_has_stable_header_and_rows(tmp_path, capsys):
    registry = tmp_path / "runs.json"
    registry.write_text(json.dumps([{
        "test_id": "sample-2", "device": "RAK4631", "protocol": "meshtastic",
        "status": "pass", "test_case": "boot", "tested_at": "2026-12-06",
    }]))
    assert main(["test-export", str(registry), "--format", "csv"]) == 0
    rows = list(csv.DictReader(capsys.readouterr().out.splitlines()))
    assert rows[0]["test_id"] == "sample-2"
    assert rows[0]["protocol"] == "meshtastic"


def test_test_export_empty_registry_is_valid_csv(tmp_path, capsys):
    registry = tmp_path / "runs.json"
    registry.write_text("[]")
    assert main(["test-export", str(registry), "--format", "csv"]) == 0
    assert "test_id,device" in capsys.readouterr().out

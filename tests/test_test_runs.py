import json

from notoryx_lab.cli import main
from notoryx_lab.test_runs import validate_registry, validate_test_run


def planned_run():
    return {
        "test_id": "lab-rak4631-boot",
        "device": "RAK4631",
        "hardware_revision": "v1.0",
        "firmware": "MeshCore companion build 1.2.3",
        "protocol": "meshcore",
        "test_case": "USB boot and serial access",
        "status": "planned",
        "tested_at": None,
        "region": None,
        "frequency_mhz": None,
        "power_source": "USB",
        "antenna": None,
        "setup": [],
        "steps": [{"name": "boot", "expected": "Device boots", "observed": "", "result": "skipped"}],
        "measurements": {},
        "evidence": [],
        "notes": "",
    }


def test_planned_run_is_valid_without_fabricated_results():
    assert validate_test_run(planned_run()) == []


def test_completed_pass_requires_all_steps_and_evidence():
    run = planned_run()
    run.update({
        "status": "pass",
        "tested_at": "2026-12-05",
        "evidence": ["https://example.com/test-log.txt"],
    })
    run["steps"][0].update({"observed": "Booted; serial console available", "result": "pass"})
    assert validate_test_run(run) == []


def test_completed_run_rejects_missing_evidence_and_date():
    run = planned_run()
    run.update({"status": "pass"})
    errors = validate_test_run(run)
    assert "completed test runs require tested_at" in errors
    assert "completed test runs require at least one evidence URL" in errors


def test_pass_rejects_failed_or_skipped_steps():
    run = planned_run()
    run.update({"status": "pass", "tested_at": "2026-12-05", "evidence": ["https://example.com/log"]})
    assert "pass requires every step to have a pass result" in validate_test_run(run)


def test_duplicate_test_ids_are_rejected():
    run = planned_run()
    errors = validate_registry([run, run.copy()])
    assert any("duplicate test_id" in error for error in errors)


def test_cli_creates_planned_run_and_updates_steps(tmp_path, capsys):
    registry = tmp_path / "test_runs.json"
    registry.write_text("[]", encoding="utf-8")
    assert main([
        "test-create", "--device", "RAK4631", "--firmware", "MeshCore 1.2.3",
        "--protocol", "meshcore", "--test-case", "boot", "--test-id", "rak-boot",
        "--step", "boot::Device starts", "--registry", str(registry),
    ]) == 0
    created = json.loads(registry.read_text(encoding="utf-8"))
    assert created[0]["status"] == "planned"
    assert created[0]["steps"][0]["result"] == "skipped"
    assert main([
        "test-step", "rak-boot", "--name", "boot", "--result", "pass",
        "--observed", "Booted successfully", "--registry", str(registry),
    ]) == 0
    updated = json.loads(registry.read_text(encoding="utf-8"))
    assert updated[0]["status"] == "in-progress"
    assert updated[0]["steps"][0]["result"] == "pass"


def test_cli_finish_requires_evidence_and_valid_step_outcomes(tmp_path, capsys):
    registry = tmp_path / "test_runs.json"
    run = planned_run()
    run["steps"][0].update({"result": "pass", "observed": "Booted"})
    registry.write_text(json.dumps([run]), encoding="utf-8")
    assert main([
        "test-finish", run["test_id"], "--status", "pass", "--tested-at", "2026-12-05",
        "--evidence", "https://example.com/log", "--registry", str(registry),
    ]) == 0
    saved = json.loads(registry.read_text(encoding="utf-8"))
    assert saved[0]["status"] == "pass"
    assert main(["test-validate", str(registry)]) == 0

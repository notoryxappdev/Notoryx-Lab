import json
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]


def test_firmware_target_matrix_matches_schema():
    schema = json.loads((ROOT / "schemas/firmware-targets.schema.json").read_text())
    data = json.loads((ROOT / "data/firmware_targets.json").read_text())
    Draft202012Validator.check_schema(schema)
    errors = list(Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(data))
    assert not errors, [error.message for error in errors]


def test_firmware_target_ids_are_unique():
    data = json.loads((ROOT / "data/firmware_targets.json").read_text())
    ids = [item["target_id"] for item in data]
    assert len(ids) == len(set(ids))


def test_protocol_and_role_are_explicit_for_every_target():
    data = json.loads((ROOT / "data/firmware_targets.json").read_text())
    assert all(item["protocol"] != "unknown" for item in data)
    assert all(item["firmware_role"] != "unknown" for item in data)

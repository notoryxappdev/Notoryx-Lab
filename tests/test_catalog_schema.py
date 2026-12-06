import json
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker


ROOT = Path(__file__).resolve().parents[1]


def _assert_schema_valid(schema_path: str, data_path: str) -> None:
    schema = json.loads((ROOT / schema_path).read_text())
    data = json.loads((ROOT / data_path).read_text())
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    errors = list(validator.iter_errors(data))
    assert errors == [], [error.message for error in errors]


def test_compatibility_catalog_matches_schema():
    _assert_schema_valid("schemas/compatibility.schema.json", "data/compatibility.json")


def test_hardware_test_registry_matches_schema():
    _assert_schema_valid("schemas/test-run.schema.json", "data/test_runs.json")

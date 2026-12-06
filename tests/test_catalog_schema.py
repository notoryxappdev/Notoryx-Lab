import json
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker


ROOT = Path(__file__).resolve().parents[1]


def test_compatibility_catalog_matches_schema():
    schema = json.loads((ROOT / "schemas/compatibility.schema.json").read_text())
    catalog = json.loads((ROOT / "data/compatibility.json").read_text())
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    errors = list(validator.iter_errors(catalog))
    assert errors == [], [error.message for error in errors]

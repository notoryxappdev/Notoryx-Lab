import json
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]

def test_hardware_assemblies_match_schema():
    schema = json.loads((ROOT / "schemas/hardware-assemblies.schema.json").read_text())
    data = json.loads((ROOT / "data/hardware_assemblies.json").read_text())
    Draft202012Validator.check_schema(schema)
    errors = list(Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(data))
    assert not errors, [error.message for error in errors]

def test_protocols_are_not_mixed_in_assemblies():
    data = json.loads((ROOT / "data/hardware_assemblies.json").read_text())
    assert {item["protocol"] for item in data} == {"meshcore", "meshtastic"}
    assert len({item["assembly_id"] for item in data}) == len(data)

# Testing NOTORYX LAB

## Requirements

- Python 3.11 or newer
- pytest, Ruff, and jsonschema with format validation (development dependencies)

## Install for development

```bash
python -m pip install -e ".[dev]"
```

## Run tests and checks

```bash
ruff check src tests
pytest
notoryx-lab validate
notoryx-lab list
python -m notoryx_lab validate data/compatibility.json
```

The test suite validates the compatibility catalog against the checked-in JSON Schema, including URI and date formats.

A validation exit code of 0 means every record passed application-level validation. Exit code 1 means one or more records failed validation. Exit code 2 indicates that the catalog could not be loaded or the command could not be executed.

A green CI result verifies automated software checks only; it does not certify physical hardware compatibility. Hardware claims still require reproducible bench or field evidence.

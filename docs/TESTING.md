# Testing NOTORYX LAB

## Requirements

- Python 3.11 or newer
- pytest (development/test dependency)

## Install for development

```bash
python -m pip install -e ".[dev]"
```

## Run tests and checks

```bash
pytest
notoryx-lab validate
notoryx-lab list
python -m notoryx_lab validate data/compatibility.json
```

A validation exit code of 0 means every record passed application-level validation. Exit code 1 means one or more records failed validation. Exit code 2 indicates that the catalog could not be loaded or the command could not be executed.

The CI workflow runs the test suite and lint checks on pushes and pull requests. A green CI result verifies automated checks only; it does not certify hardware compatibility. Hardware claims still require reproducible bench or field evidence.

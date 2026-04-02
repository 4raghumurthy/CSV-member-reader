# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
# Install in development mode (run once)
pip3 install -e .

# Run tests
python3 -m pytest -v

# Run a single test
python3 -m pytest tests/test_reader.py::test_member_fields -v

# Run the CLI
csv-member-reader mockaroo/members.csv
```

## Architecture

This is a pip-installable Python package (`csv-member-reader`) with no external dependencies.

**Package layout** (`src/csv_member_reader/`):
- `models.py` — `Member` dataclass (`id`, `first_name`, `last_name`, `email`, `gender`, `ip_address`) with a `full_name` property
- `reader.py` — `CSVMemberReader` class; accepts a `str` or `Path`, exposes `.read() -> list[Member]` and `__iter__`; raises `FileNotFoundError` if the file is missing
- `__init__.py` — re-exports `CSVMemberReader` and `Member` as the public API
- `__main__.py` — CLI entry point (`csv-member-reader <path>`)

**Tests** (`tests/`):
- Fixture CSV at `tests/fixtures/members.csv` (3 rows) used by all tests
- No mocking — tests run against the real fixture file

**Sample data**: `mockaroo/members.csv` — 1,000 Mockaroo-generated records used for manual testing via the CLI.

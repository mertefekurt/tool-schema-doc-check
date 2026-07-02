# tool-schema-doc-check

> Validate tool schema docs for examples, error cases, and auth notes.

## CLI contract Overview

Validate tool schema docs for examples, error cases, and auth notes. It solves review drift by turning plain-text plans into deterministic CI-friendly findings.

## Input Contract 43

Accepts tool schema documentation. The reader supports plain text, JSON, JSONL, and CSV so the
tool can fit into scripts, CI jobs, and review exports.

## CLI Walkthrough 43

```bash
python -m pip install -e ".[dev]"
tool-schema-doc-check examples/sample.txt
tool-schema-doc-check examples/sample.txt --json --fail-on medium
python -m tool_schema_doc_check --help
```

## Rule Surface 43

| Rule | Severity | Meaning |
|---|---:|---|
| `missing-examples` | high | examples missing |
| `missing-errors` | medium | error cases missing |
| `unknown-auth` | low | auth requirements unclear |

## Validation Notes 43

```bash
ruff check .
pytest
python -m tool_schema_doc_check --help
```

Example risky input:

```text
schema examples missing errors none auth unknown
```

Architecture: `cli.py` handles arguments, `core.py` reads and evaluates records, and
`rules.py` keeps the project-specific policy explicit.

License: MIT.

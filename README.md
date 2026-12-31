# tool-schema-doc-check

This project is now part of [recordlint](https://github.com/mertefekurt/recordlint) as `recordlint check tool-schema-doc-check`. This repository is archived.

Validate tool schema docs for examples, error cases, and auth notes.

It is a small command-line checker with no dependencies. Give it a file of short, plain-language records and it reports the ones that match a known problem.

## Checks

| Rule | Severity | Problem | Suggested fix |
| --- | --- | --- | --- |
| `missing-examples` | high | Examples missing | Add valid and invalid examples |
| `missing-errors` | medium | Error cases missing | Document error responses |
| `unknown-auth` | low | Auth requirements unclear | Document auth requirements |

## Install

Requires Python 3.11 or newer.

```bash
git clone https://github.com/mertefekurt/tool-schema-doc-check.git
cd tool-schema-doc-check
python -m pip install .
```

## Example

`examples/sample.txt` contains:

```text
schema examples missing errors none auth unknown
```

```bash
tool-schema-doc-check examples/sample.txt
```

```text
# tool-schema-doc-check report

risk level: **high**
score: `9`
records scanned: `1`

## Findings

- **high** `missing-examples` in `line:1`: examples missing
  - recommendation: add valid and invalid examples
- **medium** `missing-errors` in `line:1`: error cases missing
  - recommendation: document error responses
- **low** `unknown-auth` in `line:1`: auth requirements unclear
  - recommendation: document auth requirements
```

A record that passes every check looks like this:

```text
schema examples included errors documented auth oauth
```

## Options

- Input can be plain text (one record per line), CSV, JSON, or JSONL. The format is taken from the file extension; override it with `--format`.
- `--json` prints JSON instead of Markdown, and `--out FILE` writes the report to a file.
- `--fail-on low|medium|high` sets the lowest severity that fails the run (default: `high`).

Exit codes: `0` nothing at or above the threshold, `1` unreadable input, `2` findings at or above the threshold.

## Limitations

The rules are regular expressions over text ([rules.py](src/tool_schema_doc_check/rules.py)). They recognise specific wording and do not parse real configuration or source files, so a clean report only means that none of these phrases appeared.

## Development

```bash
python -m pip install -e ".[dev]"
pytest
ruff check .
```

## License

[MIT](LICENSE)

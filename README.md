# Tool Schema Doc Check

![Tool Schema Doc Check cover](assets/readme-cover.svg)

## Why this exists

This repository turns a tiny plain text into reviewable signals for tooling reviews.

| Detail | Value |
| --- | --- |
| Area | data quality |
| Entry | `tool-schema-doc-check` |
| Input | plain text |
| Output | terminal findings, optional JSON |

## Finding map

![Signal map](assets/readme-diagram.svg)

| Signal | Level | What it flags | Fix direction |
| --- | --- | --- | --- |
| `missing-examples` | high | examples missing | add valid and invalid examples |
| `missing-errors` | medium | error cases missing | document error responses |
| `unknown-auth` | low | auth requirements unclear | document auth requirements |

## Try the fixture

```bash
git clone https://github.com/mertefekurt/tool-schema-doc-check.git
cd tool-schema-doc-check
python -m pip install -e ".[dev]"
tool-schema-doc-check examples/sample.txt
```

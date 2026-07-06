# Tool Schema Doc Check

| | |
| --- | --- |
| Focus | tooling reviews |
| Command | `tool-schema-doc-check` |
| Inputs | text, JSON, JSONL, or CSV |
| Output | Markdown or JSON |

![Tool Schema Doc Check cover](assets/readme-cover.svg)

Validate tool schema docs for examples, error cases, and auth notes. This repo keeps the work close to the terminal: clear input, predictable output, and no service to babysit.

## Policy surface

| Rule | Level | Why it matters |
| --- | --- | --- |
| `missing-examples` | high | examples missing |
| `missing-errors` | medium | error cases missing |
| `unknown-auth` | low | auth requirements unclear |

## Local run

```bash
git clone https://github.com/mertefekurt/tool-schema-doc-check.git
cd tool-schema-doc-check
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
tool-schema-doc-check examples/sample.txt
tool-schema-doc-check examples/sample.txt --json
```

## Why the sample fails

`schema examples missing errors none auth unknown` is intentionally shaped to hit the rules above, so it is useful as a quick smoke test after edits.

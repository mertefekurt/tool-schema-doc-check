from __future__ import annotations

from tool_schema_doc_check.models import Rule

PROJECT_NAME = 'tool-schema-doc-check'
SUMMARY = 'Validate tool schema docs for examples, error cases, and auth notes.'
SAMPLE_RISK = 'schema examples missing errors none auth unknown'
SAMPLE_CLEAN = 'schema examples included errors documented auth oauth'
TEXT_FIELDS = ("text", "content", "description", "summary", "body", "notes", "message")
SUBJECT_FIELDS = ("id", "name", "path", "service", "endpoint", "field", "event")

RULES = (
    Rule(
        code='missing-examples',
        severity='high',
        pattern='examples\\s+(missing|none|0)',
        message='examples missing',
        recommendation='add valid and invalid examples',
    ),
    Rule(
        code='missing-errors',
        severity='medium',
        pattern='errors\\s+(none|missing|unknown)',
        message='error cases missing',
        recommendation='document error responses',
    ),
    Rule(
        code='unknown-auth',
        severity='low',
        pattern='auth\\s+(unknown|missing|none)',
        message='auth requirements unclear',
        recommendation='document auth requirements',
    ),
)

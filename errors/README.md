# Error Catalog — taskinity/docs

Consumer error catalog required by `wellmanifest/logs` for `taskinity/docs`.

## Operational Error Surface

`taskinity/docs` is a static MkDocs Material documentation site built from Markdown (`docs/`, `mkdocs.yml`) and verified by `mkdocs build --strict`, `tests/test_rest_examples.py`, and `scripts/verify_mermaid_render.py`. It does not emit custom structured runtime error codes; build and verification failures surface as standard Python exceptions (`RuntimeError`, `AssertionError`) and non-zero exit statuses.

## Emitted Structured Error Codes

| Code | Runbook | Summary |
| --- | --- | --- |

## Runbook Registration Rule

Whenever `taskinity/docs` introduces a custom structured error code `{CODE}`, register it in the table above with a matching `errors/{CODE}.md` runbook.

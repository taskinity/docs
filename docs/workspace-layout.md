# Workspace `[domain]/[org]/[project]`

Just like `multigit.com` organizes Git repositories by `<domain>/<org>/<project>`, Taskinity extends this canonical hierarchy to **both software Git repositories and non-Git operational projects**:

```text
<workspace_root>/
  ops.taskinity.com/
    finance/
      invoicing/
        .planfile/
        planfile.yaml
        taskinity.project.json
  acme.atlassian.net/
    hr/
      onboarding/
        .planfile/
        planfile.yaml
        taskinity.project.json
  github.com/
    taskinity/
      python/
        .git/
        .planfile/
```

## Coordinate Resolution

Taskinity parses HTTPS URLs, SSH/SCP remotes, ticketing URLs, and canonical paths:

```bash
taskinity workspace resolve https://acme.atlassian.net/hr/onboarding
taskinity workspace resolve git@github.com:taskinity/python.git
taskinity workspace resolve ops.taskinity.com/finance/invoicing
```

Each resolved coordinate provides:
- `canonical_path`: `<domain>/<org>/<project>`
- `provider`: auto-detected platform (`jira`, `linear`, `github`, `gitlab`, `zendesk`, `operational`, ...)
- `default_kind`: `operational` (non-Git) or `git`
- `lockerless_origin`: exact HTTPS origin bound in Lockerless
- `web_url`: `https://taskinity.com/<domain>/<org>/<project>`

## Initializing Operational (Non-Git) Projects

```bash
taskinity workspace init ops.taskinity.com/finance/invoicing \
  --kind operational \
  --provider generic \
  --root ~/workspaces
```

## Scanning & Legacy Migration

```bash
# Discover both .git repositories and non-Git .planfile/ projects
taskinity workspace scan --root ~/workspaces

# Read-only migration plan from <org>/<project> to [domain]/[org]/[project]
taskinity workspace migrate-plan --from-root ~/legacy --to-root ~/workspaces
```

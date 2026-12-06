# Planfile for Non-Git Operational & Git Projects

Non-software teams (Finance, HR, Legal, Customer Ops, IT Service Desk) can inspect, deduplicate, prioritize, and synchronize tickets using Planfile without initializing `.git`.

## Lifecycle

1. **Initialize an operational folder:**
   ```bash
   taskinity workspace init acme.atlassian.net/hr/onboarding --kind operational --root ~/workspaces
   ```
2. **Create or synchronize tickets into `.planfile/`:**
   ```bash
   # Dry-run preview (default)
   taskinity tickets sync jira --project acme.atlassian.net/hr/onboarding --root ~/workspaces

   # Apply bidirectional sync with deduplication (dedupe:jira:<key>)
   taskinity tickets sync jira --project acme.atlassian.net/hr/onboarding --root ~/workspaces --apply
   ```
3. **Inspect runnable queue & DAG waves:**
   ```bash
   taskinity tickets list --project acme.atlassian.net/hr/onboarding --root ~/workspaces
   taskinity tickets next --project acme.atlassian.net/hr/onboarding --root ~/workspaces
   ```

## Native `planfile` CLI Wrapper with Lockerless

When syncing native Planfile backends (`github`, `gitlab`, `onedev`, `jira`), Taskinity can inject short-lived Lockerless credentials directly into the `planfile` process:

```bash
taskinity planfile --providers jira,github --ticket HR-42 -- sync jira --direction from
```

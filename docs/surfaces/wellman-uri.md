# Wellman URI Processes (`proc://taskinity/...`)

Taskinity registers URI-addressable procedures returning `uriprocess.invocation-result/v1`:

```bash
taskinity uri proc://taskinity/platforms/list
taskinity uri proc://taskinity/workspace/resolve '{"target":"https://acme.atlassian.net/hr/onboarding"}'
taskinity uri proc://taskinity/workspace/scan --root ~/workspaces
taskinity uri proc://taskinity/tickets/list '{"project":"ops.taskinity.com/finance/invoicing"}' --root ~/workspaces
taskinity uri proc://taskinity/processes/queue '{"project":"ops.taskinity.com/finance/invoicing"}' --root ~/workspaces
taskinity uri proc://taskinity/oqllm/plan '{"project":"ops.taskinity.com/finance/invoicing","ticket_id":"PLF-001"}' --root ~/workspaces
```

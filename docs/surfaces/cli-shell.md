# CLI & Interactive Shell

## CLI Commands

```bash
taskinity auth login | status | logout
taskinity vault providers | doctor
taskinity workspace resolve | init | scan | migrate-plan
taskinity tickets list | show | create | update | next | sync
taskinity planfile --providers jira,github -- sync jira --direction from
taskinity oqllm health | models | route | plan-ticket | run-queue
```

## Interactive & Pipeable CLI Shell

```bash
# Interactive TTY mode
taskinity shell --root ~/workspaces

# Non-TTY JSON-lines script mode
printf 'projects\nuse ops.taskinity.com/finance/invoicing\ntickets\nqueue\n/exit\n' | \
  taskinity shell --root ~/workspaces
```

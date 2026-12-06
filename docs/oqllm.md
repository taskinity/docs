# OQLLM Process Orchestration

Taskinity connects Planfile ticket queues to an **OQLLM gateway** (`http://127.0.0.1:11437` or `https://api.oqllm.com`) so operational and technical tasks can be planned and orchestrated systematically.

## Commands

```bash
# Check OQLLM gateway and available models
taskinity oqllm health
taskinity oqllm models

# Build a process proposal for one ticket (suggest mode)
taskinity oqllm plan-ticket PLF-001 \
  --project ops.taskinity.com/finance/invoicing \
  --root ~/workspaces

# Process runnable Planfile queue (dry-run by default; --apply appends proposal notes)
taskinity oqllm run-queue \
  --project ops.taskinity.com/finance/invoicing \
  --root ~/workspaces \
  --limit 5
```

## Safety Model

- `autonomy_mode` is pinned to `suggest` on OQLLM `/v1/poa/route` calls.
- Proposals explicitly report `"executed": false` until an authorized actor or workflow executes the target URI process.
- Writing notes or state transitions back to Planfile requires explicit `--apply` (or `TASKINITY_MCP_ALLOW_MUTATION=1` in MCP).

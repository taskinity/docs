# MCP Server (stdio JSON-RPC 2.0)

Taskinity includes a zero-dependency stdio MCP server (`taskinity mcp`) with workspace confinement (`TASKINITY_WORKSPACE_ROOT`) and read/mutate separation (`TASKINITY_MCP_ALLOW_MUTATION=1`).

## Host Configuration

```json
{
  "mcpServers": {
    "taskinity": {
      "command": "taskinity",
      "args": ["mcp", "--root", "/home/tom/workspaces"],
      "env": {
        "TASKINITY_WORKSPACE_ROOT": "/home/tom/workspaces",
        "TASKINITY_MCP_ALLOW_MUTATION": "1",
        "OQLLM_ENDPOINT": "http://127.0.0.1:11437"
      }
    }
  }
}
```

## Available Tools (13)

- **Read-only:** `taskinity_list_platforms`, `taskinity_resolve_coordinate`, `taskinity_scan_workspaces`, `taskinity_list_tickets`, `taskinity_get_ticket`, `taskinity_process_queue`, `taskinity_oqllm_plan_ticket`, `taskinity_vault_doctor`
- **Mutating (requires `TASKINITY_MCP_ALLOW_MUTATION=1`):** `taskinity_init_project`, `taskinity_create_ticket`, `taskinity_update_ticket`, `taskinity_sync_tickets` (defaults `dry_run=true`), `taskinity_orchestrate_queue` (defaults `dry_run=true`)

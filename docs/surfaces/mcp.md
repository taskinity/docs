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

## Narrow server for a cloud agent

`taskinity mcp --agent` offers only five tools and no access to files, Lockerless or the queue. Each call is one request to
the [REST API](rest-api.md), so the grants of that server decide what the agent may do.

| Tool | Operation it needs | What it does |
| :--- | :--- | :--- |
| `list_tickets`, `get_ticket` | `tickets.read` | read tickets |
| `propose_priority` | `tickets.priority` | change the priority of a waiting ticket; needs `expected_revision` |
| `record_gap` | `evidence.submit` | add a question about a missing fact |
| `read_receipt` | `tickets.read` | show who changed a ticket, when and which fields; local server only |

```bash
taskinity mcp --agent --api-url http://127.0.0.1:8765
```

The same operations work in a terminal, for example `taskinity agent get-ticket --project github.com/acme/app --ticket-id PLF-001`.
They need a version newer than 0.3.0; see [the REST API page](rest-api.md#permissions-of-the-local-server) for installing from source.

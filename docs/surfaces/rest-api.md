# REST API (`api.taskinity.com` & Loopback Server)

Taskinity exposes a unified OpenAPI 3.1 REST API served both on Plesk (`https://api.taskinity.com`, private repository `taskinity/api`) and locally via Python (`taskinity rest`).

## Local Server

```bash
taskinity rest --port 8765 --root ~/workspaces
curl -s http://127.0.0.1:8765/api/v1/health
curl -s http://127.0.0.1:8765/openapi.json
```

## Core Endpoints

| Method | Path | Auth | Description |
| :--- | :--- | :--- | :--- |
| `GET` | `/health`, `/v1/health` | Public | Gateway & subsystem status |
| `GET` | `/openapi.json` | Public | OpenAPI 3.1.0 specification |
| `GET` | `/v1/platforms` | Public | 18 supported Git & operational platforms |
| `GET` | `/v1/resolve?target=...` | Public | Resolve `[domain]/[org]/[project]` |
| `GET` | `/v1/workspaces` | Bearer | Scan operational & Git projects |
| `POST` | `/v1/workspaces/init` | Bearer | Initialize operational or Git project |
| `GET/POST` | `/v1/projects/{domain}/{org}/{project}/tickets` | Bearer | List or create Planfile tickets |
| `GET/PATCH` | `/v1/projects/{domain}/{org}/{project}/tickets/{id}` | Bearer | Read or update ticket |
| `POST` | `/v1/projects/{domain}/{org}/{project}/sync` | Bearer | Sync platform tickets (`dry_run: true` default) |
| `GET` | `/v1/projects/{domain}/{org}/{project}/processes` | Bearer | Runnable Planfile queue & DAG waves |
| `POST` | `/v1/projects/{domain}/{org}/{project}/oqllm/plan` | Bearer | OQLLM process proposal (`suggest` mode) |

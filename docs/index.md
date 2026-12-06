# Taskinity Documentation

**Taskinity (`taskinity.com`)** connects **18 Git and non-Git operational ticketing platforms** into a single `[domain]/[org]/[project]` workspace model backed by **Planfile**, **PersonAuth** identity, **Lockerless** short-lived credential leases, and **OQLLM** process orchestration.

## Architecture

```mermaid
flowchart LR
    P["18 Ticketing & Git Platforms<br/>(Jira, Linear, Trello, Zendesk, GitHub, GitLab, OneDev...)"]
    ID["PersonAuth + Lockerless<br/>(OIDC + PKCE / RFC 8628 / lease.issue)"]
    WS["[domain]/[org]/[project]<br/>(Operational Non-Git & Git)"]
    PF["Planfile Store (.planfile/)<br/>(Deduplicated Sync & DAG Waves)"]
    OQ["OQLLM Process Execution<br/>(plan-ticket / run-queue / suggest)"]
    SF["Surfaces<br/>(WWW · CLI · Shell · MCP · REST API · URI)"]

    P --> PF
    ID --> P
    WS --> PF
    PF --> OQ
    OQ --> SF
    PF --> SF
```

## Core Principles

- **Operational Non-Git First-Class Support:** Finance, HR, Legal, Procurement, and Tier-2 Support teams do not need a `.git` repository to inspect tasks, synchronize tickets, or run OQLLM processes via `.planfile/`.
- **Unified `[domain]/[org]/[project]` Addressing:** Every project maps identically across URLs (`https://taskinity.com/<domain>/<org>/<project>`), local folders, REST API paths, and MCP calls.
- **Zero-Password Identity & Short-Lived Keys:** Browser logins use `personauth.com` OIDC + PKCE; CLIs use RFC 8628; platform tokens are leased for 15–300 s via `lockerless.com`.

## Ecosystem Portals

| Service | Purpose | Visibility |
| :--- | :--- | :--- |
| [taskinity.com](https://taskinity.com/) | Portal, `[domain]/[org]/[project]` browser & Planfile viewer (`taskinity/www`) | Private (repo) / Public (site) |
| [docs.taskinity.com](https://docs.taskinity.com/) | MkDocs documentation & `llms.txt` (`taskinity/docs`) | Public |
| [api.taskinity.com](https://api.taskinity.com/) | OpenAPI 3.1 gateway, schemas & Plesk PHP/Python adapters (`taskinity/api`) | Private (repo) / Public (API) |
| [github.com/taskinity/python](https://github.com/taskinity/python) | Python SDK, CLI, interactive Shell, MCP server, REST server & Wellman URI | Public |

# Architecture Flows, OQLLM + Twinerd VM (Claude/Codex CLI) & URI Bus

This page documents end-to-end communication flows across `taskinity.com`, `multigit.com`, `personauth.com`, `lockerless.com`, `oqllm.com`, **Twinerd VM** (`claude` / `codex` subscriptions running as CLI shell LLM backends), `tellmesh.com`, and **URI Bus** (`proc://uribus/`).

---

## 1. Full Ecosystem Topology (`[domain]/[org]/[project]`)

```mermaid
flowchart TD
    USR["User / Agent / CLI Shell"] --> TK["taskinity.com / api.taskinity.com<br/>18 Ticketing Platforms (Git &amp; Non-Git)"]
    USR --> MG["multigit.com / api.multigit.com<br/>6 Git Forges"]
    PA["PersonAuth (personauth.com)<br/>OIDC + PKCE / RFC 8628"] --> TK
    PA --> MG
    LK["Lockerless (lockerless.com)<br/>15-300s Lease &amp; SSH CA"] --> TK
    LK --> MG
    TK -->|"scope://domain/org/project"| PF["Planfile Store (.planfile/)"]
    MG -->|"scope://domain/org/project"| PF
    PF -->|"X-UriBus-Trace-Id"| OQ["OQLLM (oqllm.com / api / proxy.oqllm.com)<br/>Intent Router &lt;50ms"]
    OQ -->|"URI Bus: proc://uribus/*"| UB["Shared Host Ledger<br/>(plan -&gt; log pair)"]
    OQ -->|"operation-lease + derived_credential_ref"| TM["TellMesh (tellmesh.com)<br/>service:// + pregrant redeem"]
    TM -->|"Tunnel (WireGuard / FRP / Relay)"| VM["Twinerd VM (noVNC + llm_vm_bridge)<br/>Claude CLI / Codex CLI subscriptions"]
    VM -->|"taskinity deploy-broker (/dev/shm)"| TGT["deploy@prototypowanie.pl<br/>ecosys-deploy-ops"]
```

---

## 2. Executing Planfile Operations via `oqllm.com` and Twinerd VM (Claude / Codex CLI Shell)

When `oqllm.com` executes an operational or code task (`plan-ticket` / `run-queue`), it routes requests to a **Twinerd VM** holding active **Claude** or **Codex** CLI subscriptions (`subscription_novnc`, `api_key`, or `hybrid`), wrapped behind TellMesh `service://` and traced through **URI Bus**:

```mermaid
sequenceDiagram
    autonumber
    participant PF as Planfile / Taskinity
    participant UB as URI Bus (proc://uribus)
    participant OQ as OQLLM (proxy.oqllm.com)
    participant LK as Lockerless (lockerless.com)
    participant TM as TellMesh (tellmesh.com)
    participant VM as Twinerd VM (llm_vm_bridge)
    participant CLI as Claude / Codex CLI Shell

    PF->>UB: proc://uribus/task/plan (trace_id, dedupe_key)
    UB->>OQ: POST /v1/chat/completions + X-UriBus-Trace-Id
    OQ->>LK: POST /internal/operation-lease (derived_credential_ref)
    LK->>TM: POST /services/model.php?action=redeem
    TM-->>OQ: one-time permit for service://twinerd.com/.../vm-llm
    OQ->>TM: HTTPS call via TellMesh tunnel
    TM->>VM: Forward to VM loopback bridge
    VM->>VM: Verify token, enforce owner-only / max_tokens policy
    VM->>CLI: Invoke sandboxed Claude or Codex CLI shell
    CLI-->>VM: JSON completion + token usage
    VM->>VM: Secret-echo filter (502 on leak)
    VM-->>OQ: OpenAI chat.completion + X-Subactor-Provider
    OQ-->>PF: Execution result + trace_id
    PF->>UB: proc://uribus/task/execute + eval/record (plan to log)
```

---

## 3. Rootless Deployment & Ephemeral SSH CA Flow (`Lockerless` + `Twinerd` + `TellMesh`)

Source SSH CA keys (`plesk-ssh-ca`) never leave Lockerless or VM RAM (`/dev/shm` `0600` zeroed in `finally`). Consumers use only `derived_credential_ref` via TellMesh:

```mermaid
sequenceDiagram
    autonumber
    participant CI as Consumer (CI / OQLLM / Operator)
    participant TM as TellMesh (deploy-broker service)
    participant BR as Twinerd VM (taskinity deploy-broker)
    participant LK as Lockerless (plesk-ssh-ca)
    participant SH as RAM (/dev/shm)
    participant PL as deploy@prototypowanie.pl

    CI->>TM: POST /v1/deploy/docs.taskinity.com?ticket=ticket-003 (Bearer derived)
    TM->>BR: Forward archive (.tar.gz) + ticket
    BR->>BR: Validate scope://, derived_ref != ca_entry, tar safety
    BR->>LK: lease.issue (plesk-ssh-ca, ttl=30s, scope://...)
    LK-->>BR: secret (base64 PEM) + lease_id
    BR->>SH: Decode CA key (0600) + mint 2m cert (force-command)
    BR->>SH: Overwrite with zeros + unlink immediately
    BR->>PL: ssh -i eph -o CertificateFile=cert (stdin tar.gz)
    PL-->>BR: ecosys-deploy-ops JSON receipt (ecosys.ops-receipt/v1)
    BR-->>CI: Receipt + lease_id + cert_serial
```

---

## 4. URI Bus Transparency (`proc://uribus/`) & `plan -> log` Ledger

Under `wellmanifest.logs/uribus-autonomy-profile/v1`, URI Bus provides full step-by-step observability without ever escalating execution, lease, or merge authority:

```mermaid
flowchart LR
    T["X-UriBus-Trace-Id (ub_...)"] --> P0["proc://uribus/system/ping"]
    T --> P1["proc://uribus/permissions/check"]
    T --> P2["proc://uribus/delegation/authorize"]
    P2 --> PL["proc://uribus/task/plan<br/>(Ledger record: plan)"]
    PL --> EX["proc://uribus/task/execute<br/>(Ledger record: log)"]
    EX --> EV["proc://uribus/eval/record"]
    PL --> LG["Shared Host Ledger<br/>(NDJSON / SQLite-WAL + vault redaction)"]
    EX --> LG
    LG --> MT["proc://uribus/metrics/plan-to-log<br/>(ratio parity check)"]
```

---

## 5. URI Bus (`uribus`) Adoption Audit Across Ecosystem Projects

| Component / Repo | `wellmanifest.logs` Profile | `proc://` / `X-UriBus-Trace-Id` | Shared `plan -> log` Ledger | Current Status & Gaps |
| :--- | :--- | :--- | :--- | :--- |
| **`wellmanifest/logs` & `wellman`** | Canonical schema & checker | `uribus_autonomy_check.py` | Profile & ratio contracts | **Reference SSOT** (`v1.0.0`) |
| **`uritime/uribus`** | Runtime owner | `uritime-uribus` + URTLog | Host URTLog | Repo scaffolded; runtime package not yet installed system-wide |
| **`taskinity/{www,api,python}`** | **`contracts/uribus-autonomy.profile.v1.json`** | `X-UriBus-Trace-Id`, `/api/v1/uribus/catalog`, `/v1/uribus/catalog`, `wellman_uri.py` | Shared host NDJSON ledger + vault redaction (`ratio == 1.0`) | **LIVE & verified** (`taskinity.com`, `api.taskinity.com`, `python` `main`) |
| **`multigit-com/{www,api,python}`** | **`contracts/uribus-autonomy.profile.v1.json`** | `X-UriBus-Trace-Id`, `/api/v1/uribus/catalog`, `/v1/uribus/catalog`, `multigit uri` | Shared host NDJSON ledger + vault redaction (`ratio == 1.0`) | **LIVE & verified** (`multigit.com`, `api.multigit.com`, `python` `main`) |
| **`oqllm/api`** | Profile PR `#25` open (`MERGEABLE`) | `X-UriBus-Trace-Id`, `X-UriBus-Span-Id`, `GET /v1/uribus/catalog` | Paired `plan -> log` upstream relay ledger (`OQLLM_URIBUS_LEDGER`) | **LIVE & verified** (`api.oqllm.com/v1/uribus/catalog` `HTTP/2 200`; `oqllm/api#24` merged) |
| **`twinerd/prepanel`** | **`.governance/uribus-autonomy.profile.v1.json`** | `llm_vm_bridge.py` `X-UriBus-Trace-Id`, `X-UriBus-Span-Id`, `/v1/uribus/{catalog,metrics}` | Paired `plan -> log` NDJSON ledger for Claude/Codex CLI + 502 secret-echo guard | **Merged on `main`** (`twinerd/prepanel#14` & `#15` merged; verified in 3-hop E2E test) |
| **`oqllm/proxy`** | Profile PR `#113` open | `X-UriBus-Trace-Id` forwarding + `GET /v1/uribus/catalog` (PR `#112`) | URTLog bridge + trace forwarding toward Twinerd VM | **PRs `#112` & `#113` open** (pending merge) |
| **`personauth/personauth-com`** | Profile PR `#5` open | `X-UriBus-Trace-Id` + `GET /api/v1/uribus/catalog` (PR `#4`) | Stateless OIDC JSON trace propagation | **PRs `#4` & `#5` open** (pending merge) |
| **`lockerless/lockerless-com`** | Contract + audit trail | `proc://lockerless/*` | `/api/v1/audit` (`lease_id`, `trace_id`, `ticket_id`) | Active (`proc://lockerless/*` & `trace_id`; profile pending active `ticket-032`) |
| **`dockuri/dockuri-spec`** | Schemas + Rust fast router | `dockuri://` / `proc://` pipelines | `uribus` bridge tests in `willapx` | Active |

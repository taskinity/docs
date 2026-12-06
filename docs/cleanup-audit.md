# Ecosystem Cleanup & Consolidation Audit (`taskinity` & `multigit-com`)

Audit date: `2026-12-06`. No repositories or directories were deleted automatically; this document records findings and proposed actions for owner approval.

## 1. Subdomain & Repository Alignment (`docs.*` & `api.*`)

| Domain | DNS (`dig +short`) | Live HTTP | GitHub Repo | Status |
| :--- | :--- | :--- | :--- | :--- |
| `taskinity.com` | `217.160.250.222` | Live portal (`200 OK`) | `taskinity/www` (**private**) | Deployed & active (PersonAuth OIDC) |
| `docs.taskinity.com` | `217.160.250.222` | Live MkDocs (`200 OK`) | `taskinity/docs` (public) | Deployed & active (static, no PHP) |
| `api.taskinity.com` | `217.160.250.222` | Live API (`200 OK`) | `taskinity/api` (**private**) | Deployed & active |
| `multigit.com` | `217.160.250.222` | Live portal (`200 OK`) | `multigit-com/www` (**private**) | Deployed & active |
| `docs.multigit.com` | `217.160.250.222` | Live MkDocs (`200 OK`) | `multigit-com/docs` (public) | Deployed & active (static, no PHP) |
| `api.multigit.com` | `217.160.250.222` | Live API (`200 OK`) | `multigit-com/api` (**private**) | Deployed & active |

## 2. `github.com/taskinity` Cleanup Proposal

| Repo | Last Push | Size | Recommendation | Rationale |
| :--- | :--- | ---: | :--- | :--- |
| `www` | 2026-12-06 | — | **KEEP (Private)** | Main `taskinity.com` portal |
| `docs` | 2026-12-06 | — | **KEEP (Public)** | `docs.taskinity.com` MkDocs site |
| `api` | 2026-12-06 | — | **KEEP (Private)** | `api.taskinity.com` OpenAPI + adapters |
| `python` | 2026-12-06 | 312 KB | **KEEP (Public)** | Core CLI, Shell, MCP, REST, Planfile/OQLLM |
| `render` | 2025-05-24 | 306 KB | **KEEP / EVALUATE** | Standalone JS Markdown diagram renderer (`taskinity-render`) |
| `examples` | 2025-05-24 | 126 KB | **KEEP / EVALUATE** | Historical examples |
| `example_email` | 2025-05-24 | 194 KB | **ARCHIVED (read-only)** | Old prototype (`.env.backup` checked, archived 2026-12-06) |
| `dsl` | 2025-05-26 | 3,257 KB | **ARCHIVED (read-only)** | Legacy `DialogChain` boilerplate (archived 2026-12-06) |
| `validator` | 2025-05-25 | 41 KB | **ARCHIVED (read-only)** | Standalone `CamelGroovyValidator` (archived 2026-12-06) |
| `validator-ansible` | 2025-05-25 | 27 KB | **ARCHIVED (read-only)** | Companion Ansible validator (archived 2026-12-06) |

Also note local duplicate: `/home/tom/github/semcod/taskinity` (legacy placeholder `taskinity · semcod`, 2026-10) can be archived/removed once `taskinity/www` and `taskinity/python` are merged.

## 3. `github.com/multigit-com` Cleanup Proposal

| Repo | Last Push | Size | Recommendation | Rationale |
| :--- | :--- | ---: | :--- | :--- |
| `www` | 2026-12-06 | 73 KB | **KEEP (Private)** | Active `multigit.com` portal |
| `docs` | 2026-12-06 | — | **KEEP (Public)** | `docs.multigit.com` MkDocs site |
| `api` | 2026-12-06 | — | **KEEP (Private)** | `api.multigit.com` OpenAPI + adapters |
| `python` | 2026-12-06 | 156 KB | **KEEP (Public)** | Active `multigit` CLI/SDK (`[domain]/[org]/[project]`) |
| `.github` | 2024-02-19 | 3 KB | **KEEP (Public)** | Org profile README |
| `cleaner` | 2025-05-02 | 101 KB | **EVALUATE / ARCHIVE** | Standalone Python folder/git audit scripts (`git_projects_audit.py`) |
| `readmetest` | 2025-05-29 | 75 KB | **ARCHIVE or MOVE** | Unrelated README batch tester (`semcod` candidate) |
| `report` | 2024-10-21 | 4,545 KB | **ARCHIVED (read-only)** | Archived 2026-12-06 (old WP API / video artifacts) |
| `gui` | 2024-10-21 | 166 KB | **ARCHIVED (read-only)** | Archived 2026-12-06 (superseded by `www`) |
| `github1` | 2021-10-30 | 15 KB | **ARCHIVED (read-only)** | Archived 2026-12-06 (legacy 2021 bash scripts) |
| `github` | 2022-04-17 | 9 KB | **ARCHIVED (read-only)** | Archived 2026-12-06 (superseded 2022 shell scripts) |
| `deploy` | 2021-10-29 | 2 KB | **ARCHIVED (read-only)** | Archived 2026-12-06 (superseded by `www/scripts/`) |
| `plesk` | 2021-10-19 | 1 KB | **ARCHIVED (read-only)** | Archived 2026-12-06 (superseded by `urirun-connector-plesk`) |
| `github-orgs-plesk-domains` | 2021-11-11 | 1 KB | **ARCHIVED (read-only)** | Archived 2026-12-06 (empty stub) |
| `Github-contributers-parser` | 2021-08-25 | 6 KB | **ARCHIVED (read-only)** | Archived 2026-12-06 (2021 scraper script) |
| `multi-git` | 2017-07-06 | 101 KB | **KEEP / EVALUATE** | 2017 Node.js prototype |
| `gitline` | 2016-05-29 | 1,706 KB | **ARCHIVED (read-only)** | Archived 2026-12-06 (2016 HTML git diff viewer) |
| `roadmap` | 2024-02-19 | 11 KB | **ARCHIVED (read-only)** | Archived 2026-12-06 (superseded by `www`) |
| `identity` | 2024-02-19 | 25 KB | **ARCHIVED (read-only)** | Archived 2026-12-06 (superseded by `personauth.com`) |
| `logo` | 2023-12-02 | 1 KB | **ARCHIVED (read-only)** | Archived 2026-12-06 (empty stub) |

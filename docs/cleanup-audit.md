# Ecosystem Cleanup & Consolidation Audit (`taskinity` & `multigit-com`)

Audit date: `2026-12-06`. No repositories or directories were deleted automatically; this document records findings and proposed actions for owner approval.

## 1. Subdomain & Repository Alignment (`docs.*` & `api.*`)

| Domain | DNS (`dig +short`) | Live HTTP | GitHub Repo | Status |
| :--- | :--- | :--- | :--- | :--- |
| `taskinity.com` | `217.160.250.222` | Plesk Default | `taskinity/www` (public) | PR ready |
| `docs.taskinity.com` | `217.160.250.222` | Plesk Default | `taskinity/docs` (public) | PR ready |
| `api.taskinity.com` | *(missing DNS A record)* | — | `taskinity/api` (private) | PR ready; needs DNS A → `217.160.250.222` |
| `multigit.com` | `217.160.250.222` | Live portal | `multigit-com/www` (public) | Active |
| `docs.multigit.com` | `217.160.250.222` | Plesk Default | *(missing `multigit-com/docs`)* | Subdomain ready, no GitHub repo yet |
| `api.multigit.com` | `217.160.250.222` | Plesk Default | *(missing `multigit-com/api`)* | Subdomain ready, no GitHub repo yet |

## 2. `github.com/taskinity` Cleanup Proposal

| Repo | Last Push | Size | Recommendation | Rationale |
| :--- | :--- | ---: | :--- | :--- |
| `www` | 2026-12-06 | — | **KEEP (Public)** | Main `taskinity.com` portal |
| `docs` | 2026-12-06 | — | **KEEP (Public)** | `docs.taskinity.com` MkDocs site |
| `api` | 2026-12-06 | — | **KEEP (Private)** | `api.taskinity.com` OpenAPI + adapters |
| `python` | 2026-12-06 | 312 KB | **KEEP (Public)** | Core CLI, Shell, MCP, REST, Planfile/OQLLM |
| `render` | 2025-05-24 | 306 KB | **KEEP / EVALUATE** | Standalone JS Markdown diagram renderer (`taskinity-render`) |
| `examples` | 2025-05-24 | 126 KB | **ARCHIVE or MERGE** | Can be kept as archive or folded into `python/examples` |
| `example_email` | 2025-05-24 | 194 KB | **DELETE (after secret check)** | Old prototype; contains `.env.backup` (1,177 B) on `main` |
| `dsl` | 2025-05-26 | 3,257 KB | **DELETE / ARCHIVE** | Actually contains legacy `DialogChain` boilerplate, not Taskinity core |
| `validator` | 2025-05-25 | 41 KB | **DELETE / MOVE** | Standalone `CamelGroovyValidator` unrelated to Taskinity |
| `validator-ansible` | 2025-05-25 | 27 KB | **DELETE / MOVE** | Companion Ansible validator for Camel Groovy |

Also note local duplicate: `/home/tom/github/semcod/taskinity` (legacy placeholder `taskinity · semcod`, 2026-10) can be archived/removed once `taskinity/www` and `taskinity/python` are merged.

## 3. `github.com/multigit-com` Cleanup Proposal

| Repo | Last Push | Size | Recommendation | Rationale |
| :--- | :--- | ---: | :--- | :--- |
| `www` | 2026-12-06 | 73 KB | **KEEP (Public)** | Active `multigit.com` portal |
| `python` | 2026-12-06 | 156 KB | **KEEP (Public)** | Active `multigit` CLI/SDK (`[domain]/[org]/[project]`) |
| `.github` | 2024-02-19 | 3 KB | **KEEP (Public)** | Org profile README |
| `cleaner` | 2025-05-02 | 101 KB | **EVALUATE / ARCHIVE** | Standalone Python folder/git audit scripts (`git_projects_audit.py`) |
| `readmetest` | 2025-05-29 | 75 KB | **ARCHIVE or MOVE** | Unrelated README batch tester (`semcod` candidate) |
| `report` | 2024-10-21 | 4,545 KB | **DELETE / ARCHIVE** | Heavy repo with `screen_recording.mp4`, TTS scripts, old WP API |
| `gui` | 2024-10-21 | 166 KB | **DELETE (security audit!)** | Superseded by `www`; contains `github-token/` & `gitlab-token/` subdirs |
| `github1` | 2021-10-30 | 15 KB | **DELETE IMMEDIATELY (security!)** | Legacy 2021 bash scripts with `.password` (53 B) and `.token` (92 B) files |
| `github` | 2022-04-17 | 9 KB | **DELETE** | Superseded 2022 shell scripts |
| `deploy` | 2021-10-29 | 2 KB | **DELETE** | Obsolete 2021 shell deploy config (superseded by `www/scripts/`) |
| `plesk` | 2021-10-19 | 1 KB | **DELETE** | Obsolete 2021 Plesk bash scripts (superseded by `urirun-connector-plesk`) |
| `github-orgs-plesk-domains` | 2021-11-11 | 1 KB | **DELETE** | Empty stub (README only, 121 B) |
| `Github-contributers-parser` | 2021-08-25 | 6 KB | **DELETE** | One-off 2021 email scraper script |
| `multi-git` | 2017-07-06 | 101 KB | **ARCHIVE or DELETE** | 2017 Node.js prototype superseded by `multigit-com/python` |
| `gitline` | 2016-05-29 | 1,706 KB | **DELETE / ARCHIVE** | 2016 HTML git diff viewer |
| `roadmap` | 2024-02-19 | 11 KB | **DELETE** | Old `roadmap.multigit.com` stub (superseded by `www`) |
| `identity` | 2024-02-19 | 25 KB | **DELETE** | Old `identity.multigit.com` stub (superseded by `personauth.com`) |
| `logo` | 2023-12-02 | 1 KB | **DELETE** | Empty stub (25-byte `README.md` only) |

# REST API

There are two servers. They share the ticket model, but **their paths, permissions and features differ**.

| | Local server | Public gateway |
| :--- | :--- | :--- |
| Address | `http://127.0.0.1:8765` | `https://api.taskinity.com` |
| Path prefix | `/api/v1` | `/v1` |
| Started with | `taskinity rest` | runs on the Taskinity host |
| Sign-in | none; PersonAuth token with `--require-auth` | PersonAuth token |
| Permissions | operations in a [grants file](#permissions-of-the-local-server) | [rights](#public-gateway) per project, set by the operator |
| Largest body | 1 MiB | 256 KB |

A path of one server does not work on the other. A ticket is stored by the server that you call.

## Endpoints

Paths are shown without the prefix. `{project}` stands for `{domain}/{org}/{project}`, for example `github.com/acme/app`.

| Method and path | Local | Public | Operation (local, with `--require-auth`) |
| :--- | :---: | :---: | :--- |
| `GET /health` | yes | yes | none, public |
| `GET /platforms` | yes | yes, no token | any valid token |
| `GET /resolve?target=…` | – | yes, no token | – |
| `POST /workspaces/resolve` | yes | – | `tickets.read` |
| `GET /workspaces` | yes | yes | shows projects with `tickets.read` |
| `POST /workspaces/init` | yes | – | `workspace.init` |
| `GET /projects/{project}/tickets` | yes | yes | `tickets.read` |
| `POST /projects/{project}/tickets` | yes | yes | `tickets.propose` [^create] |
| `GET /projects/{project}/tickets/{id}` | yes | yes | `tickets.read` |
| `PATCH /projects/{project}/tickets/{id}` | yes | yes | depends on the field [^patch] |
| `GET /projects/{project}/tickets/{id}/receipts` | yes | – | `tickets.read` |
| `GET /projects/{project}/processes` | yes | yes | `tickets.read` |
| `POST /projects/{project}/sync` | yes | – | `tickets.sync` |
| `POST /projects/{project}/oqllm/plan` | yes | – | `oqllm.plan` |
| `POST /oqllm/route` | yes | – | `oqllm.route` |
| `GET /lockerless/providers` | – | yes | – |
| `GET /uribus/catalog` | – | yes, no token | – |

`GET /openapi.json` has no prefix and is public on both servers.

!!! warning "The public OpenAPI file lists more than the gateway does"
    `https://api.taskinity.com/openapi.json` also describes `workspaces/init`, `workspaces/resolve`, `sync`, `oqllm/plan`
    and `oqllm/route`. The gateway does not implement them and answers a signed-in caller with `404 not_found`.

[^create]: Labels, URI processes or an executor other than `human` also need `tickets.write`. A priority other than
    `normal` also needs `tickets.priority`.
[^patch]: `priority` needs `tickets.priority`, `note` needs `evidence.submit`, and `status`, `title` or
    `execution_state` need `tickets.write`.

## Try it on your computer

```bash
taskinity rest --port 8765 --root ~/workspaces
```

The examples below run in this order against an empty directory. A test in this repository sends each request to a real
local server and compares the answer. Answers are shortened to the important fields.

<!-- examples:local -->

Create a project, then a ticket:

```http
POST /api/v1/workspaces/init

{"target": "github.com/acme/app"}
```

```json title="201"
{"ok": true, "coordinate": "github.com/acme/app", "has_planfile": true}
```

```http
POST /api/v1/projects/github.com/acme/app/tickets

{"title": "Check the invoice"}
```

```json title="201"
{"ok": true, "created": true, "ticket": {"id": "PLF-001", "status": "open", "priority": "normal", "revision": 1}}
```

Change the priority. Send the `revision` that you read, so that you do not overwrite a newer change:

```http
PATCH /api/v1/projects/github.com/acme/app/tickets/PLF-001

{"priority": "high", "expected_revision": 1}
```

```json title="200"
{"ok": true, "ticket": {"priority": "high", "revision": 2}}
```

The same request again is refused, because the ticket has changed since revision 1:

```http
PATCH /api/v1/projects/github.com/acme/app/tickets/PLF-001

{"priority": "low", "expected_revision": 1}
```

```json title="409"
{"error": "revision_conflict"}
```

Other refusals:

```http
POST /api/v1/projects/github.com/acme/app/tickets

{}
```

```json title="400"
{"error": "missing_title"}
```

```http
GET /api/v1/projects/github.com/acme/app/tickets/PLF-999
```

```json title="404"
{"error": "ticket_not_found", "ticket_id": "PLF-999"}
```

```http
GET /api/v1/projects/github.com/acme/missing/tickets
```

```json title="404"
{"error": "project_not_found"}
```

The local server refuses requests from web pages, and the public prefix does not exist here:

```http
GET /api/v1/health
Origin: https://example.com
```

```json title="403"
{"error": "browser cross-origin requests are not accepted"}
```

```http
GET /v1/health
```

```json title="404"
{"error": "not_found"}
```

<!-- examples:end -->

!!! note "Treat `revision` as opaque"
    It is a number in a project with the built-in JSON store and a text in a project that uses the `planfile` package.

## Permissions of the local server

Without `--require-auth` the local server acts for you, with full access. With it, each request needs a PersonAuth token
**and** a grant in `~/.config/taskinity/grants.json` (or `--grants FILE`):

```json title="grants.json"
{
  "schema": "taskinity.access-grants/v1",
  "audiences": ["lockerless-cli"],
  "grants": [
    {
      "iss": "https://personauth.com",
      "sub": "pa_example",
      "scope": "scope://github.com/acme/app",
      "operations": ["tickets.read", "tickets.priority"]
    }
  ]
}
```

- `audiences` lists the PersonAuth applications whose tokens are accepted.
- `scope` names exactly one project, in the [wellmanifest/scope](https://github.com/wellmanifest/scope/tree/64108e330aac526194d02e1616a0d260bb608e0e)
  0.7.0 form: lower-case letters, digits and hyphens.
- `expires_at` is optional and needs a time zone.
- The file is read for every request, so removing a grant works at once. One invalid entry disables the whole file.

!!! warning "The grants file needs a version newer than 0.3.0"
    Taskinity 0.3.0 on PyPI has `--require-auth` but no grants: any valid PersonAuth token gets full access.
    Until the next release, install from source:
    `pip install "taskinity @ git+https://github.com/taskinity/python@de090b0040f4dc7e53429db2812160c7de89586a"`

These answers come from a server with the grants file above. `reader` stands for a valid token of `pa_example`,
`other-app` for a token that PersonAuth issued to another application, and `expired` for an old token:

<!-- examples:auth -->

```http
GET /api/v1/projects/github.com/acme/app/tickets
Authorization: Bearer reader
```

```json title="200"
{"ok": true, "project": "github.com/acme/app"}
```

```http
GET /api/v1/projects/github.com/acme/app/tickets
```

```json title="401"
{"error": "unauthorized"}
```

```http
GET /api/v1/projects/github.com/acme/app/tickets
Authorization: Bearer expired
```

```json title="401"
{"error": "invalid_token", "error_description": "Token has expired"}
```

```http
GET /api/v1/projects/github.com/acme/app/tickets
Authorization: Bearer other-app
```

```json title="401"
{"error": "invalid_token", "error_description": "Token was issued for another audience"}
```

A project without a grant and an operation without a grant are both refused:

```http
GET /api/v1/projects/github.com/acme/other/tickets
Authorization: Bearer reader
```

```json title="403"
{"error": "insufficient_scope"}
```

```http
PATCH /api/v1/projects/github.com/acme/app/tickets/PLF-001
Authorization: Bearer reader

{"status": "done"}
```

```json title="403"
{"error": "insufficient_scope", "error_description": "No active grant for tickets.write on scope://github.com/acme/app"}
```

<!-- examples:end -->

## Public gateway

These addresses answer without a token:

```bash
curl -s https://api.taskinity.com/v1/health
curl -s 'https://api.taskinity.com/v1/resolve?target=https://github.com/taskinity/python'
```

Everything else needs `Authorization: Bearer <token>`; `taskinity auth login` gets one. The commands in
`taskinity remote` use this API for you.

The gateway accepts only tokens that PersonAuth issued to the applications `taskinity-com` and `lockerless-cli`, which
`taskinity auth login` uses. The operator gives each person rights to a project:

| Right | Allows |
| :--- | :--- |
| `read` | reading; every other right includes it |
| `propose` | a new ticket for a human, without labels, URI processes or a raised priority |
| `prioritize` | changing the priority of a ticket that is not in progress or closed |
| `evidence` | adding a note |
| `write` | everything |

A project that you cannot read gives the same `404 project_not_found` as one that does not exist.

To repeat a `PATCH` safely after a lost connection, send a `request_id` of your choice. The same change with the same
`request_id` returns the first `receipt` with `"replayed": true` and changes nothing.

## Errors

Every error is a JSON object with `error` and usually `error_description`.

| Status | `error` | Server | Meaning |
| :--- | :--- | :--- | :--- |
| 400 | `bad_request`, `missing_title`, `missing_ticket_id` | both [^local-only] | The request is not valid. |
| 400 | `missing_target`, `invalid_coordinate` | public | The project address is missing or not valid. |
| 401 | `unauthorized` | both | No token was sent. |
| 401 | `invalid_token` | both | The token is expired, unknown or was issued to another application. |
| 403 | `insufficient_scope` | local | No grant for this project and operation. |
| 403 | `forbidden` | public | You do not have the right that this change needs. |
| 404 | `not_found`, `project_not_found`, `ticket_not_found` | both | It does not exist or, on the gateway, you have no access. |
| 404 | `workspace_not_configured` | public | The gateway has no ticket storage set up. |
| 405 | `method_not_allowed` | public | The path exists, but not with this method. |
| 409 | `revision_conflict` | both | The ticket changed after you read it. Read it again. |
| 409 | `ticket_locked` | both | The ticket is in progress or closed, and you may only change priorities. |
| 409 | `request_id_reused` | public | This `request_id` was used for another change. |
| 409 | `ticket_read_only` | public | The ticket comes from a sprint file and cannot be changed here. |
| 409 | `too_many_tickets` | public | The project has reached its ticket limit. |
| 413 | `payload_too_large` | both | The body is larger than the limit. |
| 500 | `storage_error` | public | The ticket store cannot be read or written. |
| 503 | `planfile_unavailable` | local | The project needs the `planfile` package, which cannot be opened. |

[^local-only]: `missing_ticket_id` belongs to `oqllm/plan`, which only the local server has.

## Sources

| Part | Version described here |
| :--- | :--- |
| Local server | [`taskinity/python@de090b0`](https://github.com/taskinity/python/tree/de090b0040f4dc7e53429db2812160c7de89586a) |
| Public gateway | commit `c4312dd` of the private repository `taskinity/api`, deployed on 2026-12-26 |
| Scope standard | [`wellmanifest/scope` 0.7.0](https://github.com/wellmanifest/scope/tree/64108e330aac526194d02e1616a0d260bb608e0e) |
| Ticket store | [`planfile`](https://pypi.org/project/planfile/) 0.1.129 or newer, optional |

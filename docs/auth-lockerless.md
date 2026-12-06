# PersonAuth & Lockerless Integration

## Identity (`personauth.com`)

- **Browser Portal (`taskinity.com`):** Uses pinned `personauth/php` for OAuth 2.1 / OIDC + PKCE (`S256`) login (`GET /auth/login` → `GET /auth/callback`). Session state is kept in a signed HMAC-SHA256 cookie (`taskinity_session`).
- **REST API (`api.taskinity.com`):** Validates `Authorization: Bearer <token>` against `https://personauth.com/oauth/userinfo`.
- **CLI & Shell (`taskinity`):** Uses RFC 8628 Device Authorization Grant (`taskinity auth login`) and stores tokens atomically (`0600`) at `~/.config/taskinity/auth.json`.

## Vault (`lockerless.com`)

Platform API tokens (Jira, Linear, Trello, Zendesk, GitHub, GitLab, OneDev, etc.) are never stored in `planfile.yaml`. Instead, store them in `lockerless.com` bound to exact `https://` origins:

```bash
lockerless secret put jira    --origin https://your-domain.atlassian.net --field api_key
lockerless secret put linear  --origin https://api.linear.app            --field api_key
lockerless secret put zendesk --origin https://your-domain.zendesk.com   --field api_key
lockerless secret put github  --origin https://api.github.com            --field api_key
```

Verify readiness without exposing secret values:

```bash
taskinity vault doctor --providers jira,linear,zendesk,github
```

## Plesk Configuration Checklist

1. Register client `taskinity-com` in `/var/www/vhosts/personauth.com/private/personauth.config.php` (`redirect_uris`: `https://taskinity.com/auth/callback`, `https://www.taskinity.com/auth/callback`, `first_party: true`).
2. Copy `taskinity.config.example.php` to `/var/www/vhosts/taskinity.com/private/taskinity.config.php` (`0600`).
3. Ensure DNS A records exist for `taskinity.com`, `docs.taskinity.com`, and `api.taskinity.com` pointing to `217.160.250.222`.

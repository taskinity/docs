# Supported Ticketing Platforms (18)

Taskinity integrates **18 platforms** across four categories, all supporting non-Git operational Planfile workflows and Lockerless secret leases.

## 1. Git-Linked Platforms (5)

| ID | Platform | Default Origin | Planfile Sync Mode | Env Vars |
| :--- | :--- | :--- | :--- | :--- |
| `github` | GitHub | `https://api.github.com` | Native bidirectional | `GITHUB_TOKEN` |
| `gitlab` | GitLab | `https://gitlab.com` | Native bidirectional | `GITLAB_TOKEN`, `GITLAB_URL` |
| `onedev` | OneDev | `https://onedev.local` | Native bidirectional | `ONEDEV_USER`, `ONEDEV_PASSWORD`, `ONEDEV_PASSWORD_FILE` |
| `gitea` | Gitea / Forgejo | `https://gitea.local` | Connector bidirectional | `GITEA_TOKEN`, `GITEA_URL` |
| `bitbucket` | Bitbucket | `https://api.bitbucket.org` | Connector bidirectional | `BITBUCKET_USERNAME`, `BITBUCKET_TOKEN` |

## 2. Operational / Project Management Platforms (9)

| ID | Platform | Default Origin | Planfile Sync Mode | Env Vars |
| :--- | :--- | :--- | :--- | :--- |
| `jira` | Jira | `https://your-domain.atlassian.net` | Native + Connector | `JIRA_EMAIL`, `JIRA_TOKEN`, `JIRA_URL` |
| `linear` | Linear | `https://api.linear.app` | GraphQL Connector | `LINEAR_API_KEY` |
| `trello` | Trello | `https://api.trello.com` | REST Connector | `TRELLO_API_KEY`, `TRELLO_TOKEN` |
| `asana` | Asana | `https://app.asana.com` | REST Connector | `ASANA_TOKEN` |
| `clickup` | ClickUp | `https://api.clickup.com` | REST Connector | `CLICKUP_TOKEN` |
| `youtrack` | YouTrack | `https://youtrack.local` | REST Connector | `YOUTRACK_TOKEN`, `YOUTRACK_URL` |
| `redmine` | Redmine | `https://redmine.local` | REST Connector | `REDMINE_API_KEY`, `REDMINE_URL` |
| `monday` | monday.com | `https://api.monday.com` | GraphQL Connector | `MONDAY_API_TOKEN` |
| `notion` | Notion Tasks | `https://api.notion.com` | Database API Connector | `NOTION_TOKEN` |

## 3. Service Desk / Enterprise (3)

| ID | Platform | Default Origin | Planfile Sync Mode | Env Vars |
| :--- | :--- | :--- | :--- | :--- |
| `zendesk` | Zendesk | `https://your-domain.zendesk.com` | REST Connector | `ZENDESK_EMAIL`, `ZENDESK_API_TOKEN`, `ZENDESK_URL` |
| `freshdesk` | Freshdesk | `https://your-domain.freshdesk.com` | REST Connector | `FRESHDESK_API_KEY`, `FRESHDESK_URL` |
| `servicenow` | ServiceNow | `https://instance.service-now.com` | Table API Connector | `SERVICENOW_USER`, `SERVICENOW_PASSWORD`, `SERVICENOW_URL` |

## 4. Universal HTTP (1)

| ID | Platform | Default Origin | Planfile Sync Mode | Env Vars |
| :--- | :--- | :--- | :--- | :--- |
| `generic` | Generic REST / Planfile HTTP | `https://tickets.local` | Generic `/tickets` JSON | `TASKINITY_GENERIC_TOKEN`, `TASKINITY_GENERIC_URL` |

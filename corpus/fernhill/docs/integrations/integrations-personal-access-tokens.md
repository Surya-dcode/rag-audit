---
id: integrations-personal-access-tokens
title: Personal access tokens
category: integrations
---
# Personal access tokens

A personal access token lets a script or internal tool call the Fernhill API as you. The token has the same access as your user, limited further by the scopes you choose. Personal access tokens are available to Owners, Admins and Members on the Team plan and above. Guests cannot create tokens.

## Create a token

1. Go to **Profile > Developer > Personal access tokens**.
2. Click **Generate new token** and give it a descriptive name, such as "Invoice export script".
3. Select the scopes the token needs.
4. Choose an expiry period and click **Generate**.
5. Copy the token now. It is shown only once and starts with fh_pat_.

If you lose a token, you cannot view it again. Revoke it and generate a new one.

## Scopes

| Scope | Allows |
|---|---|
| projects:read | List and read projects |
| projects:write | Create, update and archive projects |
| tasks:read | Read tasks, subtasks, comments and attachments |
| tasks:write | Create, update and delete tasks, subtasks and comments |
| time:read | Read time entries and timesheets |
| time:write | Create and edit time entries and submit timesheets |
| users:read | Read members and teams |
| webhooks:manage | Create, update and delete webhooks |

Write scopes do not include read access, so a script that updates tasks usually needs both tasks:read and tasks:write. A request that needs a scope the token does not have fails with 403 and the error code insufficient_scope. Approving timesheets through the API also requires that your own role allows approvals.

## Expiry

You can choose an expiry of 7, 30, 90, 180 or 365 days. The default is 90 days. Tokens with no expiry are allowed only if an Admin has turned on **Allow non-expiring tokens** at **Settings > Security > API access**; this setting is off by default. Fernhill emails you 7 days before a token expires. An expired token returns 401 with the code token_expired and cannot be renewed, so generate a replacement before the date.

## Limits

Each user can have up to 25 active personal access tokens. Tokens are tied to the workspace where they were created. All tokens in a workspace share the workspace's API rate limit.

## Revoke a token

Click **Revoke** next to the token on the Personal access tokens page. Revocation takes effect within a minute. Owners and Admins can see and revoke every member's tokens at **Settings > Security > API access > Tokens**, but cannot see the token values. When a member is removed from the workspace or deactivated, all of their tokens are revoked automatically.

## Keep tokens safe

Store tokens in a secrets manager or environment variable, never in source code. If a token is committed to a public GitHub repository, Fernhill is notified by GitHub's secret scanning and revokes the token automatically, then emails you.

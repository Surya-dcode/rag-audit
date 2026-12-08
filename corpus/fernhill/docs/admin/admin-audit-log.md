---
id: admin-audit-log
title: Audit log
category: admin
---
# Audit log

The audit log is a read-only record of important security and administration events in your workspace: who did what, when and from where. It is available on the Business and Enterprise plans. The Owner, Admins and anyone with a custom role that includes "View audit log" can open it under **Settings > Security > Audit log**.

The audit log is separate from a project's activity history. Activity history shows everyday changes to tasks, such as edits and comments, while the audit log focuses on access, permissions and settings.

## Events tracked

| Category | Examples |
|---|---|
| Sign-in | Successful sign-in, failed sign-in, sign out of all devices, SSO sign-in |
| Security | 2FA turned on or off, 2FA reset by an Admin, password changed, IP blocked |
| Members | Member invited, joined, removed, role changed, guest added to a project |
| Projects | Project created, deleted, restored from Trash, made public or private |
| Data | Workspace export started, export downloaded, data retention policy changed |
| Integrations and API | Integration connected or removed, personal access token created or revoked |
| Settings | Security setting changed, allowed domain added, plan changed |

Each event shows the time (in your time zone), the person or API token that did it, the IP address, the device and, where relevant, the before and after values.

## Filter and search

Use the filters at the top of the log to narrow by person, event category, project and date range. You can also search by IP address, which helps when you are investigating a suspicious sign-in alert.

## Retention

Audit log events are kept for 2 years on the Business plan. On the Enterprise plan, the Owner can choose a retention period of 2, 5 or 7 years under **Settings > Security > Audit log > Retention**. Events older than the retention period are deleted permanently and cannot be recovered, so export them first if you need a longer record. Deleting a project or removing a member does not delete their audit events.

## Export the audit log

1. Open the audit log and apply any filters you want; the export includes only the events that match.
2. Click **Export** and choose CSV or JSON.
3. Fernhill prepares the file in the background and emails you a download link. The link expires after 24 hours.

A single export can contain up to 100,000 events. For larger ranges, split the export by date. You can also read events programmatically with `GET /v2/audit-events` in the REST API, which returns up to 500 events per page.

## If you downgrade

If the workspace moves from Business to Team or Free, the audit log stops recording new events and is hidden. Existing events are kept for the rest of their retention period and reappear if you upgrade again.

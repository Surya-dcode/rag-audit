---
id: billing-delete-workspace
title: Delete a workspace
category: billing
---
# Delete a workspace

Deleting a workspace removes it for everyone: all projects, tasks, comments, files, timesheets and members' access. Only the workspace Owner can delete it. If you just want to stop paying, cancel your subscription instead; the workspace then stays on the Free plan.

## Before you delete

- **Export your data.** Use the project and timesheet exports to keep anything you need. Once a workspace is purged, Fernhill cannot recover it.
- **Download invoices.** Invoices are only available inside the workspace, in **Settings > Billing > Invoices**.
- **Request any refund first.** If you bought or renewed an annual plan in the last 30 days and want a refund, request it before deleting. Deleting cancels the subscription immediately and does not refund it on its own.
- **Check your account credit.** Any credit balance is lost when the workspace is purged.
- **Tell your team.** Members and guests get an email when the workspace is deleted, but they lose access immediately.

## How to delete a workspace

1. Sign in as the Owner and go to **Settings > Workspace > General**.
2. Scroll to **Danger zone** and click **Delete workspace**.
3. Type the workspace name exactly as shown to confirm.
4. Enter your password (or reauthenticate with Google or SSO) and click **Delete permanently**.

If you are an Admin, the **Delete workspace** button is greyed out with the message "Only the workspace Owner can delete this workspace." Ask the Owner, or ask them to transfer ownership to you.

## What happens after deletion

The workspace disappears from everyone's workspace switcher immediately, and any paid subscription is cancelled the same day. Integrations, webhooks and API tokens for the workspace stop working.

The workspace is kept in a deleted state for 60 days and then purged permanently. During those 60 days, the Owner can restore it using the **Restore workspace** link in the deletion confirmation email, or by emailing support@fernhill.example from the Owner's address. A restored workspace comes back on the Free plan with all members, projects and files.

## Deleting a workspace versus deleting projects

Deleting a single project moves it to Trash, where it stays for 30 days before it is permanently deleted. Deleting a workspace uses the separate 60-day window above, and individual projects cannot be recovered from a deleted workspace without restoring the whole workspace.

## Deleting your user account

Deleting a workspace does not delete your Fernhill user account. If you are the Owner of other workspaces, they are not affected. To close your account entirely, first delete or transfer every workspace you own, then go to **Profile > Account > Delete account**.

## Troubleshooting

- **"Cancel your Enterprise contract first":** Enterprise workspaces cannot be deleted from the app while a contract is active. Contact your account manager.
- **"Workspace name does not match":** The name is case sensitive and includes spaces and punctuation.

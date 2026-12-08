---
id: admin-data-retention-settings
title: Data retention settings
category: admin
---
# Data retention settings

Data retention policies automatically delete older content after a period you choose, which helps agencies meet client contracts and privacy rules. Retention policies are set by the Owner or an Admin on the Business and Enterprise plans under **Settings > Data > Retention**.

## What you can set

You can create a separate policy for each of these content types: completed tasks, comments, file attachments and time entries. For each one, choose a period of 90 days, 1 year, 2 years, 3 years or 5 years, or leave it on **Keep forever**, which is the default. The period is counted from when the item was completed (tasks), posted (comments), uploaded (files) or logged (time entries).

## How deletion happens

Retention runs once a day at 02:00 UTC. Content removed by a retention policy skips Trash and is deleted permanently, so it cannot be restored. When you create or shorten a policy, Fernhill waits 7 days before the first run and shows how many items will be removed, which gives you time to export anything you want to keep.

## Exceptions

- Time entries that belong to an approved timesheet in an open invoice period are kept until the period closes.
- On the Enterprise plan, Admins can put a project on legal hold from its settings. Retention policies skip projects on legal hold until the hold is released.
- Retention settings do not affect the audit log, which has its own retention period.

Workspaces without a retention policy keep content until someone deletes it, and deleted projects and tasks stay in Trash for 30 days before they are permanently deleted.

---
id: time-edit-delete-entries
title: Edit or delete time entries
category: time
---
# Edit or delete time entries

You can change the description, project, task, tags, billable status, start and end time of any entry you own, as long as the entry is not locked. This article explains how to edit and delete entries and which rules decide whether an entry is still editable.

## Edit a single entry

1. Open **Time > Entries**, your weekly timesheet, or the Detailed report.
2. Click the entry to open its detail panel.
3. Change the fields you need. Changing the duration moves the end time and keeps the start time.
4. Click **Save**. The change is recorded in the entry's history, which shows who made each edit and when.

## Edit many entries at once

In **Time > Entries** or the Detailed report, tick the checkboxes next to the entries and choose **Bulk edit**. You can change the project, task, tags and billable status of up to 200 entries in one go. Bulk edit cannot change durations or dates. Members can bulk edit only their own entries; Admins and the Owner can bulk edit anyone's.

## Delete entries

Open the entry and choose **More > Delete**, or select several entries and choose **Delete selected**. Deleted time entries do not go to Trash. A banner with an **Undo** link appears for 10 seconds; after that the deletion is permanent and the time cannot be restored.

## When an entry can no longer be changed

| Entry state | Member (own entry) | Admin or Owner |
|---|---|---|
| Draft (not submitted) | Can edit and delete | Can edit and delete |
| Submitted for approval | Read only | Can edit and delete |
| Approved | Read only | Can edit, change is flagged on the timesheet |
| On a sent invoice | Read only | Description and tags only |
| Inside a locked period | Read only | Read only until the period is unlocked |

A Member who needs to fix a submitted timesheet can withdraw it while it is still waiting for approval, make the change, and submit again. Once an Admin edits an approved entry, the timesheet shows an "Edited after approval" badge so the approver can review it.

For entries on an invoice, the duration, rate and billable status are frozen because they affect the amount the client was billed. To change them, void the invoice first, edit the entries, and create a new invoice.

Locked periods override everything else: not even the Owner can edit an entry inside a locked period without unlocking the period first.

## Common errors

- "This period is locked." The entry's date is on or before the workspace lock date. Ask an Admin or the Owner to unlock it.
- "Entry is part of a submitted timesheet." Withdraw the timesheet, or ask your approver to reject it so you can edit.
- "Entry is invoiced." The entry is on an invoice that has been sent. Only the description and tags can change.
- "Entry cannot be longer than 24 hours." Split the work into two entries, one per day.

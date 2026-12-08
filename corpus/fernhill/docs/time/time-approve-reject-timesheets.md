---
id: time-approve-reject-timesheets
title: Approve or reject timesheets
category: time
---
# Approve or reject timesheets

Timesheet approvals let a manager check each person's week before the time is used for invoicing and payroll. Approvals are available on the Team, Business and Enterprise plans; the Free plan does not include them.

## Turn on approvals and assign approvers

1. Go to **Settings > Time tracking > Approvals** and switch on **Require timesheet approval**.
2. Choose who approves by default: the Owner, or a specific Admin.
3. To give someone a different approver, open **Settings > Members**, select the person, and pick an approver in **Timesheet approver**. Any Admin, or a Member you promote to approver, can be chosen.

Each person has exactly one approver. If an approver leaves the workspace, their pending timesheets move to the default approver.

## Review submitted timesheets

Open **Time > Approvals**. The **Waiting** tab lists every timesheet submitted to you, with the person, week, total hours, billable hours and any warnings, such as "Below target" or "Contains auto-stopped entries". Click a row to see the full week, including each entry's description and edit history.

## Approve

Click **Approve** on a single timesheet, or tick several and click **Approve selected**. You can approve up to 50 timesheets in one action. Approved entries become read only for the person who tracked them.

## Reject

Click **Reject** and type a reason. The reason is required and is shown to the person in an email and at the top of their timesheet. The week returns to the Rejected status, which works like Draft: the person can edit entries and submit again. Rejected weeks appear on the approver's **Rejected** tab until they are resubmitted.

## Rules and edge cases

- You cannot approve your own timesheet. The Owner's timesheets are approved automatically when submitted.
- Admins can reopen an approved timesheet with **More > Reopen**, which sets it back to Draft. Reopening is not possible when the week is inside a locked period.
- If an Admin edits an entry after approval, the timesheet stays approved but gets an "Edited after approval" badge.
- Approvers who are Members can approve only the people assigned to them. Admins can approve anyone's timesheet.

## Approvals and other features

Invoices created from tracked time can be limited to approved time with the **Only include approved time** option. Lock periods can lock approved weeks so they stay fixed. To nudge people who have not submitted, or approvers who have not reviewed, see the approval reminders settings.

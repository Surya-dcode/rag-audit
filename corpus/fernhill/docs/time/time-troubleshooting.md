---
id: time-troubleshooting
title: Troubleshoot time tracking problems
category: time
---
# Troubleshoot time tracking problems

This article collects the most common time tracking problems and how to fix them. If none of these help, email support@fernhill.example with the entry date, the project and a screenshot of any error.

## The timer is not syncing between devices

The running timer normally appears on all your devices within a few seconds. If it does not:

1. Check that you are signed in to the same workspace on each device. People who belong to several workspaces have a separate timer in each.
2. In the desktop app, open **Preferences > Account** and click **Sync now**.
3. Make sure the desktop app is up to date. Versions older than 6 months stop syncing.
4. Check status.fernhill.example for any ongoing incident.

## I cannot pick a project for my entry

Archived projects cannot receive new time, and they disappear from the project picker. Ask a project owner to restore the project, or track the time on another project. You also see only projects you are a member of; Guests cannot track time at all.

## "This period is locked"

The entry's date is on or before the workspace lock date. Only the Owner or an Admin can move the lock date back. See the lock period settings in **Settings > Time tracking > Lock time entries**.

## "Entry overlaps another entry"

By default Fernhill allows overlapping entries and shows a warning icon on them. If an Admin turned on **Prevent overlapping entries**, you have to shorten one entry before saving the other. Overlaps between a timer entry and a manual entry are the most common cause.

## My timer stopped by itself

Either the workspace auto-stop limit was reached (12 hours by default), or you chose **Discard idle time and stop** in the desktop app's idle prompt. Auto-stopped entries carry an "Auto-stopped" label. Fix the end time in the entry detail panel.

## Hours in a report do not match my timesheet

- Check the report's filters, especially billable status and approval status.
- Check whether the report's **Rounding** switch is on.
- Check time zones: the Detailed report uses the viewer's time zone, while timesheets use the tracker's.
- Time off is excluded from reports unless **Include time off** is selected.

## I cannot see billable amounts

Amounts are hidden from Members unless an Admin turns on **Show billable rates to members**. If you are an Admin and amounts show as 0, the entry has no rate at any level, or it is marked non-billable.

## The desktop app says "Session expired"

Sign out from **Preferences > Account** and sign in again. If your workspace uses SAML single sign-on, your identity provider session may have ended; sign in to it in your browser first.

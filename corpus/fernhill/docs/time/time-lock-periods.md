---
id: time-lock-periods
title: Lock time entries for past periods
category: time
---
# Lock time entries for past periods

Locking a period freezes every time entry up to a chosen date, so numbers that were already invoiced, paid or reported to payroll cannot change. Lock periods are available on the Team plan and above, and only the Owner and Admins can lock or unlock.

## Lock manually

Go to **Settings > Time tracking > Lock time entries**, choose **Lock all entries up to and including**, pick a date and click **Lock**. Every entry dated on or before that day becomes read only for everyone, including the Owner.

## Lock automatically

Instead of picking a date each time, you can set a rolling rule:

- **Lock entries older than** a number of days (from 1 to 90). With 14 days, an entry from 15 days ago is locked.
- **Lock the previous month on day** a day of the month (from 1 to 28). With day 5, all of October is locked on November 5.

The lock runs at midnight in the workspace's default time zone, not in each person's own time zone.

## What a lock prevents

In a locked period nobody can add, edit or delete entries, change rates for those entries, submit or reopen timesheets, or approve time off that falls in it. Running timers that started before the lock date keep running and are saved normally when stopped.

## Unlock

To unlock, move the lock date back or turn off the automatic rule. On the Business and Enterprise plans every lock and unlock is recorded in the audit log, with who changed it and the old and new dates.

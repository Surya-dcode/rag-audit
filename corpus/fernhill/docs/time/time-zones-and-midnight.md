---
id: time-zones-and-midnight
title: Time zones and entries that cross midnight
category: time
---
# Time zones and entries that cross midnight

Fernhill stores every time entry in UTC and shows it in your own time zone. Your time zone is the workspace default unless you set your own in **Profile > Preferences > Time zone**. This matters for distributed teams and for anyone who works late.

## Which day an entry belongs to

An entry belongs to the day it started, in the time zone of the person who tracked it. If you track from 10:00 PM to 1:30 AM, the whole 3.5 hours appear on the first day in your timesheet. The entry is not split into two entries.

Reports have a **Split entries at midnight** option in the display settings. When it is on, daily totals in the Summary and Weekly reports count 2 hours on the first day and 1.5 hours on the second. The entry itself is unchanged.

## Viewing someone else's time

When a manager in another time zone opens your timesheet, they see it in your time zone, so the days match what you submitted. In the Detailed report, start and end times are shown in the viewer's time zone, which can make an entry appear on a different date than in your timesheet.

## Changing your time zone

Changing your time zone does not change the stored entries. Existing entries can move to a different day in your timesheet if they started close to midnight. If that would move an entry into or out of a submitted or approved week, Fernhill keeps it in its original week.

## Rules that use the workspace time zone

Lock periods, monthly budget resets and the auto-lock schedule all use the workspace default time zone, not personal time zones. Daylight saving changes are handled automatically: a timer running through the change records the real elapsed time.

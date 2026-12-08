---
id: integrations-google-calendar
title: Sync tasks with Google Calendar
category: integrations
---
# Sync tasks with Google Calendar

The Google Calendar integration puts your Fernhill tasks on your calendar and, if you choose two-way sync, lets you reschedule tasks by moving them in Google Calendar. It is a personal connection, so each person connects their own Google account. Google Calendar sync is available on the Team plan and above.

## Connect your Google account

1. Go to **Profile > Connected accounts > Google Calendar** and click **Connect**.
2. Sign in with Google and allow Fernhill to manage its own calendar.
3. Choose one-way or two-way sync and click **Start syncing**.

Fernhill creates a new secondary calendar named "Fernhill tasks" in your Google account. It never writes to your primary calendar, and it never reads or changes your other calendars unless you turn on calendar suggestions for timesheets (see below).

## What gets synced

Only tasks assigned to you that have a due date are synced. Tasks with a due date but no due time appear as all-day events; tasks with a due time appear as 30-minute events ending at the due time. Subtasks are synced only if you turn on **Include subtasks**. Completed tasks stay on the calendar for 7 days with a check mark in the title, then are removed. The sync covers tasks due from 90 days in the past to 1 year ahead.

## One-way and two-way sync

With one-way sync, changes flow only from Fernhill to Google Calendar. If you move an event in Google, it moves back on the next sync. With two-way sync, dragging an event to another day in Google Calendar changes the task's due date in Fernhill, and deleting the event clears the due date. Event titles and descriptions edited in Google are not copied back, so rename tasks in Fernhill.

Changes you make in Fernhill reach Google Calendar within about 2 minutes. Changes made in Google Calendar are picked up every 15 minutes, or immediately when you click **Sync now** on the connection page.

## Calendar suggestions for timesheets

If you turn on **Suggest time entries from my calendar**, Fernhill also reads events from your primary Google calendar and shows them as suggested entries on your timesheet. Nothing is logged until you accept a suggestion. Events marked as private in Google appear only as "Busy" without a title.

## Disconnect

Click **Disconnect** on the connection page. Syncing stops immediately. The "Fernhill tasks" calendar is left in your Google account so you do not lose anything unexpectedly; delete it from Google Calendar settings if you no longer want it.

## Troubleshooting

- Events stopped updating: Google may have revoked access after a password change. Reconnect from **Profile > Connected accounts**.
- Duplicate events: this happens if you connected the same Google account to two Fernhill workspaces. Each workspace creates its own calendar, named "Fernhill tasks (workspace name)".
- Wrong times: events use your personal time zone in Fernhill. Check it at **Profile > Preferences > Time zone**.

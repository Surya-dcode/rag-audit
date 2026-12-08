---
id: projects-task-notifications
title: Notifications for task changes
category: projects
---
# Notifications for task changes

Fernhill lets you know when something changes on the tasks you care about. Notifications go to your Inbox in the app and, depending on your settings, to email, mobile push and Slack.

## Who gets notified

Notifications about a task go to the people following it. You start following a task automatically when you:

- Create it.
- Are assigned to it.
- Comment on it.
- Are @mentioned in its description or a comment.

To follow a task without any of these, click **Follow** at the bottom of the task panel. To stop getting updates, click **Unfollow**. You never get notifications about changes you made yourself.

## What triggers a notification

| Event | Who is notified |
|---|---|
| You're assigned to a task | You |
| You're @mentioned | You |
| A new comment | Followers |
| Status change, including completion | Followers |
| Due date changed | Followers |
| A dependency you're waiting on is completed | Assignees of the dependent task |
| Due date approaching | Assignees |
| Task becomes overdue | Assignees and the task creator |

The due date reminder is sent 24 hours before the due date by default. You can change it to 1 hour, 3 hours or 2 days before, or turn it off, in your notification settings.

Changes to the title, description, labels, priority and custom fields appear in the task's activity log but don't send notifications.

## Choose where notifications go

Open **Profile > Notification settings**. For each event you can turn the Inbox, email, mobile push and Slack on or off. The Inbox is always on for assignments and mentions.

Email can be sent right away, as an hourly summary or as a daily digest. The daily digest arrives at 08:00 in your time zone and covers the past 24 hours. Slack notifications need the Slack integration to be connected to your workspace first.

## Grouped notifications

If several changes are made to the same task within 5 minutes, Fernhill groups them into one notification, for example "Dana changed status, due date and assignee on WEB-142."

## Muting a project

To stop notifications from an entire project, open the project's **...** menu and choose **Mute notifications**. You still get notified when you're assigned or @mentioned. Muting lasts until you turn it off.

## Not getting notifications?

- Check that you're following the task. Being a member of the project doesn't make you a follower of its tasks.
- Check **Profile > Notification settings** to see whether the event is turned off for that channel.
- Check that the project isn't muted.
- For email, check your spam folder and make sure messages from notifications@fernhill.example are allowed.
- For mobile push, check that notifications for the Fernhill app are allowed in your phone's settings.

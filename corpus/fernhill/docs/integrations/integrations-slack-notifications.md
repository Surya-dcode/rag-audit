---
id: integrations-slack-notifications
title: Slack notifications for projects and tasks
category: integrations
---
# Slack notifications for projects and tasks

Once Slack is connected, you can send project activity to Slack channels and receive personal notifications as direct messages from the Fernhill app. Channel notifications are set per project, and personal notifications are set per person.

## Send a project's updates to a channel

1. Open the project and click **Project settings > Integrations > Slack**.
2. Click **Add channel** and choose a public or private channel.
3. Pick the events to post, then click **Save**.

You can post one project to several channels, and several projects to the same channel. On the Free plan a workspace can have up to 2 project-to-channel connections in total; the Team plan and above have no limit. To post into a private channel, first invite the app in Slack by typing /invite @Fernhill in that channel, otherwise the channel does not appear in the picker.

## Events you can post

- Task created
- Task completed or reopened
- Task assigned or reassigned
- Due date changed
- Task moved to another Board column
- New comment on a task
- Project archived

Comments posted by Guests are included only if the channel setting **Include guest activity** is turned on. It is off by default.

## Personal notifications in direct messages

Each person who has linked their Slack account can choose to receive their own notifications in Slack instead of, or as well as, email. Go to **Profile > Notifications > Slack** and turn on the types you want: mentions, assignments, due soon reminders and comments on tasks you follow. Due soon reminders are sent 24 hours before a task is due, based on your personal time zone.

You can also turn on a daily digest. The digest arrives at 9:00 in your time zone on working days and lists tasks due today, overdue tasks and tasks assigned to you since the previous digest. Working days follow the workspace setting, so weekends are skipped by default.

## How busy projects are batched

To keep channels readable, Fernhill groups activity. If more than 10 events for the same project would be posted to a channel within 60 seconds, they are combined into one summary message with a "View all changes" link. Bulk edits, such as moving 40 tasks at once, always produce a single summary message.

## Troubleshooting

- Nothing is posting: check that the project's channel connection still exists, and that the Slack app was not removed from your Slack workspace. A removed app shows a red "Reconnect" banner at **Settings > Integrations > Slack**.
- A channel was renamed: no action is needed, connections follow the channel ID.
- A channel was archived in Slack: the connection is disabled and the project's Admins receive an email.
- Direct messages stopped: your Slack account link may have been removed. Link it again with /fernhill link.

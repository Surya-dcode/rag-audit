---
id: admin-notification-settings
title: Notification settings, email digests and quiet hours
category: admin
---
# Notification settings, email digests and quiet hours

Fernhill can tell you about new assignments, mentions, comments, due dates and timesheet approvals in the app, by email, by push notification on your phone and in Slack. This article explains how to choose what you receive, how the email digest works and how to pause notifications with quiet hours.

## Open your notification settings

Click your avatar and choose **Profile > Notifications**. Settings are personal and apply in every workspace you belong to, unless you change them for a single workspace with the workspace picker at the top of the page.

## Choose what you hear about

For each type of event you can turn each channel on or off:

| Event | In-app | Email | Push | Slack |
|---|---|---|---|---|
| You are assigned a task | On | On | On | Off |
| You are mentioned | On | On | On | Off |
| Comment on a task you follow | On | Digest | Off | Off |
| Task due tomorrow | On | Digest | On | Off |
| Timesheet approved or rejected | On | On | Off | Off |

The table shows the defaults. Slack notifications need the Slack integration to be connected first. In-app notifications cannot be turned off for mentions and assignments.

## Email digest

Instead of an email for every comment, Fernhill can group updates into one digest. Choose **Daily** to receive it at 08:00 in your own time zone, **Weekly** to receive it on Monday at 08:00, or **Off**. Events set to "Digest" in the table above are collected for the digest; if nothing happened, no digest is sent. Mentions and assignments are always emailed straight away unless you set them to Digest too.

## Quiet hours

Quiet hours stop push notifications and instant emails during the times you choose, for example evenings and weekends.

1. Go to **Profile > Notifications > Quiet hours**.
2. Switch on **Pause notifications** and pick a start and end time, for example 19:00 to 08:00.
3. Optionally tick **All weekend** to pause from Friday at the end time until Monday at the start time.
4. Click **Save**.

Quiet hours use your personal time zone. Anything that arrives during quiet hours waits in your in-app inbox, and the held push notifications are dropped rather than sent later in a burst. Emails held during quiet hours are combined into a single summary email when quiet hours end. Your teammates see a moon icon next to your name while your quiet hours are on.

## Following and muting

You automatically follow tasks you create, are assigned to or comment on. To stop updates for one task, click **Unfollow** in the task. To silence a whole project, open its menu and choose **Mute project**; you will still be notified if someone mentions you directly.

## Defaults for new members

Admins can set the starting notification settings and digest frequency for people who join later under **Settings > Members > Notification defaults**. This does not change the settings of people already in the workspace.

## Not getting emails?

Make sure your address is correct under **Profile > Account**, check spam, and add notifications@fernhill.example to your contacts. Clicking **Unsubscribe** in a Fernhill email turns off only that type of email, not all of them.

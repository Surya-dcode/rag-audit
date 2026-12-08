---
id: admin-sessions-and-sign-out
title: Session length and signing out of all devices
category: admin
---
# Session length and signing out of all devices

A session starts when you sign in on a browser, the desktop app or a mobile app, and lasts until you sign out or it expires. This article covers how long sessions last and how to end them everywhere at once.

## How long sessions last

By default, a web or desktop session ends after 30 days without activity. Mobile app sessions last 90 days without activity. Each time you use Fernhill the clock starts again, so people who use it daily rarely have to sign in again.

## Set a session length for your workspace

On the Business and Enterprise plans, Admins can shorten session length under **Settings > Security > Session length**. The options are 12 hours, 1 day, 7 days, 14 days and 30 days, and you can set a separate limit for mobile apps. A shorter limit applies to existing sessions too: anyone whose session is older than the new limit is signed out at their next request.

## See and end your active sessions

Go to **Profile > Security > Active sessions** to see each device you are signed in on, with the browser or app, approximate location and last activity time. Click **Sign out** next to any single session to end it.

## Sign out of all devices

Click **Sign out of all other devices** at the bottom of the Active sessions list. Every session except the one you are using ends within about a minute, including desktop and mobile apps. Personal access tokens and OAuth app connections are not affected; revoke those separately under **Profile > API tokens** and **Profile > Connected apps**.

Admins can also end every session for a specific person from **Settings > Members** by choosing **Sign out everywhere** in that person's menu, which is useful when a laptop is lost or someone leaves the company.

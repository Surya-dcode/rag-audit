---
id: integrations-troubleshooting
title: Troubleshooting integrations
category: integrations
---
# Troubleshooting integrations

This article covers problems that affect several integrations at once. For problems with one tool, see that integration's own article first.

## Check the connection status

Go to **Settings > Integrations** for workspace integrations or **Profile > Connected accounts** for personal ones. Each connection shows a status: Connected, Paused, Needs attention or Disconnected. "Needs attention" usually means the other service revoked access, for example after a password change or when the person who installed the integration left the company. Click **Reconnect** to sign in again; your settings are kept.

## Integrations paused after a plan change

If your workspace moved to the Free plan, for example when a trial ended without payment, every integration except Slack is paused. Paused integrations keep their settings for 90 days and resume when you upgrade. Webhook events and calendar changes that happened while paused are not sent later.

## The person who connected it left

Workspace integrations such as GitHub and Slack are installed in the name of the person who connected them. If that person is removed from Fernhill, the integration keeps working, but if they are removed from GitHub or Slack, the other service may revoke the app. Have another Admin click **Reconnect** to transfer the connection to themselves.

## API calls failing

- 401 unauthorized: the token was revoked, possibly because its owner was deactivated. Generate a new token.
- 401 token_expired: personal access tokens expire, 90 days by default. Create a new one.
- 403 plan_required: the workspace is on Free, which has no API access.
- 429 rate_limited: wait for the number of seconds in Retry-After. Remember that Zapier and every other token share the same workspace limit.

## Webhooks not arriving

Check the endpoint's **Deliveries** log. If there are no deliveries at all, the endpoint may be disabled after 3 days of failures, or the events you need are not selected. If deliveries show failures, look at the response code: a signature check failing on your side usually means your code parsed the body before verifying it.

## Calendar events out of date

Google Calendar picks up changes from Google every 15 minutes, Outlook is updated every 30 minutes, and iCal feeds depend on your calendar app. Click **Sync now** for Google, or wait for the next cycle.

## Still stuck

Email support@fernhill.example with the integration name, the time the problem happened including your time zone, and any request_id or delivery ID. Business and Enterprise customers can also use live chat. Check status.fernhill.example for incidents affecting integrations.

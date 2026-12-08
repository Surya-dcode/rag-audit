---
id: integrations-webhook-retries
title: Webhook retries and automatic disabling
category: integrations
---
# Webhook retries and automatic disabling

If your endpoint does not acknowledge a webhook delivery, Fernhill tries again on a fixed schedule. Endpoints that keep failing are disabled to protect your server and ours.

## Retry schedule

A delivery fails if your endpoint returns a status code outside the 2xx range, takes longer than 10 seconds to respond, or cannot be reached. Failed deliveries are retried up to 7 times, and each retry waits longer than the one before:

1. 1 minute
2. 5 minutes
3. 30 minutes
4. 2 hours
5. 6 hours
6. 12 hours
7. 24 hours

The waits add up to about 45 hours, so the last retry happens about 45 hours after the event. After that the delivery is marked as failed and is not retried again automatically. Each retry contains the same event id and payload, but a new timestamp and signature.

## Automatic disabling

If every delivery to an endpoint fails for 3 days in a row, Fernhill disables the endpoint and emails the workspace Owner and Admins. If your endpoint responds with 410 Gone, it is disabled immediately, which is a quick way to turn off a webhook from your own server. While an endpoint is disabled, events are not queued for it.

## Re-enable and redeliver

Fix the problem, then open the endpoint at **Settings > Developer > Webhooks** and click **Enable**. To recover missed events, open the **Deliveries** log, filter by **Failed**, and click **Redeliver** on individual deliveries or **Redeliver all failed**. Deliveries can be redelivered for 30 days.

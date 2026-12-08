---
id: integrations-api-rate-limits
title: API rate limits
category: integrations
---
# API rate limits

Rate limits protect Fernhill from sudden bursts of traffic. Limits are counted per workspace, so every personal access token and OAuth app token in the workspace shares the same allowance.

## Limits by plan

| Plan | Requests per minute |
|---|---|
| Team | 100 |
| Business | 300 |
| Enterprise | 1,000 |

The Free plan does not include API access. Search requests (GET /tasks/search) have their own lower limit of 30 requests per minute on every plan. Calls made by the Zapier integration count toward the workspace limit.

## Rate limit headers

Every response includes three headers: X-RateLimit-Limit is the workspace's limit per minute, X-RateLimit-Remaining is how many requests are left in the current window, and X-RateLimit-Reset is the Unix time when the window resets.

## When you exceed the limit

Requests over the limit fail with HTTP status 429 Too Many Requests and the error code rate_limited. The response includes a Retry-After header giving the number of seconds to wait before trying again. Wait at least that long; retrying sooner returns another 429 and does not reset the window any faster. For bulk jobs, spread requests evenly over the minute rather than sending them all at once, and use exponential backoff with some random jitter if you still hit the limit.

If your integration regularly needs more than your plan allows, Enterprise customers can ask their account manager about a higher limit.

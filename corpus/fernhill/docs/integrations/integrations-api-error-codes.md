---
id: integrations-api-error-codes
title: API error codes
category: integrations
---
# API error codes

When a request fails, the Fernhill API returns an HTTP status code and a JSON body that explains what went wrong. This article lists the error codes you may see and what to do about each.

## Error response format

Every error body has the same shape: an error object with a code (a stable, machine-readable string), a message (a human-readable explanation that may change) and a request_id. Validation errors also include a details array with one entry per invalid field, giving the field name and the problem. Build your error handling on code, not on message.

## Error codes

| Status | Code | Meaning |
|---|---|---|
| 400 | validation_error | A field is missing or has an invalid value. See details. |
| 400 | invalid_cursor | The pagination cursor is expired, malformed or used with different filters. |
| 400 | invalid_sort | The sort field is not supported on this endpoint. |
| 401 | unauthorized | No token was sent, or the token is invalid or revoked. |
| 401 | token_expired | The token has passed its expiry date. |
| 403 | insufficient_scope | The token is valid but lacks a scope this request needs. |
| 403 | forbidden | Your role does not allow this action, for example a Member deleting a project. |
| 403 | plan_required | The feature is not included in the workspace's plan. |
| 404 | not_found | The object does not exist, is in Trash, or you cannot see it. |
| 409 | conflict | The object was changed by someone else since you read it. |
| 409 | idempotency_key_reused | The Idempotency-Key was already used with a different request body. |
| 410 | gone | The endpoint or API version has passed its sunset date. |
| 413 | payload_too_large | The request body is over 1 MB, or an upload is over the plan file size limit. |
| 429 | rate_limited | Too many requests. Wait for the Retry-After period. |
| 500 | internal_error | Something went wrong on our side. |
| 503 | service_unavailable | Fernhill is temporarily unavailable or in maintenance. |

## Conflicts and versions

Task and project objects include a version number. To avoid overwriting someone else's change, send the version you read in the If-Match header when you update an object. If the object has changed since, the API returns 409 conflict and you should fetch it again, reapply your change and retry.

## Not found or forbidden

For privacy, the API returns 404 rather than 403 when you ask for an object in a project you are not a member of, so the response does not reveal that the project exists. Objects in Trash also return 404 until they are restored; after 30 days in Trash they are permanently deleted.

## Which errors to retry

Retry 429, 500 and 503 responses with exponential backoff, starting at 1 second and doubling up to about 60 seconds. For 429, wait at least the Retry-After value. Do not retry 4xx errors other than 429 without changing the request, because they will fail again. When retrying POST requests, send an Idempotency-Key so a retry never creates a duplicate.

## Getting help

If you see repeated 500 errors, check status.fernhill.example for incidents, then email support@fernhill.example with the request_id from the error body.

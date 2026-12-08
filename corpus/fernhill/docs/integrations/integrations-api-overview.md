---
id: integrations-api-overview
title: Fernhill REST API overview
category: integrations
---
# Fernhill REST API overview

The Fernhill REST API lets you read and change workspace data from your own code. It is available on the Team plan and above. Workspaces on the Free plan receive 403 errors with the code plan_required.

## Base URL and format

All requests go to https://api.fernhill.example/v2 over HTTPS. Requests and responses use JSON with UTF-8 encoding. Timestamps are ISO 8601 strings in UTC, for example 2026-12-07T14:30:00Z, and durations for time entries are whole seconds. Object IDs are strings with a type prefix, such as tsk_ for tasks and prj_ for projects; treat them as opaque values.

## Authentication

Send a token in the Authorization header: Authorization: Bearer followed by the token. Use a personal access token for scripts and internal tools that act as you. Use an OAuth app when other people will connect their own Fernhill accounts to your application. Every token belongs to one workspace, so integrations that work across several workspaces need one token per workspace.

## Main resources

- /projects, /tasks and /tasks/{id}/subtasks
- /comments and /attachments
- /time-entries and /timesheets
- /users and /teams
- /webhooks

The complete reference with request and response examples is at api.fernhill.example/docs.

## Request IDs

Every response includes an X-Request-Id header. Include it when you contact support@fernhill.example about a failing request, because it lets support find the exact call in the logs.

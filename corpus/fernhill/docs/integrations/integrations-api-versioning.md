---
id: integrations-api-versioning
title: API versioning and deprecation policy
category: integrations
---
# API versioning and deprecation policy

The version of the API is part of the URL. The current version is v2; v1 was deprecated on 1 March 2026 and stops working on 1 March 2027.

## What counts as a breaking change

Within a version, Fernhill only makes additive changes: new endpoints, new optional parameters, new fields in responses and new webhook event types. Your code should ignore fields it does not recognise. Removing or renaming a field, or changing its type, only happens in a new version.

## Deprecation timeline

When an endpoint or version is deprecated, Fernhill gives at least 12 months notice before it is removed. Deprecated endpoints return a Deprecation header and a Sunset header with the removal date, and changes are announced in the API changelog and by email to the owners of tokens and OAuth apps that used the endpoint in the last 90 days. After the sunset date, calls return 410 Gone.

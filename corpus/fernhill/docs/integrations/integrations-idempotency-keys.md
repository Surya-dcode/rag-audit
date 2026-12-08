---
id: integrations-idempotency-keys
title: Idempotency keys
category: integrations
---
# Idempotency keys

An idempotency key lets you retry a POST request safely. If a network error leaves you unsure whether a task was created, send the request again with the same key and Fernhill returns the original result instead of creating a duplicate.

## How to use them

Add the Idempotency-Key header to any POST request, using a unique value such as a UUID of up to 255 characters. Fernhill remembers each key for 24 hours. A repeated request with the same key and the same body returns the saved response with the header Idempotent-Replayed: true. Reusing a key with a different body returns 409 with the code idempotency_key_reused. GET, PATCH and DELETE requests are already safe to repeat and ignore the header.

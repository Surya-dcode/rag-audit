---
id: integrations-webhook-signatures
title: Verify webhook signatures
category: integrations
---
# Verify webhook signatures

Every webhook request from Fernhill is signed so you can confirm it came from Fernhill and was not changed in transit. Always verify the signature before trusting a payload.

## The signature header

The signature is in the Fernhill-Signature header, which looks like this: t=1765117800,v1=5257a869e7ecebeda32affa62cdca3fa51cad7e77a0e56ff536d0ce8e108d8bd. The t value is the Unix timestamp when Fernhill sent the request, and v1 is the signature.

## How to verify

1. Split the header on commas and read the t and v1 values.
2. Build the signed string by joining the timestamp, a period and the raw request body exactly as received: t + "." + body.
3. Compute an HMAC with SHA-256 over that string, using your endpoint's signing secret (including the whsec_ prefix) as the key, and hex-encode the result.
4. Compare your result with v1 using a constant-time comparison function.
5. Reject the request if the timestamp is more than 5 minutes away from your server's current time, to protect against replayed requests.

Use the raw body bytes. Parsing the JSON and serializing it again usually changes spacing or key order and makes the signature check fail.

## Rotate the signing secret

On the endpoint page, click **Roll secret**. For the next 24 hours Fernhill signs each request with both the old and new secrets, and the header contains two v1 values. Accept the request if either one matches, then switch your server to the new secret before the 24 hours are up.

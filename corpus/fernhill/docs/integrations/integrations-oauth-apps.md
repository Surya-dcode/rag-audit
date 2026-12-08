---
id: integrations-oauth-apps
title: Build an OAuth app
category: integrations
---
# Build an OAuth app

Use an OAuth app when you are building an application that other Fernhill users connect to their own accounts. OAuth apps use the authorization code flow, and PKCE is required for public clients such as mobile and single-page apps.

## Register an app

Owners and Admins can register apps at **Settings > Developer > OAuth apps > New app**. Enter a name, a logo, a description shown on the consent screen and at least one redirect URI. After saving, you receive a client ID and a client secret. The secret is shown once; you can generate a second secret before deleting the first, so you can rotate it without downtime. Apps registered in your workspace can be used by members of other workspaces only after you turn on **Public app**.

## Redirect URIs

- Each app can have up to 10 redirect URIs.
- The redirect_uri in the authorization request must exactly match one of them, including the path and trailing slash. Wildcards are not supported.
- Redirect URIs must use HTTPS. The only exception is http://localhost and http://127.0.0.1 with any port, for local development.

A mismatch shows the error redirect_uri_mismatch on the consent screen instead of redirecting.

## Endpoints and token lifetimes

Send users to https://app.fernhill.example/oauth/authorize and exchange codes at https://api.fernhill.example/oauth/token. Authorization codes are valid for 10 minutes and can be used once. Access tokens start with fh_oat_ and expire after 1 hour. Refresh tokens expire after 60 days without use, and each time you use a refresh token you receive a new one and the old one stops working. Using an old refresh token returns invalid_grant.

## Scopes and revocation

OAuth apps request the same scopes as personal access tokens, as a space-separated scope parameter. Users can revoke an app at **Profile > Developer > Authorized apps**, which invalidates its access and refresh tokens immediately.

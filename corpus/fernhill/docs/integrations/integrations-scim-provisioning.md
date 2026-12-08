---
id: integrations-scim-provisioning
title: Automatic user provisioning with SCIM
category: integrations
---
# Automatic user provisioning with SCIM

SCIM provisioning creates, updates and deactivates Fernhill users automatically from your identity provider, so access follows changes in your directory. SCIM is available on the Enterprise plan only, and SAML single sign-on must be enabled first. Okta and Azure AD are supported; other providers that follow the SCIM 2.0 standard usually work but are not officially supported.

## Turn on SCIM

1. Go to **Settings > Security > SCIM provisioning** and click **Enable SCIM**.
2. Copy the SCIM base URL, https://api.fernhill.example/scim/v2.
3. Click **Generate token** and copy the bearer token. It is shown once. SCIM tokens do not expire, but you can regenerate the token at any time, which immediately invalidates the old one.
4. In your identity provider, enter the base URL and token in the provisioning settings for the Fernhill app and turn on create, update and deactivate.

In Okta, these settings are on the app's **Provisioning** tab; in Azure AD, set **Provisioning Mode** to Automatic on the app's **Provisioning** page.

## What gets synced

- New assigned users are created as Members and receive a welcome email.
- Changes to first name, last name and email are copied to Fernhill.
- Groups pushed from your identity provider become Fernhill teams with the same name and membership. Group changes sync within about 40 minutes in Azure AD and almost immediately in Okta, depending on the provider's schedule.
- To set a role other than Member, send the custom attribute fernhillRole with the value admin, member or guest.

The workspace Owner cannot be changed or deactivated through SCIM. Transfer ownership in **Settings > General** if needed.

## Deprovisioning

When you unassign a user or deactivate them in your identity provider, Fernhill deactivates the account. A deactivated user cannot sign in, their personal access tokens are revoked, and their seat is freed on your next invoice. Their tasks, comments and time entries are kept, and tasks stay assigned to them until someone reassigns them. Deleting a user in the identity provider is treated the same as deactivating them; Fernhill never deletes user data through SCIM. Reactivating the user in your identity provider restores the same Fernhill account.

## Members added outside SCIM

Once SCIM is enabled, Admins can still invite people manually, for example contractors who are not in your directory. Those people are marked "Not managed by SCIM" on the Members page and are not affected by provisioning. You can turn on **Only allow SCIM-managed members** to block manual invitations, except for Guests.

## Troubleshooting

- 401 errors in the provider's provisioning log: the token was regenerated. Paste the new token in the provider.
- "User already exists": a person was invited manually with the same email. Fernhill links the SCIM user to the existing account on the next sync.
- Users created but cannot sign in: they are not assigned to the SAML app, only to provisioning.

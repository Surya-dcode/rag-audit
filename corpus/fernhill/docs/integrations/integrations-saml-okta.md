---
id: integrations-saml-okta
title: Set up SAML single sign-on with Okta
category: integrations
---
# Set up SAML single sign-on with Okta

SAML single sign-on (SSO) lets your team sign in to Fernhill with their Okta accounts. SSO is available on the Business and Enterprise plans, and only the workspace Owner or an Admin can configure it.

## Before you start

- Verify your email domain at **Settings > Security > Domains**. Fernhill gives you a DNS TXT record that starts with fernhill-verification=; add it to your domain's DNS, then click **Verify**. DNS changes can take up to 48 hours to be visible.
- Make sure you are an administrator in your Okta organization.
- Keep one browser window signed in to Fernhill as Owner while you test, in case something is misconfigured.

## Create the app in Okta

1. In the Okta Admin Console, go to **Applications > Applications** and click **Create App Integration**.
2. Choose **SAML 2.0** and click **Next**.
3. Name the app "Fernhill" and click **Next**.
4. In Fernhill, open **Settings > Security > Single sign-on** and copy the two values shown there.
5. In Okta, paste the ACS URL into **Single sign-on URL**. It has the format https://app.fernhill.example/sso/saml/acs/ followed by your workspace ID.
6. Paste the Entity ID into **Audience URI (SP Entity ID)**. It has the format https://app.fernhill.example/sso/saml/metadata/ followed by your workspace ID.
7. Set **Name ID format** to EmailAddress and **Application username** to Email.
8. Under **Attribute Statements**, add firstName mapped to user.firstName and lastName mapped to user.lastName.
9. Finish the wizard, then copy the **Metadata URL** from the app's **Sign On** tab.

## Finish in Fernhill

1. In **Settings > Security > Single sign-on**, choose **Okta** and paste the metadata URL. Fernhill reads the certificate and sign-in URL from it and refreshes them daily.
2. Click **Test sign-in**. A new window opens and signs you in through Okta. Testing does not affect anyone else.
3. When the test succeeds, click **Enable SSO**.

Assign the Fernhill app to the people or groups in Okta who should have access. Users who sign in through Okta for the first time and are not yet members are added as Members automatically (just-in-time provisioning) if their email is on a verified domain. Turn off **Create accounts on first sign-in** if you want to invite people manually instead.

## Require SSO

Once SSO is enabled it is optional, so people can still sign in with a password. To make it mandatory, turn on **Require SSO for verified domains**. Guests and people with email addresses outside your verified domains always keep password sign-in. The Owner can always sign in with a password and two-factor authentication, so you cannot be locked out if Okta has an outage.

## Troubleshooting

- "SAML response audience mismatch": the Audience URI in Okta does not exactly match the Entity ID in Fernhill.
- "User not assigned to this application": assign the app to the user in Okta.
- "Email domain not verified": the user's email domain is not verified in Fernhill.
- Users signing in create duplicate accounts: their Okta email differs from their Fernhill email. Update the email in Fernhill first.

---
id: admin-enforce-two-factor
title: Require two-factor authentication for your workspace
category: admin
---
# Require two-factor authentication for your workspace

Owners and Admins on the Team, Business and Enterprise plans can require every member to use two-factor authentication. Enforcement is not available on the Free plan, although individual users on Free can still turn on 2FA for themselves.

## Turn on enforcement

Go to **Settings > Security > Two-factor authentication** and switch on **Require 2FA for all members**. Choose a grace period from 0 to 14 days (the default is 7 days). During the grace period, people without 2FA see a banner asking them to set it up. When the grace period ends, anyone who still has not set it up is sent straight to the 2FA setup screen after signing in and cannot open any project until they finish. Guests are included unless you tick **Exclude guests**. Members who sign in through SAML single sign-on are not affected, because their identity provider handles the second factor.

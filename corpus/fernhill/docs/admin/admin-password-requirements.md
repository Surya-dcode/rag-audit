---
id: admin-password-requirements
title: Password requirements and resets
category: admin
---
# Password requirements and resets

If you sign in to Fernhill with an email address and password, your password must meet a few rules. People who sign in only with Google or single sign-on do not have a Fernhill password.

## Password rules

- At least 10 characters and no more than 128.
- It cannot contain your email address or your name.
- It cannot be a password known from public data breaches. Fernhill checks new passwords against a list of breached passwords without sending your password anywhere in readable form.

Fernhill does not force you to change your password on a schedule. Workspaces on the Business and Enterprise plans can raise the minimum length to as much as 16 characters under **Settings > Security > Password policy**.

## Reset a forgotten password

1. On the sign-in page, click **Forgot password?**.
2. Enter your email address and click **Send reset link**.
3. Open the email and click the link. Reset links expire after 60 minutes and can be used once.
4. Choose a new password that follows the rules above.

Resetting your password signs you out of every other browser, desktop app and mobile app. Personal access tokens for the API keep working.

## Change your password while signed in

Go to **Profile > Security > Password**, enter your current password and then the new one twice. If you signed up with Google and want to add a password, use **Set a password** on the same page.

## Didn't get the reset email?

Check your spam folder and wait a few minutes; reset emails come from no-reply@fernhill.example. You can request a new link after 2 minutes, and only the newest link works. If your workspace uses enforced single sign-on, password resets are turned off and you will see "Your workspace signs in with SSO" instead.

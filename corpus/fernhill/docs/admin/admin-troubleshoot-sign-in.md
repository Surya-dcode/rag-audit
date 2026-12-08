---
id: admin-troubleshoot-sign-in
title: Troubleshooting sign-in problems
category: admin
---
# Troubleshooting sign-in problems

If you cannot sign in to Fernhill, find the message you see below. Most problems can be fixed in a few minutes without contacting support.

## "Incorrect email or password"

Check for typing mistakes and make sure Caps Lock is off. If you created your account with Google, you may not have a password at all; click **Continue with Google** instead. If you still cannot get in, reset your password with **Forgot password?** on the sign-in page.

## "Too many attempts. Try again in 15 minutes."

After 5 failed sign-in attempts in a row, Fernhill locks sign-in for that account for 15 minutes to protect it. You can wait, or reset your password, which clears the lock right away. Support cannot remove the lock for you.

## The 2FA code is rejected

Authenticator codes depend on your phone's clock. If the time on your phone is wrong by more than a minute, codes will fail. Turn on automatic date and time in your phone's settings and try a new code. If you no longer have the phone, click **Use a recovery code** on the 2FA screen and enter one of your recovery codes.

## "Your workspace requires single sign-on"

Your Admin has turned on enforced SAML single sign-on. Click **Sign in with SSO**, enter your work email, and you will be sent to your company's identity provider. If the identity provider says you are not assigned to the application, ask your IT team to add you to Fernhill there.

## "Access to this workspace is restricted from your network (error IP-403)"

Your workspace uses IP allowlisting and you are on a network that is not on the list. Connect to your office network or company VPN and try again.

## "Your account has been deactivated in this workspace"

An Admin has removed or deactivated you. You can still sign in to any other workspaces you belong to. Ask an Admin of that workspace to reactivate you under **Settings > Members > Deactivated**.

## The sign-in link has expired

If you use **Email me a sign-in link**, the link is valid for 15 minutes and works once. Request a new one and open it in the same browser where you asked for it.

## The page keeps reloading or is blank

- Make sure cookies are allowed for fernhill.example.
- Turn off browser extensions that block scripts, then reload.
- Clear the cache and cookies for fernhill.example only.
- Try a private window or another supported browser to rule out a local problem.

## Still stuck?

Check status.fernhill.example to see if there is an incident affecting sign-in. If everything is operational, email support@fernhill.example from the address on your account and include the exact message you see and the time you tried.

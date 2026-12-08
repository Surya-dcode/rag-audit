---
id: admin-two-factor-authentication
title: Two-factor authentication
category: admin
---
# Two-factor authentication

Two-factor authentication (2FA) adds a second step to signing in: after your password, Fernhill asks for a code or a security key. 2FA is available to every user on every plan, including Free, and it protects your account even if your password is leaked.

## Supported methods

- **Authenticator app**: any app that supports time-based one-time passwords (TOTP), such as the ones built into common password managers. Codes are 6 digits and change every 30 seconds.
- **Security key or passkey**: a hardware key or a device passkey using WebAuthn. You can register up to 5 security keys per account.
- **Text message (SMS)**: a 6-digit code sent to your phone. SMS can only be added as a backup method alongside an authenticator app or security key, never as your only method.

## Turn on two-factor authentication

1. Click your avatar and choose **Profile > Security**.
2. Under **Two-factor authentication**, click **Set up**.
3. Enter your password to confirm it is you.
4. Choose a method. For an authenticator app, scan the QR code and type the 6-digit code it shows. For a security key, insert or tap the key when your browser asks.
5. Save your recovery codes (see below), then click **Finish**.

From then on, Fernhill asks for the second step when you sign in on a new browser or device. You can tick **Trust this device for 30 days** to skip the code on a computer you use every day.

## Recovery codes

When you turn on 2FA, Fernhill gives you 10 recovery codes. Each recovery code is 10 characters long and works only once. Use one in place of a 2FA code if you lose access to your phone or security key. Store them in a password manager or print them; Fernhill support cannot see your codes.

To get a fresh set, go to **Profile > Security > Recovery codes** and click **Regenerate**. Regenerating immediately invalidates all your old codes, including any you have not used. When you have 2 or fewer codes left, Fernhill shows a reminder banner after you sign in.

## Lost your phone and your recovery codes?

If you have no working method and no recovery codes, contact support from the email address on your account. For security, support verifies your identity before removing 2FA, which usually takes 2 to 3 business days. If your workspace enforces 2FA, a workspace Admin can instead reset your 2FA from **Settings > Members**, which lets you set it up again at your next sign-in.

## Turning 2FA off

You can turn 2FA off from **Profile > Security** after entering your password and a current code. If your workspace requires 2FA, the **Turn off** button is disabled and shows "Required by your workspace".

## 2FA and single sign-on

If you sign in with SAML single sign-on, your identity provider (such as Okta or Azure AD) handles the second factor, and Fernhill does not ask for its own code. Your Fernhill 2FA settings are still used if you ever sign in with a password, for example as the workspace Owner during an SSO outage.

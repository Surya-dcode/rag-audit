---
id: admin-ip-allowlisting
title: IP allowlisting
category: admin
---
# IP allowlisting

IP allowlisting restricts access to your workspace to a list of trusted networks, such as your office or your company VPN. Anyone who tries to open the workspace from another IP address is blocked, even with the right password. IP allowlisting is available on the Enterprise plan only.

## What the allowlist covers

The allowlist applies to the web app, the desktop app and the mobile apps for everyone in the workspace, including Guests. You can choose whether it also applies to the REST API by switching on **Apply to API requests**. When that switch is off, personal access tokens and OAuth apps work from any network. Webhook deliveries from Fernhill to your servers are not affected, because they are outgoing.

Fernhill's own support staff cannot open your workspace from outside the list either; if you ask support to look at a project, you may need to temporarily add an address they give you.

## Add trusted addresses

1. Go to **Settings > Security > IP allowlist**.
2. Click **Add range** and enter a single IP address or a CIDR range. Both IPv4 (for example 203.0.113.0/24) and IPv6 are supported.
3. Add a label so you remember what each range is, such as "London office".
4. Repeat for every network, up to 100 entries.
5. Switch on **Enforce allowlist** and click **Save**.

Changes take effect within 5 minutes. People who are already signed in from a blocked network are signed out at their next request.

## Lockout protection

To stop you from locking yourself out, Fernhill will not save an allowlist that excludes the address you are using right now. You will see "Your current IP address is not in the list. Add it before enforcing." Add your current address (shown at the top of the page) and save again.

The workspace Owner can also add an emergency bypass email. If everyone is locked out, a one-time bypass link sent to that address allows a single sign-in from any network for 1 hour so the list can be fixed.

## Mobile devices off the office network

Phones often switch between Wi-Fi and mobile data, which changes their IP address. If your team uses the mobile apps on the go, either route them through your VPN or switch on **Allow mobile apps from any network**. That setting exempts only the iOS and Android apps, not mobile browsers.

## What blocked users see

Someone outside the allowed networks sees "Access to this workspace is restricted from your network (error IP-403)" after signing in. They can still reach other workspaces they belong to that do not use an allowlist. Each blocked attempt is recorded in the audit log as an "IP blocked" event with the address that was used.

## Troubleshooting

- **The office address changed**: many internet providers rotate addresses. Ask your provider for a static IP or allow the whole range they assign.
- **Remote staff are blocked**: confirm their VPN sends all traffic through the tunnel, not only company traffic.
- **IPv6 users are blocked**: if your office network uses both IPv4 and IPv6, add both, because browsers often prefer IPv6.

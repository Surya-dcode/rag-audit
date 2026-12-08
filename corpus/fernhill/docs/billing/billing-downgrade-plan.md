---
id: billing-downgrade-plan
title: Downgrade to a lower plan
category: billing
---
# Downgrade to a lower plan

You can move from Business to Team, or from a paid plan to Free, at any time. Unlike upgrades, downgrades take effect at the end of your current billing period. Until then you keep every feature you paid for.

## Before you downgrade

Check which features you will lose so nothing surprises your team. The most common issues are:

- **Business to Team:** SAML single sign-on, the audit log and custom roles are removed. Activity history is limited to 1 year, and storage drops from 1 TB to 100 GB.
- **Team or Business to Free:** Only 3 members and 5 active projects stay active, file uploads are limited to 10 MB, total storage is limited to 2 GB, timesheet approvals stop and every integration except Slack is disconnected.

## How to downgrade

1. Go to **Settings > Billing** and click **Change plan**.
2. Select the lower plan. Fernhill lists the features and limits that will change.
3. Click **Schedule downgrade**. The page now shows "Downgrade scheduled" with the date it takes effect.

To undo a scheduled downgrade, click **Keep current plan** on the same page any time before that date.

## What happens on the downgrade date

When the downgrade takes effect:

- If you used SAML single sign-on, members are signed out and must sign in with their email and password or with Google. Fernhill sends each of them a password setup email.
- The audit log is kept for 90 days so you can export it from **Settings > Security > Audit log**, then it is deleted.
- Members with a custom role are moved to the Member role. Admins stay Admins.
- On a move to Free, the Owner chooses which 3 members stay active. Other members are deactivated, not deleted.
- Projects beyond the 5 active project limit on Free are archived, starting with the least recently updated.

## Refunds and credit on annual plans

If you downgrade an annual plan within 30 days of buying or renewing it, you can choose an immediate downgrade with a full refund instead of waiting until the end of the term. After 30 days, the downgrade still takes effect at the end of the term, or you can downgrade immediately and receive the unused value as account credit. Credit is applied automatically to future invoices.

Monthly plans are not refunded. A monthly downgrade simply takes effect at your next renewal date.

## Downgrading with too much storage

If your files use more storage than the lower plan allows, the downgrade still goes through, but new uploads are blocked until you are back under the limit. Existing files stay available to view and download.

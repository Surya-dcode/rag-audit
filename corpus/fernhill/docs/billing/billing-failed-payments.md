---
id: billing-failed-payments
title: Failed payments, retries and the grace period
category: billing
---
# Failed payments, retries and the grace period

If a renewal or seat charge fails, Fernhill does not lock your workspace right away. Payments are retried automatically, and your team keeps working normally during a grace period while you fix the problem.

## Why payments fail

The most common reasons, with the message you see in **Settings > Billing**, are:

- "Your card was declined": the bank refused the charge, often because of a spending limit or a fraud check.
- "Your card has expired": the card on file is past its expiry date.
- "Authentication required": your bank wants you to confirm the payment with 3D Secure. Click **Confirm payment** on the billing page to complete it.
- "Insufficient funds": common with debit cards and Direct Debit mandates.

## Retry schedule

After the first failed attempt, Fernhill retries the charge automatically 1 day, 3 days and 7 days later. Each retry uses the current payment method on file, so updating your card before the next retry is usually enough. The billing contact and the Owner get an email after every failed attempt.

You do not have to wait for a retry. To pay right away, open **Settings > Billing > Invoices**, find the invoice marked **Open** and click **Pay now**.

## Grace period

The grace period lasts 14 days from the first failed payment. During this time the workspace works normally for everyone. Owners and billing managers see a red banner reading "Payment failed. Update your payment method to avoid interruption." Members and guests do not see the banner.

## What happens after the grace period

If the invoice is still unpaid after 14 days:

1. The workspace becomes read-only. Everyone can still sign in, view and export projects, tasks and timesheets, but nobody can create or edit anything. Timers that are running are stopped.
2. Upgrades, new seats and new invitations are blocked until the invoice is paid.
3. If the invoice is still unpaid 30 days after the workspace became read-only, the subscription is cancelled and the workspace moves to the Free plan. Free plan limits then apply.

As soon as the open invoice is paid, the workspace returns to normal within a few minutes. Paying after the move to Free does not restore the old subscription automatically; buy the plan again from **Settings > Billing**.

## Direct Debit and bank transfer payments

SEPA and Bacs Direct Debit payments can take up to 5 business days to confirm, so a failure may be reported a few days after the renewal date. The grace period still starts from the day the failure is reported. For pay by invoice customers, the invoice is due 30 days after it is issued, and the 14-day grace period starts on the due date.

## Troubleshooting

- **Bank says the payment was approved but Fernhill says it failed:** The bank may have approved a 3D Secure request that was never completed. Click **Confirm payment** and try again.
- **Charged twice:** One of the charges is usually the $1 card verification hold, which is released within 7 days. If you see two full charges, contact support@fernhill.example with both invoice numbers.
- **Card updated but invoice still open:** Updating a card does not pay an open invoice immediately. Click **Pay now** or wait for the next retry.

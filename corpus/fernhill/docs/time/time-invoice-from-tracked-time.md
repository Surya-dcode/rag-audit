---
id: time-invoice-from-tracked-time
title: Create invoices from tracked time
category: time
---
# Create invoices from tracked time

Fernhill can turn billable time into a client invoice, so you do not have to copy hours into a separate tool. Invoicing is available on the Team plan and above. Only the Owner and Admins can create, send or void invoices. These are invoices you send to your clients; your own Fernhill subscription invoices are under **Settings > Billing**.

## Before you start

- Each project you bill must belong to a client. Set the client in **Project settings > General**.
- Billable entries need an hourly rate. Entries with no rate are added at 0 and flagged.
- Set your company details, logo and default payment terms in **Invoices > Settings**. The default payment terms are Net 30.

## Create the invoice

1. Go to **Invoices** and click **New invoice > From tracked time**.
2. Choose the client and the date range.
3. Tick the projects to include. Only billable entries that have not been invoiced yet are offered.
4. Choose how to group lines: one line per project, per task, per person, or per entry.
5. Optionally tick **Only include approved time** to leave out entries from weeks that are not approved.
6. Click **Create draft**.

The draft opens in the editor, where you can change line descriptions, add fixed-price lines or expenses, apply a discount, and add up to two tax rates. Lines created from tracked time keep a link to their entries.

## Numbering and currency

Invoices are numbered INV-0001, INV-0002 and so on. Change the prefix and next number in **Invoices > Settings > Numbering**. The invoice uses the project's currency; you cannot mix projects with different currencies on one invoice.

## Send the invoice

Click **Send** to email the client a PDF and a link to view the invoice online, or click **Mark as sent** if you deliver it yourself. Once an invoice is sent, its entries are marked as invoiced. Their duration, rate and billable status are then frozen, and they cannot be added to another invoice.

## Invoice statuses

| Status | Meaning |
|---|---|
| Draft | Editable; entries are reserved but not frozen |
| Sent | Delivered to the client; entries are frozen |
| Paid | Payment recorded manually or synced from accounting |
| Void | Cancelled; entries are released and can be invoiced again |

Deleting a draft also releases its entries. Sent invoices cannot be deleted, only voided, so your numbering has no gaps.

## Record payments

Click **Record payment** on a sent invoice and enter the amount and date. Partial payments are allowed; the invoice becomes Paid when the full amount is recorded. If QuickBooks Online or Xero is connected, payments recorded there are synced back automatically.

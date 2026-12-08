---
id: time-quickbooks-xero-sync
title: Sync invoices with QuickBooks Online and Xero
category: time
---
# Sync invoices with QuickBooks Online and Xero

If your accountant works in QuickBooks Online or Xero, Fernhill can send the invoices you create from tracked time straight into your accounting system and bring payment status back. Accounting integrations need the Team plan or higher, and only the Owner or an Admin can connect them.

## Connect your accounting system

1. Go to **Settings > Integrations** and choose **QuickBooks Online** or **Xero**.
2. Click **Connect** and sign in to your accounting company. Approve the access request.
3. Back in Fernhill, map the settings described below and click **Start syncing**.

A workspace can be connected to one accounting system at a time. To switch from QuickBooks Online to Xero, disconnect first. Disconnecting does not delete anything already synced.

## Mapping

- **Income account**: the account that invoice lines are posted to. The default is "Services" in QuickBooks Online and account code 200 in Xero.
- **Tax rates**: each tax rate used on Fernhill invoices must be matched to a tax rate in your accounting system. Invoices that use an unmatched rate do not sync.
- **Clients**: Fernhill matches clients to existing customers (QuickBooks) or contacts (Xero) by exact name. Clients with no match are created as new customers or contacts.

## What syncs

| Item | Direction | When |
|---|---|---|
| Sent invoices | Fernhill to accounting | When the invoice is sent or marked as sent |
| Invoice edits and voids | Fernhill to accounting | Within a few minutes |
| Payments | Accounting to Fernhill | Every hour |
| Clients | Fernhill to accounting | When their first invoice syncs |

Draft invoices, individual time entries, cost rates and budgets are never sent to your accounting system. Payments recorded in Fernhill are not pushed to the accounting system, to avoid recording them twice, so record payments in one place only.

## Sync errors

Invoices that fail to sync show a red icon in the **Invoices** list. Open the invoice to see the reason. Common errors:

- "Tax rate not mapped": add the rate under **Settings > Integrations > Mapping**, then click **Retry sync**.
- "Currency not enabled in your accounting company": turn on that currency in your accounting system, or invoice in your home currency.
- "Duplicate document number": an invoice with the same number already exists in the accounting system. Change the next number in **Invoices > Settings > Numbering**.
- "Connection expired": Xero connections expire after 60 days without use, and QuickBooks Online connections expire after 100 days. Click **Reconnect**.

## Limits

Only QuickBooks Online is supported; QuickBooks Desktop is not. Invoices sent before you connected are not synced automatically, but you can select them in the **Invoices** list and choose **Sync to accounting**, up to 100 at a time.

---
id: time-hourly-rates
title: Set hourly rates
category: time
---
# Set hourly rates

Hourly rates turn billable hours into money. Fernhill uses them in the billable amount column of reports, in money budgets, and on invoices created from tracked time. You can set rates at four levels, and the most specific rate always wins.

## The four rate levels

1. **Workspace default rate**: one rate for all billable work in the workspace. Set it in **Settings > Time tracking > Rates**.
2. **Member rate**: a person's rate across every project. Set it in **Settings > Members**, open the person and edit **Billable rate**.
3. **Project rate**: one rate for everyone working on a project. Set it in **Project settings > Time > Billing method > Project hourly rate**.
4. **Project member rate**: a person's rate on one specific project. Set it in **Project settings > Time > Billing method > Rate per person**.

On the Free plan only the workspace default rate is available. Member, project and project member rates need the Team plan or higher.

## Which rate is used

When Fernhill prices a billable entry, it checks the levels in this order and uses the first one that has a value:

1. Project member rate
2. Project rate
3. Member rate
4. Workspace default rate

For example, if the workspace default is $100, Priya's member rate is $120, and the Website Redesign project has a project rate of $140, Priya's time on Website Redesign is priced at $140. If the project then sets a project member rate of $150 for Priya, her entries on that project use $150, while everyone else on the project stays at $140.

If no level has a rate, billable entries show an amount of 0 and a warning icon in reports.

## Changing a rate

When you save a new rate, Fernhill asks which entries it should apply to:

- **From today onward** (the default): past entries keep their old rate.
- **From a specific date**: entries on or after the date you pick use the new rate.
- **All entries, including past ones**: every uninvoiced entry is repriced.

Entries already on a sent invoice are never repriced, whichever option you choose. Entries inside a locked period are repriced only if you pick a date before the lock and confirm the warning.

## Currency and limits

Rates are entered in the project's currency, which defaults to the workspace currency. Rates can have up to two decimal places, and the maximum rate is 9,999.99 per hour.

## Who can see rates

The Owner and Admins can see and edit every rate. Members do not see rates unless an Admin turns on **Show billable rates to members**, in which case they can see their own rate and the amounts on their own entries, but not other people's. Guests never see rates.

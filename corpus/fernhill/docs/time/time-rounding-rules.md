---
id: time-rounding-rules
title: Rounding rules for tracked time
category: time
---
# Rounding rules for tracked time

Many agencies bill in fixed increments, such as quarter hours. Fernhill can round durations for you without changing what people actually tracked. Rounding is set per workspace by Admins and the Owner in **Settings > Time tracking > Rounding**.

## Options

Choose a direction and an increment:

- Direction: **Round up**, **Round down** or **Round to nearest**.
- Increment: 1, 5, 6, 10, 15, 30 or 60 minutes.

The default is no rounding. A common setup for legal and consulting work is rounding up to 6 minutes (one tenth of an hour).

## Where rounding applies

Rounding is applied to each entry separately, and then the rounded entries are added up. It is not applied to totals. For example, with rounding up to 15 minutes, three entries of 7 minutes each become 45 minutes, not 30.

Rounding affects reports, exports and invoices. It never changes the stored entry, so the timesheet, the timer and the entry detail panel always show the real tracked duration. Reports include a **Rounding** switch in the toolbar so you can compare rounded and unrounded totals. Budgets always use unrounded time.

## Changing the rule later

A new rounding rule applies to every report you open afterwards, including reports covering past dates. Invoices that were already created keep the amounts they had when they were created.

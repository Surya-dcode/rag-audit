---
id: time-project-budgets
title: Project budgets and budget alerts
category: time
---
# Project budgets and budget alerts

A project budget tells you how much of the agreed work has been used. Fernhill compares tracked time against the budget as entries come in and alerts you before the project runs over. Budgets are available on the Team plan and above.

## Choose a budget type

Open the project and go to **Project settings > Budget**. Pick one of these types:

- **Hours budget**: a total number of hours, for example 120 hours.
- **Money budget**: a total billable amount, for example $18,000. Each billable entry counts at its hourly rate.
- **Cost budget**: a total internal cost, calculated from cost rates. This option appears only on the Business and Enterprise plans.

A project can have one budget at a time. Changing the type keeps the tracked time but recalculates the progress.

## Total or monthly

Choose **Total budget** for fixed-scope work, or **Monthly budget** for retainers. A monthly budget resets on the 1st of each month in the workspace time zone. Unused budget does not roll over unless you turn on **Carry over unused budget**.

## What counts toward the budget

- Hours budgets count billable and non-billable time. Turn off **Include non-billable time** to count only billable hours.
- Money budgets count only billable time, because non-billable time has no amount.
- Time off never counts toward any budget.
- Budgets use the real tracked duration, never the rounded one.

## Budget alerts

By default Fernhill sends alerts when a project reaches 80% and 100% of its budget. You can edit these thresholds and add more, up to 5 per project, with any value between 1% and 200%. Alerts go to the project's owners and to every Admin, by email and in the notification bell. If Slack is connected, you can also post alerts to a channel picked in **Project settings > Budget > Notify a Slack channel**.

Each threshold fires once per budget period. If someone deletes entries and the project drops back below a threshold, the alert can fire again when it is crossed the next time.

## Budget progress

The budget bar on the project header is green until the first threshold, amber after it, and red once the project goes over 100%. Hover over the bar to see used, remaining and the percentage.

## Stop tracking at the limit

On the Business and Enterprise plans you can turn on **Block new time when the budget is used up**. Members then cannot start timers or add entries on the project once it reaches 100%. Admins and the Owner can still track time, and existing entries are not changed.

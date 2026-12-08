---
id: projects-statuses-and-workflows
title: Task statuses and custom workflows
category: projects
---
# Task statuses and custom workflows

A status shows where a task is in your process. The set of statuses a project uses, in order, is called its workflow. New projects start with the default workflow: To do, In progress and Done.

## Status categories

Every status belongs to one of four categories, which Fernhill uses for reporting and automation:

- **Not started**: work hasn't begun (for example To do or Backlog).
- **In progress**: someone is working on it (for example In progress or In review).
- **Done**: the task is complete. Moving a task to any Done status marks it complete.
- **Cancelled**: the task won't be done. Cancelled tasks count as closed but are left out of completion rates.

## Edit statuses on the Free plan

On the Free plan you can rename the three default statuses, change their colors and add statuses, up to 5 per project. Statuses on the Free plan are set per project and can't be shared.

## Custom workflows (Team and above)

On Team, Business and Enterprise plans you can build workflows with up to 20 statuses and reuse them across projects.

1. Go to **Settings > Workflows** and click **New workflow**.
2. Add statuses, give each a name and color, and assign a category.
3. Drag statuses into the order you want. Board view shows columns in this order.
4. Click **Save**.
5. To use it, open a project and choose the workflow in **Project settings > Workflow**.

When you change a project's workflow, Fernhill asks you to map each old status to a new one. Tasks are moved in one step, and the change is logged once in each task's activity.

Editing a shared workflow changes it for every project that uses it. To change one project only, choose **Duplicate workflow** first and edit the copy.

## Transition rules (Business and Enterprise)

On the Business and Enterprise plans you can restrict which statuses a task can move to from each status. For example, you can require that tasks pass through In review before Done. A member who tries a move that isn't allowed sees "This status change isn't allowed in this workflow." Admins and the project owner can override the rule when needed.

## Delete a status

Before a status can be deleted, its tasks need a new home. Fernhill asks you to pick another status, moves the tasks, and then deletes the status. A workflow must always keep at least one status in the Not started category and one in the Done category.

## Statuses versus labels and priority

Statuses describe stage, and a task has exactly one at a time. Use labels for themes that cut across stages, and priority for urgency.

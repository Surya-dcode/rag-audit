---
id: projects-troubleshooting
title: Troubleshooting projects and tasks
category: projects
---
# Troubleshooting projects and tasks

This page collects the most common problems people run into with projects and tasks, along with the error messages you might see and how to fix them. If none of these help, email support@fernhill.example with the project name, the task ID and a screenshot of any error.

## I can't create a new project

If the **+ New project** button is greyed out, check your role: Guests can't create projects. If you see "You've reached the 5 active project limit on the Free plan," archive a finished project or upgrade to Team. Archived projects don't count toward the limit.

## A task is missing from Timeline view

Timeline view only draws tasks that have at least a due date. Tasks with no dates sit in the **Unscheduled** panel on the left of the timeline. If the panel is empty too, check whether a filter is applied to the view, or whether the task is a subtask: subtasks only show when their parent is expanded.

## I can't find a project someone mentioned

The project may be private, in which case only invited people can see it. Ask the project owner to invite you. It may also be archived: look under **Projects > Archived**. If it was deleted less than 30 days ago, an Admin can restore it from Trash.

## I can edit some tasks but not others

You probably have different access levels in different projects. Open **Project settings > Members** to see your level in that project. Can comment and Can view don't allow changes to task fields. Archived projects are read-only for everyone.

## A dependency won't save

If you see "This dependency would create a loop," the predecessor you picked already depends on this task somewhere down the chain. Open Timeline view to follow the arrows and remove the link that closes the loop. If the dependency type you want is greyed out, you're on the Free plan, which supports only Finish to start. If the task you want to link is in another project, cross-project dependencies need a Business or Enterprise plan.

## Dates moved on their own

If a task's dates changed and nobody edited it directly, a predecessor probably moved. When **Auto-shift dependent tasks** is on, moving a predecessor later shifts every dependent task too. Check the task's activity log: automatic moves are recorded as "Rescheduled by dependency on" followed by the predecessor's ID. Turn the setting off in **Project settings > Dates** if you'd rather move dates yourself.

## A moved task lost its custom field values

When a task moves to a project that doesn't have the same custom fields, those values are dropped unless **Add missing fields to destination** was ticked. Values dropped this way can't be recovered from Trash. If you exported the project before the move, you can copy the values back from the export.

## CSV import problems

- **Accented letters look garbled**: the file wasn't saved as UTF-8. Re-save it with UTF-8 encoding and import again.
- **Dates are wrong or swapped**: the date format chosen on the mapping screen doesn't match the file. A date like 03/04/2026 reads as 3 April with DD/MM/YYYY and as 4 March with MM/DD/YYYY.
- **"File has too many rows"**: split the file. The limit is 5,000 rows per file on paid plans and 1,000 on Free.
- **Tasks are unassigned**: the assignee email in the file doesn't match anyone in the workspace.

## Subtask can't be added

"Subtasks can only be nested 4 levels deep" means the parent is already at the deepest level. Add the subtask one level up, or use a checklist inside the deepest subtask instead.

## File upload fails

"This file is larger than your plan allows" means the file is over 10 MB on Free or 250 MB on paid plans. If uploads fail with "Workspace storage is full," an Admin can free space by deleting old attachments, which frees storage straight away, or by upgrading.

## Changes aren't showing for my teammates

Fernhill syncs changes in real time. If a teammate doesn't see your edit within a few seconds, ask them to reload the page. Check status.fernhill.example for any ongoing incident. Search can take about 30 seconds to pick up new and edited tasks.

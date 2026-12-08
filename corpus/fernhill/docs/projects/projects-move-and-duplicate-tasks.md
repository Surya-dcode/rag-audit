---
id: projects-move-and-duplicate-tasks
title: Move and duplicate tasks between projects
category: projects
---
# Move and duplicate tasks between projects

You can move a task to a different project when it was filed in the wrong place, or duplicate it when you need a copy. Both actions are available from the task's **...** menu, and from the bulk edit bar when several tasks are selected. You need Can edit access in both the source and the destination project.

## Move a task

1. Open the task and click **...** in the top right of the panel.
2. Choose **Move to project**.
3. Pick the destination project and, optionally, a section.
4. Review the summary of what will change, then click **Move**.

A moved task gets a new task ID with the destination's project key, for example WEB-142 might become APP-58. Links to the old ID keep working and redirect to the new one. Subtasks, checklists, attachments, comments, time entries and the activity log all move with the task.

### What changes when a task moves

- **Status**: if the destination uses a different workflow, the task takes the first status in the same category. A task that was In review (In progress category) lands in the first In progress status of the destination.
- **Custom fields**: values for fields that exist in both projects are kept. Values for fields that don't exist in the destination are dropped, unless you tick **Add missing fields to destination** in the move summary.
- **Dependencies**: on Business and Enterprise plans dependencies are kept, because cross-project links are allowed. On Free and Team plans, dependencies with tasks left behind in the old project are removed.
- **Access**: Guests who could see the task only through the old project lose access to it.

### Moving a subtask

When you move a subtask on its own, it becomes a top-level task in the destination. To keep it nested, move its parent instead.

## Duplicate a task

1. Open the task and choose **...** > **Duplicate**, or press **Ctrl+D** (**Cmd+D** on Mac).
2. Choose the project for the copy. It defaults to the current project.
3. Choose what to include. Subtasks, checklists, assignees, dates, labels and custom field values are included by default. Attachments and comments are left out by default; tick them to include them.
4. Click **Duplicate**.

The copy's title starts with "Copy of" and gets a new task ID. Time entries and the activity log are never duplicated. Recurring settings are copied, so a duplicated recurring task also repeats. Dependencies are not copied.

You can duplicate up to 500 tasks at a time using bulk edit. Duplicating attachments copies the files, so they count toward your workspace storage a second time.

## Common questions

**Can I move a task to a project in another workspace?** No. Tasks can only move between projects in the same workspace. Export the task and import it into the other workspace instead.

**Why can't I see a project in the destination list?** The list only shows projects where you have Can edit access or higher, and it hides archived projects. Ask the project owner for access, or unarchive the project first.

**Can I undo a move?** There is no undo button, but you can move the task back. Its original task ID is not restored; it gets the next free number in the original project.

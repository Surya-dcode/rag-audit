---
id: projects-export-project-data
title: Export project data to CSV or JSON
category: projects
---
# Export project data to CSV or JSON

You can export a project's tasks to keep a backup, share them with someone outside Fernhill or work with them in a spreadsheet. Anyone with Can view access or higher can export a project. This article covers tasks; timesheets and reports have their own exports.

## Choose a format

- **CSV** gives one row per task, including subtasks. Subtasks have a Parent ID column pointing to their parent's task ID, so the file can be imported back into Fernhill. Comments are not included in CSV exports.
- **JSON** gives the full structure of the project: sections, tasks, subtasks, checklists, dependencies, custom field definitions and values, and comments.

Neither format includes the attached files themselves. Both list each attachment's file name and a link that works for anyone signed in with access to the task.

## Export a project

1. Open the project and click **...** next to its name.
2. Choose **Export**.
3. Pick CSV or JSON and choose whether to include completed tasks.
4. Click **Export**.

Projects with up to 2,000 tasks download straight away. Larger projects are prepared in the background, and Fernhill emails you a download link that stays valid for 7 days.

## Export only some tasks

To export a subset, apply a filter or open a saved filter first, then choose **... > Export current view**. Only the tasks visible in that view are exported, in CSV format.

## Dates and time zones

Dates are exported in YYYY-MM-DD format. Due times are converted to UTC in JSON exports and to your own time zone in CSV exports.

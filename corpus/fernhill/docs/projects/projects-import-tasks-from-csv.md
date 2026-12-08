---
id: projects-import-tasks-from-csv
title: Import tasks from a CSV file
category: projects
---
# Import tasks from a CSV file

If your tasks live in a spreadsheet or another tool, you can bring them into Fernhill with a CSV file. Each row becomes a task, and you decide which column fills which field. You need Can edit access to the project you're importing into.

## Prepare your file

- Save the file as CSV with UTF-8 encoding. Other encodings can turn accented letters into garbled characters.
- The first row must contain column headers.
- Include a column for the task title. It's the only required column, and rows with an empty title are skipped.
- Separate multiple values in one cell, such as several labels or assignees, with semicolons, for example `design;urgent-client`.
- Identify assignees by the email address they use in Fernhill.

A single file can have up to 5,000 rows on Team, Business and Enterprise plans and up to 1,000 rows on the Free plan. The file can be up to 10 MB. To import more, split the data into several files.

## Run the import

1. Open the project and click **...** next to its name.
2. Choose **Import > CSV file** and upload your file.
3. On the mapping screen, pick a Fernhill field for each column, or choose **Don't import** to skip it.
4. Choose the date format used in the file: YYYY-MM-DD, DD/MM/YYYY or MM/DD/YYYY.
5. Review the preview of the first 10 tasks.
6. Click **Import**.

Small files finish in a few seconds. Larger files run in the background, and you get an Inbox notification when the import is done.

## Column mapping

| Fernhill field | What the column should contain |
|---|---|
| Title | Task name (required) |
| Description | Plain text or Markdown |
| Assignee | One or more email addresses |
| Status | A status name in the project's workflow |
| Start date, Due date | Dates in the format you chose |
| Priority | Urgent, High, Medium, Low or blank |
| Labels | One or more label names |
| Section | A section name; missing sections are created |
| Task ID | Your own ID for the row, used to link subtasks |
| Parent ID | The Task ID of the row this task should sit under |
| Custom field | A value matching the field's type |

You can also map a column to **New custom field** on the mapping screen, which creates the field as part of the import. The new fields count toward your plan's custom field limit.

## How Fernhill handles unmatched values

- **Assignees** whose email isn't in the workspace are left unassigned. Fernhill doesn't send invitations during an import.
- **Statuses** that don't exist in the workflow are mapped to the first Not started status, unless you tick **Create missing statuses**.
- **Labels** that don't exist are created.
- **Priority** values that aren't one of the five levels are set to No priority.

## Subtasks

To import subtasks, give every row a value in a Task ID column and fill the Parent ID column on each subtask with its parent's Task ID. The parent row can appear anywhere in the file. The normal nesting limit applies, so rows deeper than 4 levels below a top-level task are imported as top-level tasks and listed in the error report.

## Errors and undo

When the import finishes, a summary shows how many tasks were created and how many rows were skipped. Click **Download error report** to get a CSV of skipped rows with a reason for each. Fix those rows and import just them again.

If the result isn't what you expected, go to **... > Import > Import history** and click **Undo import**. Undo removes every task that import created, and it's available for 24 hours after the import finishes.

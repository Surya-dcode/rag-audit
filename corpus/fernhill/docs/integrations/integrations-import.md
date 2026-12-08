---
id: integrations-import
title: Import from other tools with CSV or the Importer
category: integrations
---
# Import from other tools with CSV or the Importer

You can bring projects and tasks into Fernhill in two ways: the Importer, which connects directly to several popular project management tools, or a CSV file, which works with any tool that can export a spreadsheet. Both are at **Settings > Import**, and only the Owner and Admins can run an import.

## Which one to use

| | Importer | CSV import |
|---|---|---|
| Projects and tasks | Yes | Yes, one project per file |
| Subtasks | Yes | Yes, with a parent column |
| Comments | Yes | No |
| Attachments | Yes | No |
| Assignees | Matched by email | Matched by email |
| Time entries | No | No |

Use the Importer when it supports your old tool, because it keeps comments and attachments. Use CSV for anything else, or when you want to clean up data in a spreadsheet before importing.

## Use the Importer

1. Go to **Settings > Import** and choose your old tool from the list.
2. Sign in to that tool and authorize read access.
3. Select the projects to import. Archived projects can be included by turning on **Include archived**.
4. Match people from the old tool to Fernhill members. Unmatched people can be invited as Members, as Guests, or left unassigned.
5. Click **Start import**.

Imports run in the background. You can keep working, and you receive an email when the import finishes. Large imports with thousands of attachments can take several hours.

## Prepare a CSV file

The file must be UTF-8 encoded, have a header row and be no larger than 5 MB or 10,000 rows. Recognized columns are Title (required), Description, Status, Assignee email, Due date, Priority, Tags, Section and Parent task. Due dates can be written as YYYY-MM-DD or in your workspace's date format. Download a template from the import page to start with the right columns. Other columns can be mapped to custom fields in the next step or skipped.

To create subtasks, put the exact title of the parent task in the Parent task column. The parent must appear in the same file, earlier or later.

## Plan limits

Imported projects count toward your plan's limits. On the Free plan, an import that would bring the workspace above 5 active projects stops before creating anything, so archive projects or upgrade first. Imported attachments count toward storage, and files larger than your plan's maximum file size are skipped and listed in the import report.

## Undo an import

For 7 days after an import, you can click **Undo import** next to it in **Settings > Import > History**. This moves every project created by that import to Trash, where it stays for 30 days. Changes you made to imported tasks after the import are moved to Trash with them.

## Troubleshooting

- "Column Title is required": the header row is missing or the first column has a different name.
- Strange characters in task names: the file is not UTF-8. Save it again as "CSV UTF-8" from your spreadsheet app.
- Assignees missing: the email in the file does not match any member or invited person.

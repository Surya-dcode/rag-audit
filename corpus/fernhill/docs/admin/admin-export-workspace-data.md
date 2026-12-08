---
id: admin-export-workspace-data
title: Export all workspace data
category: admin
---
# Export all workspace data

You can download a complete copy of your workspace for a backup, an audit or a move to another tool. Only the Owner and Admins can export a whole workspace. To export a single project, a report or timesheets instead, use the export option in that view.

## What the export includes

The export is a single ZIP file containing:

- One JSON file per object type: projects, tasks and subtasks, comments, members, tags, custom fields and time entries.
- CSV copies of tasks and time entries, for opening in a spreadsheet.
- A files folder with every attachment, sorted into folders named after their projects (paid plans only).
- A manifest.json file listing the export date, workspace ID and the number of records in each file.

The export does not include the audit log, integration credentials, passwords, personal access tokens or items in Trash. On the Free plan, attachments are left out and listed in attachments.csv with their names and sizes instead.

## Start an export

1. Go to **Settings > Data > Export workspace**.
2. Choose whether to include attachments and archived projects.
3. Click **Start export**.
4. Wait for the email that says the file is ready. Small workspaces take a few minutes; very large workspaces with many attachments can take up to 24 hours.

You can run one workspace export at a time and start a new one at most once every 24 hours.

## Download the file

The email contains a link to download the ZIP. The download link lasts 7 days and works only for the person who started the export, after signing in. If the file is larger than 10 GB, it is split into parts named export-part-1.zip, export-part-2.zip and so on. After 7 days the file is deleted and you need to run a new export.

## Using the data

JSON files use the same field names as the REST API, so you can read them with the same code you use for api.fernhill.example. Dates are in UTC in ISO 8601 format. Task IDs and project IDs match the IDs in the app, which makes it easy to match records between files.

## Troubleshooting

- **The export button is greyed out**: an export is already running, or one finished less than 24 hours ago. The page shows when you can start the next one.
- **The link says "Export expired"**: the 7-day window has passed. Start a new export.
- **The ZIP will not open**: large exports use ZIP64, which some older built-in unzip tools cannot read. Try a current archive tool.

Every export is recorded in the audit log on Business and Enterprise plans, including who downloaded it.

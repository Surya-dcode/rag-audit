---
id: projects-search-syntax
title: Search syntax for tasks and projects
category: projects
---
# Search syntax for tasks and projects

Search finds tasks, projects and comments across every project you have access to. Press **/** anywhere to jump to the search box, then type plain words or use operators to narrow the results.

## What search looks at

Plain words match task titles, task descriptions, comments, project names and attachment file names. Search does not look inside the contents of attached files. New and edited tasks are usually searchable within about 30 seconds.

Results are limited to 500 matches. If you hit that cap, add operators to narrow the search.

## Operators

| Operator | Example | Finds |
|---|---|---|
| `assignee:` | `assignee:me`, `assignee:dana` | Tasks assigned to a person. Use `assignee:none` for unassigned tasks. |
| `project:` | `project:WEB` | Tasks in a project, by project key or name |
| `status:` | `status:"In review"` | Tasks in a status. Use quotes for names with spaces. |
| `label:` | `label:bug` | Tasks with a label |
| `priority:` | `priority:urgent` | Tasks with a priority |
| `due:` | `due:today`, `due:overdue`, `due:<2027-01-31` | Tasks by due date |
| `created:` | `created:>2026-10-01` | Tasks by creation date |
| `is:` | `is:open`, `is:completed`, `is:archived`, `is:milestone`, `is:recurring` | Tasks by state |
| `has:` | `has:attachment`, `has:subtasks`, `has:dependency` | Tasks that have something |
| `in:` | `in:comments` | Limits plain words to one place: `in:title`, `in:description` or `in:comments` |

Dates use the YYYY-MM-DD format and can be combined with `<`, `>`, `<=` and `>=`. Relative words such as `today`, `tomorrow`, `this-week` and `next-week` also work.

## Combining terms

- Words and operators separated by spaces must all match. `logo assignee:me` finds tasks assigned to you that mention "logo".
- Use `OR` in capital letters to match either term: `label:bug OR label:regression`.
- Put a minus sign in front of a term to exclude it: `-status:Done` or `-label:internal`.
- Use double quotes for an exact phrase: `"homepage hero"`.

Searches are not case sensitive, except for `OR`, which must be in capitals.

## Archived and completed tasks

By default, search includes open and completed tasks but leaves out tasks in archived projects. Add `is:archived` to search only archived projects. Deleted tasks in Trash never appear in search.

## Save a search

Click **Save search** under the search box to keep the query. Saved searches appear under **Search > Saved** and run against the latest data each time you open them. You can keep up to 25 saved searches. Saved searches are personal; to share a set of filters with your team, use a saved filter inside a project instead.

## Examples

- `assignee:me due:overdue is:open` finds your overdue open tasks.
- `project:WEB has:attachment -status:Done` finds unfinished tasks with files in the WEB project.
- `in:comments "sign off" created:>2026-11-01` finds recent tasks whose comments mention "sign off".

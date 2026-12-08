---
id: integrations-api-filtering-sorting
title: Filter and sort API results
category: integrations
---
# Filter and sort API results

Most list endpoints accept query parameters to filter and sort results, so you fetch only what you need.

## Filters

Common filters on /tasks are project_id, assignee_id, status (open or completed), due_before, due_after and updated_since. Dates use ISO 8601. Combine filters with &, and all conditions must match. To match several values for one filter, separate them with commas, for example status=open,completed. You can use up to 10 filters in one request. To sync changes efficiently, store the time of your last run and pass it as updated_since.

## Sorting

Use the sort parameter with a field name, such as sort=due_date. Add a minus sign for descending order: sort=-updated_at. Sortable fields on tasks are created_at, updated_at, due_date, priority and title. Without a sort parameter, results are returned by created_at, oldest first. Sorting by an unsupported field returns 400 with the code invalid_sort.
